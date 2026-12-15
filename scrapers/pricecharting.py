"""PriceCharting realized sales for item 25 (outlier-printing model and measurement check). Blind: no price printed.

  py scrapers\\pricecharting.py

Source cleared in docs/source-terms.md (2026-12-05): robots.txt disallows only /stripe-connect, /publish-offer, /buy;
collect for non-commercial research, never commit PriceCharting data, publish with citation + visible link.

Rules: DEVIATIONS, clarifications 2026-12-14 (item 25, PriceCharting pair).
  Cards: every ever-listed Game Changer and every drawn donor. Per card the search page for its front-face name; a
  product page is fetched only if it maps to a wanted Scryfall printing (Game Changers: every non-memorabilia printing;
  donors: outlier printings, 13c). Map: product set slug = slug of the Scryfall set name and trailing number = collector
  number (letters/symbols ignored); judge gifts: set slug contains "judge" and the number agrees. Unmatched and
  ambiguous products are listed, not guessed. Pages saved by the 2026-12-05 pilot are reused, not refetched.
  Sales tables: each row's date, price and venue, attributed to its condition tab (`completed-auctions-<tab>`).

Raw:      data/raw/pricecharting/<run>/...                   (local, gitignored)
Derived:  data/derived/pricecharting/sales_<run>.csv          card, product, tab, date, price_usd, venue  (local only)
Coverage: prereg/coverage/pricecharting_<run>.csv             products, map, tab row counts and date ranges (commit)
          prereg/coverage/pricecharting_<run>.md              counts (commit)
Manifest: data/manifests/pricecharting_<run>.sha256           (commit)
Interrupted? Run it again: saved pages are reused.
"""
import csv
import re
import sys
import unicodedata
import urllib.parse
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REPO, Fetcher, write_manifest  # noqa: E402

PC = "https://www.pricecharting.com"
COV = REPO / "prereg/coverage"
PILOT = REPO / "data/raw/pilot/2026-12-05"
CAP = 30
RE_PROD = re.compile(rb'href="(?:https://www\.pricecharting\.com)?(/game/magic-[^"#?/]+/[^"#?/]+)"')
RE_CANON = re.compile(rb'<link rel="canonical" href="https://www\.pricecharting\.com(/game/magic-[^"#?/]+/[^"#?/]+)"')
RE_TAB = re.compile(rb"completed-auctions-([a-z0-9-]+)")
RE_ROW = re.compile(rb'<tr id="([a-z]+)-[^"]*"[^>]*>\s*<td class="date">(\d{4}-\d{2}-\d{2})</td>(.*?)</tr>', re.S)
RE_PRICE = re.compile(rb'class="js-price"[^>]*>\s*\$([0-9,]+(?:\.[0-9]+)?)')


def say(*a):
    print(*a, flush=True)


def fold(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


def slug(s):
    s = urllib.parse.unquote(s)                     # PriceCharting writes apostrophes as %27 in its URLs
    s = fold(s).lower().replace("'", "").replace("’", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def num(s):
    return re.sub(r"[^0-9a-z]", "", fold(s).lower())


def safe(name):                                     # pilot_v2.safe: pilot file names
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name)[:120]


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def cards():
    gc = list(dict.fromkeys(r["card"] for r in read(REPO / "data/membership/timeline.csv")
                            if r["change"] != "unban_not_gc"))
    donors = [r["card"] for r in read(COV / "donor_draw_all_2026-12-08.csv")]
    return [(c, "gc") for c in gc] + [(c, "donor") for c in donors if c not in set(gc)]


def outlier(r):
    return "serialized" in r["promo_types"] or "judgegift" in r["promo_types"] or r["set_type"] == "masterpiece"


def printings():
    """{card: [printing dict]} from the committed Scryfall printing exports (metadata only)."""
    out = defaultdict(list)
    for f in ("scryfall_printings_gc_ever.csv", "scryfall_printings_donors_batch1.csv",
              "scryfall_printings_donors_batch2.csv"):
        for r in read(COV / f):
            if r["set_type"] == "memorabilia" or r.get("digital") == "True":
                continue
            out[r["card"]].append(r)
    return out


def parse_product(p, name_slug):
    """(set slug, variant words, number) of /game/magic-<set>/<name>[-words]-<number>, or None if not this card."""
    m = re.match(r"/game/magic-([^/]+)/(.+)$", p)
    if not m:
        return None
    setslug, rest = slug(m.group(1)), slug(m.group(2))
    if not rest.startswith(name_slug + "-") and rest != name_slug:
        return None
    toks = rest[len(name_slug):].strip("-").split("-") if rest != name_slug else []
    if not toks or not re.search(r"\d", toks[-1]):  # no collector number in the product URL
        return setslug, toks, ""
    return setslug, toks[:-1], toks[-1]


def match(setslug, number, prs):
    """Scryfall printings this product can be: set-name slug and number, or judge gift by number."""
    n = num(number)
    bare = lambda x: x[4:] if x.startswith("the-") else x   # noqa: E731  "The Brothers' War" vs "brothers-war"
    same_set = [r for r in prs if bare(slug(r["set_name"])) == bare(setslug)]
    judge = [r for r in prs if "judgegift" in r["promo_types"]] if "judge" in setslug else []
    if not n:                                       # DEVIATIONS 2026-12-15: no number -> the only printing there
        cand = same_set or judge
        return cand if len({(r["set"], r["collector_number"]) for r in cand}) == 1 else cand * 2
    hit = [r for r in same_set if num(r["collector_number"]) == n]
    if not hit:
        hit = [r for r in judge if num(r["collector_number"]) == n]
    if not hit and len({(r["set"], r["collector_number"]) for r in judge}) == 1:
        hit = judge                                 # DEVIATIONS 2026-12-15 (2): PriceCharting numbers judge gifts by
    return hit                                      # the original set's collector number; take the only judge gift


def sales(page):
    """[(tab, venue, date, price)] for every sale row on a product page."""
    out = []
    for m in RE_ROW.finditer(page):
        i = page.rfind(b"completed-auctions-", 0, m.start())
        t = RE_TAB.match(page, i) if i >= 0 else None
        pm = RE_PRICE.search(m.group(3))
        if not t or not pm:
            continue
        out.append((t.group(1).decode(), m.group(1).decode(), m.group(2).decode(),
                    float(pm.group(1).replace(b",", b""))))
    return out


def main():
    base = REPO / "data/raw/pricecharting"
    runf = base / "sales.run"
    base.mkdir(parents=True, exist_ok=True)
    rid = runf.read_text().strip() if runf.exists() else date.today().isoformat()
    runf.write_text(rid)
    raw = base / rid
    fx = Fetcher(raw)
    cs = cards()
    prs = printings()
    say(f"PriceCharting sales, run {rid}: {len(cs)} cards ({sum(g == 'gc' for _, g in cs)} Game Changers). "
        "Blind: no prices printed.")
    der = REPO / "data/derived/pricecharting"
    der.mkdir(parents=True, exist_ok=True)
    cov_rows, n_sales, reused = [], 0, 0
    with open(der / f"sales_{rid}.csv", "w", encoding="utf-8", newline="") as fs:
        ws = csv.writer(fs, lineterminator="\n")
        ws.writerow(["card", "group", "product", "scry_id", "set", "collector_number", "finish", "outlier", "tab",
                     "venue", "date", "price_usd"])
        for i, (card, group) in enumerate(cs, 1):
            front = card.split(" // ")[0]
            ns = slug(front)
            say(f"--- {i}/{len(cs)} {card}  (requests so far {fx.n_net})")
            q = PC + "/search-products?" + urllib.parse.urlencode({"q": front, "type": "prices"})
            st, sp = fx.get(q, f"search/{safe(ns)}.html", "text/html")
            if st != 200:
                cov_rows.append({"card": card, "group": group, "status": f"search_http_{st}"})
                continue
            # a unique name can redirect straight to its product page: count its canonical URL too
            prods = sorted({p.decode() for p in RE_PROD.findall(sp) + RE_CANON.findall(sp)})
            own = [(p, parse_product(p, ns)) for p in prods]
            own = [(p, x) for p, x in own if x]
            if not own:
                cov_rows.append({"card": card, "group": group, "status": "no_product_found",
                                 "n_search_products": len(prods)})
                continue
            for p, (setslug, words, number) in own:
                fin = "etched" if "etched" in words else "foil" if "foil" in words else "nonfoil"
                hit = match(setslug, number, prs.get(card, []))
                row = {"card": card, "group": group, "product": p, "set_slug": setslug,
                       "words": "-".join(words), "finish": fin, "n_search_products": len(prods)}
                if len(hit) != 1:
                    row["status"] = "unmatched" if not hit else f"ambiguous_{len(hit)}"
                    cov_rows.append(row)
                    continue
                h = hit[0]
                out = outlier(h)
                row.update({"scry_id": h["id"], "set": h["set"], "collector_number": h["collector_number"],
                            "outlier": int(out)})
                if group == "donor" and not out:
                    row["status"] = "not_wanted"
                    cov_rows.append(row)
                    continue
                pilot = PILOT / f"pc_prod_{safe(p)}.html"
                if pilot.exists():
                    st, pg = 200, pilot.read_bytes()
                    reused += 1
                    row["page_source"] = "pilot_2026-12-05"
                else:
                    st, pg = fx.get(PC + p, f"product/{safe(p)}.html", "text/html")
                    row["page_source"] = rid
                if st != 200:
                    row["status"] = f"product_http_{st}"
                    cov_rows.append(row)
                    continue
                rows = sales(pg)
                by = defaultdict(list)
                for tab, venue, day, price in rows:
                    by[tab].append(day)
                    if day <= "2026-12-05":
                        ws.writerow([card, group, p, h["id"], h["set"], h["collector_number"], fin, int(out), tab,
                                     venue, day, f"{price:.2f}"])
                        n_sales += 1
                row["status"] = "ok"
                row["tabs"] = ";".join(f"{t}:{len(d)}:{min(d)}..{max(d)}:{'capped' if len(d) >= CAP else 'full'}"
                                       for t, d in sorted(by.items()))
                row["n_rows"] = len(rows)
                cov_rows.append(row)
                say(f"  {p}: {len(rows)} sale rows in {len(by)} tabs" + ("  (pilot page)" if pilot.exists() else ""))
            fs.flush()

    cols = ["card", "group", "status", "product", "set_slug", "words", "finish", "scry_id", "set", "collector_number",
            "outlier", "page_source", "n_rows", "tabs", "n_search_products"]
    with open(COV / f"pricecharting_{rid}.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(cov_rows)
    write_manifest(raw, REPO / f"data/manifests/pricecharting_{rid}.sha256")
    stc = Counter((r["group"], r["status"]) for r in cov_rows)
    ok = [r for r in cov_rows if r["status"] == "ok"]
    many = sorted({r["card"] for r in cov_rows if int(r.get("n_search_products") or 0) >= 50})
    L = [f"# PriceCharting sales, run {rid}", "", "Item 25 (DEVIATIONS 2026-12-14). Counts only; no prices.", "",
         f"- Cards: {len(cs)}; product rows by group and status: {dict(sorted(stc.items()))}",
         f"- Product pages parsed: {len(ok)} ({reused} reused from the 2026-12-05 pilot); sale rows kept (≤ 2026-12-05): {n_sales:,}",
         f"- Outlier products parsed: {sum(1 for r in ok if r.get('outlier') == 1)} "
         f"(Game Changers {sum(1 for r in ok if r.get('outlier') == 1 and r['group'] == 'gc')}, "
         f"donors {sum(1 for r in ok if r.get('outlier') == 1 and r['group'] == 'donor')})",
         f"- Searches with ≥ 50 products (results may be cut off; check): {', '.join(many) or 'none'}",
         f"- Network requests: {fx.n_net}"]
    (COV / f"pricecharting_{rid}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    say("\n".join(L[4:]))
    say(f"Commit prereg/coverage/pricecharting_{rid}.csv, pricecharting_{rid}.md and data/manifests/pricecharting_{rid}.sha256 "
        "(never data/raw or data/derived).")


if __name__ == "__main__":
    main()
