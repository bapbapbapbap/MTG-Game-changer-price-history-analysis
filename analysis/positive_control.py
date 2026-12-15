"""Phase E step 1: positive control (PREREG 19e). Runs the full pipeline on donor reprints.

  python analysis/positive_control.py

Stacks: one per reveal date r of a drawn donor's supply event (`primary` definition, phase D step 5 table)
inside the data window. Windows of 13b around r: lead -9..-1, pre-window up to 52 weeks, post 0..5 (the
6-week removal horizon). Treated = the donor(s) reprinted at r; their own supply interval is the treatment
and triggers no drop (13b exemption). Controls = the other drawn donors clean in that stack (13b + 13f).
The treated card-stack must itself be clean apart from the exemption. Model = (b) without moderators:

    y = printing x stack FE + week x stack x segment FE + b_lead Lead + b_pc Post + g Play60 + e

clustered by card, WCR bootstrap (Webb, 9,999). Pass = upper 95% bound of b_pc below 0. A failure does
not stop the study: the main results are then flagged as coming from a pipeline that failed validation.

How 19e is read (DEVIATIONS, clarifications 2026-12-13): "the windows of 13b" are applied as written,
including the post-window cut at the day before the next list event's lead window; reveal dates with no
clean treated card form no stack; "inside the data window" = the stack's weeks lie inside the span where
every model input exists (analysis/stacks.py).

Writes results/phase_e/positive_control_<date>.md and .json (estimates, counts, card names; no prices) and
results/phase_e/positive_control_<date>_stacks.csv (every candidate card-stack and its fate).
Reads only donors: no Game Changer price enters this step.
"""
import json
import math
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import estimate as E  # noqa: E402
import panel as P  # noqa: E402
import stacks as S  # noqa: E402

H_PC = 6                                            # 19e: post 0..5
LABEL = "positive_control"
OUT = P.REPO / "results/phase_e"


def say(*a):
    print(*a, flush=True)


def build(D, h=H_PC):
    """The 19e sample: candidate reveal dates, stacks, every candidate's fate, and the model rows.
    Each treated row carries `hc` (its post horizon) and `pc_group` (A: every treatment event of the
    card-stack has reveal tier 1-3 and a set other than plst/mb2; B: the rest; DEVIATIONS E1). `h`: treated post
    horizon in weeks (19e: 6; E2 uses 13). Every row also carries its card-stack's window lengths (`pre_n`,
    `post_n`) and, for treated rows, the treatment event's release date as an ordinal (`release`; 0 for controls)."""
    drawn = set(D.donor_seg)
    events = defaultdict(lambda: defaultdict(list))     # r -> card -> [(supply interval, sets, tier)]
    for r in P.read_csv(P.REVEAL_EVENTS):
        if r["definition"] == "primary" and r["group"] == "donor" and r["card"] in drawn:
            iv = (P.d(r["supply_start"]), P.d(r["supply_end"]))
            events[P.d(r["reveal_date"])][r["card"]].append((iv, r["sets"], r["reveal_tier"], P.d(r["released_at"])))
    cand = sorted(r for r in events if r <= P.DATA_END)

    R = S.Rows()
    log, stacks = [], []
    for r in cand:
        tag = f"pc:{r.isoformat()}"
        treated = []
        for card, evs in sorted(events[r].items()):
            exempt = [iv for iv, *_ in evs]
            sets = "+".join(sorted({s for _, s, _, _ in evs}))
            group = "A" if all(t in ("1", "2", "3") and not ({"plst", "mb2"} & set(s.split("+")))
                               for _, s, t, _ in evs) else "B"
            release = min(rel for *_, rel in evs).toordinal()
            w, pp, why = D.clean_donor(card, r, exempt=exempt)
            rows = None
            if not why:
                rows = D.card_stack_rows(card, r, w, keep_post=h)
                if rows is None:
                    why = "no_printing_enters"
            log.append({"stack": tag, "card": card, "role": "treated", "sets": sets, "pc_group": group,
                        "tiers": "+".join(sorted({t for _, _, t, _ in evs})), "fate": why or "in",
                        "pre_weeks": len(w["pre"]), "post_weeks": len(w["post"]),
                        "n_printings": rows["n_printings"] if rows else 0})
            if not why:
                treated.append((card, w, rows, group, release))
        if not treated:
            continue
        tcards = {c for c, *_ in treated}
        controls, why_c = [], Counter()
        for card in sorted(drawn - tcards):
            w, pp, why = D.clean_donor(card, r)
            rows = None
            if not why:
                rows = D.card_stack_rows(card, r, w)
                if rows is None:
                    why = "no_printing_enters"
            why_c[why or "clean"] += 1
            if not why:
                controls.append((card, w, rows))
        for card, w, rows, group, release in treated:
            hc = min(h, len(w["post"]))
            R.add(tag, card, D.segment[card], rows, 1, hc=hc, pc_group=group, pre_n=len(w["pre"]),
                  post_n=len(w["post"]), release=release)
        for card, w, rows in controls:
            R.add(tag, card, D.segment[card], rows, 0, hc=0, pc_group="", pre_n=len(w["pre"]),
                  post_n=len(w["post"]), release=0)
        seg_ctrl = Counter(D.segment[c] for c, _, _ in controls)
        stacks.append({"stack": tag, "r": r.isoformat(), "next_list_event": str(P.next_event(r)),
                       "treated": sorted(tcards), "treated_segments": sorted({D.segment[c] for c in tcards}),
                       "controls_RL": seg_ctrl["RL"], "controls_nonRL": seg_ctrl["nonRL"],
                       "control_reasons": dict(why_c)})

    return {"cand": cand, "stacks": stacks, "log": log, "rows": R}


def main():
    say("Phase E step 1 — positive control (PREREG 19e). Donors only.")
    D = S.Data(gc=False, say=say)
    B = build(D)
    cand, stacks, log = B["cand"], B["stacks"], B["log"]
    say(f"Drawn donors: {len(D.donor_seg)}; reveal dates of their supply events on or before {P.DATA_END}: {len(cand)}")
    fates = Counter(x["fate"] for x in log)
    say(f"Treated card-stacks: {fates.get('in', 0)} in, by fate {dict(fates)}; stacks formed: {len(stacks)}")
    if not stacks:
        sys.exit("No positive-control stack formed. Nothing to estimate; report this (19e).")

    a = B["rows"].arrays()
    k, treat = a["k"], a["treat"]
    hc = a["hc"].astype(float)
    lead = treat * ((k >= -9) & (k <= -1))
    post = treat * ((k >= 0) & (k < hc))
    X = np.column_stack([lead, post, a["play60"]])
    names = ["lead", "post", "play60"]
    say(f"Rows {len(a['y']):,}; clusters (cards) {len(set(a['card']))}; fitting …")
    f = E.Fit(a["y"], X, names, a["stack"], a["unit"], a["cell"], a["w"], a["card"])
    say(f"Fit: n {f.n:,} (dropped for missing Play60/price: {f.n_dropped_missing:,}), G {f.G}, stacks {f.n_stacks}. "
        "WCR bootstrap, 9,999 Webb draws; intervals by test inversion …")
    res = {nm: f.row(nm, LABEL, ci=("95",)) for nm in ("post", "lead")}
    b, (lo, hi) = res["post"]["beta"], res["post"]["ci95"]
    passed = hi < 0
    ctrl_n = [s["controls_RL"] + s["controls_nonRL"] for s in stacks]

    OUT.mkdir(parents=True, exist_ok=True)
    day = S.today()
    S.write_csv(OUT / f"positive_control_{day}_stacks.csv", log,
                ["stack", "card", "role", "sets", "tiers", "pc_group", "fate", "pre_weeks", "post_weeks", "n_printings"])
    summary = {
        "rule": "PREREG 19e (prereg-v1); readings in DEVIATIONS 2026-12-13", "run_date": day,
        "series_files": [str(x.relative_to(P.REPO).as_posix()) for x in D.series],
        "play60_files": [x.name for x in D.play60.files],
        "n_candidate_reveal_dates": len(cand), "n_stacks": len(stacks), "treated_card_stack_fates": dict(fates),
        "n_rows": f.n, "n_clusters": f.G, "controls_per_stack": {"min": min(ctrl_n), "median": statistics.median(ctrl_n),
                                                                  "max": max(ctrl_n)},
        "beta_pc": b, "beta_pc_pct": math.exp(b) - 1, "se_cr1": res["post"]["se_cr1"],
        "p_wcr_two_sided": res["post"]["p_two"], "ci95": [lo, hi], "ci95_pct": [math.exp(lo) - 1, math.exp(hi) - 1],
        "passed": passed, "lead": res["lead"], "play60_coef": f.coef("play60"),
        "mota_2026_draft": {"announcement_CAP_0_2_days": -0.147, "pre_announcement_drift": -0.083,
                            "through_release_plus_30": -0.402},
        "stacks": stacks,
    }
    (OUT / f"positive_control_{day}.json").write_text(json.dumps(summary, indent=2, default=str) + "\n",
                                                      encoding="utf-8", newline="\n")
    pct = lambda x: f"{100 * (math.exp(x) - 1):+.1f}%"  # noqa: E731
    L = [f"# Positive control (PREREG 19e) — run {day}", "",
         "Script `analysis/positive_control.py`. Donor reprints as the treatment, model (b) without moderators, "
         "WCR bootstrap (Webb, 9,999 draws), clustered by card. Donors only; no Game Changer price is read.", "",
         "## Result", "",
         f"- **b_pc = {b:+.4f} log points ({pct(b)})**, CR1 se {res['post']['se_cr1']:.4f}, "
         f"WCR p (two-sided) = {res['post']['p_two']:.4f}",
         f"- 95% interval (WCR test inversion): [{lo:+.4f}, {hi:+.4f}] = [{pct(lo)}, {pct(hi)}]",
         f"- **Validation: {'PASSED' if passed else 'FAILED'}** (rule: upper 95% bound below 0)",
         f"- Lead (weeks −9…−1, diagnostic): {res['lead']['beta']:+.4f} ({pct(res['lead']['beta'])}), "
         f"95% [{res['lead']['ci95'][0]:+.4f}, {res['lead']['ci95'][1]:+.4f}], p {res['lead']['p_two']:.4f}",
         f"- Play60 coefficient: {f.coef('play60')[0]:+.4f} (se {f.coef('play60')[1]:.4f})", "",
         "Next to Mota (2026, working draft; TCGplayer, 2003–2023, MacKinlay event study): announcement CAP [0, +2] "
         "days ≈ −14.7%, pre-announcement drift ≈ −8.3%, through release + 30 ≈ −40.2%. b_pc here is the average "
         "over weeks 0–5 after the reveal, relative to clean donors, on Goldfish prices of existing printings; the "
         "windows differ, so this is a narrow check of sign and rough size, not a replication (design §Validation).", "",
         "## Sample", "",
         f"- Reveal dates of drawn donors' supply events up to {P.DATA_END}: {len(cand)}; stacks formed: {len(stacks)}",
         f"- Treated card-stacks by fate: {dict(fates)} (every candidate in `positive_control_{day}_stacks.csv`)",
         f"- Rows {f.n:,} (missing Play60 or price dropped: {f.n_dropped_missing:,}); clusters (cards) {f.G}",
         f"- Clean controls per stack: min {min(ctrl_n)}, median {statistics.median(ctrl_n)}, max {max(ctrl_n)}", "",
         "| Stack (reveal r) | Next list event | Treated | Controls RL | Controls nonRL |", "|---|---|---|---|---|"]
    L += [f"| {s['r']} | {s['next_list_event']} | {', '.join(s['treated'])} | {s['controls_RL']} | {s['controls_nonRL']} |"
          for s in stacks]
    (OUT / f"positive_control_{day}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")

    say("")
    say(f"b_pc = {b:+.4f} ({pct(b)}), 95% [{lo:+.4f}, {hi:+.4f}], WCR p {res['post']['p_two']:.4f}  ->  "
        f"{'PASSED' if passed else 'FAILED'} (upper bound below 0)")
    say(f"Lead (diagnostic) = {res['lead']['beta']:+.4f}, p {res['lead']['p_two']:.4f}")
    say(f"Wrote results/phase_e/positive_control_{day}.md, .json and _stacks.csv (commit all three).")


if __name__ == "__main__":
    main()
