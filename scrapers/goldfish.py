"""
MTGGoldfish paper price-history scraper. It runs BLIND: no price is ever printed.

For each card it:
  1. searches Goldfish and opens the card page,
  2. collects every printing/variant page (each has its own card_uuid),
  3. requests /price_history_component?type=paper for each uuid (MTGO is never requested),
  4. saves the raw responses, then parses the daily series into a local CSV.

Outputs
  data/raw/goldfish/<run>/...                        raw pages + components (local, gitignored)
  data/derived/goldfish/<tag>/series_<run>.csv       card, printing, uuid, date, price (local, gitignored)
  prereg/coverage/goldfish_<tag>_<run>.csv           coverage only: dates and counts (commit this)
  data/manifests/goldfish_<tag>_<run>.sha256         hashes of every raw file (commit this)

Usage (PowerShell, from the repo root)
  py scrapers\\goldfish.py                     # every card ever on the Game Changers list
  py scrapers\\goldfish.py --cards list.txt --tag donors_batch1   # later: donors, one name per line
Interrupted? Run the same command again. It resumes from what is already saved.
"""
import argparse
import csv
import html
import re
import sys
import urllib.parse
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REPO, Fetcher, write_manifest  # noqa: E402

GF = "https://www.mtggoldfish.com"
XHR = {"X-Requested-With": "XMLHttpRequest"}
JS_ACCEPT = "text/javascript, application/javascript, application/ecmascript, application/x-ecmascript, */*; q=0.01"
RE_POINT = re.compile(rb'd \+= "\\n(\d{4}-\d{2}-\d{2}),\s*([0-9]+(?:\.[0-9]+)?)"')
RE_HREF = re.compile(rb'href="(/price/[^"#?]+)"')
RE_TAG_A = re.compile(rb"<a\s[^>]*>")
RE_ATTR = re.compile(rb'([a-zA-Z_:-]+)=(["\'])(.*?)\2', re.S)
RE_PAGE_UUID = re.compile(rb'id=["\']card_uuid["\'][^>]*value=["\']([0-9a-f-]{36})')
TIMELINE = REPO / "data" / "membership" / "timeline.csv"


def slug(name):
    front = name.split(" // ")[0]
    s = front.lower().replace("'", "").replace("\u2019", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def safe(s):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s)[:150]


def matches(href, sl):
    seg = urllib.parse.unquote(href).rstrip("/").split("/")[-1].replace(" ", "-")
    return seg == sl or seg.startswith(sl + "-")


def label_name(label):
    """Card name from a Goldfish label such as 'Farewell <extended> [NEO] (F)'."""
    return re.split(r" <| \[", html.unescape(label))[0].strip()


def same_card(label, name):
    """A printing belongs to the card only if Goldfish labels it with that exact name.
    The URL prefix alone is not enough: 'farewell-' also matches Farewell to Arms.
    In the gc_ever run every true printing carried a label and every unlabeled one was another card."""
    return label_name(label) in (name, name.split(" // ")[0])


def anchor_uuid_map(page):
    """href -> (uuid, label) from <a> tags that carry both an href and a data-card-uuid."""
    out = {}
    for tag in RE_TAG_A.findall(page):
        attrs = {k.decode(): v.decode("utf-8", "replace") for k, _, v in RE_ATTR.findall(tag)}
        h, u = attrs.get("href", ""), attrs.get("data-card-uuid", "")
        if h.startswith("/price/") and re.fullmatch(r"[0-9a-f-]{36}", u):
            out[h] = (u, attrs.get("data-card-id", ""))
    return out


def run_id(base, tag):
    f = base / f"{tag}.run"
    if f.exists():
        return f.read_text().strip()
    rid = date.today().isoformat()
    base.mkdir(parents=True, exist_ok=True)
    f.write_text(rid)
    return rid


def load_cards(path):
    p = Path(path)
    if p.suffix.lower() == ".csv":
        with open(p, encoding="utf-8") as f:
            return sorted({r["card"] for r in csv.DictReader(f)})
    return [l.strip() for l in p.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def scrape_card(fx, name, w_series, w_cov):
    sl = slug(name)
    d = safe(sl)
    print(f"\n[{name}]")
    q = GF + "/q?" + urllib.parse.urlencode({"query_string": name.split(" // ")[0]})
    st, sp = fx.get(q, f"{d}/search.html", "text/html")
    if st != 200:
        w_cov.writerow([name, "", "", "", 0, "", "", f"search HTTP {st}"])
        return 0
    hrefs = [h.decode() for h in RE_HREF.findall(sp)]
    hits = [h for h in hrefs if matches(h, sl)]
    pages, own_uuid = {}, None
    if RE_PAGE_UUID.search(sp):  # search went straight to a card page
        pages["(search)"] = sp
    if hits:
        st, cp = fx.get(GF + hits[0], f"{d}/card_{safe(hits[0])}.html", "text/html")
        if st == 200:
            pages[hits[0]] = cp
            m = RE_PAGE_UUID.search(cp)
            if m:
                own_uuid = (m.group(1).decode(), "")
    if not pages:
        print("  no matching Goldfish page")
        w_cov.writerow([name, "", "", "", 0, "", "", "no_match"])
        return 0

    links, amap = set(hits), {}
    for pg in pages.values():
        links |= {h.decode() for h in RE_HREF.findall(pg) if matches(h.decode(), sl)}
        amap.update(anchor_uuid_map(pg))
    if own_uuid and hits and hits[0] not in amap:
        amap[hits[0]] = own_uuid
    print(f"  {len(links)} printing/variant pages")

    n_ok = 0
    for href in sorted(links):
        uuid, label = amap.get(href, ("", ""))
        if not same_card(label, name):
            w_cov.writerow([name, href, uuid, label, 0, "", "", "other_card"])
            print(f"  {href}: skipped, not labeled as {name}")
            continue
        if not uuid:
            st, pg = fx.get(GF + href, f"{d}/page_{safe(href)}.html", "text/html")
            m = RE_PAGE_UUID.search(pg) if st == 200 else None
            uuid = m.group(1).decode() if m else ""
        if not uuid:
            w_cov.writerow([name, href, "", label, 0, "", "", "no_uuid"])
            print(f"  {href}: no uuid")
            continue
        qs = urllib.parse.urlencode({"card_uuid": uuid, "selector": "#tab-paper", "type": "paper", "price_type": "card"})
        st, comp = fx.get(f"{GF}/price_history_component?{qs}", f"{d}/component_{uuid}.js", JS_ACCEPT, XHR)
        if st != 200:
            w_cov.writerow([name, href, uuid, label, 0, "", "", f"component HTTP {st}"])
            print(f"  {href}: component HTTP {st}")
            continue
        pts = RE_POINT.findall(comp)
        for dt, px in pts:
            w_series.writerow([name, href, uuid, label, dt.decode(), px.decode()])
        if pts:
            first, last = pts[0][0].decode(), pts[-1][0].decode()
            w_cov.writerow([name, href, uuid, label, len(pts), first, last, "ok"])
            print(f"  {href}: {len(pts)} days {first}..{last}")
            n_ok += 1
        else:
            w_cov.writerow([name, href, uuid, label, 0, "", "", "empty"])
            print(f"  {href}: empty (no paper series)")
    return n_ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cards", default=str(TIMELINE), help="timeline.csv or a text file with one card name per line")
    ap.add_argument("--tag", default="gc_ever", help="label for this card set")
    ap.add_argument("--limit", type=int, default=0, help="only the first N cards (for a test run)")
    ap.add_argument("--run", default="", help="reuse an earlier run id (YYYY-MM-DD) so cached pages are read, not refetched")
    a = ap.parse_args()

    base = REPO / "data" / "raw" / "goldfish"
    rid = a.run or run_id(base, a.tag)
    raw = base / f"{a.tag}_{rid}"
    cards = load_cards(a.cards)
    if a.limit:
        cards = cards[: a.limit]
    der = REPO / "data" / "derived" / "goldfish" / a.tag
    der.mkdir(parents=True, exist_ok=True)
    cov_path = REPO / "prereg" / "coverage" / f"goldfish_{a.tag}_{rid}.csv"
    cov_path.parent.mkdir(parents=True, exist_ok=True)
    print(f"Goldfish scrape '{a.tag}', run {rid}: {len(cards)} cards. Blind: no prices printed.")

    fx = Fetcher(raw)
    with open(der / f"series_{rid}.csv", "w", newline="", encoding="utf-8") as fs, \
         open(cov_path, "w", newline="", encoding="utf-8") as fc:
        ws, wc = csv.writer(fs), csv.writer(fc)
        ws.writerow(["card", "printing_url", "uuid", "label", "date", "price_usd"])
        wc.writerow(["card", "printing_url", "uuid", "label", "n_days", "first", "last", "status"])
        tot = 0
        for i, c in enumerate(cards, 1):
            print(f"--- {i}/{len(cards)}  (network requests so far: {fx.n_net})")
            tot += scrape_card(fx, c, ws, wc)
            fs.flush()
            fc.flush()

    man = REPO / "data" / "manifests" / f"goldfish_{a.tag}_{rid}.sha256"
    write_manifest(raw, man)
    runf = base / f"{a.tag}.run"
    if not a.limit and runf.exists():
        runf.replace(base / f"{a.tag}.run.done")
    print(f"\nDone: {tot} printings with paper history across {len(cards)} cards. Network requests this run: {fx.n_net}.")
    print(f"Commit: {cov_path.relative_to(REPO)}  and  {man.relative_to(REPO)}")


if __name__ == "__main__":
    main()
