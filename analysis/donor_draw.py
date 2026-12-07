"""Phase D step 3 (PREREG 13g): donor screen and seeded draw, from the committed frame and step 2.

  python analysis/donor_draw.py                 # batch 1: 50 donors per segment

Reads:
  prereg/coverage/donor_frame_2026-12-06.csv            frame (13e); its SHA-256 is the seed
  prereg/coverage/step2_support_<run>.json              F, d, screen, strata edges and sizes (step 2)
  data/raw/scryfall/2026-12-06/scryfall_default_cards.json   Scryfall bulk (manifest-checked)
Writes:
  prereg/coverage/donor_draw_batch<N>_<date>.csv   drawn donors: card, oracle_id, segment (commit)
  prereg/coverage/donor_draw_batch<N>_<date>.txt   one name per line, for goldfish.py / ebay_links.py (commit)
  prereg/coverage/donor_draw_batch<N>_<date>.md    counts per cell, screen pass rates (commit)
  data/derived/phase_d/donor_order_<date>.csv      every screened donor with its cell and draw rank (local:
                                                   cells are Scryfall price bins, and 13g says that price
                                                   is never published)

Randomness: each screened donor gets key = SHA-256(seed + oracle_id); within a cell, donors are taken in
key order. That is a uniformly random order fixed by the seed, identical on any machine or Python
version, and top-up batches continue down the same order.
Prints counts only; no card's price.
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import math
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scrapers"))
from common import iter_bulk  # noqa: E402

FRAME = REPO / "prereg/coverage/donor_frame_2026-12-06.csv"
SEED = "a08f8edd20534dd458171365fe5cd9eb92aa01384c950ad058cd5dc3f998dbf0"     # HANDOFF / 13g
BULK = REPO / "data/raw/scryfall/2026-12-06/scryfall_default_cards.json"
BULK_SHA = "6fc6ba6283eca6f48c7493cd11dca31a394698c0b2264516dc41557e11058c7c"  # data/manifests/scryfall_2026-12-06
PER_SEGMENT = 50                                                                 # 13g first batch


def say(*a):
    print(*a, flush=True)


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def largest_remainder(total, weights):
    s = sum(weights)
    raw = [total * w / s for w in weights]
    out = [math.floor(x) for x in raw]
    order = sorted(range(len(raw)), key=lambda i: (-(raw[i] - out[i]), i))
    for i in order[: total - sum(out)]:
        out[i] += 1
    return out


def bin_of(x, edges):
    return sum(1 for e in edges if x > e)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--step2", default=None, help="step2_support_<run>.json (default: newest)")
    ap.add_argument("--batch", type=int, default=1)
    a = ap.parse_args()

    if sha(FRAME) != SEED:
        sys.exit("Frame file hash differs from the committed seed. Do not draw; the frame must not change (HANDOFF).")
    say(f"Frame {FRAME.name}: hash matches the seed {SEED[:12]}…")
    if not BULK.exists():
        sys.exit(f"Missing {BULK.relative_to(REPO)} (the 2026-12-06 Scryfall bulk the frame was built from).")
    if sha(BULK) != BULK_SHA:
        sys.exit("Scryfall bulk hash differs from data/manifests/scryfall_2026-12-06.sha256. Stopping.")
    if a.batch != 1:
        sys.exit("Only batch 1 is defined so far; top-ups come after the first clean-donor count (13g).")

    s2 = Path(a.step2) if a.step2 else max((REPO / "prereg/coverage").glob("step2_support_*.json"))
    st2 = json.loads(s2.read_text(encoding="utf-8"))
    screen = st2["screen_usd"]
    say(f"Step 2 file {s2.name}: screen ≥ ${screen:.2f}; strata {[(k, v['bins']) for k, v in st2['strata'].items()]}")

    frame = {r["oracle_id"]: r for r in csv.DictReader(open(FRAME, encoding="utf-8"))}

    # 13g screen price: median prices.usd over the card's legal paper non-foil printings
    prices = defaultdict(list)
    n_obj = 0
    for o in iter_bulk(BULK):
        n_obj += 1
        oid = o.get("oracle_id") or (o.get("card_faces") or [{}])[0].get("oracle_id")
        if oid not in frame:
            continue
        if o.get("digital") or "paper" not in (o.get("games") or []) or o.get("set_type") == "memorabilia":
            continue
        if o.get("oversized") or "nonfoil" not in (o.get("finishes") or []):
            continue
        usd = (o.get("prices") or {}).get("usd")
        if usd:
            prices[oid].append(float(usd))
    say(f"Read {n_obj:,} bulk objects; {len(prices):,} of {len(frame):,} frame cards have a non-foil paper USD price.")

    cells = defaultdict(list)          # (segment, bin) -> [(key, oid)]
    tally = Counter()
    for oid, r in frame.items():
        seg = r["segment"]
        if oid not in prices:
            tally[(seg, "no_price")] += 1
            continue
        p = statistics.median(prices[oid])
        if p < screen:
            tally[(seg, "below_screen")] += 1
            continue
        tally[(seg, "passes")] += 1
        b = bin_of(math.log(p), st2["strata"][seg]["edges_log"])
        key = hashlib.sha256((SEED + oid).encode()).hexdigest()
        cells[(seg, b)].append((key, oid))
    for c in cells:
        cells[c].sort()

    today = dt.date.today().isoformat()
    drawn, plan = [], []
    for seg in ("RL", "nonRL"):
        s = st2["strata"][seg]
        if not s["bins"]:
            say(f"{seg}: no treated card-stacks, no strata; nothing drawn.")
            continue
        alloc = largest_remainder(PER_SEGMENT, s["sizes"])
        for b, n in enumerate(alloc):
            pool = cells.get((seg, b), [])
            take = pool[:n]
            drawn += [(seg, b, oid) for _, oid in take]
            plan.append((seg, b, s["sizes"][b], n, len(pool), len(take)))
        say(f"{seg}: screen pass {tally[(seg, 'passes')]:,}, below screen {tally[(seg, 'below_screen')]:,}, "
            f"no price {tally[(seg, 'no_price')]:,}; drawn {sum(1 for x in drawn if x[0] == seg)} (target {PER_SEGMENT})")

    cov = REPO / "prereg/coverage"
    stem = f"donor_draw_batch{a.batch}_{today}"
    with open(cov / f"{stem}.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["card", "oracle_id", "segment", "batch"])
        for seg, b, oid in sorted(drawn, key=lambda x: frame[x[2]]["card"]):
            w.writerow([frame[oid]["card"], oid, seg, a.batch])
    (cov / f"{stem}.txt").write_text("".join(frame[oid]["card"] + "\n" for _, _, oid in
                                             sorted(drawn, key=lambda x: frame[x[2]]["card"])),
                                     encoding="utf-8", newline="\n")
    der = REPO / "data/derived/phase_d"
    der.mkdir(parents=True, exist_ok=True)
    with open(der / f"donor_order_{today}.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["segment", "cell", "rank", "card", "oracle_id", "drawn_batch"])
        got = {oid for *_, oid in drawn}
        for (seg, b), pool in sorted(cells.items()):
            for i, (_, oid) in enumerate(pool):
                w.writerow([seg, b, i, frame[oid]["card"], oid, a.batch if oid in got else ""])

    L = [f"# Donor draw, batch {a.batch} ({today})", "",
         f"PREREG 13g. Frame `{FRAME.name}` (sha256 = seed `{SEED}`); Scryfall bulk 2026-12-06 (sha256 `{BULK_SHA}`);",
         f"step 2 `{s2.name}`. Screen: median Scryfall `prices.usd` over legal paper non-foil printings ≥ ${screen:.2f}",
         "(e^F × (1 − d)). Order within a cell: SHA-256(seed + oracle_id). Scryfall prices are used for the screen",
         "and the cell only and are not published (13g).", "",
         "| Segment | Screen pass | Below screen | No price |", "|---|---|---|---|"]
    for seg in ("RL", "nonRL"):
        L.append(f"| {seg} | {tally[(seg, 'passes')]:,} | {tally[(seg, 'below_screen')]:,} | {tally[(seg, 'no_price')]:,} |")
    L += ["", "| Segment | Cell | Treated card-stacks | Allocated | Eligible in cell | Drawn |", "|---|---|---|---|---|---|"]
    L += [f"| {s} | {b} | {t} | {n} | {e} | {g} |" for s, b, t, n, e, g in plan]
    short = [(s, b, n - g) for s, b, t, n, e, g in plan if g < n]
    L += ["", f"Cells short of their allocation: {short if short else 'none'}.",
          "", "Next: Goldfish scrape of the drawn names, Scryfall map, eBay links (HANDOFF); then the clean-donor",
          "count per segment, stack and cohort decides top-ups (target J ≥ 39)."]
    (cov / f"{stem}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    say(f"\nWrote prereg/coverage/{stem}.csv / .txt / .md (commit all three); "
        f"data/derived/phase_d/donor_order_{today}.csv (local).")
    if short:
        say(f"Cells short of allocation: {short}")


if __name__ == "__main__":
    main()
