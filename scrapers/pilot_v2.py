"""
Pilot v2: confirm how price history is delivered, then measure history coverage.

  A. Test card (out-of-study, values may print):
     - Goldfish: card page -> card_uuid -> /price_history_component?type=paper
     - PriceCharting: the regular card product page (v1 hit the Art Series product)
  B. In-study cards: COVERAGE ONLY (date ranges and counts; no price values printed)
     - Goldfish: up to 8 printings each of two Game Changers
     - PriceCharting: up to 4 products each, sales-table date ranges per condition tab

Run from the repo root:   py scrapers\\pilot_v2.py
Reuses pilot.py's polite fetcher, throttle, honest User-Agent and today's cache.
"""
import hashlib
import re
import sys
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pilot  # noqa: E402
from pilot import fetch, log, RAW, REPO, TODAY  # noqa: E402

REPORT = REPO / "prereg" / "pilot" / f"pilot_v2_{TODAY}.md"
MANIFEST = REPO / "data" / "manifests" / f"pilot_v2_{TODAY}.sha256"
GF = "https://www.mtggoldfish.com"
PC = "https://www.pricecharting.com"
TEST_GF_PAGE = "/price/bloomburrow/224/mabel-heir-to-cragflame"
TEST_PC_PAGE = "/game/magic-bloomburrow/mabel-heir-to-cragflame-224"
# In-study coverage probes: (card name, token that appears in its URL slugs)
IN_STUDY = [("Gaea's Cradle", "cradle"), ("Smothering Tithe", "smothering")]
MAX_GF_PRINTINGS = 8
MAX_PC_PRODUCTS = 4

UUID = rb"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
RE_ISO = re.compile(rb"(?<!\d)(\d{4}-\d{2}-\d{2})(?!\d)")
RE_SLASH = re.compile(rb"(?<!\d)(\d{4}/\d{2}/\d{2})(?!\d)")
RE_EPOCH_MS = re.compile(rb"(?<!\d)(1[0-9]{12})(?!\d)")


def safe(name):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name)[:120]


def find_uuid(page):
    near = re.findall(rb"uuid[^0-9a-f]{1,40}(" + UUID + rb")", page)
    if near:
        return near[0].decode(), "near 'uuid'"
    every = sorted(set(re.findall(UUID, page)))
    return (every[0].decode(), f"first of {len(every)} UUIDs on page") if every else (None, "none found")


def coverage(body):
    """Dates only: counts and ranges per date format. Never values."""
    out = []
    iso = sorted(set(d.decode() for d in RE_ISO.findall(body)))
    if iso:
        out.append(f"ISO n={len(iso)} {iso[0]}..{iso[-1]}")
    sl = sorted(set(d.decode() for d in RE_SLASH.findall(body)))
    if sl:
        out.append(f"slash n={len(sl)} {sl[0]}..{sl[-1]}")
    ep = sorted(set(int(x) for x in RE_EPOCH_MS.findall(body)))
    ep = [e for e in ep if 946684800000 <= e <= 1893456000000]  # 2000..2030 only
    if ep:
        f = lambda e: datetime.fromtimestamp(e / 1000, timezone.utc).date().isoformat()
        out.append(f"epoch-ms n={len(ep)} {f(ep[0])}..{f(ep[-1])}")
    return "; ".join(out) if out else "no dates found"


def snippet(body, n=700):
    """Test card only: the start of the first region containing a date."""
    m = RE_ISO.search(body) or RE_SLASH.search(body) or RE_EPOCH_MS.search(body)
    start = max(0, m.start() - 200) if m else 0
    return body[start:start + n].decode("utf-8", "replace")


def gf_component(uuid, tag):
    q = urllib.parse.urlencode({"card_uuid": uuid, "selector": "#tab-paper",
                                "type": "paper", "price_type": "card"})
    return fetch(f"{GF}/price_history_component?{q}", f"gf_component_{tag}.html", "text/html")


def pc_tabs(page):
    """Per condition tab: count of ISO dates inside that tab's section (coverage only)."""
    tabs = sorted(set(t.decode() for t in re.findall(rb'data-show-tab="(completed-auctions-[a-z-]+)"', page)))
    res = []
    for t in tabs:
        m = re.search(rb'class="[^"]*\b' + t.encode() + rb'\b[^"]*"', page)
        if not m:
            res.append(f"{t}: section not found")
            continue
        nxt = re.search(rb'class="[^"]*\bcompleted-auctions-[a-z-]+\b', page[m.end():])
        seg = page[m.start(): m.end() + (nxt.start() if nxt else 200000)]
        res.append(f"{t}: {coverage(seg)}")
    return res


def pager_markers(page):
    keys = [b"load more", b"Load More", b"show more", b"Show More", b"more sales", b"?page=",
            b"&page=", b"pagination", b"See all", b"see all", b"sales-history"]
    return {k.decode(): page.count(k) for k in keys if page.count(k)}


def part_a():
    log("\n## A1. Goldfish price_history_component (test card; values OK)")
    st, page, _ = fetch(GF + TEST_GF_PAGE, "goldfish_card.html", "text/html")
    if st != 200:
        return
    uuid, how = find_uuid(page)
    log(f"  card_uuid: {uuid} ({how}); expected from DevTools: 019ce2f0-0412-7ed9-87ad-8c030ff34b99")
    if not uuid:
        return
    st, comp, _ = gf_component(uuid, "testcard")
    if st == 200:
        log(f"  component coverage: {coverage(comp)}")
        log("  component snippet:\n" + "\n".join("    | " + l for l in snippet(comp).splitlines()))

    log("\n## A2. PriceCharting regular card product (test card; values OK)")
    st, page, _ = fetch(PC + TEST_PC_PAGE, "pricecharting_card_regular.html", "text/html")
    if st != 200:
        return
    log(f"  page coverage: {coverage(page)}")
    for line in pc_tabs(page):
        log(f"    {line}")
    log(f"  pagination markers: {pager_markers(page)}")
    m = re.search(rb'completed-auctions-used', page)
    if m:
        seg = page[m.start(): m.start() + 4000]
        log("  first sales rows (raw):\n" + "\n".join("    | " + l.strip() for l in
            seg.decode("utf-8", "replace").splitlines() if l.strip())[:3000])


def part_b():
    log("\n## B. In-study coverage (dates and counts only)")
    for name, token in IN_STUDY:
        log(f"\n### {name}")
        # Goldfish
        q = GF + "/q?" + urllib.parse.urlencode({"query_string": name})
        st, sp, final = fetch(q, f"gf_search_{safe(token)}.html", "text/html")
        if st == 200:
            first = [l.decode() for l in re.findall(rb'href="(/price/[^"#?]+)"', sp) if token.encode() in l]
            if "/price/" in final:
                first = [urllib.parse.urlparse(final).path] + first
            if first:
                st, cp, _ = fetch(GF + first[0], f"gf_card_{safe(token)}.html", "text/html")
                links = sorted(set([first[0]] + [l.decode() for l in re.findall(rb'href="(/price/[^"#?]+)"', cp)
                                                  if token.encode() in l]))
                log(f"  Goldfish printing/variant pages: {len(links)} (probing {min(len(links), MAX_GF_PRINTINGS)})")
                for l in links[:MAX_GF_PRINTINGS]:
                    st, pg, _ = fetch(GF + l, f"gf_print_{safe(l)}.html", "text/html")
                    if st != 200:
                        continue
                    uuid, how = find_uuid(pg)
                    if not uuid:
                        log(f"    {l}: no uuid")
                        continue
                    st, comp, _ = gf_component(uuid, safe(l))
                    log(f"    {l}: {coverage(comp) if st == 200 else f'HTTP {st}'}")
            else:
                log("  Goldfish: no matching /price/ links on search page")
        # PriceCharting
        q = PC + "/search-products?" + urllib.parse.urlencode({"q": name, "type": "prices"})
        st, sp, final = fetch(q, f"pc_search_{safe(token)}.html", "text/html")
        if st == 200:
            prods = sorted(set(l.decode() for l in re.findall(
                rb'href="(?:https://www\.pricecharting\.com)?(/game/magic-[^"#?]+)"', sp) if token.encode() in l))
            if "/game/" in final:
                prods = [urllib.parse.urlparse(final).path] + prods
            log(f"  PriceCharting products: {len(prods)} (probing {min(len(prods), MAX_PC_PRODUCTS)})")
            for p in prods[:MAX_PC_PRODUCTS]:
                st, pg, _ = fetch(PC + p, f"pc_prod_{safe(p)}.html", "text/html")
                if st != 200:
                    continue
                log(f"    {p}: page {coverage(pg)}; pagination {pager_markers(pg)}")
                for line in pc_tabs(pg):
                    log(f"      {line}")


def main():
    pilot._lines.clear()
    log(f"# Pilot v2 — {TODAY}")
    log("Part A prints values for the out-of-study test card only. Part B prints dates and counts only.")
    part_a()
    part_b()
    with open(MANIFEST, "w", encoding="utf-8", newline="\n") as m:
        for p in sorted(RAW.iterdir()):
            if p.is_file() and not p.name.endswith(".part"):
                h = hashlib.sha256()
                with open(p, "rb") as f:
                    while chunk := f.read(1 << 20):
                        h.update(chunk)
                m.write(f"{h.hexdigest()}  data/raw/pilot/{TODAY}/{p.name}\n")
    REPORT.write_text("\n".join(pilot._lines) + "\n", encoding="utf-8")
    log(f"\nDone. Report: {REPORT.relative_to(REPO)}  Manifest: {MANIFEST.relative_to(REPO)}")


if __name__ == "__main__":
    main()
