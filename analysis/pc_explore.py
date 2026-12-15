"""EXPLORATORY E1 (DEVIATIONS 2026-12-13): positive-control diagnostics, planned after the 19e result was seen.

  python analysis/pc_explore.py

Same sample, model, bootstrap and seed rule as the positive control (analysis/positive_control.py build()):
  1. Split (`pc_explore_split`): Lead and Post separately for group A (every treatment event of the card-stack has
     reveal tier 1-3 and a set other than plst/mb2) and group B (the rest); Post_A, Post_B with 95% intervals, and the
     WCR test of Post_A = Post_B.
  2. Event path (`pc_explore_path`): one treated indicator per week k = -9..5 (reference: pre-window weeks), each with
     its 95% interval.
Neither changes the 19e verdict. Writes results/phase_e/pc_explore_<date>.md and .json (estimates, counts; no prices).
"""
import json
import math
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import estimate as E  # noqa: E402
import positive_control as PC  # noqa: E402
import stacks as S  # noqa: E402

say = PC.say


def pct(x):
    return f"{100 * (math.exp(x) - 1):+.1f}%"


def main():
    say("EXPLORATORY E1 — positive-control diagnostics (DEVIATIONS 2026-12-13). Donors only.")
    D = S.Data(gc=False, say=say)
    B = PC.build(D)
    a = B["rows"].arrays()
    k, treat, hc, grp = a["k"], a["treat"], a["hc"].astype(float), a["pc_group"]
    lead = treat * ((k >= -9) & (k <= -1))
    post = treat * ((k >= 0) & (k < hc))
    n_in = Counter(x["pc_group"] for x in B["log"] if x["fate"] == "in")
    say(f"Treated card-stacks in: group A {n_in['A']}, group B {n_in['B']}; rows {len(a['y']):,}")
    fit_args = (a["stack"], a["unit"], a["cell"], a["w"], a["card"])
    out = {"plan": "DEVIATIONS 2026-12-13, exploratory addition E1", "run_date": S.today(),
           "treated_card_stacks": dict(n_in)}

    # 1. split
    isA, isB = (grp == "A").astype(float), (grp == "B").astype(float)
    X = np.column_stack([lead * isA, post * isA, lead * isB, post * isB, a["play60"]])
    names = ["lead_A", "post_A", "lead_B", "post_B", "play60"]
    say("Split model: fitting and bootstrapping …")
    f = E.Fit(a["y"], X, names, *fit_args)
    lab = "pc_explore_split"
    split = {nm: f.row(nm, lab, ci=("95",)) for nm in ("post_A", "post_B", "lead_A", "lead_B")}
    diff = f.test(None, 0.0, "two", lab, R=np.array([[0, 1, 0, -1, 0]], float))
    out["split"] = {**split, "post_A_minus_post_B": {"beta": float(f.beta[1] - f.beta[3]), "p_two": diff["p"]},
                    "n": f.n, "G": f.G}

    # 2. event path
    ks = list(range(-9, 6))
    cols = [treat * (k == j) * (k < hc) for j in ks]          # treated rows exist only for k < hc
    names = [f"k{j:+d}" for j in ks]
    X = np.column_stack(cols + [a["play60"]])
    say("Event-path model: fitting and bootstrapping 15 intervals …")
    g = E.Fit(a["y"], X, names + ["play60"], *fit_args)
    lab = "pc_explore_path"
    path = [g.row(nm, lab, ci=("95",)) for nm in names]
    out["path"] = path

    day = S.today()
    PC.OUT.mkdir(parents=True, exist_ok=True)
    (PC.OUT / f"pc_explore_{day}.json").write_text(json.dumps(out, indent=2, default=str) + "\n",
                                                   encoding="utf-8", newline="\n")
    L = [f"# EXPLORATORY E1 — positive-control diagnostics, run {day}", "",
         "Planned after the 19e result was seen (DEVIATIONS 2026-12-13, committed before this code). Same sample, model, "
         "WCR bootstrap and seed rule as 19e. Exploratory: does not change the 19e verdict (FAILED).", "",
         f"Treated card-stacks: group A (tier 1–3, not The List / MB2) {n_in['A']}; group B {n_in['B']}.", "",
         "## 1. Split", "", "| Term | b | % | CR1 se | WCR p | 95% interval | Treated clusters |", "|---|---|---|---|---|---|---|"]
    for nm in ("post_A", "post_B", "lead_A", "lead_B"):
        r = split[nm]
        L.append(f"| {nm} | {r['beta']:+.4f} | {pct(r['beta'])} | {r['se_cr1']:.4f} | {r['p_two']:.4f} | "
                 f"[{r['ci95'][0]:+.4f}, {r['ci95'][1]:+.4f}] | {r['clusters_with_term']} |")
    L += ["", f"Post_A − Post_B = {out['split']['post_A_minus_post_B']['beta']:+.4f}, WCR p = {diff['p']:.4f}.", "",
          "## 2. Event path (reference: pre-window weeks)", "", "| Week k | b | % | WCR p | 95% interval |", "|---|---|---|---|---|"]
    for j, r in zip(ks, path):
        L.append(f"| {j:+d} | {r['beta']:+.4f} | {pct(r['beta'])} | {r['p_two']:.4f} | [{r['ci95'][0]:+.4f}, {r['ci95'][1]:+.4f}] |")
    (PC.OUT / f"pc_explore_{day}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")

    say("")
    for nm in ("post_A", "post_B"):
        r = split[nm]
        say(f"{nm}: {r['beta']:+.4f} ({pct(r['beta'])}), 95% [{r['ci95'][0]:+.4f}, {r['ci95'][1]:+.4f}], p {r['p_two']:.4f}")
    say(f"post_A − post_B: p {diff['p']:.4f}")
    say("Event path: " + "  ".join(f"{j:+d}:{r['beta']:+.3f}" for j, r in zip(ks, path)))
    say(f"Wrote results/phase_e/pc_explore_{day}.md and .json (commit both).")


if __name__ == "__main__":
    main()
