"""
Pilot v3: fix the two v2 failures and measure the PriceCharting sales-table cap.

  A. Test card (out-of-study; values may print)
     1. Every UUID on Mabel's Goldfish page with its surrounding text (which one is the chart's?)
     2. The history component requested the way the page's own script requests it
        (several Accept / X-Requested-With variants; report which one returns 200)
     3. PriceCharting: raw HTML around the first sale row, plus row counts per condition tab
  B. In-study cards (dates and counts only): Goldfish history start/end per printing,
     PriceCharting sales rows per tab with date ranges.

The User-Agent stays the honest research UA. Only the content-negotiation headers change.
Run from the repo root:   py scrapers\\pilot_v3.py
"""
import hashlib
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pilot  # noqa: E402
from pilot import fetch, log, RAW, REPO, TODAY  # noqa: E402
from pilot_v2 import (GF, PC, TEST_GF_PAGE, TEST_PC_PAGE, IN_STUDY, UUID, RE_ISO,  # noqa: E402
                      coverage, safe)

REPORT = REPO / "prereg" / "pilot" / f"pilot_v3_{TODAY}.md"
MANIFEST = REPO / "data" / "manifests" / f"pilot_v3_{TODAY}.sha256"
MAX_GF_PRINTINGS = 10
MAX_PC_PRODUCTS = 6

# How the page's own script might ask for the component. Tried in order on the test card.
VARIANTS = [
    ("js+xhr", "text/javascript, application/javascript, application/ecmascript, application/x-ecmascript, */*; q=0.01",
     {"X-Requested-With": "XMLHttpRequest"}),
    ("html+xhr", "text/html, */*; q=0.01", {"X-Requested-With": "XMLHttpRequest"}),
    ("any+xhr", "*/*", {"X-Requested-With": "XMLHttpRequest"}),
    ("turbo", "text/vnd.turbo-stream.html, text/html, application/xhtml+xml", {}),
    ("json+xhr", "application/json, text/javascript, */*; q=0.01", {"X-Requested-With": "XMLHttpRequest"}),
]


def uuid_contexts(page):
    out = []
    for m in re.finditer(UUID, page):
        a, b = max(0, m.start() - 90), min(len(page), m.end() + 40)
        out.append(page[a:b].decode("utf-8", "replace").replace("\n", " "))
    return out


def gf_uuids(page):
    """Candidate UUIDs tied to the paper chart, best guess first."""
    cands = []
    for m in re.finditer(UUID, page):
        ctx = page[max(0, m.start() - 200): m.end() + 200]
        score = (b"paper" in ctx) * 2 + (b"price-history" in ctx or b"price_history" in ctx) * 2 + (b"uuid" in ctx)
        cands.append((score, m.group().decode()))
    seen, ordered = set(), []
    for _, u in sorted(cands, key=lambda x: -x[0]):
        if u not in seen:
            seen.add(u)
            ordered.append(u)
    return ordered


def component(uuid, tag, variant):
    name, accept, extra = variant
    q = urllib.parse.urlencode({"card_uuid": uuid, "selector": "#tab-paper", "type": "paper", "price_type": "card"})
    return fetch(f"{GF}/price_history_component?{q}", f"gf3_{tag}_{name}.txt", accept, extra)


def pc_rows(page):
    """Attribute each ISO date to the nearest preceding 'completed-auctions-<tab>' token."""
    tabs = {}
    for m in RE_ISO.finditer(page):
        i = page.rfind(b"completed-auctions-", 0, m.start())
        if i < 0:
            tab = "(outside sales tables)"
        else:
            t = re.match(rb"completed-auctions-([a-z-]+)", page[i:i + 60])
            tab = t.group(1).decode() if t else "?"
        tabs.setdefault(tab, []).append(m.group(1).decode())
    return {t: (len(ds), min(ds), max(ds)) for t, ds in tabs.items()}


def part_a():
    log("\n## A1. UUIDs on Mabel's Goldfish page (test card)")
    st, page, _ = fetch(GF + TEST_GF_PAGE, "goldfish_card.html", "text/html")
    for c in uuid_contexts(page)[:12]:
        log(f"    | {c}")
    devtools = "019ce2f0-0412-7ed9-87ad-8c030ff34b99"
    log(f"  DevTools UUID present on page: {devtools.encode() in page}")

    log("\n## A2. Component request variants (test card)")
    uuids = gf_uuids(page)
    if devtools not in uuids:
        uuids.insert(0, devtools)
    working = None
    for u in uuids[:3]:
        for v in VARIANTS:
            st, body, _ = component(u, f"test_{u[:8]}", v)
            log(f"    uuid {u[:13]}… variant {v[0]:<9} -> HTTP {st}, {len(body):,} B; {coverage(body) if st == 200 else ''}")
            if st == 200 and body and working is None:
                working = v
                log("    sample:\n" + "\n".join("      | " + l for l in
                    body[:1500].decode("utf-8", "replace").splitlines()[:25]))
        if working:
            break
    log(f"  working variant: {working[0] if working else 'NONE'}")

    log("\n## A3. PriceCharting sales rows (test card)")
    st, page, _ = fetch(PC + TEST_PC_PAGE, "pricecharting_card_regular.html", "text/html")
    if st == 200:
        for t, (n, a, b) in sorted(pc_rows(page).items()):
            log(f"    tab {t:<22} rows-with-date {n:>4}  {a}..{b}")
        m = None
        for mm in RE_ISO.finditer(page):
            i = page.rfind(b"completed-auctions-", 0, mm.start())
            if i >= 0 and page[i:i + 24].startswith(b"completed-auctions-used"):
                m = mm
                break
        if m:
            seg = page[max(0, m.start() - 600): m.start() + 900].decode("utf-8", "replace")
            log("  raw around first sale row:\n" + "\n".join("      | " + l.strip() for l in seg.splitlines() if l.strip()))
    return working


def part_b(working):
    log("\n## B. In-study coverage (dates and counts only)")
    for name, token in IN_STUDY:
        log(f"\n### {name}")
        st, cp, _ = fetch(GF + "/q?" + urllib.parse.urlencode({"query_string": name}),
                          f"gf_search_{safe(token)}.html", "text/html")
        first = [l.decode() for l in re.findall(rb'href="(/price/[^"#?]+)"', cp) if token.encode() in l]
        if first and working:
            st, card, _ = fetch(GF + first[0], f"gf_card_{safe(token)}.html", "text/html")
            links = sorted(set([first[0]] + [l.decode() for l in re.findall(rb'href="(/price/[^"#?]+)"', card)
                                              if token.encode() in l]))
            log(f"  Goldfish pages: {len(links)} (probing {min(len(links), MAX_GF_PRINTINGS)})")
            for l in links[:MAX_GF_PRINTINGS]:
                st, pg, _ = fetch(GF + l, f"gf_print_{safe(l)}.html", "text/html")
                if st != 200:
                    log(f"    {l}: page HTTP {st}")
                    continue
                us = gf_uuids(pg)
                if not us:
                    log(f"    {l}: no uuid")
                    continue
                st, body, _ = component(us[0], safe(l), working)
                log(f"    {l}: {coverage(body) if st == 200 else f'HTTP {st}'}")
        elif not working:
            log("  Goldfish skipped: no working component variant.")
        st, sp, _ = fetch(PC + "/search-products?" + urllib.parse.urlencode({"q": name, "type": "prices"}),
                          f"pc_search_{safe(token)}.html", "text/html")
        prods = sorted(set(l.decode() for l in re.findall(
            rb'href="(?:https://www\.pricecharting\.com)?(/game/magic-[^"#?]+)"', sp) if token.encode() in l))
        log(f"  PriceCharting products: {len(prods)} (probing {min(len(prods), MAX_PC_PRODUCTS)})")
        for p in prods[:MAX_PC_PRODUCTS]:
            st, pg, _ = fetch(PC + p, f"pc_prod_{safe(p)}.html", "text/html")
            if st != 200:
                continue
            log(f"    {p}")
            for t, (n, a, b) in sorted(pc_rows(pg).items()):
                log(f"      tab {t:<22} rows-with-date {n:>4}  {a}..{b}")


def main():
    pilot._lines.clear()
    log(f"# Pilot v3 — {TODAY}")
    log("Part A prints values for the out-of-study test card only. Part B prints dates and counts only.")
    working = part_a()
    part_b(working)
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
