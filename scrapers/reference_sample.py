"""Δ reference sample (PREREG 20; phase D step 7). Out-of-study printings only. One command, resumable.

  python scrapers/reference_sample.py

PREREG 20: Δ = median over 200 printings of −log(1 − s/2), s = Goldfish "Spread" (codebook `spread`). The 200 are
drawn at random (seed = SHA-256 of the reference frame file) from every Goldfish paper non-foil printing of a
never-listed card first printed on or after 2024-02-01 whose current Goldfish retail price is inside [e^F, e^C]
(13f; F, C from prereg/coverage/step2_support_*.json).

What it does, in order (prints a request count and time estimate before each network stage):
  1. Eligible cards from the 2026-12-06 Scryfall bulk (no network): oracle cards whose earliest paper printing is
     on/after 2024-02-01, not in data/membership/timeline.csv, not flagged game_changer, not a token/emblem/etc.
  2. Goldfish /sets index (1 request): every set's name, code, release date.
  3. One "All Cards" page per set that can hold an eligible printing: release date on/after 2024-02-01, or a code
     that matches a Scryfall set holding a paper printing of an eligible card (catches Secret Lair, promo sets).
     Each page embeds every printing as JSON (card_uuid, finish, current paper price). One request per set.
  4. Frame = eligible-card printings with finish "regular" (non-foil), a current paper price, price in [e^F, e^C].
     Written WITHOUT prices to prereg/coverage/reference_frame_<run>.csv; its SHA-256 is the seed. Never rewritten:
     if the file exists and a rebuild differs, the run stops.
  5. Draw: printings in order of SHA-256(seed + card_uuid) (same construction as the donor draw); go down the order
     fetching each printing's price component (1 request each, the call scrapers/goldfish.py uses) until 200 have a
     Spread. A printing with no Spread row (no buylist) is skipped and logged (DEVIATIONS clarification 2026-12-13).
  6. Δ, Δ/2, 2Δ to prereg/coverage/reference_delta_<run>.md.

Interrupted? Run the same command again: saved pages are read from disk, not refetched (run id in
data/raw/goldfish/reference.run). Stops on HTTP 403/429/503 (rerun later). Polite: 6 s between requests.

Raw:       data/raw/goldfish/reference_<run>/                      (local, gitignored)
Derived:   data/derived/goldfish/reference_frame_prices_<run>.csv  (gitignored: frame with current prices)
           data/derived/goldfish/reference_spreads_<run>.csv       (gitignored: per drawn printing)
Commit:    prereg/coverage/reference_frame_<run>.csv, reference_draw_<run>.csv, reference_delta_<run>.md,
           data/manifests/goldfish_reference_<run>.sha256
"""
import argparse
import csv
import datetime as dt
import glob
import hashlib
import html
import io
import json
import math
import re
import statistics
import sys
import unicodedata
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REPO, Fetcher, iter_bulk, write_manifest, DELAY  # noqa: E402
import goldfish as G  # noqa: E402

GF = "https://www.mtggoldfish.com"
CUTOFF = "2024-02-01"                       # PREREG 20: first printed on or after
N_DRAW = 200
BULK = REPO / "data/raw/scryfall/2026-12-06/scryfall_default_cards.json"   # the frame's own bulk (13e)
NONCARD_LAYOUTS = {"token", "double_faced_token", "emblem", "art_series", "planar", "scheme", "vanguard"}
RUN_FILE = REPO / "data/raw/goldfish/reference.run"
SEC = DELAY["www.mtggoldfish.com"]

RE_SET = re.compile(r"<ul class='sets-set-information'>(.*?)</ul>", re.S)
RE_SET_NAME = re.compile(r"sets-set-information-name'><a href=\"(/sets/[^\"]+)\">([^<]*)</a>")
RE_SET_CODE = re.compile(r"sets-set-information-code'><a href=\"[^\"]+\">([^<]*)</a>")
RE_SET_REL = re.compile(r"sets-set-information-release'>\s*([A-Z][a-z]{2} \d{1,2}, \d{4})\s*<")
RE_PROPS = re.compile(r'data-react-class="CardsContainer" data-react-props="([^"]*)"')
RE_STAT = re.compile(r"<td>([^<]+)</td>\s*<td class='text-end'>([^<]*)</td>")


def say(*a):
    print(*a, flush=True)


def norm(name):
    """Name key: front face, ASCII, lowercase, letters and digits only."""
    s = unicodedata.normalize("NFKD", name.split(" // ")[0]).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def eta(n):
    m = math.ceil(n * SEC / 60)
    return f"{n} new requests ≈ {m} min (finish ≈ {(dt.datetime.now() + dt.timedelta(minutes=m)):%H:%M})"


def run_id():
    if RUN_FILE.exists():
        return RUN_FILE.read_text().strip()
    RUN_FILE.parent.mkdir(parents=True, exist_ok=True)
    rid = dt.date.today().isoformat()
    RUN_FILE.write_text(rid)
    return rid


def eligible_cards():
    gc = {r["card"] for r in csv.DictReader(open(REPO / "data/membership/timeline.csv", encoding="utf-8"))}
    gc_keys = {norm(n) for n in gc}
    cards = {}
    for o in iter_bulk(BULK):
        if o.get("layout") in NONCARD_LAYOUTS:
            continue
        oid = o.get("oracle_id") or ((o.get("card_faces") or [{}])[0].get("oracle_id"))
        if not oid:
            continue
        c = cards.setdefault(oid, {"name": o.get("name", ""), "first": "9999-99-99", "gc": False, "sets": set()})
        if "paper" in (o.get("games") or []):
            c["first"] = min(c["first"], o.get("released_at") or "9999-99-99")
            c["sets"].add((o.get("set") or "").upper())
        c["gc"] = c["gc"] or bool(o.get("game_changer"))
    elig = {oid: c for oid, c in cards.items()
            if CUTOFF <= c["first"] < "9999" and not c["gc"] and norm(c["name"]) not in gc_keys}
    by_key = {}
    clash = set()
    for oid, c in cards.items():                     # every card, so a name shared with an old card is caught
        k = norm(c["name"])
        if k in by_key and by_key[k] != oid:
            clash.add(k)
        by_key[k] = oid
    keys = {norm(c["name"]) for c in elig.values()} - clash
    sets = set().union(*(c["sets"] for c in elig.values())) if elig else set()
    return elig, keys, clash, sets, len(cards)


def parse_index(page):
    out = {}
    for block in RE_SET.findall(page):
        n, c, r = RE_SET_NAME.search(block), RE_SET_CODE.search(block), RE_SET_REL.search(block)
        if not n:
            continue
        rel = dt.datetime.strptime(r.group(1), "%b %d, %Y").date().isoformat() if r else ""
        out[n.group(1)] = {"href": n.group(1), "name": html.unescape(n.group(2)).strip(),
                           "code": html.unescape(c.group(1)).strip().upper() if c else "", "release": rel}
    return list(out.values())


def parse_set(page):
    m = RE_PROPS.search(page)
    if not m:
        return None
    return json.loads(html.unescape(m.group(1))).get("cards", [])


def spread_of(comp):
    t = comp.decode("utf-8", "replace").replace("\\/", "/").replace("\\'", "'").replace("\\n", "\n")
    stats = {k.strip(): v.strip() for k, v in RE_STAT.findall(t)}
    pts = G.RE_POINT.findall(comp)
    last = float(pts[-1][1]) if pts else None
    s = stats.get("Spread", "")
    m = re.match(r"^(-?\d+(?:\.\d+)?)\s*%$", s)
    hb = stats.get("Highest Buylist", "")
    try:
        hb = float(hb.replace("$", "").replace(",", ""))
    except ValueError:
        hb = None
    return (float(m.group(1)) / 100 if m else None), hb, last, s


def main():
    argparse.ArgumentParser(description=__doc__.split("\n")[0]).parse_args()
    rid = run_id()
    raw = REPO / f"data/raw/goldfish/reference_{rid}"
    cov = REPO / "prereg/coverage"
    der = REPO / "data/derived/goldfish"
    der.mkdir(parents=True, exist_ok=True)
    fx = Fetcher(raw)
    sup = json.load(open(sorted(glob.glob(str(cov / "step2_support_*.json")))[-1], encoding="utf-8"))
    lo, hi = math.exp(sup["F_log"]), math.exp(sup["C_log"])
    say(f"Δ reference sample, run {rid}. Raw: {raw.relative_to(REPO)}. Band [e^F, e^C] = [${lo:.2f}, ${hi:,.2f}].")

    say("\n[1/5] Eligible cards from the Scryfall bulk (no network, ~1 min) ...")
    elig, keys, clash, scry_sets, n_all = eligible_cards()
    say(f"  {n_all:,} oracle cards; {len(elig):,} eligible (first paper printing ≥ {CUTOFF}, never listed); "
        f"{len(clash)} names shared by two oracle cards (excluded); {len(scry_sets)} Scryfall sets hold their printings.")

    say("\n[2/5] Goldfish sets index (1 request) ...")
    st, b = fx.get(GF + "/sets", "sets_index.html", "text/html")
    sets = parse_index(b.decode("utf-8", "replace")) if st == 200 else []
    if not sets:
        sys.exit(f"  STOP: /sets gave HTTP {st} and {len(sets)} sets. Nothing else was fetched. Paste this to Claude.")
    pick = [s for s in sets if s["release"] >= CUTOFF or s["code"] in scry_sets]
    unmatched = sorted(scry_sets - {s["code"] for s in sets})
    say(f"  {len(sets)} sets listed; {len(pick)} can hold an eligible printing "
        f"({sum(s['release'] >= CUTOFF for s in pick)} released ≥ {CUTOFF}, rest by code).")
    say(f"  Scryfall set codes with eligible printings and no Goldfish code match: {len(unmatched)}")

    def setfile(s):
        return f"sets/{re.sub(r'[^A-Za-z0-9]+', '_', s['href'][6:])[:90]}.html"

    todo = sum(not (raw / setfile(s)).exists() for s in pick)
    say(f"\n[3/5] Set pages: {len(pick)} sets, {len(pick) - todo} already saved; {eta(todo)}")
    frame, prices, n_rows, n_bad = [], {}, 0, []
    for i, s in enumerate(pick, 1):
        st, b = fx.get(GF + s["href"] + "/All+Cards", setfile(s), "text/html")
        rows = parse_set(b.decode("utf-8", "replace")) if st == 200 else None
        if rows is None:
            n_bad.append((s["name"], st))
            say(f"  {i}/{len(pick)} {s['name']}: no card list (HTTP {st})")
            if i == 1:
                sys.exit("  STOP: the first set page has no card list; the page format may have changed. Paste this to Claude.")
            continue
        n_rows += len(rows)
        kept = 0
        for c in rows:
            if c.get("foil") or c.get("finish") != "regular" or norm(c.get("display_name", "")) not in keys:
                continue
            p = ((c.get("prices") or {}).get("paper") or {}).get("current_price")
            try:
                p = float(p)
            except (TypeError, ValueError):
                continue
            if lo <= p <= hi and c.get("card_uuid"):
                frame.append((c["card_uuid"], s["code"], str(c.get("card_num", "")), c.get("display_name", ""),
                              c.get("subset_id", "")))
                prices[c["card_uuid"]] = p
                kept += 1
        if i % 10 == 0 or i == len(pick):
            say(f"  {i}/{len(pick)} sets read; {len(frame):,} frame printings so far  (requests so far {fx.n_net})")
    frame = sorted(set(frame))
    if len({u for u, *_ in frame}) != len(frame):
        sys.exit("  STOP: one card_uuid appears with two descriptions. Paste this to Claude.")

    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["card_uuid", "gf_set_code", "card_num", "card", "subset"])
    w.writerows(frame)
    text = buf.getvalue().encode("utf-8")
    ff = cov / f"reference_frame_{rid}.csv"
    if ff.exists() and ff.read_bytes() != text:
        sys.exit(f"  STOP: {ff.relative_to(REPO)} exists and the rebuild differs. Not overwriting. Paste this to Claude.")
    ff.write_bytes(text)
    seed = hashlib.sha256(text).hexdigest()
    with open(der / f"reference_frame_prices_{rid}.csv", "w", encoding="utf-8", newline="") as fh:
        pw = csv.writer(fh, lineterminator="\n")
        pw.writerow(["card_uuid", "paper_price"])
        pw.writerows((u, prices[u]) for u, *_ in frame)
    say(f"\n[4/5] Frame: {len(frame):,} printings ({len({r[3] for r in frame}):,} cards) from {n_rows:,} set rows. "
        f"Written {ff.relative_to(REPO)}; seed (SHA-256) {seed}")
    if len(frame) < N_DRAW:
        sys.exit(f"  STOP: frame has fewer than {N_DRAW} printings. Paste this to Claude.")

    order = sorted(frame, key=lambda r: hashlib.sha256((seed + r[0]).encode()).hexdigest())
    done = sum((raw / f"components/{u}.js").exists() for u, *_ in order[:N_DRAW])
    say(f"\n[5/5] Spreads: walking the seeded order until {N_DRAW} printings have a Spread. "
        f"First {N_DRAW}: {done} already saved; {eta(N_DRAW - done)} (+1 per printing without a Spread).")
    got, log = [], []
    for k, (u, code, num, name, sub) in enumerate(order, 1):
        if len(got) == N_DRAW:
            break
        qs = urllib.parse.urlencode({"card_uuid": u, "selector": "#tab-paper", "type": "paper", "price_type": "card"})
        st, comp = fx.get(f"{GF}/price_history_component?{qs}", f"components/{u}.js", G.JS_ACCEPT, G.XHR)
        s, hb, last, s_txt = spread_of(comp) if st == 200 else (None, None, None, "")
        status = "used" if s is not None and s < 2 else (f"HTTP {st}" if st != 200 else f"no spread ({s_txt or 'blank'})")
        log.append((k, u, code, num, name, sub, status))
        if status == "used":
            got.append((u, code, num, name, sub, s, -math.log(1 - s / 2), hb, last))
        if k % 20 == 0:
            say(f"  {k} walked, {len(got)}/{N_DRAW} with a Spread  (requests so far {fx.n_net})")
    if len(got) < N_DRAW:
        say(f"  Only {len(got)} printings with a Spread in the whole frame.")

    with open(cov / f"reference_draw_{rid}.csv", "w", encoding="utf-8", newline="") as fh:
        dw = csv.writer(fh, lineterminator="\n")
        dw.writerow(["order", "card_uuid", "gf_set_code", "card_num", "card", "subset", "status"])
        dw.writerows(log)
    with open(der / f"reference_spreads_{rid}.csv", "w", encoding="utf-8", newline="") as fh:
        sw = csv.writer(fh, lineterminator="\n")
        sw.writerow(["card_uuid", "gf_set_code", "card_num", "card", "subset", "spread", "half_spread_log",
                     "highest_buylist", "last_retail"])
        sw.writerows(got)

    hs = [g[6] for g in got]
    delta = statistics.median(hs) if hs else float("nan")
    chk = [g for g in got if g[7] is not None and g[8]]
    agree = sum(abs((g[8] - g[7]) / g[8] - g[5]) <= 0.015 for g in chk)
    skipped = [r for r in log if r[6] != "used"]
    L = [f"# Δ reference sample ({rid})", "",
         f"PREREG 20. Frame `prereg/coverage/reference_frame_{rid}.csv`: {len(frame):,} Goldfish paper non-foil printings "
         f"of never-listed cards first printed ≥ {CUTOFF}, current Goldfish price in [${lo:.2f}, ${hi:,.2f}] "
         f"(13f, `{Path(sorted(glob.glob(str(cov / 'step2_support_*.json')))[-1]).name}`). Seed = SHA-256 of the frame "
         f"file: `{seed}`.", "",
         f"- Sets read: {len(pick)} of {len(sets)} on Goldfish's index ({len(n_bad)} without a card list); "
         f"Scryfall set codes with eligible printings and no Goldfish match: {len(unmatched)}"
         + (f" ({', '.join(unmatched[:40])}{'…' if len(unmatched) > 40 else ''})" if unmatched else ""),
         f"- Eligible cards (Scryfall): {len(elig):,}; name clashes excluded: {len(clash)}",
         f"- Walked {len(log)} printings in seeded order; {len(got)} with a Spread; {len(skipped)} skipped "
         f"(no Spread row or HTTP error, `reference_draw_{rid}.csv`)",
         f"- Spread vs (retail − highest buylist) ÷ retail, within 1.5 points: {agree} of {len(chk)} (check only; "
         "Goldfish's Spread is the measure)", "",
         "| | log points | ≈ % |", "|---|---|---|",
         f"| **Δ** (median half-spread) | {delta:.4f} | {100 * (math.exp(delta) - 1):.1f}% |",
         f"| Δ/2 | {delta / 2:.4f} | {100 * (math.exp(delta / 2) - 1):.1f}% |",
         f"| 2Δ | {2 * delta:.4f} | {100 * (math.exp(2 * delta) - 1):.1f}% |", "",
         f"Half-spread quartiles: {', '.join(f'{q:.4f}' for q in statistics.quantiles(hs, n=4))}" if len(hs) >= 4 else ""]
    (cov / f"reference_delta_{rid}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    write_manifest(raw, REPO / f"data/manifests/goldfish_reference_{rid}.sha256")
    say(f"\nDone. Δ = {delta:.4f} log points from {len(got)} printings ({len(skipped)} skipped). "
        f"Network requests: {fx.n_net}.")
    say(f"Commit: prereg/coverage/reference_frame_{rid}.csv prereg/coverage/reference_draw_{rid}.csv "
        f"prereg/coverage/reference_delta_{rid}.md data/manifests/goldfish_reference_{rid}.sha256")


if __name__ == "__main__":
    main()
