"""Phase D step 3, after each donor scrape (PREREG 13b, 13f, 13g): count clean donors per segment in every
unit the models use, and draw the next top-up batch in deficient cells.

  python analysis/clean_donors.py            # count only
  python analysis/clean_donors.py --draw     # count, then write the next top-up batch if any unit is short

Units (PREREG 19): primary stacks apr25, oct25, feb26 (19a-b); H6 cohorts = addition stacks launch, apr25,
feb26 (19c2: clean in the addition stack); H4 cohorts launch->oct, launch->apr, apr->oct (19c: clean in
both source stacks). Only units with at least one treated card-stack (step 2 roles) are checked.
Clean in a stack = passes the 13b drop checks (event/lead overlap, pre-window >= 9 weeks, >= 1 post week)
and its pre-price in that stack lies in [F, C] (13f). Target: >= 39 clean donors per segment per unit (13g).

Top-up (13g "batches drawn in deficient cells"): each cell gets a target share of 39 in proportion to treated
card-stacks (the batch-1 weights). A cell is deficient if, in any unit, its clean donors (by Goldfish
pre-price bin in that unit) fall short of its share. A top-up batch draws, in each deficient cell, the same
number as that cell's batch-1 allocation, continuing down the seeded order (`donor_order_*.csv`), until the
cell is exhausted. Then scrape the new names and run this again.

Reads: step2_support_*.json; donor_draw_batch*_*.csv; scryfall_map_donors_batch*.csv;
data/derived/goldfish/donors_batch*/series_*.csv; reveal_events (donor rows); data/derived/phase_d/donor_order_*.csv.
Writes: prereg/coverage/clean_donors_<date>.md (counts; commit); data/derived/phase_d/clean_donors_<date>.csv
(per donor x stack, local); with --draw, prereg/coverage/donor_draw_batch<N>_<date>.csv/.txt/.md (commit).
Prints counts only.
"""
import argparse
import csv
import datetime as dt
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import panel as P  # noqa: E402
import donor_draw as DD  # noqa: E402

COV = P.REPO / "prereg/coverage"
TARGET = 39


def say(*a):
    print(*a, flush=True)


def treated_units(step2_md):
    """Units with >= 1 treated card-stack, from the step 2 role table."""
    units, h4 = set(), set()
    for line in step2_md.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 10 or cells[-1] != "yes":
            continue
        card, stack, _, _, _, _, _, roles, _, _ = cells
        if "primary" in roles:
            units.add(("stack", stack))
        if "H6_addition" in roles:
            units.add(("H6", stack))
        if "H4_addition" in roles:
            h4.add((card, stack))
    tl = P.load_timeline()
    for card, add_stack in h4:
        rem = [P.STACK_TAG[d] for d, ch in tl.get(card, []) if ch == "remove"]
        if rem:
            units.add(("H4", f"{add_stack}>{rem[0]}"))
    return sorted(units)


def unit_stacks(u):
    kind, name = u
    return name.split(">") if kind == "H4" else [name]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--draw", action="store_true")
    a = ap.parse_args()
    s2 = max(COV.glob("step2_support_*.json"))
    st2 = json.loads(s2.read_text(encoding="utf-8"))
    F, C = st2["F_log"], st2["C_log"]
    units = treated_units(s2.with_suffix(".md"))
    say(f"Step 2 {s2.name}: F ${st2['F_usd']}, C ${st2['C_usd']}. Units with treated card-stacks: "
        + ", ".join(f"{k}:{n}" for k, n in units))

    drawn = {}
    for f in sorted(COV.glob("donor_draw_batch*_*.csv")):
        for r in P.read_csv(f):
            drawn[r["card"]] = (r["segment"], int(r["batch"]))
    maps = [r for f in sorted(COV.glob("scryfall_map_donors_batch*.csv")) for r in P.read_csv(f)]
    have_map = {r["card"] for r in maps}
    series = sorted((P.REPO / "data/derived/goldfish").glob("donors_batch*/series_*.csv"))
    say(f"Drawn donors: {len(drawn)} in {len({b for _, b in drawn.values()})} batch(es); mapped: {len(have_map & set(drawn))}; "
        f"series files: {len(series)}")
    missing = sorted(set(drawn) - have_map)
    if missing:
        say(f"  Not mapped yet ({len(missing)}), counted as not clean: {missing[:8]}{' …' if len(missing) > 8 else ''}")

    panel, _ = P.panel_printings(maps)
    daily = {}
    for f in series:
        daily.update(P.load_daily(f, panel))
    W = P.Weekly(panel, daily)
    supply = P.load_supply("primary", groups={"donor"})
    timeline = {}

    clean = defaultdict(dict)               # card -> stack tag -> (pre-price or None, clean bool, reason)
    for card in drawn:
        for e in P.EVENTS:
            tag = P.STACK_TAG[e]
            w = P.windows(card, e, timeline, supply, P.next_event(e))
            reason = w["drop"] or ("no_full_post_week" if not w["post"] else "")
            pp, _ = P.preprice(W, card, e, w["pre"]) if not reason else (None, 0)
            if not reason and pp is None:
                reason = "no_pre_price"
            elif not reason and not (F <= pp <= C):
                reason = "outside_common_support"
            clean[card][tag] = (pp, not reason, reason)

    # counts per unit x segment, and per final cell (Goldfish pre-price bin in the unit's pre-window stack)
    rows, need = [], defaultdict(int)
    for seg in ("RL", "nonRL"):
        s = st2["strata"][seg]
        if not s["bins"]:
            continue
        share = [math.ceil(TARGET * z / sum(s["sizes"])) for z in s["sizes"]]
        for u in units:
            st = unit_stacks(u)
            ok = [c for c, (sg, _) in drawn.items() if sg == seg and all(clean[c][t][1] for t in st)]
            per_cell = [0] * s["bins"]
            for c in ok:
                per_cell[DD.bin_of(clean[c][st[0]][0], s["edges_log"])] += 1
            rows.append((seg, u, len(ok), per_cell, share))
            for b in range(s["bins"]):
                if len(ok) < TARGET and per_cell[b] < share[b]:
                    need[(seg, b)] = 1
    short = [(seg, u, n) for seg, u, n, _, _ in rows if n < TARGET]

    today = dt.date.today().isoformat()
    der = P.REPO / "data/derived/phase_d"
    der.mkdir(parents=True, exist_ok=True)
    with open(der / f"clean_donors_{today}.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["card", "segment", "batch", "stack", "clean", "reason", "preprice_log"])
        for c, (seg, b) in sorted(drawn.items()):
            for tag, (pp, ok, why) in clean[c].items():
                w.writerow([c, seg, b, tag, int(ok), why, "" if pp is None else f"{pp:.6f}"])
    reasons = defaultdict(lambda: defaultdict(int))
    for c in drawn:
        for tag, (_, ok, why) in clean[c].items():
            reasons[tag][why or "clean"] += 1

    L = [f"# Clean donors ({today})", "", f"PREREG 13b/13f/13g. Step 2 `{s2.name}`; {len(drawn)} drawn donors. Counts only.", "",
         "| Segment | Unit | Clean donors | Per cell (Goldfish pre-price bins) | Cell shares of 39 |", "|---|---|---|---|---|"]
    L += [f"| {seg} | {k}:{n} | {c} {'' if c >= TARGET else '**short**'} | {pc} | {sh} |" for seg, (k, n), c, pc, sh in rows]
    L += ["", "| Stack | " + " | ".join(sorted({r for t in reasons for r in reasons[t]})) + " |"]
    keys = sorted({r for t in reasons for r in reasons[t]})
    L += ["|---" * (len(keys) + 1) + "|"]
    L += [f"| {t} | " + " | ".join(str(reasons[t][k]) for k in keys) + " |" for t in sorted(reasons)]
    L += ["", f"Units short of {TARGET}: {[(s_, f'{k}:{n}', c) for s_, (k, n), c in short] or 'none'}",
          f"Deficient cells: {sorted(need) or 'none'}"]
    (COV / f"clean_donors_{today}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    for seg, (k, n), c, pc, sh in rows:
        say(f"  {seg:5s} {k}:{n:14s} clean {c:3d}{'' if c >= TARGET else '  SHORT'}  per cell {pc}  shares {sh}")
    say(f"Wrote prereg/coverage/clean_donors_{today}.md (commit).")
    if not short:
        say("Every unit has >= 39 clean donors per segment. No top-up needed.")
        return
    if not a.draw:
        say(f"Short units: {len(short)}; deficient cells: {sorted(need)}. Rerun with --draw for the next top-up batch.")
        return

    orders = sorted(der.glob("donor_order_*.csv"))
    if not orders:
        sys.exit("No data/derived/phase_d/donor_order_*.csv (written by donor_draw.py). Stopping.")
    order = defaultdict(list)
    for r in P.read_csv(orders[-1]):
        order[(r["segment"], int(r["cell"]))].append((int(r["rank"]), r["card"], r["oracle_id"]))
    batch = max(b for _, b in drawn.values()) + 1
    new, plan = [], []
    for seg in ("RL", "nonRL"):
        s = st2["strata"][seg]
        if not s["bins"]:
            continue
        alloc = DD.largest_remainder(DD.PER_SEGMENT, s["sizes"])
        for b in range(s["bins"]):
            if (seg, b) not in need:
                continue
            pool = [x for x in sorted(order[(seg, b)]) if x[1] not in drawn]
            take = pool[:alloc[b]]
            new += [(seg, b, card, oid) for _, card, oid in take]
            plan.append((seg, b, alloc[b], len(pool), len(take)))
    if not new:
        say("Deficient cells are exhausted: no donors left to draw. Record the shortfall (13g).")
        return
    stem = f"donor_draw_batch{batch}_{today}"
    with open(COV / f"{stem}.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["card", "oracle_id", "segment", "batch"])
        for seg, b, card, oid in sorted(new, key=lambda x: x[2]):
            w.writerow([card, oid, seg, batch])
    (COV / f"{stem}.txt").write_text("".join(c + "\n" for _, _, c, _ in sorted(new, key=lambda x: x[2])),
                                     encoding="utf-8", newline="\n")
    M = [f"# Donor top-up, batch {batch} ({today})", "", "PREREG 13g; rule in `analysis/clean_donors.py`. Seeded order "
         f"from `{orders[-1].name}`.", "", "| Segment | Cell | Batch-1 allocation | Left in cell | Drawn |", "|---|---|---|---|---|"]
    M += [f"| {s_} | {b} | {al} | {left} | {t} |" for s_, b, al, left, t in plan]
    (COV / f"{stem}.md").write_text("\n".join(M) + "\n", encoding="utf-8", newline="\n")
    say(f"Top-up batch {batch}: {len(new)} donors → prereg/coverage/{stem}.csv/.txt/.md (commit). Scrape them next.")


if __name__ == "__main__":
    main()
