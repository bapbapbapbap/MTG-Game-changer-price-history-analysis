"""EXPLORATORY E2 (DEVIATIONS 2026-12-13): positive-control diagnostics, second set. Planned after 19e and E1 were seen.

  python analysis/pc_e2.py

On the 19e sample (analysis/positive_control.py build(), treated post rows kept to 13 weeks; the 6-week models drop
treated rows at k >= min(6, H_c), which reproduces the 19e rows exactly):
  1. Late drop      (pc_e2_late):   event path k = -9..12; release windows (before / around [release, +30] / after)
  2. Baseline       (pc_e2_base):   Post - Lead in the 19e model; 19e model + a linear trend per treated card-stack
  3. Cheapest       (pc_e2_cheap):  19e model on each card-stack's cheapest printing, and on the rest; path on cheapest
  4. Sales volume   (pc_e2_volume): eBay weekly sold counts, PPML as model 19d, CR1 + wild score bootstrap
Neither changes the 19e verdict. Writes results/phase_e/pc_e2_<date>.md and .json (estimates, counts; no prices).
"""
import csv
import datetime as dt
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import estimate as E  # noqa: E402
import panel as P  # noqa: E402
import positive_control as PC  # noqa: E402
import stacks as S  # noqa: E402

say = PC.say
H_LONG = 13
PATH = list(range(-9, H_LONG))


def pct(x):
    return f"{100 * (math.exp(x) - 1):+.1f}%"


def fit(a, keep, cols, names, weights=None):
    w = a["w"] if weights is None else weights
    return E.Fit(a["y"][keep], np.column_stack(cols)[keep], names, a["stack"][keep], a["unit"][keep],
                 a["cell"][keep], w[keep], a["card"][keep])


def path_rows(f, ks, label):
    return [f.row(f"k{j:+d}", label, ci=("95",)) for j in ks]


def ebay_weekly():
    """{card: {week_start: sold}} from every data/derived/ebay/weekly_sold_*.csv (Monday buckets only; the partial
    first bucket of a page is dropped), and the set of cards whose saved listings include another game's card."""
    norm = lambda c: (m.group(1) if (m := re.match(r'^search: "(.*)"$', c)) else c)  # noqa: E731
    sold = defaultdict(dict)
    files = sorted((P.REPO / "data/derived/ebay").glob("weekly_sold_*.csv"))
    for f in files:
        for r in P.read_csv(f):
            day = P.d(r["week_start"])
            if day.weekday() == 0:
                sold[norm(r["card"])][day] = float(r["sold"])
    other = set()
    for f in sorted((P.REPO / "prereg/coverage").glob("ebay_2*.csv")):
        for r in P.read_csv(f):
            if r.get("titles_other_game") not in (None, "", "0"):
                other.add(norm(r["card"]))
    return sold, other, files


def main():
    say("EXPLORATORY E2 — positive-control diagnostics, second set (DEVIATIONS 2026-12-13). Donors only.")
    D = S.Data(gc=False, say=say)
    B = PC.build(D, h=H_LONG)
    a = B["rows"].arrays()
    k, treat = a["k"], a["treat"]
    post_n = a["post_n"].astype(float)
    h6 = np.minimum(6, post_n)
    h13 = np.minimum(H_LONG, post_n)
    keep6 = (treat == 0) | (k < h6)                        # = the 19e rows
    keep13 = np.ones(len(k), bool)
    lead = treat * ((k >= -9) & (k <= -1))
    post6 = treat * ((k >= 0) & (k < h6))
    p60 = a["play60"]
    out = {"plan": "DEVIATIONS 2026-12-13, exploratory addition E2", "run_date": S.today()}
    cs = np.char.add(np.char.add(a["stack"].astype(str), "|"), a["card"].astype(str))   # card-stack key

    # --- check: the 6-week rows reproduce 19e
    f0 = fit(a, keep6, [lead, post6, p60], ["lead", "post", "play60"])
    out["check_19e_b_pc"] = f0.coef("post")[0]
    say(f"Check: 19e model on the 6-week rows, b_pc = {f0.coef('post')[0]:+.4f} (19e run: same sample and rules)")

    # --- 1. late drop
    say("1a. Event path k = -9..12 …")
    cols = [treat * (k == j) for j in PATH]
    f = fit(a, keep13, cols + [p60], [f"k{j:+d}" for j in PATH] + ["play60"])
    late_path = path_rows(f, PATH, "pc_e2_late")
    n_per_k = {j: int(len(np.unique(cs[(treat == 1) & (k == j)]))) for j in PATH}
    say("1b. Release windows …")
    r_ord = np.array([dt.date.fromisoformat(s[3:]).toordinal() for s in a["stack"].astype(str)])
    ws = r_ord + 7 * k                                     # week start (ordinal)
    we = ws + 6
    rel = a["release"].astype(np.int64)
    tp = (treat == 1) & (k >= 0) & (k < h13)
    before = tp & (we < rel)
    around = tp & (we >= rel) & (ws <= rel + 30)
    after = tp & (ws > rel + 30)
    f = fit(a, keep13, [lead, before * 1.0, around * 1.0, after * 1.0, p60],
            ["lead", "post_before_release", "post_release_to_30", "post_after_30", "play60"])
    rel_win = {nm: f.row(nm, "pc_e2_late", ci=("95",)) for nm in
               ("post_before_release", "post_release_to_30", "post_after_30", "lead")}
    out["late"] = {"path": late_path, "treated_card_stacks_per_week": n_per_k, "release_windows": rel_win}

    # --- 2. baseline
    say("2a. Post − Lead …")
    base_a = f0.combo(np.array([[-1.0, 1.0, 0.0]]), "pc_e2_base")
    say("2b. Linear trend per treated card-stack …")
    tcs = sorted(set(cs[treat == 1]))
    trends = [np.where(cs == x, k, 0).astype(float) for x in tcs]
    f = fit(a, keep6, [lead, post6, p60] + trends, ["lead", "post", "play60"] + [f"trend{i}" for i in range(len(tcs))])
    base_b = {nm: f.row(nm, "pc_e2_base", ci=("95",)) for nm in ("post", "lead")}
    out["baseline"] = {"post_minus_lead": base_a, "with_trends": base_b, "n_trends": len(tcs)}

    # --- 3. cheapest printing
    say("3. Cheapest printing …")
    foil = a["foil"]
    has_nf = defaultdict(bool)
    for key, fo in zip(cs, foil):
        has_nf[key] |= fo == 0
    pre_med = defaultdict(list)
    for i in np.flatnonzero(k <= -10):
        if foil[i] == 0 or not has_nf[cs[i]]:
            pre_med[(cs[i], a["unit"][i])].append(a["y"][i])
    best = {}
    for (key, u), ys in sorted(pre_med.items(), key=lambda x: (x[0][0], D.urls[x[0][1]])):
        m = float(np.median(ys))
        if key not in best or m < best[key][1]:
            best[key] = (u, m)
    cheap = np.array([best.get(key, (-1,))[0] == u for key, u in zip(cs, a["unit"])])
    n_rest = defaultdict(set)
    for key, u, ch in zip(cs, a["unit"], cheap):
        if not ch:
            n_rest[key].add(u)
    w_rest = np.array([1.0 / len(n_rest[key]) if not ch else 0.0 for key, ch in zip(cs, cheap)])
    ones = np.ones(len(k))
    fc = fit(a, keep6 & cheap, [lead, post6, p60], ["lead", "post", "play60"], weights=ones)
    fr = fit(a, keep6 & ~cheap, [lead, post6, p60], ["lead", "post", "play60"], weights=w_rest)
    f = fit(a, keep13 & cheap, cols + [p60], [f"k{j:+d}" for j in PATH] + ["play60"], weights=ones)
    out["cheapest"] = {"cheapest": {nm: fc.row(nm, "pc_e2_cheap", ci=("95",)) for nm in ("post", "lead")},
                       "rest": {nm: fr.row(nm, "pc_e2_cheap", ci=("95",)) for nm in ("post", "lead")},
                       "path_cheapest": path_rows(f, PATH, "pc_e2_cheap"),
                       "treated_card_stacks_with_rest": int(len({x for x in tcs if n_rest[x]}))}

    # --- 4. sales volume (19d grid)
    say("4. eBay sales volume (PPML) …")
    sold, other, efiles = ebay_weekly()
    rows = []
    for m in B["rows"].meta:
        card, r = m["card"], dt.date.fromisoformat(m["stack"][3:])
        if card in other or card not in sold:
            continue
        m0 = r - dt.timedelta(days=r.weekday())
        hc = min(6, m["post_n"])
        for kk in range(-9 - m["pre_n"], m["post_n"]):
            if m["treat"] and kk >= hc:
                continue
            day = m0 + dt.timedelta(days=7 * kk)
            if day + dt.timedelta(days=6) > P.DATA_END or day not in sold[card]:
                continue
            rows.append((m["stack"], card, kk, sold[card][day], m["treat"]))
    vol = {"ebay_files": [x.name for x in efiles], "cards_other_game_dropped": sorted(other & set(D.donor_seg))}
    if rows:
        st, cd, kk, y, tr = map(np.array, zip(*rows))
        kk, y, tr = kk.astype(int), y.astype(float), tr.astype(float)
        keep = E.separation_keep(y, st, cd, kk)
        lead_v = tr * ((kk >= -9) & (kk <= -1))
        post_v = tr * (kk >= 0)
        pf = E.PoissonFit(y[keep], np.column_stack([lead_v, post_v])[keep], ["lead", "post"], st[keep], cd[keep],
                          kk[keep], cd[keep])
        vol.update({"n": pf.n, "G": pf.G, "iters": pf.iters, "post": pf.row("post"), "lead": pf.row("lead"),
                    "post_score_bootstrap": pf.score_test("post", "pc_e2_volume"),
                    "treated_card_stacks": int(len({(s_, c_) for s_, c_, t_ in zip(st[keep], cd[keep], tr[keep]) if t_}))})
    out["volume"] = vol

    # --- write
    day = S.today()
    PC.OUT.mkdir(parents=True, exist_ok=True)
    (PC.OUT / f"pc_e2_{day}.json").write_text(json.dumps(out, indent=2, default=str) + "\n", encoding="utf-8", newline="\n")

    def line(nm, r):
        ci = r.get("ci95") or r.get("ci95_cr1")
        p = r.get("p_two", "")
        return (f"| {nm} | {r['beta']:+.4f} | {pct(r['beta'])} | {r['se_cr1']:.4f} | "
                f"{p if p == '' else f'{p:.4f}'} | [{ci[0]:+.4f}, {ci[1]:+.4f}] |")

    hdr = ["| Term | b | % | CR1 se | WCR p | 95% interval |", "|---|---|---|---|---|---|"]
    L = [f"# EXPLORATORY E2 — positive-control diagnostics, second set, run {day}", "",
         "Planned after 19e and E1 were seen (DEVIATIONS 2026-12-13, committed before this code). 19e sample, WCR "
         "bootstrap and seed rule unless stated. Exploratory: the 19e verdict (FAILED) stands.", "",
         f"Check: the 6-week rows give b_pc = {out['check_19e_b_pc']:+.4f} (must equal the 19e run).", "",
         "## 1. Late drop", "", "### 1a. Event path (reference: pre-window weeks)", "",
         "| Week k | b | % | WCR p | 95% interval | Treated card-stacks |", "|---|---|---|---|---|---|"]
    L += [f"| {j:+d} | {r['beta']:+.4f} | {pct(r['beta'])} | {r['p_two']:.4f} | [{r['ci95'][0]:+.4f}, {r['ci95'][1]:+.4f}] "
          f"| {n_per_k[j]} |" for j, r in zip(PATH, late_path)]
    L += ["", "### 1b. Release windows", ""] + hdr + [line(nm, r) for nm, r in rel_win.items()]
    L += ["", "## 2. Baseline", "", ""] + hdr + [line("post − lead (19e model)", base_a)]
    L += [line(f"{nm} (with {len(tcs)} card-stack trends)", r) for nm, r in base_b.items()]
    L += ["", "## 3. Cheapest printing", ""] + hdr
    L += [line(f"{nm}, cheapest printing", r) for nm, r in out["cheapest"]["cheapest"].items()]
    L += [line(f"{nm}, other printings", r) for nm, r in out["cheapest"]["rest"].items()]
    L += ["", f"Treated card-stacks with other printings: {out['cheapest']['treated_card_stacks_with_rest']} of {len(tcs)}.",
          "", "Event path, cheapest printing:", "", "| Week k | b | % | WCR p | 95% interval |", "|---|---|---|---|---|"]
    L += [f"| {j:+d} | {r['beta']:+.4f} | {pct(r['beta'])} | {r['p_two']:.4f} | [{r['ci95'][0]:+.4f}, {r['ci95'][1]:+.4f}] |"
          for j, r in zip(PATH, out["cheapest"]["path_cheapest"])]
    L += ["", "## 4. Sales volume (eBay, PPML, model 19d grid)", ""]
    if "post" in vol:
        L += [f"Rows {vol['n']:,}, card clusters {vol['G']}, treated card-stacks {vol['treated_card_stacks']}; cards "
              f"dropped for other-game listings: {vol['cards_other_game_dropped'] or 'none'}.", "",
              "| Term | b (log count) | % | CR1 se | 95% interval (CR1) |", "|---|---|---|---|---|"]
        L += [f"| {nm} | {vol[nm]['beta']:+.4f} | {pct(vol[nm]['beta'])} | {vol[nm]['se_cr1']:.4f} | "
              f"[{vol[nm]['ci95_cr1'][0]:+.4f}, {vol[nm]['ci95_cr1'][1]:+.4f}] |" for nm in ("post", "lead")]
        L += ["", f"Post, wild score bootstrap p (Kline & Santos 2012, Webb, 9,999): {vol['post_score_bootstrap']['p']:.4f}."]
    else:
        L += ["No eBay rows matched (no weekly_sold files, or no overlap)."]
    (PC.OUT / f"pc_e2_{day}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")

    say("")
    say(f"1b release windows: " + "; ".join(f"{nm} {r['beta']:+.3f} [{r['ci95'][0]:+.3f}, {r['ci95'][1]:+.3f}]"
                                           for nm, r in rel_win.items() if nm != "lead"))
    say(f"2a post − lead {base_a['beta']:+.3f} [{base_a['ci95'][0]:+.3f}, {base_a['ci95'][1]:+.3f}]; "
        f"2b post with trends {base_b['post']['beta']:+.3f} [{base_b['post']['ci95'][0]:+.3f}, {base_b['post']['ci95'][1]:+.3f}]")
    c1, c2 = out["cheapest"]["cheapest"]["post"], out["cheapest"]["rest"]["post"]
    say(f"3 post cheapest {c1['beta']:+.3f} [{c1['ci95'][0]:+.3f}, {c1['ci95'][1]:+.3f}]; "
        f"rest {c2['beta']:+.3f} [{c2['ci95'][0]:+.3f}, {c2['ci95'][1]:+.3f}]")
    if "post" in vol:
        say(f"4 volume post {vol['post']['beta']:+.3f} (score-bootstrap p {vol['post_score_bootstrap']['p']:.3f})")
    say(f"Wrote results/phase_e/pc_e2_{day}.md and .json (commit both).")


if __name__ == "__main__":
    main()
