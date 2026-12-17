"""
eBay Product Research parser. It runs BLIND: no sale count or price is ever printed.

Input: pages the author saves by hand from scrapers/ebay_links.html (Chrome "Webpage, Single File",
.mhtml), in data/raw/ebay/<run>/. eBay's terms forbid automated access (OPEN-16), so nothing here
touches the network. File names don't matter: each .mhtml carries its own search URL.

What it reads from each page: the "Total sold" chart (Highcharts column series). Each column is one
week; its pixel height converts back to a sale count using the y-axis labels. The x-axis labels
date the columns. Bucket 0 starts on the search's start date; every later bucket starts on a Monday.

Pages whose search isn't a list card (market series, ban benchmarks, donors) are parsed too and
labelled "search: <keywords>".

Outputs
  data/derived/ebay/weekly_sold_<run>.csv       card, week_start, sold, exact   (local, gitignored)
  prereg/coverage/ebay_<run>.csv                coverage only, no values           (commit this)
  data/manifests/ebay_<run>.sha256              hashes of every raw file           (commit this)

Usage (PowerShell, from the repo root)
  py scrapers\\ebay_parse.py                  # run = today's date
  py scrapers\\ebay_parse.py --run 2026-12-06
"""
import argparse
import csv
import email
import json
import re
import sys
import urllib.parse
from datetime import date, datetime, timedelta, timezone
from email import policy
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REPO, write_manifest  # noqa: E402

MONTHS = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
OTHER_GAME = re.compile(r"pok[eé]mon|yu-?gi-?oh|lorcana|one piece|flesh and blood|digimon", re.I)
NOT_GENUINE = re.compile(r"\bproxy\b|\bproxies\b|\bcustom\b|\bart card\b|\baltered\b|\bfan art\b", re.I)


def search_name(card):
    """The phrase searched for a card: the front face of a double-faced card."""
    return card.split(" // ")[0]


def load_cards():
    with open(REPO / "data" / "membership" / "timeline.csv", encoding="utf-8") as f:
        return sorted({r["card"] for r in csv.DictReader(f)})


def read_mhtml(path):
    """Return (search URL, page HTML) from a Chrome single-file save (.mhtml, or .txt with the same
    content) or a "Webpage, Complete" save (.htm). An .htm has no URL header, so the search is
    rebuilt from the page's own embedded queryParams."""
    with open(path, "rb") as f:
        head = f.read(4096)
    if b"Snapshot-Content-Location" in head or b"MIME-Version" in head:
        msg = email.message_from_binary_file(open(path, "rb"), policy=policy.default)
        url = msg.get("Snapshot-Content-Location") or ""
        html = next((p.get_content() for p in msg.walk() if p.get_content_type() == "text/html"), "")
        return url, html
    html = open(path, encoding="utf-8", errors="replace").read()
    m = re.search(r'"queryParams":(\{.*?\})', html)
    url = ""
    if m:
        try:
            qp = json.loads(m.group(1))
            keep = ["marketplace", "keywords", "dayRange", "endDate", "startDate", "categoryId",
                    "offset", "limit", "tabName", "tz"]
            url = "https://www.ebay.com/sh/research?" + urllib.parse.urlencode(
                {k: qp[k] for k in keep if k in qp})
        except ValueError:
            pass
    return url, html


def axis_number(s):
    s = s.replace(",", "").strip()
    mult = 1000 if s.lower().endswith("k") else 1
    return float(s.rstrip("kK")) * mult


def parse_chart(html, start):
    """Return (rows, info). rows = [(week_start, sold)], info = QC fields. Never prints values."""
    svgs = [s for s in re.findall(r"<svg.*?</svg>", html, flags=re.S) if "Trend line" in s]
    if not svgs:
        return None, {"status": "no_total_sold_chart"}
    s = svgs[0]
    # The column series <g> carries both classes; Highcharts may put others between them
    # (e.g. "highcharts-dense-data" when columns render narrow), so match them in any order.
    g = re.search(r'<g class="(?=[^"]*\bhighcharts-column-series\b)(?=[^"]*\bhighcharts-tracker\b)[^"]*"[^>]*'
                  r'transform="translate\(([\d.]+),([\d.]+)\)[^>]*>(.*?)</g>', s, flags=re.S)
    if not g:
        return None, {"status": "no_column_series"}
    tx = float(g.group(1))
    rects = re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', g.group(3))
    if not rects:
        return None, {"status": "no_columns"}

    # y scale from the axis labels (right-aligned numbers)
    ylab = sorted({(float(y), axis_number(v)) for y, v in re.findall(
        r'<text[^>]*text-anchor="end"[^>]*\sy="([\d.]+)"[^>]*>(?:<tspan[^>]*>)?([\d.,]+k?)<', s)},
        key=lambda t: t[1])
    if len(ylab) < 2:
        return None, {"status": "no_y_axis"}
    px_per_unit = (ylab[0][0] - ylab[-1][0]) / (ylab[-1][1] - ylab[0][1])

    # x scale: fit pixel -> days from the month labels
    xlab = [(float(x), lab) for x, lab in re.findall(
        r'<text[^>]*\sx="([\d.]+)"[^>]*>(?:<tspan[^>]*>)?([A-Z][a-z]{2} \d{1,2})<', s)]
    pts, cur = [], start
    for x, lab in sorted(xlab):
        mo, dd = lab.split()
        d = date(cur.year, MONTHS[mo], int(dd))
        if d < cur:
            d = date(cur.year + 1, MONTHS[mo], int(dd))
        pts.append((x, (d - start).days))
        cur = d
    if len(pts) < 2:
        return None, {"status": "no_x_axis"}
    mx = sum(p[0] for p in pts) / len(pts)
    my = sum(p[1] for p in pts) / len(pts)
    b = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)
    a = my - b * mx

    first_monday = start + timedelta(days=(7 - start.weekday()) % 7 or 7)
    rows, worst_x, worst_y = [], 0.0, 0.0
    for i, (x, _y, w, h) in enumerate(rects):
        week = start if i == 0 else first_monday + timedelta(weeks=i - 1)
        fitted = a + b * (tx + float(x) + float(w) / 2)
        worst_x = max(worst_x, abs(fitted - (week - start).days))
        v = float(h) / px_per_unit
        worst_y = max(worst_y, abs(v - round(v)))
        rows.append((week, round(v)))
    exact = px_per_unit >= 1.0 and worst_y < 0.45
    info = {
        "status": "ok" if worst_x <= 3.5 else "x_misaligned",
        "n_weeks": len(rows),
        "week_first": rows[0][0].isoformat(),
        "week_last": rows[-1][0].isoformat(),
        "x_align_days": round(worst_x, 1),
        "exact": "yes" if exact else "approx",
    }
    return rows, info


def title_flags(html):
    """Counts of suspicious titles among the saved top listings. Titles only, never prices."""
    titles = re.findall(r'research-table-row__product-info-name"><span[^>]*>(.*?)</span>', html, flags=re.S)
    titles = list(dict.fromkeys(t.strip() for t in titles))
    return (len(titles), sum(bool(OTHER_GAME.search(t)) for t in titles),
            sum(bool(NOT_GENUINE.search(t)) for t in titles))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default=date.today().isoformat())
    ap.add_argument("--test-card", help="add an out-of-study card (parser test only)")
    a = ap.parse_args()
    raw = REPO / "data" / "raw" / "ebay" / a.run
    # Chrome sometimes saves the single-file page with a .txt extension; the content is the same.
    files = sorted(p for p in raw.iterdir() if p.suffix.lower() in (".mhtml", ".mht", ".txt", ".htm", ".html"))
    print(f"eBay parse, run {a.run}: {len(files)} saved pages in {raw.relative_to(REPO)}")
    if not files:
        print("Nothing to do. Save the pages into that folder first.")
        return

    cards = load_cards() + ([a.test_card] if a.test_card else [])
    by_phrase = {search_name(c).lower(): c for c in cards}
    picked, unknown, others = {}, [], set()
    for f in files:
        url, html = read_mhtml(f)
        q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        kw = (q.get("keywords") or [""])[0].strip().strip('"').lower()
        card = by_phrase.get(kw)
        if not card and kw and not url.startswith("chrome-error"):
            # Not a list card: a market series, benchmark, or donor search. Kept under its raw keywords.
            card = "search: " + (q.get("keywords") or [""])[0].strip()
            if q.get("categoryId", [""])[0] != "183454":
                card += " [category " + (q.get("categoryId", ["all"])[0]) + "]"
            others.add(card)
        if not card:
            why = "load error page" if url.startswith("chrome-error") else "no keywords"
            unknown.append(f"{f.name} ({why})")
            continue
        if (card in cards and q.get("categoryId", [""])[0] != "183454") or q.get("tabName", [""])[0] != "SOLD":
            unknown.append(f.name + " (wrong category or tab)")
            continue
        if card in picked and picked[card][0].stat().st_mtime >= f.stat().st_mtime:
            continue
        start = datetime.fromtimestamp(int(q["startDate"][0]) / 1000, tz=timezone.utc).date()
        picked[card] = (f, html, start)

    out = REPO / "data" / "derived" / "ebay" / f"weekly_sold_{a.run}.csv"
    cov = REPO / "prereg" / "coverage" / f"ebay_{a.run}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    cov.parent.mkdir(parents=True, exist_ok=True)
    n_ok = 0
    with open(out, "w", newline="", encoding="utf-8") as fo, open(cov, "w", newline="", encoding="utf-8") as fc:
        wo, wc = csv.writer(fo), csv.writer(fc)
        wo.writerow(["card", "week_start", "sold", "exact"])
        wc.writerow(["card", "file", "status", "n_weeks", "week_first", "week_last", "x_align_days",
                     "exact", "titles_seen", "titles_other_game", "titles_not_genuine"])
        for card in cards + sorted(others):
            if card not in picked:
                wc.writerow([card, "", "missing"] + [""] * 8)
                continue
            f, html, start = picked[card]
            rows, info = parse_chart(html, start)
            nt, og, ng = title_flags(html)
            wc.writerow([card, f.name, info["status"], info.get("n_weeks", ""), info.get("week_first", ""),
                         info.get("week_last", ""), info.get("x_align_days", ""), info.get("exact", ""),
                         nt, og, ng])
            if rows:
                n_ok += info["status"] == "ok"
                for wk, v in rows:
                    wo.writerow([card, wk.isoformat(), v, info["exact"]])

    missing = [c for c in cards if c not in picked]
    print(f"pages parsed ok: {n_ok} ({len(cards)} list cards, {len(others)} other searches)")
    if missing:
        print(f"missing ({len(missing)}): " + "; ".join(missing))
    if unknown:
        print(f"files not matching a list card ({len(unknown)}): " + "; ".join(unknown))
    print(f"coverage (commit): {cov.relative_to(REPO)}")
    print(f"weekly table (local only): {out.relative_to(REPO)}")
    man = REPO / "data" / "manifests" / f"ebay_{a.run}.sha256"
    write_manifest(raw, man)
    print(f"manifest (commit): {man.relative_to(REPO)}")


if __name__ == "__main__":
    main()
