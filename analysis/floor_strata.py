"""Phase D step 2 (PREREG 13f-g): floor F, ceiling C, decline bound d, and draw strata, from the Game
Changer Goldfish pull. Script only, no human choice; every rule is cited.

  python analysis/floor_strata.py

Reads (all already on the laptop):
  data/derived/goldfish/gc_ever/series_<run>.csv          daily Goldfish prices (local)
  prereg/coverage/scryfall_map_gc_ever.csv                Goldfish -> Scryfall printings
  prereg/coverage/reveal_events_2026-12-06.csv            supply intervals (phase D step 5, `primary`)
  data/membership/timeline.csv                            list events
Writes:
  prereg/coverage/step2_support_<run>.json   F, C, d, strata edges and counts (commit; step 3 reads it)
  prereg/coverage/step2_support_<run>.md     the same, readable, plus every card-stack's role and drop
  data/derived/phase_d/step2_preprices_<run>.csv   per card-stack pre-prices (local, gitignored)

Prints the rule outputs (F, C, d, bin edges: needed for the draw and reported in the paper) and
counts. It prints no card's own price.
"""
import argparse
import datetime as dt
import hashlib
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import panel as P  # noqa: E402

MAP = P.REPO / "prereg/coverage/scryfall_map_gc_ever.csv"
SERIES_DIR = P.REPO / "data/derived/goldfish/gc_ever"
D_CUTOFF = dt.date(2024, 12, 10)          # 13g: weeks before the launch's lead window
D_SPAN = 104                              # 13g: peak-to-trough within any 104-week span
PRIMARY = {P.EVENTS[1], P.EVENTS[2], P.EVENTS[3]}   # 13d
H4_ADD = {P.EVENTS[0], P.EVENTS[1]}       # 13d: regular addition at launch or April
H6_ADD = {P.EVENTS[0], P.EVENTS[1], P.EVENTS[3]}    # 13d


def say(*a):
    print(*a, flush=True)


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def listed_weeks(card, e, timeline, supply):
    """13d H6 listed window: addition date to the earliest of the day before the removal's lead window,
    the day before the first supply interval after the addition, and data end. Whole weeks."""
    ends = [P.DATA_END]
    rem = [day for day, ch in timeline.get(card, []) if day > e and ch == "remove"]
    if rem:
        ends.append(min(rem) - dt.timedelta(days=P.LEAD_DAYS + 1))
    later = [s for s, t in supply.get(card, []) if s > e]
    if later:
        ends.append(min(later) - dt.timedelta(days=1))
    end, n = min(ends), 0
    while P.week_days(e, n)[1] <= end:
        n += 1
    return n


def equal_count_bins(values, b):
    """Split sorted values into b groups as equal in size as possible (larger groups first); edges are
    midpoints between neighbouring groups. Returns (edges, sizes)."""
    v = sorted(values)
    n = len(v)
    q, r = divmod(n, b)
    sizes = [q + (1 if i < r else 0) for i in range(b)]
    edges, i = [], 0
    for s in sizes[:-1]:
        i += s
        edges.append((v[i - 1] + v[i]) / 2)
    return edges, sizes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--series", default=None, help="Goldfish series CSV (default: newest in data/derived/goldfish/gc_ever)")
    a = ap.parse_args()
    series = Path(a.series) if a.series else max(SERIES_DIR.glob("series_*.csv"))
    run = series.stem.split("_", 1)[1]
    say(f"Phase D step 2 (PREREG 13f-g). Series {series.relative_to(P.REPO)} (sha256 {sha(series)[:16]}…)")

    panel, plog = P.panel_printings(P.read_csv(MAP))
    daily = P.load_daily(series, panel)
    W = P.Weekly(panel, daily)
    timeline = P.load_timeline()
    supply = P.load_supply("primary")
    reserved = defaultdict(bool)
    for u, p in panel.items():
        reserved[p["card"]] |= p["reserved"]
    say(f"Panel printings (13a/13c): {len(panel)} kept; dropped by reason: "
        f"{dict(Counter(w.split(' ')[0] for _, _, w in plog))}")
    say(f"Cards with ≥1 panel printing with daily points: {len({panel[u]['card'] for u in daily})}")

    # ---- every treated card-stack and the tests it can enter (11, 13b, 13d)
    rows, enter = [], []
    for card, evs in timeline.items():
        for e, ch in evs:
            if ch not in P.TREAT_CHANGES:
                continue
            w = P.windows(card, e, timeline, supply, P.next_event(e))
            pre_ok = w["drop"] is None                      # event/lead overlap + pre-window >= 9 weeks
            roles = []
            if e in PRIMARY and pre_ok and w["post"]:
                roles.append("primary")
            if ch in ("add_launch", "add") and e in H4_ADD and pre_ok:
                rem = [(day, c2) for day, c2 in evs if day > e and c2 == "remove"]
                if rem:
                    wr = P.windows(card, rem[0][0], timeline, supply, P.next_event(rem[0][0]))
                    if wr["drop"] != "supply_overlaps_event_or_lead" and wr["post"]:
                        roles.append("H4_addition")
            if ch in ("add_launch", "add") and e in H6_ADD and pre_ok and listed_weeks(card, e, timeline, supply) >= 1:
                roles.append("H6_addition")
            pp, n_obs = (P.preprice(W, card, e, w["pre"]) if roles else (None, 0))
            row = {"card": card, "stack": P.STACK_TAG[e], "change": ch, "segment": "RL" if reserved[card] else "nonRL",
                   "drop_13b": w["drop"] or ("no_full_post_week" if not w["post"] else ""),
                   "pre_weeks": len(w["pre"]), "post_weeks": len(w["post"]), "roles": "+".join(roles),
                   "pre_weeks_with_price": n_obs,
                   "enters_F": "yes" if roles and pp is not None else ("no_pre_price" if roles else "no")}
            rows.append(row)
            if roles and pp is not None:
                enter.append((card, e, row["segment"], pp))

    if not enter:
        sys.exit("No treated card-stack has a pre-price. Check the series file.")
    F = min(pp for *_, pp in enter)
    C = max(pp for *_, pp in enter)
    say(f"\nCard-stacks entering a confirmatory test with a pre-price: {len(enter)} "
        f"(primary/H4/H6 roles in the .md). Floor F = {F:.4f} (${math.exp(F):.2f}); ceiling C = {C:.4f} (${math.exp(C):.2f})")

    # ---- d (13g): largest peak-to-trough decline of v within any 104-week span, treated cards,
    # weeks before 2024-12-10 touching no supply interval. Launch-stack grid (it ends at week -10).
    e0 = P.EVENTS[0]
    last_k = (D_CUTOFF - e0).days // 7 - 1          # last week ending before 2024-12-10
    assert P.week_days(e0, last_k)[1] < D_CUTOFF <= P.week_days(e0, last_k + 1)[1]
    d_best = (0.0, None, None, None)
    n_cards_d = 0
    for card in sorted({c for c, *_ in enter}):
        sup = supply.get(card, [])
        ks = set()
        for u in W.use_urls(card):
            ks |= set(W.printing(u, e0))
        ser = []
        for k in sorted(x for x in ks if x <= last_k):
            a_, b_ = P.week_days(e0, k)
            if P.touches(a_, b_, sup):
                continue
            v = W.v(card, e0, k)
            if v is not None and v > 0:
                ser.append((k, v))
        if len(ser) < 2:
            continue
        n_cards_d += 1
        for j, (kj, vj) in enumerate(ser):
            for i in range(j - 1, -1, -1):
                ki, vi = ser[i]
                if kj - ki > D_SPAN - 1:
                    break
                dec = 1 - vj / vi
                if dec > d_best[0]:
                    d_best = (dec, card, ki, kj)
    d_val, d_card, d_k1, d_k2 = d_best
    screen = math.exp(F) * (1 - d_val)
    say(f"d = {d_val:.4f} over {n_cards_d} treated cards (largest decline: {d_card}, launch-grid weeks {d_k1} → {d_k2}). "
        f"Draw screen (13g): Scryfall price ≥ e^F × (1 − d) = ${screen:.2f}")

    # ---- strata (13g): segment × equal-count bins of treated pre-price; quintiles if n ≥ 10, else ⌊n/2⌋
    strata = {}
    for seg in ("RL", "nonRL"):
        vals = [pp for _, _, s, pp in enter if s == seg]
        n = len(vals)
        if n == 0:
            strata[seg] = {"n_card_stacks": 0, "bins": 0, "edges_log": [], "edges_usd": [], "sizes": []}
            continue
        b = 5 if n >= 10 else max(1, n // 2)
        edges, sizes = equal_count_bins(vals, b)
        strata[seg] = {"n_card_stacks": n, "bins": b, "edges_log": [round(x, 6) for x in edges],
                       "edges_usd": [round(math.exp(x), 2) for x in edges], "sizes": sizes}
        say(f"Segment {seg}: {n} card-stacks → {b} bins; edges ${[round(math.exp(x), 2) for x in edges]}; sizes {sizes}")

    # ---- outputs
    cov = P.REPO / "prereg/coverage"
    out = {"run": run, "series_sha256": sha(series), "rule": "PREREG 13f-g (prereg-v1)",
           "F_log": round(F, 6), "C_log": round(C, 6), "F_usd": round(math.exp(F), 2), "C_usd": round(math.exp(C), 2),
           "d": round(d_val, 6), "d_card": d_card, "d_weeks_launch_grid": [d_k1, d_k2],
           "screen_usd": round(screen, 2), "n_card_stacks": len(enter), "strata": strata}
    (cov / f"step2_support_{run}.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    der = P.REPO / "data/derived/phase_d"
    der.mkdir(parents=True, exist_ok=True)
    with open(der / f"step2_preprices_{run}.csv", "w", encoding="utf-8", newline="") as fh:
        fh.write("card,stack,segment,preprice_log\n")
        for c, e, s, pp in enter:
            fh.write(f"\"{c}\",{P.STACK_TAG[e]},{s},{pp:.6f}\n")

    L = [f"# Phase D step 2 — floor, ceiling, d, strata (run {run})", "",
         f"Script `analysis/floor_strata.py` on `{series.relative_to(P.REPO).as_posix()}` (sha256 `{sha(series)}`).",
         "Rules: PREREG 12, 13a–d, 13f–g (prereg-v1). Supply intervals: `reveal_events_2026-12-06.csv`, `primary`.", "",
         "## Results", "",
         f"- Card-stacks entering a confirmatory test with a pre-price: **{len(enter)}**",
         f"- Floor F = {F:.4f} (**${math.exp(F):.2f}**); ceiling C = {C:.4f} (**${math.exp(C):.2f}**)",
         f"- d = **{d_val:.4f}** ({n_cards_d} treated cards; largest decline {d_card}, launch-grid weeks {d_k1} → {d_k2})",
         f"- Draw screen: Scryfall price ≥ e^F × (1 − d) = **${screen:.2f}**", "",
         "| Segment | Card-stacks | Bins | Edges (USD) | Card-stacks per bin |", "|---|---|---|---|---|"]
    for seg, s in strata.items():
        L.append(f"| {seg} | {s['n_card_stacks']} | {s['bins']} | {s['edges_usd']} | {s['sizes']} |")
    L += ["", "## Every treated card-stack (roles, 13b drops)", "",
          "Roles: primary (13d), H4_addition, H6_addition. `enters_F` = has a role and an observed pre-price.", "",
          "| Card | Stack | Change | Segment | 13b drop | Pre weeks | Post weeks | Roles | Pre weeks with price | Enters F |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["stack"], r["card"])):
        L.append("| " + " | ".join(str(r[k]) for k in ("card", "stack", "change", "segment", "drop_13b", "pre_weeks",
                                                         "post_weeks", "roles", "pre_weeks_with_price", "enters_F")) + " |")
    L += ["", "## Panel drops (13a, 13c)", ""] + [f"- {c} · `{u}` · {w}" for c, u, w in sorted(plog)]
    (cov / f"step2_support_{run}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    say(f"\nWrote prereg/coverage/step2_support_{run}.json and .md (commit both), "
        f"data/derived/phase_d/step2_preprices_{run}.csv (local).")


if __name__ == "__main__":
    main()
