"""E10 (exploratory, post hoc; plan in prereg/DEVIATIONS.md, 2026-12-26): the 19e pipeline on the September 2024
Commander bans. Does the pipeline register a demand shock everyone saw?

  python analysis/e10_bans.py

One stack at r = 2024-09-23 (Commander Rules Committee: Mana Crypt, Jeweled Lotus, Dockside Extortionist and Nadu,
Winged Wisdom banned, effective the same day). Treated = the banned cards whose card-stack passes 13b and 13f, as 19e's
treated cards did, with no supply exemption (a ban is not a supply event). Controls = drawn donors clean in that stack.
Model = 19e's: (b) without moderators, b_ban on Post x Treat (post 0..5), Lead diagnostic, Play60; CR1 by card, WCR
bootstrap (Webb, 9,999), test-inversion 95% interval. Rule (as 19e): registered if the upper 95% bound is below 0.

Sensitivities fixed in the plan: (i) every post week available to the cut; (ii) leave each entering treated card out in
turn; (iii) a treated card that 13b drops for a supply event kept, its supply intervals exempted as in 19e.

Needs the laptop data: donors' Goldfish series, the ban_benchmark Goldfish series and Scryfall map, the ban_benchmark
reveal events, and MTGTop8 rerun with the four names appended. Writes results/phase_e/e10_bans_<date>.md, .json and
_stacks.csv (estimates, counts, card names; no prices). No Game Changer price is read.
"""
import datetime as dt
import json
import math
import statistics
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import estimate as E  # noqa: E402
import panel as P  # noqa: E402
import stacks as S  # noqa: E402

TAG = "ban_benchmark"
R_BAN = dt.date(2024, 9, 23)
BANNED = ["Mana Crypt", "Jeweled Lotus", "Dockside Extortionist", "Nadu, Winged Wisdom"]
H = 6                                                  # 19e: post 0..5
LABEL = "e10_bans"
OUT = P.REPO / "results/phase_e"
SUPPLY_FILE = P.REPO / "prereg/coverage/reveal_events_ban_benchmark_2026-12-26.csv"


def say(*a):
    print(*a, flush=True)


def touches_supply(why):
    return why in ("supply_overlaps_event_or_lead",)


def build(D, h=H, keep=None, exempt_supply=()):
    """Rows for the ban stack. `keep`: treated cards allowed (None = all); `exempt_supply`: treated cards whose
    supply intervals are exempted (sensitivity iii). h = None means every post week available to the cut."""
    tag = f"ban:{R_BAN.isoformat()}"
    R = S.Rows()
    log, treated = [], []
    for card in BANNED:
        if keep is not None and card not in keep:
            continue
        if card not in D.by_card:
            log.append({"stack": tag, "card": card, "role": "treated", "fate": "no_goldfish_series",
                        "pre_weeks": 0, "post_weeks": 0, "n_printings": 0})
            continue
        ex = list(D.supply.get(card, [])) if card in exempt_supply else []
        w, pp, why = D.clean_donor(card, R_BAN, exempt=ex)
        rows = None
        if not why:
            rows = D.card_stack_rows(card, R_BAN, w, keep_post=h if h else len(w["post"]))
            if rows is None:
                why = "no_printing_enters"
        log.append({"stack": tag, "card": card, "role": "treated", "fate": why or "in",
                    "pre_weeks": len(w["pre"]), "post_weeks": len(w["post"]),
                    "n_printings": rows["n_printings"] if rows else 0})
        if not why:
            treated.append((card, w, rows))
    tcards = {c for c, *_ in treated}
    controls, why_c = [], Counter()
    for card in sorted(set(D.donor_seg) - tcards):
        w, pp, why = D.clean_donor(card, R_BAN)
        rows = None
        if not why:
            rows = D.card_stack_rows(card, R_BAN, w)
            if rows is None:
                why = "no_printing_enters"
        why_c[why or "clean"] += 1
        if not why:
            controls.append((card, w, rows))
    for card, w, rows in treated:
        hc = min(h, len(w["post"])) if h else len(w["post"])
        R.add(tag, card, D.segment[card], rows, 1, hc=hc, pre_n=len(w["pre"]), post_n=len(w["post"]))
    for card, w, rows in controls:
        R.add(tag, card, D.segment[card], rows, 0, hc=0, pre_n=len(w["pre"]), post_n=len(w["post"]))
    seg = Counter(D.segment[c] for c, _, _ in controls)
    stack = {"stack": tag, "r": R_BAN.isoformat(), "next_list_event": str(P.next_event(R_BAN)),
             "treated": sorted(tcards), "controls_RL": seg["RL"], "controls_nonRL": seg["nonRL"],
             "control_reasons": dict(why_c),
             "post_weeks_treated": {c: len(w["post"]) for c, w, _ in treated}}
    return {"log": log, "stack": stack, "rows": R, "treated": sorted(tcards)}


def fit(B, label):
    a = B["rows"].arrays()
    k, treat = a["k"], a["treat"]
    hc = a["hc"].astype(float)
    lead = treat * ((k >= -9) & (k <= -1))
    post = treat * ((k >= 0) & (k < hc))
    X = np.column_stack([lead, post, a["play60"]])
    f = E.Fit(a["y"], X, ["lead", "post", "play60"], a["stack"], a["unit"], a["cell"], a["w"], a["card"])
    res = {nm: f.row(nm, label, ci=("95",)) for nm in ("post", "lead")}
    b, (lo, hi) = res["post"]["beta"], res["post"]["ci95"]
    return {"label": label, "treated": B["treated"], "n_rows": f.n, "n_dropped_missing": f.n_dropped_missing,
            "n_clusters": f.G, "beta": b, "beta_pct": math.exp(b) - 1, "se_cr1": res["post"]["se_cr1"],
            "p_wcr_two_sided": res["post"]["p_two"], "ci95": [lo, hi],
            "ci95_pct": [math.exp(lo) - 1, math.exp(hi) - 1], "registered": hi < 0, "lead": res["lead"],
            "play60_coef": f.coef("play60")}


def main():
    say("E10 (exploratory) — the 19e pipeline on the 2024-09-23 Commander bans. No Game Changer price is read.")
    if not SUPPLY_FILE.exists():
        sys.exit(f"Need {SUPPLY_FILE.relative_to(P.REPO)} (scrapers/reveal_dates.py with the four-card frame).")
    D = S.Data(gc=False, say=say, extra_tags=(TAG,))
    ban_sup = P.load_supply("primary", path=SUPPLY_FILE)
    for c in BANNED:
        D.supply[c] = list(ban_sup.get(c, []))
        say(f"  {c}: {len(D.by_card.get(c, []))} panel printings; primary supply intervals {D.supply[c]}")

    runs = {}
    B = build(D)
    say(f"Treated fates: {[(x['card'], x['fate']) for x in B['log']]}")
    if not B["treated"]:
        main_res = None
        say("No banned card enters under 13b. Main estimate: none (reported as such).")
    else:
        say(f"Main fit: treated {B['treated']}; controls {B['stack']['controls_RL'] + B['stack']['controls_nonRL']} …")
        main_res = runs["main"] = fit(B, LABEL)
    stack_main, log_main = B["stack"], B["log"]

    if B["treated"]:
        say("Sensitivity (i): every post week to the cut …")
        runs["all_post_weeks"] = fit(build(D, h=None), LABEL + "_allpost")
        if len(B["treated"]) > 1:
            for c in B["treated"]:
                say(f"Sensitivity (ii): leaving out {c} …")
                runs[f"leave_out:{c}"] = fit(build(D, keep=set(B["treated"]) - {c}), LABEL + "_loo")
    dropped_supply = [x["card"] for x in log_main if touches_supply(x["fate"])]
    if dropped_supply:
        say(f"Sensitivity (iii): keeping {dropped_supply} with supply exempted …")
        B3 = build(D, exempt_supply=set(dropped_supply))
        log3 = B3["log"]
        if B3["treated"]:
            runs["supply_exempt"] = fit(B3, LABEL + "_exempt")
            runs["supply_exempt"]["fates"] = [(x["card"], x["fate"]) for x in log3]

    OUT.mkdir(parents=True, exist_ok=True)
    day = S.today()
    S.write_csv(OUT / f"e10_bans_{day}_stacks.csv", log_main,
                ["stack", "card", "role", "fate", "pre_weeks", "post_weeks", "n_printings"])
    summary = {"plan": "prereg/DEVIATIONS.md, Exploratory addition E10 (2026-12-26)", "run_date": day,
               "event": {"r": R_BAN.isoformat(), "cards": BANNED},
               "series_files": [str(x.relative_to(P.REPO).as_posix()) for x in D.series],
               "supply_file": SUPPLY_FILE.relative_to(P.REPO).as_posix(),
               "play60_files": [x.name for x in D.play60.files], "play60_n_added": D.play60.n_added,
               "treated_fates": {x["card"]: x["fate"] for x in log_main}, "stack": stack_main,
               "delta_log": 0.2263, "runs": runs}
    (OUT / f"e10_bans_{day}.json").write_text(json.dumps(summary, indent=2, default=str) + "\n",
                                              encoding="utf-8", newline="\n")
    pct = lambda x: f"{100 * (math.exp(x) - 1):+.1f}%"  # noqa: E731
    L = [f"# E10 — the pipeline on the September 2024 Commander bans (exploratory, post hoc) — run {day}", "",
         "Script `analysis/e10_bans.py`; plan in `prereg/DEVIATIONS.md` (E10, 2026-12-26). 19e's model on one stack at "
         "r = 2024-09-23, the banned cards as treated, drawn donors clean in that stack as controls. "
         "Rule (as 19e): registered if the upper 95% bound is below 0.", "",
         "## Treated cards", ""]
    L += [f"- {x['card']}: {x['fate']} (pre-window {x['pre_weeks']} weeks, post {x['post_weeks']}, "
          f"printings {x['n_printings']})" for x in log_main]
    L += ["", f"Controls: {stack_main['controls_RL']} RL, {stack_main['controls_nonRL']} nonRL "
          f"(reasons {stack_main['control_reasons']}).", "", "## Results", "",
          "| Run | Treated | b (log) | % | 95% interval | WCR p | Lead | Registered |", "|---|---|---|---|---|---|---|---|"]
    for name, r in runs.items():
        L.append(f"| {name} | {', '.join(r['treated'])} | {r['beta']:+.4f} | {pct(r['beta'])} | "
                 f"[{pct(r['ci95'][0])}, {pct(r['ci95'][1])}] | {r['p_wcr_two_sided']:.4f} | "
                 f"{pct(r['lead']['beta'])} (p {r['lead']['p_two']:.3f}) | {'yes' if r['registered'] else 'no'} |")
    if main_res:
        L += ["", f"Main: **{'REGISTERED' if main_res['registered'] else 'NOT REGISTERED'}**. "
              f"|b| = {abs(main_res['beta']):.4f} log points against Δ = 0.2263."]
    else:
        L += ["", "Main: no banned card entered under 13b; no estimate."]
    (OUT / f"e10_bans_{day}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    say("\n".join(L[-(len(runs) + 4):]))
    say(f"Wrote results/phase_e/e10_bans_{day}.md, .json and _stacks.csv (commit all three).")


if __name__ == "__main__":
    main()
