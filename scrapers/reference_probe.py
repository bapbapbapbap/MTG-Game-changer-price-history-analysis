"""Probe for the Δ reference sample (PREREG 20; phase D step 7). Run only AFTER the donor Goldfish scrape has
finished (one process per site keeps the request rate polite).

Item 20 needs every Goldfish paper non-foil printing of never-listed cards first printed on or after 2024-02-01,
with its current retail price (to keep those inside [e^F, e^C]), then the Goldfish "Spread" of 200 drawn
printings. This probe checks, on out-of-study cards only, that (1) Goldfish's set pages list every printing of a
set with its current paper price in one request, (2) the set index links every set, and (3) the price component
of one out-of-study printing carries the Spread row. Out-of-study values may print (CLAUDE.md §1).

  python scrapers/reference_probe.py
"""
import datetime as dt
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REPO, Fetcher, write_manifest  # noqa: E402
import goldfish as G  # noqa: E402

GF = "https://www.mtggoldfish.com"
TODAY = dt.date.today().isoformat()
TEST_SET = "Murders+at+Karlov+Manor"          # released 2024-02-09: every card first printed there is out-of-study
                                               # unless it is a reprint or on the list; the probe checks one row only


def strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def main():
    raw = REPO / f"data/raw/goldfish/reference_probe_{TODAY}"
    f = Fetcher(raw)
    print(f"Reference-sample probe {TODAY}. Raw: {raw.relative_to(REPO)}")

    st, b = f.get(GF + "/sets", "sets_index.html", "text/html")
    page = b.decode("utf-8", "replace")
    links = sorted(set(re.findall(r'href="(/sets/[^"#?]+)"', page)))
    print(f"\n/sets HTTP {st}: {len(links)} set links; first 8: {links[:8]}")
    dates = re.findall(r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2}, \d{4}\b", page)
    print(f"  release-date strings on the index: {len(dates)} (first 3: {dates[:3]})")

    st, b = f.get(f"{GF}/sets/{TEST_SET}/All+Cards", "set_mkm_all.html", "text/html")
    page = b.decode("utf-8", "replace")
    code = re.search(r"Three-Letter Code:\s*</?[^>]*>?\s*([A-Z0-9]{2,6})", page)
    print(f"\n/sets/{TEST_SET}/All+Cards HTTP {st}, {len(page):,} chars; code: {code.group(1) if code else '?'}")
    tables = re.findall(r"<table\b.*?</table>", page, re.S)
    print(f"  tables: {len(tables)}; rows per table: {[t.count('<tr') for t in tables]}")
    hdr = re.findall(r"<th\b[^>]*>(.*?)</th>", tables[0] if tables else "", re.S)
    print(f"  header: {[strip(h) for h in hdr]}")
    rows = re.findall(r"<tr\b[^>]*>(.*?)</tr>", max(tables, key=len) if tables else "", re.S)
    body = [r for r in rows if "<td" in r]
    for r in body[:3]:
        cells = [strip(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)]
        hrefs = re.findall(r'href="(/price/[^"]+)"', r)[:2]
        print(f"  row: {cells}")
        print(f"       links: {hrefs}")
    variants = sum(1 for r in body if re.search(r"(?i)borderless|showcase|extended|foil", strip(r)))
    print(f"  data rows: {len(body)}; rows naming a variant/foil: {variants}")

    first = next((re.search(r'href="(/price/[^"]+)"', r).group(1) for r in body if re.search(r'href="(/price/[^"]+)"', r)), None)
    if first:
        st, cp = f.get(GF + first, "test_card_page.html", "text/html")
        m = G.RE_PAGE_UUID.search(cp)
        print(f"\nTest printing {first}: HTTP {st}, uuid {m.group(1).decode() if m else '?'}")
        if m:
            import urllib.parse
            qs = urllib.parse.urlencode({"card_uuid": m.group(1).decode(), "selector": "#tab-paper", "type": "paper",
                                         "price_type": "card"})
            st, comp = f.get(f"{GF}/price_history_component?{qs}", "test_component.js", G.JS_ACCEPT, G.XHR)
            t = comp.decode("utf-8", "replace").replace("\\/", "/").replace("\\'", "'").replace("\\n", "\n")
            stats = re.findall(r"<td>([^<]+)</td>\s*<td class='text-end'>([^<]*)</td>", t)
            print(f"  component HTTP {st}; statistics rows: {stats}")
    write_manifest(raw, REPO / f"data/manifests/goldfish_reference_probe_{TODAY}.sha256")
    print(f"\nDone: {f.n_net} requests. Paste this output to Claude; commit the manifest it wrote.")


if __name__ == "__main__":
    main()
