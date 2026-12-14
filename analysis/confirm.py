"""Phase E step 3: the confirmatory tests (PREREG 19a, 19b, 19c, 19c2, 22): H1, H2, H3, H4, H6; plus E3 (exploratory,
DEVIATIONS 2026-12-13). Robustness (item 24) and the rest of the exploratory list (item 25) are separate scripts.

  python analysis/confirm.py

Run only after the 2026-12-14 Commander update is entered in data/membership/timeline.csv (if it changes the Game
Changers list it is a "next list event" for 13b; HANDOFF flag). The script prints the list events it read.

Models (all clustered by card, WCR bootstrap with Webb weights and 9,999 draws, seeds by label; analysis/estimate.py):
  (a)  event time:  primary stacks apr25, oct25, feb26; one indicator per direction x week (leads -9..-1, lags 0..H_c-1);
                    joint lead test per direction (diagnostic, Roth 2022).
  (b)  moderators:  Lead/Post per direction, Post x {pre-price, foil, Reserved List, Play60 pre-window mean} centred at
                    the treated mean over that direction's Post printing-weeks (weighted by w); treated weeks past
                    min(H_dir, H_c) dropped. H1 = joint Wald on all Post terms and interactions; H2 = each estimable
                    interaction (with c2's), Benjamini-Hochberg q = .05; H3 = Post_add < +Delta (one-sided).
  (c)  H4:          cohorts launch>oct25, launch>apr25, apr25>oct25: addition stack's pre-window + removal stack's
                    post-window in calendar weeks; donors clean in both stacks; Treat x PostRemoval. H4a = 0 (two-sided);
                    H4b inside +-Delta (TOST).
  (c2) H6:          cohorts launch, apr25, feb26: addition stack's pre-window + listed window (lead window left out);
                    donors clean in the addition stack, cut at their next supply interval; Treat x Listed with (b)'s
                    moderators centred over listed printing-weeks; Play60. H6a = 0; H6b < +Delta. Cohort-specific and
                    months-since-listing effects as estimates.
Every result carries the 19e flag: the positive control failed validation (results/phase_e/positive_control_*).

How the frozen text is read where it needed reading: DEVIATIONS, clarifications 2026-12-13 (phase E confirmatory).
Writes results/phase_e/confirmatory_<date>.md and .json (estimates, tests, counts, card names; no prices).
"""
import argparse
import datetime as dt
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import estimate as E  # noqa: E402
import panel as P  # noqa: E402
import stacks as S  # noqa: E402

OUT = P.REPO / "results/phase_e"
LAUNCH, APR, OCT, FEB = P.EVENTS
PRIMARY = (APR, OCT, FEB)                       # 13d
H6_COHORTS = (LAUNCH, APR, FEB)                 # 13d
MODS = ("preprice", "foil", "rl", "p60pre")     # 19b table
BINARY = ("foil", "rl")
FROZEN_H = {"add": 17, "rem": 6}                # 19b, from the timeline at freeze


def say(*a):
    print(*a, flush=True)


def read_delta():
    txt = (P.REPO / "prereg/coverage/reference_delta_2026-12-13.md").read_text(encoding="utf-8")
    m = re.search(r"\*\*Δ\*\* \(median half-spread\) \| ([0-9.]+)", txt)
    if not m:
        sys.exit("Could not read Δ from prereg/coverage/reference_delta_2026-12-13.md")
    return float(m.group(1))


def direction(ch):
    return "add" if ch in ("add", "add_launch") else "rem"


def pct(x):
    return f"{100 * (math.exp(x) - 1):+.1f}%"


def treated_events(D):
    """[(card, e, change)] for every regular status change (codebook `treat`)."""
    return sorted((c, day, ch) for c, evs in D.timeline.items() for day, ch in evs if ch in P.TREAT_CHANGES)


def p60_mean(D, card, e, weeks):
    vals = [x for x in (D.play60.value(card, P.week_days(e, k)[1]) for k in weeks) if x is not None]
    return float(np.mean(vals)) if vals else float("nan")


def card_meta(D, card, e, pre):
    pp = D.preprice(card, e, pre)
    return {"preprice": float("nan") if pp is None else pp, "rl": float(D.segment[card] == "RL"),
            "p60pre": p60_mean(D, card, e, pre)}


# ---------------------------------------------------------------------------------------------- sample builders
def build_primary(D, log):
    """Primary stacks (13d): treated card-stacks passing 13b, donors clean in the stack (13b + 13f). Treated rows carry
    their full post-window (model a); model b cuts them."""
    R = S.Rows()
    tev = treated_events(D)
    for e in PRIMARY:
        tag = P.STACK_TAG[e]
        for card, day, ch in tev:
            if day != e:
                continue
            w = D.windows(card, e)
            why, rows = w["drop"], None
            if not why:
                rows = D.card_stack_rows(card, e, w)
                why = "" if rows else "no_printing_enters"
            log.append({"unit": tag, "card": card, "change": ch, "role": "treated", "fate": why or "in",
                        "pre_weeks": len(w["pre"]), "post_weeks": len(w["post"])})
            if why:
                continue
            R.add(tag, card, D.segment[card], rows, 1, dir=direction(ch), hc=len(w["post"]),
                  **card_meta(D, card, e, w["pre"]))
        n = Counter()
        for card in sorted(D.donor_seg):
            w, pp, why = D.clean_donor(card, e)
            rows = None if why else D.card_stack_rows(card, e, w)
            if not why and rows is None:
                why = "no_printing_enters"
            n[why or "clean"] += 1
            if not why:
                R.add(tag, card, D.segment[card], rows, 0, dir="", hc=0, **card_meta(D, card, e, w["pre"]))
        log.append({"unit": tag, "card": "(donors)", "role": "donors", "fate": dict(n)})
    return R


def build_h4(D, log):
    """H4 cohorts (13d, 19c): one stack per cohort on the addition stack's week grid."""
    R = S.Rows()
    by_cohort = defaultdict(list)
    for card, evs in D.timeline.items():
        adds = [(day, ch) for day, ch in evs if ch in ("add", "add_launch") and day in (LAUNCH, APR)]
        for ea, _ in adds:
            rems = [day for day, ch in evs if ch == "remove" and day > ea]
            if rems:
                by_cohort[(ea, min(rems))].append(card)
    for (ea, er), cards in sorted(by_cohort.items()):
        tag = f"h4:{P.STACK_TAG[ea]}>{P.STACK_TAG[er]}"
        if er > P.DATA_END:
            # Removal after data end (e.g. 2026-12-14): no removal post-window exists (13b/13d), so the cohort has no
            # estimable card; every card is counted as dropped. Checked before the weekday assert (12-14 is a Monday).
            for card in sorted(cards):
                log.append({"unit": tag, "card": card, "change": "add>remove", "role": "treated",
                            "fate": "removal_after_data_end", "pre_weeks": 0, "post_weeks": 0})
            continue
        off = (er - ea).days // 7
        assert (er - ea).days % 7 == 0, "addition and removal events on different weekdays"
        for card in sorted(cards):
            wa, wr = D.windows(card, ea), D.windows(card, er)
            why = ""
            if wa["drop"] in ("supply_overlaps_event_or_lead", "pre_window_under_9_weeks"):
                why = "addition_" + wa["drop"]
            elif wr["drop"] == "supply_overlaps_event_or_lead":
                why = "removal_" + wr["drop"]
            elif not wr["post"]:
                why = "removal_no_full_post_week"
            rows = None
            if not why:
                rows = D.card_stack_rows(card, ea, {"pre": wa["pre"], "lead": [], "post": [k + off for k in wr["post"]]})
                why = "" if rows else "no_printing_enters"
            log.append({"unit": tag, "card": card, "change": "add>remove", "role": "treated", "fate": why or "in",
                        "pre_weeks": len(wa["pre"]), "post_weeks": len(wr["post"])})
            if not why:
                R.add(tag, card, D.segment[card], rows, 1, off=off)
        n = Counter()
        for card in sorted(D.donor_seg):
            wa, _, why_a = D.clean_donor(card, ea)
            wr, _, why_r = D.clean_donor(card, er)
            why = why_a and f"addition_{why_a}" or why_r and f"removal_{why_r}"
            rows = None
            if not why:
                rows = D.card_stack_rows(card, ea, {"pre": wa["pre"], "lead": [], "post": [k + off for k in wr["post"]]})
                why = "" if rows else "no_printing_enters"
            n[why or "clean"] += 1
            if not why:
                R.add(tag, card, D.segment[card], rows, 0, off=off)
        log.append({"unit": tag, "card": "(donors)", "role": "donors", "fate": dict(n)})
    return R


def listed_len(D, card, e):
    """13d listed window in whole weeks from e: to the earliest of the day before the removal's lead window, the day
    before the first supply interval after e, and data end. Not cut at other list events."""
    ends = [P.DATA_END]
    rem = [day for day, ch in D.timeline.get(card, []) if day > e and ch == "remove"]
    if rem:
        ends.append(min(rem) - dt.timedelta(days=P.LEAD_DAYS + 1))
    later = [s for s, t in D.supply.get(card, []) if s > e]
    if later:
        ends.append(min(later) - dt.timedelta(days=1))
    end, n = min(ends), 0
    while P.week_days(e, n)[1] <= end:
        n += 1
    return n


def donor_len(D, card, e, horizon):
    """Weeks 0..n-1 for a donor in an H6 cohort: up to the cohort's longest listed window, cut at the day before the
    donor's next supply interval after e and at data end (19c2)."""
    ends = [P.DATA_END]
    later = [s for s, t in D.supply.get(card, []) if s > e]
    if later:
        ends.append(min(later) - dt.timedelta(days=1))
    end, n = min(ends), 0
    while n < horizon and P.week_days(e, n)[1] <= end:
        n += 1
    return n


def build_h6(D, log, fake=None, listed_weeks=None):
    """H6 cohorts (13d, 19c2). `fake`/`listed_weeks`: placebo use (item 21): the cohort's cards at a fake date with a
    fixed listed window."""
    R = S.Rows()
    tev = treated_events(D)
    cohorts = [(fake, [c for c, day, ch in tev if ch in ("add", "add_launch") and day in H6_COHORTS])] if fake else \
        [(e, [c for c, day, ch in tev if day == e and ch in ("add", "add_launch")]) for e in H6_COHORTS]
    for e, cards in cohorts:
        tag = f"h6:{P.STACK_TAG.get(e, e.isoformat())}"
        lens = {}
        for card in sorted(set(cards)):
            w = D.windows(card, e)
            why = w["drop"] if w["drop"] in ("supply_overlaps_event_or_lead", "pre_window_under_9_weeks") else ""
            L = 0
            if not why:
                # placebo: a fixed listed window, cut at the card's next supply interval and data end like a donor's
                L = listed_len(D, card, e) if listed_weeks is None else donor_len(D, card, e, listed_weeks)
                if L < 1:
                    why = "no_listed_week"
            rows = None
            if not why:
                rows = D.card_stack_rows(card, e, {"pre": w["pre"], "lead": [], "post": list(range(L))})
                why = "" if rows else "no_printing_enters"
            log.append({"unit": tag, "card": card, "change": "add", "role": "treated", "fate": why or "in",
                        "pre_weeks": len(w["pre"]), "post_weeks": L})
            if not why:
                lens[card] = L
                R.add(tag, card, D.segment[card], rows, 1, **card_meta(D, card, e, w["pre"]))
        horizon = max(lens.values()) if lens else 0
        n = Counter()
        for card in sorted(D.donor_seg):
            w, _, why = D.clean_donor(card, e)
            rows = None
            if not why:
                L = donor_len(D, card, e, horizon)
                rows = D.card_stack_rows(card, e, {"pre": w["pre"], "lead": [], "post": list(range(L))}) if L else None
                why = "" if rows else "no_printing_enters"
            n[why or "clean"] += 1
            if not why:
                R.add(tag, card, D.segment[card], rows, 0, **card_meta(D, card, e, w["pre"]))
        log.append({"unit": tag, "card": "(donors)", "role": "donors", "fate": dict(n)})
    return R


# ---------------------------------------------------------------------------------------------- helpers
def fit(a, keep, cols, names, weights=None):
    w = a["w"] if weights is None else weights
    X = np.column_stack(cols) if cols else np.zeros((len(a["y"]), 0))
    return E.Fit(a["y"][keep], X[keep], names, a["stack"][keep], a["unit"][keep], a["cell"][keep], w[keep],
                 a["card"][keep])


def moderator_columns(a, post_mask, d, keep):
    """Centred Post x moderator columns for direction d (19b). Returns (cols, names, notes)."""
    cols, names, notes = [], [], {}
    pm = post_mask & keep
    w = a["w"]
    cs = np.char.add(np.char.add(a["stack"].astype(str), "|"), a["card"].astype(str))
    for m in MODS:
        x = a[m].astype(float)
        if m in BINARY:
            lv = {v: len(set(a["card"][pm & (x == v)])) for v in (0.0, 1.0)}
            if min(lv.values()) < 2:
                notes[m] = f"not estimable: treated cards per level {lv} (19b rule: >= 2 each)"
                continue
        else:
            vals = {(c, float(v)) for c, v in zip(cs[pm], x[pm])}
            if len({v for _, v in vals}) < 2:
                notes[m] = "not estimable: no variation among treated card-stacks"
                continue
        if not np.isfinite(x[pm]).all():
            notes[m] = f"{int((~np.isfinite(x[pm])).sum())} treated post rows lack this moderator (rows leave the model)"
        fin = pm & np.isfinite(x)
        mbar = float(np.sum(w[fin] * x[fin]) / np.sum(w[fin]))
        cols.append(np.where(post_mask, x - mbar, 0.0))
        names.append(f"post_{d}_x_{m}")
        notes.setdefault(m, f"centred at treated mean {mbar:.4f}")
    return cols, names, notes


def bh(pvals, q=0.05):
    """Benjamini-Hochberg: returns {name: (p, adjusted p, rejected)}."""
    items = sorted(pvals.items(), key=lambda x: x[1])
    m = len(items)
    adj, run = {}, 1.0
    for i in range(m - 1, -1, -1):
        name, p = items[i]
        run = min(run, p * m / (i + 1))
        adj[name] = run
    return {n: (p, adj[n], adj[n] <= q) for n, p in pvals.items()}


def onesided_rows(f, term, delta, label):
    """H3/H6b-type: p of H0 b >= d (alternative b < d) at d = Delta/2, Delta, 2Delta."""
    return {f"{k}": f.test([term], d, "less", label)["p"] for k, d in
            (("half_delta", delta / 2), ("delta", delta), ("two_delta", 2 * delta))}


def tost_rows(f, term, delta, label):
    out = {}
    for k, d in (("half_delta", delta / 2), ("delta", delta), ("two_delta", 2 * delta)):
        p_hi = f.test([term], d, "less", label)["p"]
        p_lo = f.test([term], -d, "greater", label)["p"]
        out[k] = {"p_upper": p_hi, "p_lower": p_lo, "equivalent": max(p_hi, p_lo) < 0.05}
    return out


# ---------------------------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-event-time", action="store_true", help="skip model (a)'s per-week intervals (slow)")
    args = ap.parse_args()
    delta = read_delta()
    say(f"Phase E step 3 — confirmatory tests (PREREG 19, 22). Δ = {delta} log points.")
    D = S.Data(gc=True, say=say)
    if D.list_events[-1] <= FEB:
        say("NOTE: no list event after 2026-02-09 in timeline.csv. If the 2026-12-14 Commander update changed the "
            "Game Changers list, add it to data/membership/timeline.csv and rerun.")
    out = {"rule": "PREREG 19a-c2, 22 (prereg-v1); DEVIATIONS 2026-12-13", "run_date": S.today(), "delta": delta,
           "list_events": [str(x) for x in D.list_events], "flag_19e": "positive control FAILED validation (19e)"}
    log = []

    # ======================== primary stacks: (a) and (b)
    say("Building primary stacks (apr25, oct25, feb26) …")
    Rp = build_primary(D, log)
    a = Rp.arrays()
    k, treat, d_ = a["k"], a["treat"], a["dir"].astype(str)
    hc = a["hc"].astype(float)
    horizons = {P.STACK_TAG[e]: D.horizon(e) for e in PRIMARY}
    H = {}
    for d in ("add", "rem"):
        stacks_d = {s for s, t, dd in zip(a["stack"], treat, d_) if t and dd == d}
        H[d] = min(horizons[s] for s in stacks_d) if stacks_d else 0
    out["stack_horizons"], out["H_dir"] = horizons, H
    say(f"Stack horizons {horizons}; H_add = {H['add']}, H_rem = {H['rem']} (frozen text: 17 and 6)")
    p60 = a["play60"]

    # ---- (a) event time
    say("Model (a): event time …")
    cols, names = [], []
    for d in ("add", "rem"):
        isd = (treat == 1) & (d_ == d)
        for j in sorted(set(k[isd & (k >= -9)])):           # leads and lags; pre-window weeks are the reference
            cols.append((isd & (k == j)).astype(float))
            names.append(f"{d}_k{j:+d}")
    fa = fit(a, np.ones(len(k), bool), cols + [p60], names + ["play60"])
    ev = {nm: (fa.row(nm, "h_a", ci=("95",), rtol=1e-3) if not args.skip_event_time else
               {"term": nm, "beta": fa.coef(nm)[0], "se_cr1": fa.coef(nm)[1]}) for nm in names}
    lead_joint = {}
    for d in ("add", "rem"):
        leads = [nm for nm in names if nm.startswith(f"{d}_k-")]
        if leads:
            lead_joint[d] = fa.test(leads, 0.0, label="h_a_leads")
    out["model_a"] = {"terms": ev, "joint_leads": lead_joint, "n": fa.n, "G": fa.G}

    # ---- (b) moderators
    say("Model (b): moderators, H1, H2 (part), H3, E3 …")
    Hcut = np.where(d_ == "add", H["add"], np.where(d_ == "rem", H["rem"], 0))
    keep_b = (treat == 0) | (k < np.minimum(Hcut, hc))
    cols, names, notes = [], [], {}
    for d in ("add", "rem"):
        isd = (treat == 1) & (d_ == d)
        if not isd.any():
            continue
        lead_d = (isd & (k >= -9) & (k <= -1)).astype(float)
        post_d = isd & (k >= 0)
        cols += [lead_d, post_d.astype(float)]
        names += [f"lead_{d}", f"post_{d}"]
        mc, mn, nt = moderator_columns(a, post_d, d, keep_b)
        cols += mc
        names += mn
        notes[d] = nt
    fb = fit(a, keep_b, cols + [p60], names + ["play60"])
    rows_b = {nm: fb.row(nm, "h_b", ci=("95", "90")) for nm in names}
    post_terms = [nm for nm in names if nm.startswith("post_")]
    h1 = fb.test(post_terms, 0.0, label="h1")
    h2_b = {nm: rows_b[nm]["p_two"] for nm in names if "_x_" in nm}
    h3 = onesided_rows(fb, "post_add", delta, "h3") if "post_add" in names else None
    e3 = {}
    for d in ("add", "rem"):
        if f"post_{d}" in names:
            R = np.zeros((1, len(fb.names)))
            R[0, fb.names.index(f"post_{d}")], R[0, fb.names.index(f"lead_{d}")] = 1, -1
            e3[d] = fb.combo(R, "e3_lead_ref")
    out["model_b"] = {"terms": rows_b, "moderator_notes": notes, "H1": h1, "H3_p_less": h3, "E3_post_minus_lead": e3,
                      "n": fb.n, "G": fb.G, "n_dropped_missing": fb.n_dropped_missing}

    # ======================== H4
    say("Model (c): H4 cohorts …")
    R4 = build_h4(D, log)
    out["model_c"] = None
    if R4.parts:
        a4 = R4.arrays()
        postrem = a4["treat"] * (a4["k"] >= a4["off"])
        cal = np.char.add(np.char.add((a4["k"]).astype(str), "|"), a4["seg"].astype(str))   # calendar week x segment
        a4["cell"] = cal
        f4 = fit(a4, np.ones(len(postrem), bool), [postrem], ["treat_x_postremoval"])
        r4 = f4.row("treat_x_postremoval", "h4", ci=("95", "90"))
        out["model_c"] = {"H4a": r4, "H4b_TOST": tost_rows(f4, "treat_x_postremoval", delta, "h4"), "n": f4.n, "G": f4.G,
                          "cohorts": sorted(set(a4["stack"].astype(str)))}

    # ======================== H6
    say("Model (c2): H6 cohorts …")
    R6 = build_h6(D, log)
    a6 = R6.arrays()
    listed = (a6["treat"] == 1) & (a6["k"] >= 0)
    keep6 = np.ones(len(listed), bool)
    mc, mn, nt6 = moderator_columns(a6, listed, "listed", keep6)
    mn = [nm.replace("post_listed_x_", "listed_x_") for nm in mn]
    f6 = fit(a6, keep6, [listed.astype(float)] + mc + [a6["play60"]], ["treat_x_listed"] + mn + ["play60"])
    rows6 = {nm: f6.row(nm, "h6", ci=("95", "90")) for nm in ["treat_x_listed"] + mn}
    h6b = onesided_rows(f6, "treat_x_listed", delta, "h6b")
    h2_c2 = {nm: rows6[nm]["p_two"] for nm in mn}
    # cohort-specific and months since listing (estimates)
    coh = a6["stack"].astype(str)
    cc = [(listed & (coh == c)).astype(float) for c in sorted(set(coh))]
    fcoh = fit(a6, keep6, cc + [a6["play60"]], [f"listed_{c[3:]}" for c in sorted(set(coh))] + ["play60"])
    by_cohort = {nm: fcoh.row(nm, "h6_cohort", ci=("95",)) for nm in fcoh.names if nm != "play60"}
    month = np.floor(a6["k"] * 7 / 30.4375).astype(int)
    mcols, mnames = [], []
    for m in sorted(set(month[listed])):
        mcols.append((listed & (month == m)).astype(float))
        mnames.append(f"listed_month{m}")
    fmon = fit(a6, keep6, mcols + [a6["play60"]], mnames + ["play60"])
    by_month = {nm: fmon.row(nm, "h6_month", ci=("95",), rtol=1e-3) for nm in mnames}
    out["model_c2"] = {"terms": rows6, "moderator_notes": nt6, "H6b_p_less": h6b, "by_cohort": by_cohort,
                       "by_month": by_month, "n": f6.n, "G": f6.G}

    # ======================== H2 family, BH
    fam = {**h2_b, **h2_c2}
    out["H2_BH"] = {n: {"p": p, "p_bh": pa, "reject": rj} for n, (p, pa, rj) in bh(fam).items()} if fam else {}

    # ======================== write
    out["sample_log"] = log
    day = S.today()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"confirmatory_{day}.json").write_text(json.dumps(out, indent=2, default=str) + "\n", encoding="utf-8",
                                                  newline="\n")
    write_md(out, day, delta)
    say(f"\nH1: Wald {h1['stat']:.2f} on {h1['q']} terms, WCR p {h1['p']:.4f}")
    if h3:
        b = rows_b["post_add"]
        say(f"H3: post_add {b['beta']:+.4f} ({pct(b['beta'])}), 90% upper {b['ci90'][1]:+.4f} vs Δ {delta}; p(less) {h3['delta']:.4f}")
    if out["model_c"]:
        r = out["model_c"]["H4a"]
        say(f"H4: net {r['beta']:+.4f} ({pct(r['beta'])}), p {r['p_two']:.4f}, 90% [{r['ci90'][0]:+.4f}, {r['ci90'][1]:+.4f}]; "
            f"TOST at Δ: {out['model_c']['H4b_TOST']['delta']['equivalent']}")
    r = rows6["treat_x_listed"]
    say(f"H6: listed {r['beta']:+.4f} ({pct(r['beta'])}), p {r['p_two']:.4f}; 90% upper {r['ci90'][1]:+.4f}; p(less, Δ) {h6b['delta']:.4f}")
    say(f"H2: {sum(v['reject'] for v in out['H2_BH'].values())} of {len(out['H2_BH'])} moderator terms rejected after BH")
    say("All results carry the 19e flag (positive control failed validation).")
    say(f"Wrote results/phase_e/confirmatory_{day}.md and .json (commit both).")


def write_md(o, day, delta):
    def ci(r, key):
        return f"[{r[key][0]:+.4f}, {r[key][1]:+.4f}]" if key in r else ""

    L = [f"# Confirmatory tests — run {day}", "",
         "PREREG 19a–c2 and 22 (prereg-v1). Script `analysis/confirm.py`. Clustered by card; WCR bootstrap, Webb, 9,999 "
         "draws; 95% intervals from the two-sided test, 90% equal-tailed from the one-sided tests.", "",
         "> **Flag (19e):** the positive control failed validation. These results come from a pipeline that did not "
         "recover a reprint effect (`positive_control_*.md`; exploratory diagnostics E1, E2).", "",
         f"Δ = {delta} log points ({pct(delta)}). List events read: {', '.join(o['list_events'])}. Stack horizons "
         f"{o['stack_horizons']}; H_add = {o['H_dir']['add']}, H_rem = {o['H_dir']['rem']}.", "",
         "## H1 — does status matter at all (model b)", "",
         f"Joint Wald on {o['model_b']['H1']['q']} Post terms and interactions: {o['model_b']['H1']['stat']:.3f}, "
         f"WCR p = **{o['model_b']['H1']['p']:.4f}**.", "",
         "## Model (b) terms", "", "| Term | b | % | CR1 se | WCR p | 95% | 90% | Treated clusters |",
         "|---|---|---|---|---|---|---|---|"]
    for nm, r in o["model_b"]["terms"].items():
        L.append(f"| {nm} | {r['beta']:+.4f} | {pct(r['beta'])} | {r['se_cr1']:.4f} | {r['p_two']:.4f} | {ci(r, 'ci95')} | "
                 f"{ci(r, 'ci90')} | {r['clusters_with_term']} |")
    L += ["", "Moderators: " + "; ".join(f"{d}: " + ", ".join(f"{m} — {t}" for m, t in nt.items())
                                          for d, nt in o["model_b"]["moderator_notes"].items()), ""]
    if o["model_b"]["H3_p_less"]:
        h = o["model_b"]["H3_p_less"]
        L += ["## H3 — no clear positive addition effect (Post_add < +Δ, one-sided)", "",
              f"p at Δ/2 = {h['half_delta']:.4f}; at Δ = **{h['delta']:.4f}**; at 2Δ = {h['two_delta']:.4f}. "
              f"Supported at a level when p < .05 (90% upper bound below it).", ""]
    if o["model_c"]:
        r, t = o["model_c"]["H4a"], o["model_c"]["H4b_TOST"]
        L += ["## H4 — reversal (model c)", "", f"Cohorts: {', '.join(o['model_c']['cohorts'])}.", "",
              f"Net (Treat × PostRemoval) = {r['beta']:+.4f} ({pct(r['beta'])}), CR1 se {r['se_cr1']:.4f}; "
              f"**H4a** WCR p = {r['p_two']:.4f}; 95% {ci(r, 'ci95')}; 90% {ci(r, 'ci90')}.", "",
              "**H4b** (TOST): " + "; ".join(f"{k}: p_upper {v['p_upper']:.4f}, p_lower {v['p_lower']:.4f}, "
                                              f"equivalent = {v['equivalent']}" for k, v in t.items()), ""]
    c2 = o["model_c2"]
    L += ["## H6 — the whole listing (model c2)", "", "| Term | b | % | CR1 se | WCR p | 95% | 90% | Treated clusters |",
          "|---|---|---|---|---|---|---|---|"]
    for nm, r in c2["terms"].items():
        L.append(f"| {nm} | {r['beta']:+.4f} | {pct(r['beta'])} | {r['se_cr1']:.4f} | {r['p_two']:.4f} | {ci(r, 'ci95')} | "
                 f"{ci(r, 'ci90')} | {r['clusters_with_term']} |")
    h = c2["H6b_p_less"]
    L += ["", f"**H6a**: p = {c2['terms']['treat_x_listed']['p_two']:.4f}. **H6b** (< +Δ): p at Δ/2 = {h['half_delta']:.4f}; "
          f"Δ = {h['delta']:.4f}; 2Δ = {h['two_delta']:.4f}.", "",
          "Moderators: " + ", ".join(f"{m} — {t}" for m, t in c2["moderator_notes"].items()), "",
          "By cohort (estimates): " + "; ".join(f"{nm} {r['beta']:+.4f} {ci(r, 'ci95')}" for nm, r in c2["by_cohort"].items()),
          "", "By months since listing (estimates): " +
          "; ".join(f"month {nm.replace('listed_month', '')}: {r['beta']:+.3f} {ci(r, 'ci95')}"
                    for nm, r in c2["by_month"].items()), "",
          "## H2 — heterogeneity (Benjamini–Hochberg, q = .05, across models b and c2)", "",
          "| Term | WCR p | BH-adjusted | Rejected |", "|---|---|---|---|"]
    L += [f"| {n} | {v['p']:.4f} | {v['p_bh']:.4f} | {v['reject']} |" for n, v in o["H2_BH"].items()]
    e3 = o["model_b"]["E3_post_minus_lead"]
    L += ["", "## E3 (exploratory) — Post − Lead in model (b)", ""]
    L += [f"- {d}: {r['beta']:+.4f} ({pct(r['beta'])}), se {r['se_cr1']:.4f}, WCR p {r['p_two']:.4f}, 95% "
          f"[{r['ci95'][0]:+.4f}, {r['ci95'][1]:+.4f}]" for d, r in e3.items()]
    L += ["", "## Model (a) — event time (estimates; leads are a diagnostic, not a gate)", ""]
    L += [f"Joint leads, {d}: Wald {v['stat']:.3f} on {v['q']}, WCR p {v['p']:.4f}" for d, v in o["model_a"]["joint_leads"].items()]
    L += ["", "| Term | b | % | 95% |", "|---|---|---|---|"]
    L += [f"| {nm} | {r['beta']:+.4f} | {pct(r['beta'])} | {ci(r, 'ci95')} |" for nm, r in o["model_a"]["terms"].items()]
    L += ["", "## Sample", "", "| Unit | Card | Change | Fate | Pre weeks | Post/listed weeks |", "|---|---|---|---|---|---|"]
    L += [f"| {x['unit']} | {x['card']} | {x.get('change', '')} | {x['fate']} | {x.get('pre_weeks', '')} | {x.get('post_weeks', '')} |"
          for x in o["sample_log"]]
    (OUT / f"confirmatory_{day}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
