"""Phase E step 2: placebo power check (PREREG 21). Reported before the main results.

  python analysis/placebo_power.py

Needs the MTGTop8 early span (scrapers/mtgtop8.py cards-early, then decks-early): the placebo windows reach back to
2020-11, and model (b) includes Play60.

Short window (H1-H3): fake event dates every 4 weeks (Tuesdays) from 2023-01-03 to the last date whose 17-week
post-window ends before 2024-12-10. At each fake date, the real treated cards of each direction (the cards whose
primary card-stack enters model b) and the clean donors are run through model (b) without moderators: Lead, Post
(k < min(H, H_c); H_add = 17, H_rem = 6), Play60. One fit per fake date and direction.
Whole listing (H6): fake dates every 4 weeks from 2022-01-04 to the last date whose 52-week placebo listed window ends
before 2024-12-10; model (c2) without moderators (Listed, Play60; lead window left out) on the H6 cards.
MDE = 2.8 x the standard deviation (n - 1) of the placebo estimates (80% power, alpha = .05 two-sided; Bloom 1995).

Writes results/phase_e/placebo_power_<date>.md and .json (placebo estimates, SDs, MDEs; no prices).
"""
import datetime as dt
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import confirm as C  # noqa: E402
import stacks as S  # noqa: E402

CUTOFF = dt.date(2024, 12, 10)                  # launch lead window starts here
H = {"add": 17, "rem": 6}                       # item 21


def say(*a):
    print(*a, flush=True)


def fake_dates(first, weeks):
    out, f = [], first
    while f + dt.timedelta(days=7 * weeks - 1) < CUTOFF:
        out.append(f)
        f += dt.timedelta(days=28)
    return out


def treated_cards(D):
    """{direction: [cards]} whose primary card-stack passes 13b and has a printing entering (= enters model b)."""
    out = {"add": [], "rem": []}
    for card, e, ch in C.treated_events(D):
        if e not in C.PRIMARY:
            continue
        w = D.windows(card, e)
        if not w["drop"] and D.card_stack_rows(card, e, w):
            out[C.direction(ch)].append(card)
    return {d: sorted(set(v)) for d, v in out.items()}


def mde(est):
    sd = float(np.std(est, ddof=1)) if len(est) > 1 else float("nan")
    return sd, 2.8 * sd


def main():
    delta = C.read_delta()
    say(f"Phase E step 2 — placebo power check (PREREG 21). Δ = {delta}.")
    D = S.Data(gc=True, play60_early=True, say=say)
    tc = treated_cards(D)
    say(f"Treated cards: additions {len(tc['add'])}, removals {len(tc['rem'])}")
    out = {"rule": "PREREG 21 (prereg-v1); DEVIATIONS 2026-12-13", "run_date": S.today(), "delta": delta,
           "treated_cards": tc, "short": {}, "h6": {}}

    dates = fake_dates(dt.date(2023, 1, 3), 17)
    say(f"Short-window fake dates: {len(dates)} ({dates[0]} … {dates[-1]})")
    for d in ("add", "rem"):
        res = []
        for f in dates:
            R = S.Rows()
            nt = 0
            for card in tc[d]:
                w = D.windows(card, f)
                rows = None if w["drop"] else D.card_stack_rows(card, f, w)
                if rows:
                    R.add("pl", card, D.segment[card], rows, 1, hc=min(H[d], len(w["post"])))
                    nt += 1
            if not nt:
                res.append({"date": str(f), "treated": 0})
                continue
            for card in sorted(D.donor_seg):
                w, _, why = D.clean_donor(card, f)
                rows = None if why else D.card_stack_rows(card, f, w)
                if rows:
                    R.add("pl", card, D.segment[card], rows, 0, hc=0)
            a = R.arrays()
            k, t, hc = a["k"], a["treat"], a["hc"].astype(float)
            keep = (t == 0) | (k < hc)
            lead = t * ((k >= -9) & (k <= -1))
            post = t * ((k >= 0) & (k < hc))
            fit = C.fit(a, keep, [lead, post, a["play60"]], ["lead", "post", "play60"])
            b, se = fit.coef("post")
            res.append({"date": str(f), "treated": nt, "beta": b, "se_cr1": se, "n": fit.n})
            say(f"  {d} {f}: treated {nt}, placebo b = {b:+.4f}")
        est = [r["beta"] for r in res if "beta" in r]
        sd, m = mde(est)
        out["short"][d] = {"H": H[d], "dates": res, "n_estimates": len(est), "mean": float(np.mean(est)) if est else None,
                           "sd": sd, "mde": m, "mde_pct": math.exp(m) - 1 if est else None, "mde_over_delta": m / delta}
        say(f"{d}: {len(est)} placebo estimates, SD {sd:.4f}, MDE = 2.8 × SD = {m:.4f} ({100 * (math.exp(m) - 1):+.1f}%), "
            f"MDE / Δ = {m / delta:.2f}")

    dates6 = fake_dates(dt.date(2022, 1, 4), 52)
    say(f"H6 fake dates: {len(dates6)} ({dates6[0]} … {dates6[-1]})")
    res = []
    for f in dates6:
        log = []
        R = C.build_h6(D, log, fake=f, listed_weeks=52)
        nt = sum(1 for x in log if x["role"] == "treated" and x["fate"] == "in")
        if not nt:
            res.append({"date": str(f), "treated": 0})
            continue
        a = R.arrays()
        listed = ((a["treat"] == 1) & (a["k"] >= 0)).astype(float)
        fit = C.fit(a, np.ones(len(listed), bool), [listed, a["play60"]], ["listed", "play60"])
        b, se = fit.coef("listed")
        res.append({"date": str(f), "treated": nt, "beta": b, "se_cr1": se, "n": fit.n})
        say(f"  H6 {f}: treated {nt}, placebo b = {b:+.4f}")
    est = [r["beta"] for r in res if "beta" in r]
    sd, m = mde(est)
    out["h6"] = {"weeks": 52, "dates": res, "n_estimates": len(est), "mean": float(np.mean(est)) if est else None,
                 "sd": sd, "mde": m, "mde_pct": math.exp(m) - 1 if est else None, "mde_over_delta": m / delta}
    say(f"H6: {len(est)} placebo estimates, SD {sd:.4f}, MDE = {m:.4f} ({100 * (math.exp(m) - 1):+.1f}%), MDE / Δ = {m / delta:.2f}")

    day = S.today()
    C.OUT.mkdir(parents=True, exist_ok=True)
    (C.OUT / f"placebo_power_{day}.json").write_text(json.dumps(out, indent=2, default=str) + "\n", encoding="utf-8",
                                                     newline="\n")
    L = [f"# Placebo power check (PREREG 21) — run {day}", "",
         "Fake event dates in pre-treatment data; the real treated cards and clean donors through model (b) without "
         "moderators (short window) and model (c2) without moderators (H6). MDE = 2.8 × SD of the placebo estimates "
         f"(Bloom 1995). Δ = {delta} log points.", "",
         "| Test | Fake dates with estimates | Mean placebo b | SD | MDE | MDE % | MDE / Δ |", "|---|---|---|---|---|---|---|"]
    for nm, r in (("Additions (H = 17)", out["short"]["add"]), ("Removals (H = 6)", out["short"]["rem"]),
                  ("H6 (52-week listed window)", out["h6"])):
        L.append(f"| {nm} | {r['n_estimates']} | {r['mean']:+.4f} | {r['sd']:.4f} | {r['mde']:.4f} | "
                 f"{100 * r['mde_pct']:+.1f}% | {r['mde_over_delta']:.2f} |")
    L += ["", "Reading: MDE / Δ below 1 means an effect the size of the smallest effect of interest would be detected "
          "with about 80% power; above 1, the test can only detect effects larger than Δ.", "",
          "## Every placebo estimate", "", "| Test | Fake date | Treated card-stacks | b | CR1 se |", "|---|---|---|---|---|"]
    for nm, rs in (("add", out["short"]["add"]["dates"]), ("rem", out["short"]["rem"]["dates"]), ("H6", out["h6"]["dates"])):
        L += [f"| {nm} | {r['date']} | {r['treated']} | " + (f"{r['beta']:+.4f} | {r['se_cr1']:.4f} |" if "beta" in r else "— | — |")
              for r in rs]
    (C.OUT / f"placebo_power_{day}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    say(f"Wrote results/phase_e/placebo_power_{day}.md and .json (commit both). Report before the main results.")


if __name__ == "__main__":
    main()
