"""
Pilot v1: data-access feasibility check (prereg item 9; CLAUDE.md rule 1).

Prints NO price for any in-study card. Prices are printed only for the out-of-study
test card, which is verified at runtime to be a non-Game Changer first printed after
the donor cutoff.

What it does:
  1. Scryfall: the current Game Changer list (names only); which fields mark the
     non-legal printing sets (CE, IE, WCD, 30A); the promo-type vocabulary; frame sizes
     (Reserved List x Game Changer counts). Bulk card data is downloaded once (~500 MB).
  2. MTGGoldfish: how one test card's page delivers price history.
  3. PriceCharting: how one test card's page delivers sales history.
  4. MTGTop8: robots.txt only (terms check before any scraping).

Run from the repo root in PowerShell:   py scrapers\\pilot.py
Standard library only. Re-runs reuse anything already downloaded today.
"""
import gzip
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TODAY = date.today().isoformat()
RAW = REPO / "data" / "raw" / "pilot" / TODAY
REPORT = REPO / "prereg" / "pilot" / f"pilot_v1_{TODAY}.md"
MANIFEST = REPO / "data" / "manifests" / f"pilot_{TODAY}.sha256"

UA = ("GC-price-study-pilot/0.1 (non-commercial research; "
      "https://github.com/bapbapbapbap/MTG-Game-changer-price-history-analysis)")
DELAY = {"api.scryfall.com": 0.2, "data.scryfall.io": 1.0,
         "www.mtggoldfish.com": 6.0, "www.pricecharting.com": 6.0, "mtgtop8.com": 6.0}
TEST_CARD = "Mabel, Heir to Cragflame"   # verified below: not a GC, first printed after cutoff
DONOR_CUTOFF = "2024-02-01"
NONLEGAL_SETS = ["ced", "cei", "30a", "wc97", "wc98", "wc99", "wc00", "wc01", "wc02", "wc03", "wc04"]
CONTRAST_SETS = ["usg", "lea"]          # ordinary legal printings, for comparison

_last = {}
_lines = []


def log(s=""):
    print(s, flush=True)
    _lines.append(s)


def _decode(body, headers):
    if body[:2] == b"\x1f\x8b" or (headers and headers.get("Content-Encoding") == "gzip"):
        try:
            return gzip.decompress(body)
        except OSError:
            pass
    return body


def fetch(url, name, accept="*/*", extra=None):
    """Polite GET with per-host throttle, honest UA, and on-disk cache."""
    url = urllib.parse.quote(url, safe=":/?&=%#+,;@'~")
    path = RAW / name
    meta = RAW / (name + ".url")
    if path.exists():
        final = meta.read_text(encoding="utf-8") if meta.exists() else url
        log(f"  cached        {path.stat().st_size:>11,} B         {name}")
        return 200, path.read_bytes(), final
    host = urllib.parse.urlparse(url).netloc
    wait = DELAY.get(host, 6.0) - (time.time() - _last.get(host, 0))
    if wait > 0:
        time.sleep(wait)
    hdrs = {"User-Agent": UA, "Accept": accept, "Accept-Encoding": "gzip"}
    hdrs.update(extra or {})
    req = urllib.request.Request(url, headers=hdrs)
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body, status, final = _decode(r.read(), r.headers), r.status, r.geturl()
    except urllib.error.HTTPError as e:
        body, status, final = _decode(e.read() or b"", e.headers), e.code, url
    except Exception as e:  # network failure
        _last[host] = time.time()
        log(f"  FAILED  {name}: {type(e).__name__}: {e}")
        return None, b"", url
    _last[host] = time.time()
    log(f"  HTTP {status}  {len(body):>11,} B  {time.time() - t0:5.1f}s  {name}")
    if status in (403, 429, 503) and (b"cloudflare" in body.lower() or b"cf-chl" in body):
        log("  -> Blocked by Cloudflare. Do NOT work around this; report it.")
    if status == 200:
        path.write_bytes(body)
        meta.write_text(final, encoding="utf-8")
    return status, body, final


def download(url, name):
    """Stream a large file to disk (Scryfall bulk)."""
    path = RAW / name
    if path.exists():
        log(f"  cached        {path.stat().st_size:>11,} B         {name}")
        return path
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    t0, n = time.time(), 0
    with urllib.request.urlopen(req, timeout=120) as r, open(path.with_suffix(".part"), "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
            n += len(chunk)
            if n % (50 << 20) < (1 << 20):
                print(f"    ... {n >> 20} MB", flush=True)
    path.with_suffix(".part").rename(path)
    log(f"  downloaded    {n:>11,} B  {time.time() - t0:5.1f}s  {name}")
    return path


# ---------------------------------------------------------------- Scryfall
SAFE_FIELDS = ["set", "set_type", "released_at", "border_color", "oversized", "promo",
               "promo_types", "frame", "frame_effects", "finishes", "games", "digital",
               "reserved", "game_changer", "security_stamp", "variation"]


def scry_search(q, tag, unique="prints"):
    url = "https://api.scryfall.com/cards/search?" + urllib.parse.urlencode({"q": q, "unique": unique})
    cards, i = [], 0
    while url:
        st, body, _ = fetch(url, f"scryfall_{tag}_{i:02d}.json", "application/json")
        if st != 200:
            if st == 404:
                log(f"  (no results for: {q})")
            break
        d = json.loads(body)
        cards += d.get("data", [])
        url = d.get("next_page") if d.get("has_more") else None
        i += 1
    # strip prices before anything else touches these objects
    return [{k: c.get(k) for k in SAFE_FIELDS + ["name"]} for c in cards]


def describe(cards, label):
    by_set = {}
    for c in cards:
        by_set.setdefault(c["set"], []).append(c)
    log(f"\n  {label}")
    for s, cs in sorted(by_set.items()):
        def vals(k):
            return dict(Counter(json.dumps(c.get(k)) for c in cs).most_common(4))
        log(f"  [{s}] n={len(cs)} set_type={vals('set_type')} border={vals('border_color')} "
            f"oversized={vals('oversized')} games={vals('games')} promo_types={vals('promo_types')}")


def iter_bulk(path):
    """Scryfall bulk files hold one card object per line; parse line by line to save RAM."""
    with open(path, "rb") as fb:
        gz = fb.read(2) == b"\x1f\x8b"

    def opener():
        return gzip.open(path, "rt", encoding="utf-8") if gz else open(path, encoding="utf-8")

    n = 0
    with opener() as f:
        for line in f:
            line = line.strip().rstrip(",")
            if line.startswith("{") and line.endswith("}"):
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue
                n += 1
                yield obj
    if n == 0:  # not one-object-per-line: parse the whole array (uses more RAM)
        with opener() as f:
            yield from json.load(f)


def scryfall_section():
    log("\n## 1. Scryfall")
    gcs = scry_search("is:gamechanger", "gamechangers", unique="cards")
    gc_names = sorted(c["name"] for c in gcs)
    log(f"\n  Current Game Changers (Scryfall is:gamechanger): {len(gc_names)}")
    for n in gc_names:
        log(f"    - {n}")

    describe(scry_search(" or ".join(f"set:{s}" for s in NONLEGAL_SETS), "nonlegal"),
             "Non-legal printing sets: which fields mark them?")
    describe(scry_search(" or ".join(f"set:{s}" for s in CONTRAST_SETS), "contrast"),
             "Contrast: ordinary legal printings")

    st, body, _ = fetch("https://api.scryfall.com/bulk-data", "scryfall_bulk_index.json", "application/json")
    if st != 200:
        log("  Bulk index unavailable; skipping bulk counts.")
        return gc_names
    entry = next((b for b in json.loads(body).get("data", []) if b.get("type") == "default_cards"), None)
    if entry is None:
        log("  No 'default_cards' entry in the bulk index; skipping bulk counts.")
        return gc_names

    def find_download(obj):
        for k, v in obj.items():
            if "download" in k and isinstance(v, str) and v.startswith("http"):
                return v
        return None

    uri = find_download(entry)
    if uri is None and isinstance(entry.get("uri"), str):
        st, body, _ = fetch(entry["uri"], "scryfall_bulk_default_cards_meta.json", "application/json")
        if st == 200:
            uri = find_download(json.loads(body))
    if uri is None:
        log(f"  Bulk entry has no download link. Keys seen: {sorted(entry.keys())}. Skipping bulk counts.")
        return gc_names
    log("\n  Downloading Scryfall default_cards bulk (one time, ~500 MB) ...")
    path = download(uri, "scryfall_default_cards.json")

    promo, set_types, borders = Counter(), Counter(), Counter()
    has_gc_field = False
    names_all, names_rl, names_gc, names_frame = set(), set(), set(), set()
    first_print = {}
    for c in iter_bulk(path):
        if "paper" not in (c.get("games") or []):
            continue
        n = c["name"]
        names_all.add(n)
        for p in c.get("promo_types") or []:
            promo[p] += 1
        set_types[c.get("set_type")] += 1
        borders[c.get("border_color")] += 1
        if "game_changer" in c:
            has_gc_field = True
        if c.get("reserved"):
            names_rl.add(n)
        if c.get("game_changer"):
            names_gc.add(n)
        ra = c.get("released_at") or "9999"
        first_print[n] = min(first_print.get(n, "9999"), ra)
        if (c.get("legalities") or {}).get("commander") == "legal":
            names_frame.add(n)
    gc_set = set(gc_names) | names_gc
    frame = {n for n in names_frame if n not in gc_set and first_print.get(n, "9999") < DONOR_CUTOFF}
    log(f"\n  Bulk: {len(names_all):,} unique paper card names. 'game_changer' field present: {has_gc_field}")
    log(f"  promo_types vocabulary ({len(promo)} values): {dict(promo.most_common())}")
    log(f"  set_type counts: {dict(set_types.most_common())}")
    log(f"  border_color counts: {dict(borders.most_common())}")
    log(f"  Reserved List names: {len(names_rl)}; RL AND Game Changer: {len(names_rl & gc_set)}")
    log(f"    RL Game Changers: {sorted(names_rl & gc_set)}")
    log(f"  Donor frame before price rules (Commander-legal, not GC, first printed < {DONOR_CUTOFF}): {len(frame):,}")
    log(f"    of which Reserved List: {len(frame & names_rl):,}")
    return gc_names


def verify_test_card(gc_names):
    prints = scry_search(f'!"{TEST_CARD}"', "testcard")
    first = min((c["released_at"] for c in prints), default="")
    ok = bool(prints) and TEST_CARD not in gc_names and first > DONOR_CUTOFF \
        and not any(c.get("game_changer") for c in prints)
    log(f"\n  Test card '{TEST_CARD}': {len(prints)} printing(s), first printed {first}, "
        f"out-of-study = {ok}")
    return ok


# ---------------------------------------------------------------- page probes
DATE_PAIR = re.compile(rb"(\d{4}-\d{2}-\d{2})\s*,\s*\$?([\d]+\.?\d*)")
DATE_ANY = re.compile(rb"(?<!\d)(\d{4}-\d{2}-\d{2})(?!\d)")


def page_report(body, label):
    pairs = DATE_PAIR.findall(body)
    dates = sorted(set(DATE_ANY.findall(body)))
    log(f"  {label}: {len(body):,} B; ISO dates on page: {len(dates)}"
        + (f" ({dates[0].decode()} .. {dates[-1].decode()})" if dates else ""))
    log(f"  'date, price' pairs: {len(pairs)}"
        + (f"; first {[(d.decode(), p.decode()) for d, p in pairs[:3]]}"
           f"; last {[(d.decode(), p.decode()) for d, p in pairs[-2:]]}" if pairs else ""))
    for kw in [b"Dygraph", b"chart_data", b"price-history", b"paper", b"online", b"tix",
               b"foil", b"completed-auctions", b"sold", b"VGPC"]:
        log(f"    keyword {kw.decode():<20} x{body.count(kw)}")
    scripts = re.findall(rb"(?:src|href)=\"([^\"]*(?:\.json|/api/|history|chart)[^\"]*)\"", body)
    if scripts:
        log(f"    data-like URLs: {sorted(set(s.decode() for s in scripts))[:10]}")


def goldfish_section():
    log("\n## 2. MTGGoldfish (test card only)")
    q = "https://www.mtggoldfish.com/q?" + urllib.parse.urlencode({"query_string": TEST_CARD})
    st, body, final = fetch(q, "goldfish_search.html", "text/html")
    if st != 200:
        return
    log(f"  search final URL: {final}")
    if "/price/" in final:
        page, url = body, final
    else:
        links = sorted(set(l.decode() for l in re.findall(rb'href="(/price/[^"#?]+)"', body)))
        log(f"  /price/ links on search page: {links[:15]}")
        hits = [l for l in links if "mabel" in l.lower()]
        if not hits:
            log("  No test-card link found; page structure differs from expected.")
            return
        url = "https://www.mtggoldfish.com" + hits[0]
        st, page, url = fetch(url, "goldfish_card.html", "text/html")
        if st != 200:
            return
    log(f"  card page: {url}")
    page_report(page, "Goldfish card page")
    others = sorted(set(l.decode() for l in re.findall(rb'href="(/price/[^"#?]+)"', page)
                        if b"abel" in l))
    log(f"  printing links for test card: {others}")


def pricecharting_section():
    log("\n## 3. PriceCharting (test card only)")
    q = "https://www.pricecharting.com/search-products?" + urllib.parse.urlencode(
        {"q": TEST_CARD, "type": "prices"})
    st, body, final = fetch(q, "pricecharting_search.html", "text/html")
    if st != 200:
        return
    log(f"  search final URL: {final}")
    if "/game/" in final:
        page, url = body, final
    else:
        links = sorted(set(l.decode() for l in re.findall(rb'href="(?:https://www\.pricecharting\.com)?(/game/[^"#?]+)"', body)))
        log(f"  /game/ links: {links[:15]}")
        hits = [l for l in links if "mabel" in l.lower()]
        if not hits:
            log("  No test-card link found (MTG coverage or structure differs).")
            return
        url = "https://www.pricecharting.com" + hits[0]
        st, page, url = fetch(url, "pricecharting_card.html", "text/html")
        if st != 200:
            return
    log(f"  card page: {url}")
    page_report(page, "PriceCharting card page")


def mtgtop8_section():
    log("\n## 4. MTGTop8 robots.txt")
    st, body, _ = fetch("https://mtgtop8.com/robots.txt", "mtgtop8_robots.txt", "text/plain")
    if st == 200:
        for line in body.decode("utf-8", "replace").splitlines()[:60]:
            log(f"    | {line}")


# ---------------------------------------------------------------- main
def main():
    RAW.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    log(f"# Pilot v1 — {TODAY}")
    log(f"Python {sys.version.split()[0]}; User-Agent: {UA}")
    log("No prices are printed for in-study cards. Test-card values are out-of-study.")

    gc_names = scryfall_section()
    if verify_test_card(gc_names):
        goldfish_section()
        pricecharting_section()
    else:
        log("  Test card failed the out-of-study check; page probes skipped.")
    mtgtop8_section()

    with open(MANIFEST, "w", encoding="utf-8", newline="\n") as m:
        for p in sorted(RAW.iterdir()):
            if p.is_file() and not p.name.endswith(".part"):
                h = hashlib.sha256()
                with open(p, "rb") as f:
                    while chunk := f.read(1 << 20):
                        h.update(chunk)
                m.write(f"{h.hexdigest()}  data/raw/pilot/{TODAY}/{p.name}\n")
    REPORT.write_text("\n".join(_lines) + "\n", encoding="utf-8")
    log(f"\nDone. Report: {REPORT.relative_to(REPO)}  Manifest: {MANIFEST.relative_to(REPO)}")


if __name__ == "__main__":
    main()
