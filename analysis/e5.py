"""Exploratory addition E5 (DEVIATIONS 2026-12-15, plan committed before this code): the removal path and H6's two
newly listed donors.

  python analysis/e5.py

Exploratory: every confirmatory result had been seen; no verdict or rule changes; reported whatever it shows.

  1. Leave one removal card out: Post_rem and Lead_rem in model (b) without moderators; the lead step b(-7) - b(-8) in
     model (a); entering printings observed in weeks -8 and -7 per card. Estimates only.
  2. Late removal window (weeks 8-51) with post-windows not cut at the next list event: Lead, Early (0-7), Late, Play60.
     Against (a) the same cards at fake dates before the launch, (b) each nonRL donor alone as the treated card.
  3. H6 (model c2) as frozen; with Tainted Pact and Gemstone Caverns cut before their own lead window; with both dropped.

Uses the data already on the laptop (no downloads). Part 2a needs the MTGTop8 early span, as item 21 did.
Writes results/phase_e/e5_<date>.md and .json (estimates and counts; no prices). All results carry the 19e flag.
"""
import copy
import datetime as dt
import json
import sys
import warnings
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import confirm as C  # noqa: E402
import estimate as E  # noqa: E402
import panel as P  # noqa: E402
import placebo_power as PP  # noqa: E402
import robustness as RB  # noqa: E402
import stacks as S  # noqa: E402
from play60 import Play60  # noqa: E402

LAUNCH, APR, OCT, FEB = P.EVENTS
LATE_FROM, LATE_TO = 8, 52                      # Early = weeks 0-7, Late = weeks 8-51
H_REM = C.FROZEN_H["rem"]
NEW_DONORS = ("Tainted Pact", "Gemstone Caverns")
DEC = dt.date(2026, 12, 14)
PERM_REPS = 9999
J_MIN = 39


def say(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------------------------------- part 1
def removal_fits(a, drop=None):
    """Post_rem, Lead_rem (model b without moderators) and b(-7) - b(-8) (model a), without removal card `drop`."""
    card, d_, t, k = a["card"].astype(str), a["dir"].astype(str), a["treat"], a["k"]
    hc = a["hc"].astype(float)
    out_row = (t == 1) & (d_ == "rem") & (card == drop) if drop else np.zeros(len(t), bool)
    H = np.where(d_ == "add", C.FROZEN_H["add"], H_REM)
    keep = ~out_row & ((t == 0) | (k < np.minimum(H, hc)))
    cols, names = [], []
    for d in ("add", "rem"):
        isd = (t == 1) & (d_ == d)
        cols += [isd & (k >= -9) & (k <= -1), isd & (k >= 0)]
        names += [f"lead_{d}", f"post_{d}"]
    f = C.fit(a, keep, [c.astype(float) for c in cols] + [a["play60"]], names + ["play60"])
    cols, names = [], []
    for d in ("add", "rem"):
        isd = (t == 1) & (d_ == d) & ~out_row
        for j in sorted(set(k[isd & (k >= -9)])):
            cols.append((isd & (k == j)).astype(float))
            names.append(f"{d}_k{j:+d}")
    g = C.fit(a, ~out_row, cols + [a["play60"]], names + ["play60"])
    R = g.R_of(["rem_k-7"]) - g.R_of(["rem_k-8"])
    return {"post_rem": f.coef("post_rem"), "lead_rem": f.coef("lead_rem"),
            "step_-8_to_-7": (float((R @ g.beta)[0]), float(np.sqrt((R @ g.V @ R.T)[0, 0])))}


def part1(D, log):
    a = C.build_primary(D, log).arrays()
    rem = (a["treat"] == 1) & (a["dir"].astype(str) == "rem")
    card = a["card"].astype(str)
    cards = sorted(set(card[rem]))
    out = {"all": removal_fits(a), "without": {}, "printings_observed": {}}
    for c in cards:
        out["without"][c] = removal_fits(a, c)
        m = rem & (card == c)
        u8, u7 = set(a["unit"][m & (a["k"] == -8)]), set(a["unit"][m & (a["k"] == -7)])
        out["printings_observed"][c] = {"entering": len(set(a["unit"][m])), "week_-8": len(u8), "week_-7": len(u7),
                                        "both": len(u8 & u7)}
        say(f"  without {c}: post_rem {out['without'][c]['post_rem'][0]:+.4f}, "
            f"step {out['without'][c]['step_-8_to_-7'][0]:+.4f}")
    return out, cards


# ---------------------------------------------------------------------------------------- part 2
def window_rows(D, cards, e, log=None):
    """The cards' rows at date e (treated) plus the clean donors there; D.next_list decides the post cut."""
    R = S.Rows()
    for role, cs in ((1, cards), (0, sorted(D.donor_seg))):
        for card in cs:
            if role:
                w = D.windows(card, e)
                why = w["drop"]
            else:
                w, _, why = D.clean_donor(card, e)
            rows = None if why else D.card_stack_rows(card, e, w)
            if log is not None and role:
                log.append({"unit": f"e5:{e}", "card": card, "role": "treated", "fate": why or ("in" if rows else "no_printing_enters"),
                            "post_weeks": len(w["post"])})
            if rows:
                R.add("s", card, D.segment[card], rows, role)
    return R.arrays()


def late_cols(flag, k):
    return [(flag & (k >= -9) & (k <= -1)).astype(float), (flag & (k >= 0) & (k < LATE_FROM)).astype(float),
            (flag & (k >= LATE_FROM)).astype(float)]


def late_fit(a, flag, base):
    """Lead, Early, Late, Play60 for the rows flagged as treated against `base` rows. None if not estimable."""
    k = a["k"]
    keep = (flag | base) & (k < LATE_TO)
    if not (flag & keep & (k >= LATE_FROM)).any() or not (flag & (k < -9)).any():
        return None
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return C.fit(a, keep, late_cols(flag, k) + [a["play60"]], ["lead", "early", "late", "play60"])
    except np.linalg.LinAlgError:
        return None


def late_vals(f):
    if f is None:
        return None
    return {"late": f.coef("late")[0], "late_minus_lead": f.coef("late")[0] - f.coef("lead")[0]}


def part2(D, cards, log):
    V = RB.variant_data(D, {"no_next": True})
    a = window_rows(V, cards, OCT, log)
    t, card = a["treat"] == 1, a["card"].astype(str)
    f = late_fit(a, t, ~t)
    R = f.R_of(["late"]) - f.R_of(["lead"])
    out = {"real": {"late": f.row("late", "e5_late", ci=("95",)), "early": f.row("early", "e5_early", ci=("95",)),
                    "lead": f.row("lead", "e5_lead", ci=("95",)), "late_minus_lead": f.combo(R, "e5_late_lead"),
                    "n": f.n, "G": f.G, "treated_late": sorted(set(card[t & (a["k"] >= LATE_FROM)]))}}
    say(f"  real: late {out['real']['late']['beta']:+.4f}, late - lead {out['real']['late_minus_lead']['beta']:+.4f}")

    say("  2a. fake dates …")
    W = copy.copy(D)
    W.play60 = Play60(early=True)
    res = []
    for e in PP.fake_dates(dt.date(2023, 1, 3), LATE_TO):
        b = window_rows(W, cards, e)
        tb = b["treat"] == 1
        fb = late_fit(b, tb, ~tb) if tb.any() else None
        n = len(set(b["card"][tb & (b["k"] >= LATE_FROM) & (b["k"] < LATE_TO)].astype(str)))
        r = {"date": str(e), "treated": len(set(b["card"][tb].astype(str))), "treated_late": n, **(late_vals(fb) or {})}
        res.append(r)
        say(f"    {e}: treated {r['treated']} ({n} in the late window)" + (f", late {r['late']:+.4f}" if "late" in r else ", no estimate"))
    out["fake_dates"] = {"dates": res}
    for q in ("late", "late_minus_lead"):
        x = np.array([r[q] for r in res if q in r])
        out["fake_dates"][q] = {"n": len(x), "mean": float(x.mean()) if len(x) else None,
                                "sd": float(x.std(ddof=1)) if len(x) > 1 else None,
                                "share_at_or_below_real": float(np.mean(x <= out["real"][q]["beta"])) if len(x) else None}

    say("  2b. donor permutation …")
    donors = sorted({c for c in set(card[~t]) if D.segment[c] == "nonRL"})
    real = {c: late_vals(late_fit(a, t & (card == c), ~t)) for c in cards}
    don = {c: late_vals(late_fit(a, ~t & (card == c), ~t & (card != c))) for c in donors}
    rng = np.random.default_rng(E.seed_for("e5_permutation"))
    out["permutation"] = {"cards_without_estimate": [c for c, v in real.items() if v is None]}
    for q in ("late", "late_minus_lead"):
        rv = np.array([v[q] for v in real.values() if v])
        dv = np.array([v[q] for v in don.values() if v])
        r = {"n_treated": len(rv), "J": len(dv)}
        if len(rv) and len(dv) >= max(J_MIN, len(rv)):
            sims = np.array([dv[rng.choice(len(dv), len(rv), replace=False)].mean() for _ in range(PERM_REPS)])
            r.update({"real_mean": float(rv.mean()), "donor_mean": float(dv.mean()), "donor_sd": float(dv.std(ddof=1)),
                      "p_perm_two": float(np.mean(np.abs(sims) >= abs(rv.mean())))})
            say(f"    {q}: real mean {r['real_mean']:+.4f}, donor mean {r['donor_mean']:+.4f}, p {r['p_perm_two']:.4f}")
        else:
            r["note"] = f"not run: needs >= {J_MIN} donor estimates and >= 1 treated card"
        out["permutation"][q] = r
    return out


# ---------------------------------------------------------------------------------------- part 3
def h6_fit(a, keep, delta, label):
    listed = (a["treat"] == 1) & (a["k"] >= 0)
    mc, mn, _ = C.moderator_columns(a, listed, "listed", keep)
    f = C.fit(a, keep, [listed.astype(float)] + mc + [a["play60"]], ["treat_x_listed"] + mn + ["play60"])
    return {**RB.finish_row(f, "treat_x_listed", label, delta, "less"), "n": f.n, "G": f.G}


def part3(D, delta, log):
    a = C.build_h6(D, log).arrays()
    card, stack, k = a["card"].astype(str), a["stack"].astype(str), a["k"]
    new = np.isin(card, NEW_DONORS) & (a["treat"] == 0)
    last = DEC - dt.timedelta(days=P.LEAD_DAYS + 1)                     # 2026-10-11
    cut = np.zeros(len(k), bool)
    for e in C.H6_COHORTS:
        m = new & (stack == f"h6:{P.STACK_TAG[e]}")
        cut |= m & np.array([P.week_days(e, int(x))[1] > last for x in k])
    out = {"rows_new_donors": int(new.sum()), "rows_cut": int(cut.sum()), "cut_after": str(last)}
    for nm, keep in (("frozen", np.ones(len(k), bool)), ("cut", ~cut), ("dropped", ~new)):
        out[nm] = h6_fit(a, keep, delta, "e5_h6")
        say(f"  H6 {nm}: {out[nm]['beta']:+.4f}, p {out[nm]['p_two']:.4f}")
    cf = sorted(C.OUT.glob("confirmatory_*.json"))
    if cf:
        ref = json.loads(cf[-1].read_text(encoding="utf-8"))["model_c2"]["terms"]["treat_x_listed"]["beta"]
        out["reproduces_confirmatory"] = {"file": cf[-1].name, "difference": out["frozen"]["beta"] - ref,
                                          "ok": abs(out["frozen"]["beta"] - ref) < 1e-8}
        say(f"  reproduces {cf[-1].name}: {out['reproduces_confirmatory']['ok']}")
    return out


# ---------------------------------------------------------------------------------------- report
def report(o):
    p = C.pct
    L = [f"# Exploratory E5 — removal path and H6 donor checks (run {o['run_date']})", "",
         "Exploratory (DEVIATIONS E5, 2026-12-15; plan committed before code, every phase E result already seen). No "
         "confirmatory test or verdict changes. All results carry the 19e flag.", "",
         "## 1. Leave one removal card out", "",
         "Model (b) without moderators; step = model (a), week −7 minus week −8. CR1 se in parentheses.", "",
         "| Sample | Post_rem | % | Lead_rem | Step −8 → −7 | Printings entering / wk −8 / wk −7 / both |", "|---|---|---|---|---|---|"]

    def cell(x):
        return f"{x[0]:+.4f} ({x[1]:.4f})"
    q = o["part1"]
    for nm, r in [("All removal cards", q["all"])] + [(f"without {c}", r) for c, r in q["without"].items()]:
        n = q["printings_observed"].get(nm.replace("without ", ""))
        L.append(f"| {nm} | {cell(r['post_rem'])} | {p(r['post_rem'][0])} | {cell(r['lead_rem'])} | "
                 f"{cell(r['step_-8_to_-7'])} | " + (f"{n['entering']} / {n['week_-8']} / {n['week_-7']} / {n['both']} |" if n else "— |"))
    q = o["part2"]
    L += ["", f"## 2. Long removal window (weeks {LATE_FROM}–{LATE_TO - 1}; post-windows not cut at the next list event)", "",
          f"Treated cards with a late week: {len(q['real']['treated_late'])}.", "",
          "| Term | b | % | CR1 se | WCR p | 95% |", "|---|---|---|---|---|---|"]
    for nm in ("lead", "early", "late", "late_minus_lead"):
        r = q["real"][nm]
        L.append(f"| {nm.replace('_minus_', ' − ')} | {r['beta']:+.4f} | {p(r['beta'])} | {r['se_cr1']:.4f} | {r['p_two']:.4f} | "
                 f"[{r['ci95'][0]:+.4f}, {r['ci95'][1]:+.4f}] |")
    L += ["", "### 2a. Same cards at fake dates before the launch", "",
          "| Estimate | Real | Fake-date mean | SD | n | Share at or below the real one |", "|---|---|---|---|---|---|"]
    for nm in ("late", "late_minus_lead"):
        r = q["fake_dates"][nm]
        L.append(f"| {nm.replace('_minus_', ' − ')} | {q['real'][nm]['beta']:+.4f} | " +
                 (f"{r['mean']:+.4f} | " if r["n"] else "— | ") + (f"{r['sd']:.4f} | " if r["sd"] is not None else "— | ") +
                 f"{r['n']} | " + (f"{r['share_at_or_below_real']:.3f} |" if r["n"] else "— |"))
    L += ["", "| Fake date | Treated cards | with a late week | Late | Late − Lead |", "|---|---|---|---|---|"]
    for r in q["fake_dates"]["dates"]:
        L.append(f"| {r['date']} | {r['treated']} | {r['treated_late']} | " +
                 (f"{r['late']:+.4f} | {r['late_minus_lead']:+.4f} |" if "late" in r else "— | — |"))
    L += ["", "### 2b. Donor permutation (nonRL)", "",
          "| Estimate | Treated | J | Real mean | Donor mean | Donor SD | Permutation p |", "|---|---|---|---|---|---|---|"]
    for nm in ("late", "late_minus_lead"):
        r = q["permutation"][nm]
        L.append(f"| {nm.replace('_minus_', ' − ')} | {r['n_treated']} | {r['J']} | " +
                 (f"{r['real_mean']:+.4f} | {r['donor_mean']:+.4f} | {r['donor_sd']:.4f} | {r['p_perm_two']:.4f} |"
                  if "p_perm_two" in r else f"— | — | — | {r['note']} |"))
    q = o["part3"]
    L += ["", "## 3. H6 and the two donors listed on 2026-12-14", "",
          f"Donors: {', '.join(NEW_DONORS)}. Rows {q['rows_new_donors']:,}, of which {q['rows_cut']:,} after {q['cut_after']}.", "",
          "| Run | Treat × Listed | % | WCR p | 90% | p(< Δ) |", "|---|---|---|---|---|---|"]
    for nm, lab in (("frozen", "As frozen"), ("cut", "Cut before their lead window"), ("dropped", "Both dropped")):
        r = q[nm]
        L.append(f"| {lab} | {r['beta']:+.4f} | {p(r['beta'])} | {r['p_two']:.4f} | [{r['ci90'][0]:+.4f}, {r['ci90'][1]:+.4f}] | "
                 f"{r['p_less_delta']:.4f} |")
    if "reproduces_confirmatory" in q:
        x = q["reproduces_confirmatory"]
        L += ["", f"Reproduction check against `{x['file']}`: {'identical' if x['ok'] else 'DIFFERENT by %.2e' % x['difference']}."]
    return "\n".join(L) + "\n"


def main():
    delta = C.read_delta()
    say(f"E5 (exploratory). Δ = {delta}.")
    D = S.Data(gc=True, say=say)
    log = []
    out = {"rule": "DEVIATIONS E5 (2026-12-15), exploratory", "run_date": S.today(), "delta": delta,
           "flag_19e": "positive control FAILED validation (19e)"}
    say("1. Leave one removal card out …")
    out["part1"], cards = part1(D, log)
    say("2. Long removal window …")
    out["part2"] = part2(D, cards, log)
    say("3. H6 and the newly listed donors …")
    out["part3"] = part3(D, delta, log)
    out["sample_log"] = log
    C.OUT.mkdir(parents=True, exist_ok=True)
    stem = C.OUT / f"e5_{S.today()}"
    stem.with_suffix(".json").write_text(json.dumps(out, indent=2, default=str) + "\n", encoding="utf-8", newline="\n")
    stem.with_suffix(".md").write_text(report(out), encoding="utf-8", newline="\n")
    say(f"Wrote results/phase_e/{stem.name}.md and .json (commit both).")


if __name__ == "__main__":
    main()
