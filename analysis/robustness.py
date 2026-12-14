"""Phase E step 4: robustness (PREREG 24), every check declared there, run on the confirmatory models.

  python analysis/robustness.py                 # everything (overnight: the permutation part refits ~600 models)
  python analysis/robustness.py --skip-permutation
  python analysis/robustness.py --only base,unweighted      # some variants (comma list), for checking

Run after confirm.py (reads results/phase_e/confirmatory_<latest>.json to check that `base` reproduces it).
How the frozen text is read where it needed reading: DEVIATIONS, clarifications 2026-12-14 (robustness), written
before this script ran on real data.

Variants (each reruns the frozen models it touches with one change; H_dir recomputed by the 19b rule every time):
  base              the confirmatory run again (reproduction check)
  oct_ref_cut       October stack's pre-window cut to weeks starting after 2025-04-22 (primary models)
  no_next_list_cut  post-windows not cut at the next list event (13b sensitivity)
  every_printing    every paper non-memorabilia printing is a supply event (13b sensitivity; also H6's)
  plain_literal     panel restricted to printings with no promo_types and no frame_effects (13c, as written)
  plain_regular     the same, not counting Scryfall values that mark every regular printing of a card type or IP
                    (frame_effects legendary / enchantment / companion; promo_types universesbeyond)
  unweighted        w = 1 (16)
  wing              Wing, Freedman & Hollingsworth (2024) stack weights x item 16 weights
  pooled_segment    week x stack fixed effects (one market segment)
  play60_dropped    Play60 leaves the control set and the moderator family (as contingency 23)
  play60_8wk        Play60 over 56 days
  last_point        weekly price = last daily point of the week (weeks kept where the median rule keeps them)
  min80             a printing enters only with >= 80% of its window weeks observed (14)
  drop_sway         Sway of the Stars' removal dropped (11)
  h4_no_short       H4 without Trouble in Pairs and Trinisphere
  launch_added      launch stack added to H1-H3, post-window extended to 2025-04-21
  h6_no_launch      H6 without the launch cohort
Delta/2 and 2 Delta for H3, H4b, H6b and H6 by cohort are already in confirmatory_<date>.md (copied into the report).
Rambachan & Roth (2023) relative-magnitude bounds, M-bar in {0.5, 1}: from model (a), pooled post effect relative to
week -1 (plug-in bound; see DEVIATIONS).
Placebo-permutation inference (each donor in turn as a fake treated card), per segment with J >= 39.

Writes results/phase_e/robustness_<date>.md and .json (estimates, tests, counts; no prices). Every result carries the
19e flag.
"""
import argparse
import copy
import datetime as dt
import json
import math
import sys
import types
import warnings
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import confirm as C  # noqa: E402
import estimate as E  # noqa: E402
import panel as P  # noqa: E402
import stacks as S  # noqa: E402
from play60 import Play60  # noqa: E402

LAUNCH, APR, OCT, FEB = P.EVENTS
REGULAR_MARKS = {"frame_effects": {"legendary", "enchantment", "companion"}, "promo_types": {"universesbeyond"}}
SHORT_H4 = {"Trouble in Pairs", "Trinisphere"}
MBAR = (0.5, 1.0)
PERM_REPS = 9999
J_MIN = 39
SMOKE = 0                                               # --smoke: donors and treated cards per permutation test


def say(*a):
    print(*a, flush=True)


# ============================================================================== Data variants (cheap copies)
def weekly_last(self, url, e):
    """Data.weekly with the last daily point of each week in place of the median; same >= 3-point rule."""
    g = e.toordinal() % 7
    key = (url, g)
    if key not in self._wk:
        o, p = self.daily.get(url, (np.array([], np.int64), np.array([])))
        if len(o) == 0:
            self._wk[key] = (0, np.array([]))
        else:
            widx = (o - g) // 7
            w0 = int(widx[0])
            rel = widx - w0
            n = int(rel[-1]) + 1
            cnt = np.bincount(rel, minlength=n)
            last = np.full(n, np.nan)
            has = cnt > 0
            last[has] = p[(np.cumsum(cnt) - 1)[has]]        # daily points are sorted: last point of each week
            last[cnt < 3] = np.nan
            self._wk[key] = (w0, last)
    w0, val = self._wk[key]
    return (e.toordinal() - g) // 7 - w0, val


def printing_marks():
    """{printing_url: (promo_types set, frame_effects set)} from the Scryfall maps the panel is built from."""
    out = {}
    for f in [S.COV / "scryfall_map_gc_ever.csv"] + sorted(S.COV.glob("scryfall_map_donors_batch*.csv")):
        for r in P.read_csv(f):
            out[r["printing_url"]] = ({x for x in (r.get("promo_types") or "").split("|") if x},
                                      {x for x in (r.get("frame_effects") or "").split("|") if x})
    return out


def variant_data(D, opts):
    """A shallow copy of the loaded Data with the variant's change; nothing is reloaded from disk."""
    V = copy.copy(D)
    V._wk = D._wk
    if opts.get("supply"):
        V.supply_definition = opts["supply"]
        V.supply = P.load_supply(opts["supply"])
    if opts.get("play60_days"):
        V.play60 = Play60(days=opts["play60_days"])
    if opts.get("last_point"):
        V._wk = {}
        V.weekly = types.MethodType(weekly_last, V)
    if opts.get("plain"):
        marks = printing_marks()
        drop = REGULAR_MARKS if opts["plain"] == "regular" else {"frame_effects": set(), "promo_types": set()}

        def plain(u):
            pt, fe = marks.get(u, (set(), set()))
            return not (pt - drop["promo_types"]) and not (fe - drop["frame_effects"])
        V.by_card = defaultdict(list, {c: [u for u in us if plain(u)] for c, us in D.by_card.items()})
    if opts.get("min80"):
        orig = V.card_stack_rows

        def csr(card, e, w, keep_post=None, min_post_share=None):
            return orig(card, e, w, keep_post, 0.8)
        V.card_stack_rows = csr
    if opts.get("no_next"):
        V.next_list = lambda e: None
    return V


def with_oct_cut(V):
    W = copy.copy(V)
    orig = V.windows

    def win(card, e, *a, **kw):
        w = orig(card, e, *a, **kw)
        if e == OCT:
            w = dict(w)
            w["pre"] = [k for k in w["pre"] if P.week_days(OCT, k)[0] > APR]
            if w["drop"] is None and len(w["pre"]) < P.MIN_PRE_WEEKS:
                w["drop"] = "pre_window_under_9_weeks"
        return w
    W.windows = win
    return W


def with_launch_extension(V):
    """The launch stack's post-window ends the day before the April event (24): its 'next list event' is moved so
    that 13b's cut (the day before that event's lead window) falls on 2025-04-21."""
    W = copy.copy(V)
    orig = V.next_list
    W.next_list = lambda e: APR + dt.timedelta(days=P.LEAD_DAYS) if e == LAUNCH else orig(e)
    return W


# ============================================================================== builders
def build_primary(D, log, stacks, drop_sway=False):
    """confirm.build_primary for any list of stacks; donors also carry hc (their post-window length) for the
    permutation step. Treated rows carry their full post-window."""
    R = S.Rows()
    tev = C.treated_events(D)
    for e in stacks:
        tag = P.STACK_TAG[e]
        for card, day, ch in tev:
            if day != e or (drop_sway and card == "Sway of the Stars" and ch == "remove"):
                continue
            w = D.windows(card, e)
            why, rows = w["drop"], None
            if not why:
                rows = D.card_stack_rows(card, e, w)
                why = "" if rows else "no_printing_enters"
            log.append({"unit": tag, "card": card, "change": ch, "role": "treated", "fate": why or "in"})
            if not why:
                R.add(tag, card, D.segment[card], rows, 1, dir=C.direction(ch), hc=len(w["post"]),
                      **C.card_meta(D, card, e, w["pre"]))
        n = Counter()
        for card in sorted(D.donor_seg):
            w, pp, why = D.clean_donor(card, e)
            rows = None if why else D.card_stack_rows(card, e, w)
            if not why and rows is None:
                why = "no_printing_enters"
            n[why or "clean"] += 1
            if not why:
                R.add(tag, card, D.segment[card], rows, 0, dir="", hc=len(w["post"]), **C.card_meta(D, card, e, w["pre"]))
        log.append({"unit": tag, "card": "(donors)", "role": "donors", "fate": dict(n)})
    return R


def set_weights(a, mode):
    if mode == "unweighted":
        a["w"] = np.ones(len(a["w"]))
    elif mode == "wing":
        st, cd, t = a["stack"].astype(str), a["card"].astype(str), a["treat"]
        cs = {(s, c, int(x)) for s, c, x in zip(st, cd, t)}
        nd, nc = Counter(s for s, _, x in cs if x == 1), Counter(s for s, _, x in cs if x == 0)
        ND, NC = sum(nd.values()), sum(nc.values())
        q = {s: (nd[s] / ND) / (nc[s] / NC) if nc[s] and ND else 0.0 for s in set(st)}
        a["w"] = a["w"] * np.where(t == 1, 1.0, np.array([q[s] for s in st]))
    return a


def set_cells(a, pooled, h4=False):
    k = a["k"].astype(str)
    if pooled:
        a["cell"] = k
    elif h4:
        a["cell"] = np.char.add(np.char.add(k, "|"), a["seg"].astype(str))
    return a


def finish_row(f, term, label, delta, kind):
    r = f.row(term, label, ci=("90",))
    if kind == "less":
        r["p_less_delta"] = f.test([term], delta, "less", label)["p"]
    elif kind == "tost":
        p_hi = f.test([term], delta, "less", label)["p"]
        p_lo = f.test([term], -delta, "greater", label)["p"]
        r["tost_delta"] = {"p_upper": p_hi, "p_lower": p_lo, "equivalent": max(p_hi, p_lo) < 0.05}
    return r


# ============================================================================== one variant
def run_variant(D, name, opts, delta, which):
    lab = f"rob_{name}"
    out = {"options": {k: v for k, v in opts.items()}, "models": which}
    log = []
    mods_saved = C.MODS
    if opts.get("play60_dropped"):
        C.MODS = tuple(m for m in C.MODS if m != "p60pre")
    try:
        if "b" in which:
            stacks = (LAUNCH, APR, OCT, FEB) if opts.get("launch_added") else C.PRIMARY
            Db = with_oct_cut(D) if opts.get("oct_cut") else D
            Db = with_launch_extension(Db) if opts.get("launch_added") else Db
            a = build_primary(Db, log, stacks, drop_sway=opts.get("drop_sway", False)).arrays()
            set_weights(a, opts.get("weights"))
            set_cells(a, opts.get("pooled"))
            k, treat, d_ = a["k"], a["treat"], a["dir"].astype(str)
            hc = a["hc"].astype(float)
            horizons = {P.STACK_TAG[e]: Db.horizon(e) for e in stacks}
            H = {}
            for d in ("add", "rem"):
                sd = {s for s, t, dd in zip(a["stack"], treat, d_) if t and dd == d}
                H[d] = min(horizons[s] for s in sd) if sd else 0
            Hcut = np.where(d_ == "add", H["add"], np.where(d_ == "rem", H["rem"], 0))
            keep = (treat == 0) | (k < np.minimum(Hcut, hc))
            cols, names = [], []
            for d in ("add", "rem"):
                isd = (treat == 1) & (d_ == d)
                if not isd.any():
                    continue
                post_d = isd & (k >= 0)
                cols += [(isd & (k >= -9) & (k <= -1)).astype(float), post_d.astype(float)]
                names += [f"lead_{d}", f"post_{d}"]
                mc, mn, _ = C.moderator_columns(a, post_d, d, keep)
                cols += mc
                names += mn
            if not opts.get("play60_dropped"):
                cols, names = cols + [a["play60"]], names + ["play60"]
            fb = C.fit(a, keep, cols, names)
            posts = [n for n in names if n.startswith("post_")]
            out["b"] = {"horizons": horizons, "H_dir": H, "n": fb.n, "G": fb.G,
                        "treated_card_stacks": {d: len({(s, c) for s, c, t, dd in zip(a["stack"], a["card"], treat, d_)
                                                        if t and dd == d}) for d in ("add", "rem")},
                        "H1": fb.test(posts, 0.0, label=f"{lab}_h1")}
            if "post_add" in names:
                out["b"]["post_add"] = finish_row(fb, "post_add", f"{lab}_h3", delta, "less")
            if "post_rem" in names:
                out["b"]["post_rem"] = finish_row(fb, "post_rem", f"{lab}_rem", delta, None)
            say(f"  [{name}] b: H1 p {out['b']['H1']['p']:.4f}; post_add "
                f"{out['b'].get('post_add', {}).get('beta', float('nan')):+.4f}; H {H}")
        if "c" in which:
            R4 = C.build_h4(D, log)
            a4 = R4.arrays()
            if opts.get("h4_no_short"):
                m = ~np.isin(a4["card"].astype(str), list(SHORT_H4))
                a4 = {kk: v[m] for kk, v in a4.items()}
            set_weights(a4, opts.get("weights"))
            set_cells(a4, opts.get("pooled"), h4=True)
            postrem = a4["treat"] * (a4["k"] >= a4["off"])
            f4 = C.fit(a4, np.ones(len(postrem), bool), [postrem], ["treat_x_postremoval"])
            out["c"] = {"net": finish_row(f4, "treat_x_postremoval", f"{lab}_h4", delta, "tost"), "n": f4.n, "G": f4.G,
                        "treated_cards": sorted(set(a4["card"][a4["treat"] == 1].astype(str)))}
            say(f"  [{name}] c: H4 net {out['c']['net']['beta']:+.4f}, p {out['c']['net']['p_two']:.4f}")
        if "6" in which:
            a6 = C.build_h6(D, log).arrays()
            if opts.get("h6_no_launch"):
                m = a6["stack"].astype(str) != f"h6:{P.STACK_TAG[LAUNCH]}"
                a6 = {kk: v[m] for kk, v in a6.items()}
            set_weights(a6, opts.get("weights"))
            set_cells(a6, opts.get("pooled"))
            listed = (a6["treat"] == 1) & (a6["k"] >= 0)
            keep6 = np.ones(len(listed), bool)
            mc, mn, _ = C.moderator_columns(a6, listed, "listed", keep6)
            mn = [nm.replace("post_listed_x_", "listed_x_") for nm in mn]
            cols, names = [listed.astype(float)] + mc, ["treat_x_listed"] + mn
            if not opts.get("play60_dropped"):
                cols, names = cols + [a6["play60"]], names + ["play60"]
            f6 = C.fit(a6, keep6, cols, names)
            out["h6"] = {"listed": finish_row(f6, "treat_x_listed", f"{lab}_h6", delta, "less"), "n": f6.n, "G": f6.G,
                         "treated_card_stacks": len({(s, c) for s, c, t in zip(a6["stack"], a6["card"], a6["treat"]) if t})}
            say(f"  [{name}] H6 listed {out['h6']['listed']['beta']:+.4f}, p {out['h6']['listed']['p_two']:.4f}")
    except Exception as ex:                                  # one failed variant must not end an overnight run
        out["error"] = f"{type(ex).__name__}: {ex}"
        say(f"  [{name}] ERROR {out['error']}")
    finally:
        C.MODS = mods_saved
    out["sample_log"] = log
    return out


VARIANTS = [
    ("base", {}, "bc6"),
    ("oct_ref_cut", {"oct_cut": True}, "b"),
    ("no_next_list_cut", {"no_next": True}, "bc"),
    ("every_printing", {"supply": "every_printing"}, "bc6"),
    ("plain_literal", {"plain": "literal"}, "bc6"),
    ("plain_regular", {"plain": "regular"}, "bc6"),
    ("unweighted", {"weights": "unweighted"}, "bc6"),
    ("wing", {"weights": "wing"}, "bc6"),
    ("pooled_segment", {"pooled": True}, "bc6"),
    ("play60_dropped", {"play60_dropped": True}, "b6"),
    ("play60_8wk", {"play60_days": 56}, "b6"),
    ("last_point", {"last_point": True}, "bc6"),
    ("min80", {"min80": True}, "bc6"),
    ("drop_sway", {"drop_sway": True}, "b"),
    ("h4_no_short", {"h4_no_short": True}, "c"),
    ("launch_added", {"launch_added": True}, "b"),
    ("h6_no_launch", {"h6_no_launch": True}, "6"),
]


# ============================================================================== Rambachan & Roth
def rr_bounds(D):
    log = []
    a = build_primary(D, log, C.PRIMARY).arrays()
    k, treat, d_ = a["k"], a["treat"], a["dir"].astype(str)
    horizons = {P.STACK_TAG[e]: D.horizon(e) for e in C.PRIMARY}
    H = {}
    for d in ("add", "rem"):
        sd = {s for s, t, dd in zip(a["stack"], treat, d_) if t and dd == d}
        H[d] = min(horizons[s] for s in sd) if sd else 0
    cols, names = [], []
    for d in ("add", "rem"):
        isd = (treat == 1) & (d_ == d)
        for j in sorted(set(k[isd & (k >= -9)])):
            cols.append((isd & (k == j)).astype(float))
            names.append(f"{d}_k{j:+d}")
    fa = C.fit(a, np.ones(len(k), bool), cols + [a["play60"]], names + ["play60"])
    out = {}
    for d in ("add", "rem"):
        lags = [f"{d}_k{j:+d}" for j in range(H[d]) if f"{d}_k{j:+d}" in names]
        leads = [f"{d}_k{j:+d}" for j in range(-9, 0) if f"{d}_k{j:+d}" in names]
        if not lags or f"{d}_k-1" not in names:
            out[d] = {"note": "no lags or no week -1 in model (a)"}
            continue
        R = np.zeros((1, len(fa.names)))
        for nm in lags:
            R[0, fa.names.index(nm)] += 1 / len(lags)
        R[0, fa.names.index(f"{d}_k-1")] -= 1
        th = fa.combo(R, f"rob_rr_{d}")
        b = [0.0] + [fa.coef(nm)[0] for nm in leads]          # reference (pre-window) = 0, then k = -9..-1
        dpre = float(max(abs(x - y) for x, y in zip(b[1:], b[:-1])))
        mean_steps = float(np.mean([j + 1 for j in range(len(lags))]))
        rows = {}
        for m in MBAR:
            B = m * dpre * mean_steps
            rows[str(m)] = {"bias_bound": B, "identified_set": (th["beta"] - B, th["beta"] + B),
                            "robust_ci95": (th["ci95"][0] - B, th["ci95"][1] + B)}
        out[d] = {"H": H[d], "lags_used": len(lags), "theta_rel_k-1": th, "max_pre_step": dpre, "mbar": rows}
    return out


# ============================================================================== placebo permutation
def perm_test(fit_one, real_cards, donors, segment, delta_label, rng):
    """fit_one(card, role) -> estimate or None. Per segment with J >= 39: mean of real single-card estimates vs
    9,999 same-size random subsets of donor single-card estimates (two-sided on |mean|)."""
    if SMOKE:
        real_cards, donors = real_cards[:SMOKE], donors[:SMOKE]
    est_real = {c: fit_one(c, "treated") for c in real_cards}
    est_don = {c: fit_one(c, "donor") for c in donors}
    out = {"fits_failed": {"treated": [c for c, v in est_real.items() if v is None],
                           "donors": sum(1 for v in est_don.values() if v is None)}, "segments": {}}
    for g in ("RL", "nonRL"):
        rv = np.array([v for c, v in est_real.items() if v is not None and segment[c] == g])
        dv = np.array([v for c, v in est_don.items() if v is not None and segment[c] == g])
        r = {"n_treated": int(len(rv)), "J": int(len(dv))}
        if len(rv) and len(dv) >= J_MIN and len(dv) >= len(rv):
            m = float(rv.mean())
            sims = np.array([dv[rng.choice(len(dv), len(rv), replace=False)].mean() for _ in range(PERM_REPS)])
            r.update({"real_mean": m, "donor_mean": float(dv.mean()), "donor_sd": float(dv.std(ddof=1)),
                      "p_perm_two": float(np.mean(np.abs(sims) >= abs(m)))})
        else:
            r["note"] = f"not run: needs >= {J_MIN} donor estimates and >= 1 treated card in the segment"
        out["segments"][g] = r
    return out


def permutation(D):
    out = {}
    seg = D.segment
    rng = np.random.default_rng(E.seed_for("rob_permutation"))
    log = []
    a = build_primary(D, log, C.PRIMARY).arrays()
    k, t0, d_ = a["k"], a["treat"], a["dir"].astype(str)
    hc = a["hc"].astype(float)
    card, stack = a["card"].astype(str), a["stack"].astype(str)
    horizons = {P.STACK_TAG[e]: D.horizon(e) for e in C.PRIMARY}
    for d in ("add", "rem"):
        st_d = {s for s, t, dd in zip(stack, t0, d_) if t and dd == d}
        Hd = min(horizons[s] for s in st_d)
        in_st = np.isin(stack, list(st_d))
        base = in_st & (t0 == 0)
        real = sorted(set(card[(t0 == 1) & (d_ == d)]))
        donors = sorted(set(card[base]))

        def fit_one(c, role, d=d, Hd=Hd, base=base, in_st=in_st):
            fl = (card == c) & ((t0 == 0) & in_st if role == "donor" else (t0 == 1) & (d_ == d))
            keep = (base | fl) & (~fl | (k < np.minimum(Hd, hc)))
            if not (fl & keep & (k >= 0)).any():
                return None
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    f = C.fit(a, keep, [(fl & (k >= -9) & (k <= -1)).astype(float), (fl & (k >= 0)).astype(float),
                                        a["play60"]], ["lead", "post", "play60"])
                return f.coef("post")[0]
            except np.linalg.LinAlgError:
                return None
        say(f"  permutation {d}: {len(real)} treated cards, {len(donors)} donors …")
        out[d] = {"H": Hd, **perm_test(fit_one, real, donors, seg, d, rng)}

    a4 = C.build_h4(D, log).arrays()
    c4, t4 = a4["card"].astype(str), a4["treat"]
    real4, don4 = sorted(set(c4[t4 == 1])), sorted(set(c4[t4 == 0]))
    a4["cell"] = np.char.add(np.char.add(a4["k"].astype(str), "|"), a4["seg"].astype(str))

    def fit4(c, role):
        fl = (c4 == c) & ((t4 == 0) if role == "donor" else (t4 == 1))
        keep = (t4 == 0) | fl
        pr = (fl & (a4["k"] >= a4["off"])).astype(float)
        if not pr[keep].any():
            return None
        try:
            return C.fit(a4, keep, [pr], ["pr"]).coef("pr")[0]
        except np.linalg.LinAlgError:
            return None
    say(f"  permutation H4: {len(real4)} treated cards, {len(don4)} donors …")
    out["h4"] = perm_test(fit4, real4, don4, seg, "h4", rng)

    a6 = C.build_h6(D, log).arrays()
    c6, t6 = a6["card"].astype(str), a6["treat"]
    real6, don6 = sorted(set(c6[t6 == 1])), sorted(set(c6[t6 == 0]))

    def fit6(c, role):
        fl = (c6 == c) & ((t6 == 0) if role == "donor" else (t6 == 1))
        keep = (t6 == 0) | fl
        li = (fl & (a6["k"] >= 0)).astype(float)
        if not li[keep].any():
            return None
        try:
            return C.fit(a6, keep, [li, a6["play60"]], ["listed", "play60"]).coef("listed")[0]
        except np.linalg.LinAlgError:
            return None
    say(f"  permutation H6: {len(real6)} treated cards, {len(don6)} donors …")
    out["h6"] = perm_test(fit6, real6, don6, seg, "h6", rng)
    return out


# ============================================================================== report
def fmt_row(r, extra=""):
    if not r:
        return "— | — | — | —"
    ci = r.get("ci90", (float("nan"), float("nan")))
    return f"{r['beta']:+.4f} ({C.pct(r['beta'])}) | {r['p_two']:.4f} | [{ci[0]:+.4f}, {ci[1]:+.4f}] | {extra}"


def write_md(out, day, delta, conf):
    L = [f"# Robustness (PREREG 24) — run {day}", "",
         f"Δ = {delta}. All results carry the 19e flag (positive control failed validation). Readings: DEVIATIONS, "
         "clarifications 2026-12-14 (robustness). Intervals: 90% equal-tailed WCR (what H3, H4b and H6b read).", "",
         "## Variants", "",
         "| Variant | H_add / H_rem | H1 p | post_add (H3): b | WCR p | 90% | p(< Δ) | post_rem: b | H4 net: b | p | TOST Δ | "
         "H6 listed: b | p | p(< Δ) |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for name, v in out["variants"].items():
        if "error" in v:
            L.append(f"| {name} | error: {v['error']} |" + " |" * 12)
            continue
        b, c, h = v.get("b", {}), v.get("c", {}), v.get("h6", {})
        pa, pr = b.get("post_add"), b.get("post_rem")
        net, li = c.get("net"), h.get("listed")
        cells = [name,
                 f"{b['H_dir']['add']} / {b['H_dir']['rem']}" if b else "—",
                 f"{b['H1']['p']:.4f}" if b else "—",
                 f"{pa['beta']:+.4f} ({C.pct(pa['beta'])})" if pa else "—",
                 f"{pa['p_two']:.4f}" if pa else "—",
                 f"[{pa['ci90'][0]:+.4f}, {pa['ci90'][1]:+.4f}]" if pa else "—",
                 f"{pa['p_less_delta']:.4f}" if pa else "—",
                 f"{pr['beta']:+.4f}" if pr else "—",
                 f"{net['beta']:+.4f}" if net else "—",
                 f"{net['p_two']:.4f}" if net else "—",
                 str(net["tost_delta"]["equivalent"]) if net else "—",
                 f"{li['beta']:+.4f} ({C.pct(li['beta'])})" if li else "—",
                 f"{li['p_two']:.4f}" if li else "—",
                 f"{li['p_less_delta']:.4f}" if li else "—"]
        L.append("| " + " | ".join(cells) + " |")
    if out.get("reproduction"):
        L += ["", f"Reproduction check (`base` vs `{out['reproduction']['file']}`): {out['reproduction']['result']}"]
    if conf:
        L += ["", "## Δ/2 and 2Δ (from the confirmatory run)", "", "| Test | Δ/2 | Δ | 2Δ |", "|---|---|---|---|"]
        h3 = conf["model_b"].get("H3_p_less")
        if h3:
            L.append(f"| H3 p(post_add < bound) | {h3['half_delta']:.4f} | {h3['delta']:.4f} | {h3['two_delta']:.4f} |")
        if conf.get("model_c"):
            t = conf["model_c"]["H4b_TOST"]
            L.append(f"| H4b equivalent | {t['half_delta']['equivalent']} | {t['delta']['equivalent']} | "
                     f"{t['two_delta']['equivalent']} |")
        h6 = conf["model_c2"]["H6b_p_less"]
        L.append(f"| H6b p(listed < bound) | {h6['half_delta']:.4f} | {h6['delta']:.4f} | {h6['two_delta']:.4f} |")
        L += ["", "H6 by cohort: see confirmatory report (estimates)."]
    if out.get("rr"):
        L += ["", "## Rambachan & Roth (2023) relative magnitudes, pooled post effect relative to week −1", "",
              "Plug-in bound: B = M̄ × (largest pre-period step) × mean(j + 1) over post weeks j; robust interval = WCR "
              "95% interval widened by B (DEVIATIONS reading).", "",
              "| Direction | H | θ (post − week −1) | 95% | max pre step | M̄ | bound | identified set | robust 95% |",
              "|---|---|---|---|---|---|---|---|---|"]
        for d, r in out["rr"].items():
            if "note" in r:
                L.append(f"| {d} | {r['note']} |" + " |" * 7)
                continue
            th = r["theta_rel_k-1"]
            for m, x in r["mbar"].items():
                L.append(f"| {d} | {r['H']} | {th['beta']:+.4f} | [{th['ci95'][0]:+.4f}, {th['ci95'][1]:+.4f}] | "
                         f"{r['max_pre_step']:.4f} | {m} | {x['bias_bound']:.4f} | "
                         f"[{x['identified_set'][0]:+.4f}, {x['identified_set'][1]:+.4f}] | "
                         f"[{x['robust_ci95'][0]:+.4f}, {x['robust_ci95'][1]:+.4f}] |")
    if out.get("permutation"):
        L += ["", "## Placebo-permutation inference (each donor in turn as a fake treated card)", "",
              "Per segment with J ≥ 39: mean of the real cards' single-card estimates against 9,999 same-size random "
              "subsets of the donors' single-card estimates; two-sided on |mean|.", "",
              "| Test | Segment | Treated | J | Real mean | Donor mean | Donor SD | Permutation p |", "|---|---|---|---|---|---|---|---|"]
        for tname, r in out["permutation"].items():
            for g, s in r["segments"].items():
                if "p_perm_two" in s:
                    L.append(f"| {tname} | {g} | {s['n_treated']} | {s['J']} | {s['real_mean']:+.4f} | {s['donor_mean']:+.4f} | "
                             f"{s['donor_sd']:.4f} | {s['p_perm_two']:.4f} |")
                else:
                    L.append(f"| {tname} | {g} | {s['n_treated']} | {s['J']} | — | — | — | {s['note']} |")
    (C.OUT / f"robustness_{day}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


def reproduction(base, conf, cf):
    if not conf or "b" not in base:
        return None
    pairs = [("post_add", base["b"].get("post_add", {}).get("beta"), conf["model_b"]["terms"].get("post_add", {}).get("beta")),
             ("H6 listed", base.get("h6", {}).get("listed", {}).get("beta"), conf["model_c2"]["terms"]["treat_x_listed"]["beta"])]
    if conf.get("model_c") and base.get("c"):
        pairs.append(("H4 net", base["c"]["net"]["beta"], conf["model_c"]["H4a"]["beta"]))
    bad = [f"{n}: {x} vs {y}" for n, x, y in pairs if x is None or y is None or abs(x - y) > 1e-9]
    return {"file": cf, "result": "identical estimates" if not bad else "DIFFERS — " + "; ".join(bad)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-permutation", action="store_true")
    ap.add_argument("--skip-rr", action="store_true")
    ap.add_argument("--only", default="", help="comma list of variant names")
    ap.add_argument("--smoke", action="store_true", help="code check: base variant, R&R, a 3-donor permutation; "
                    "writes robustness_smoke_<date>.*")
    args = ap.parse_args()
    global PERM_REPS, J_MIN, SMOKE
    if args.smoke:
        PERM_REPS, J_MIN, SMOKE = 99, 1, 3
    delta = C.read_delta()
    say(f"Phase E step 4 — robustness (PREREG 24). Δ = {delta}.")
    D = S.Data(gc=True, say=say)
    if D.list_events[-1] <= FEB:
        say("NOTE: timeline.csv has no list event after 2026-02-09; confirm.py's runs had the 2026-12-14 update.")
    cfs = sorted(C.OUT.glob("confirmatory_*.json"))
    conf = json.loads(cfs[-1].read_text(encoding="utf-8")) if cfs else None
    out = {"rule": "PREREG 24 (prereg-v1); DEVIATIONS clarifications 2026-12-14 (robustness)", "run_date": S.today(),
           "delta": delta, "flag_19e": "positive control FAILED validation (19e)", "variants": {}}
    only = {x.strip() for x in args.only.split(",") if x.strip()}
    for name, opts, which in VARIANTS:
        if (only and name not in only) or (args.smoke and name != "base"):
            continue
        say(f"Variant {name} …")
        out["variants"][name] = run_variant(variant_data(D, opts), name, opts, delta, which)
    if "base" in out["variants"]:
        out["reproduction"] = reproduction(out["variants"]["base"], conf, cfs[-1].name if cfs else None)
        if out["reproduction"]:
            say(f"Reproduction check: {out['reproduction']['result']}")
    day = S.today() + ("_smoke" if args.smoke else "")
    C.OUT.mkdir(parents=True, exist_ok=True)

    def save(stage):                                       # written after every stage, so a late failure loses nothing
        (C.OUT / f"robustness_{day}.json").write_text(json.dumps(out, indent=2, default=str) + "\n", encoding="utf-8",
                                                      newline="\n")
        write_md(out, day, delta, conf)
        say(f"  saved after {stage}: results/phase_e/robustness_{day}.md/.json")
    save("variants")
    for key, skip, fn, msg in (("rr", args.skip_rr, rr_bounds, "Rambachan & Roth bounds …"),
                               ("permutation", args.skip_permutation, permutation, "Placebo-permutation inference (long) …")):
        if skip or only:
            continue
        say(msg)
        try:
            out[key] = fn(D)
        except Exception as ex:
            out[key + "_error"] = f"{type(ex).__name__}: {ex}"
            say(f"  ERROR in {key}: {out[key + '_error']}")
        save(key)
    say(f"Done. Commit results/phase_e/robustness_{day}.md and .json. All results carry the 19e flag.")


if __name__ == "__main__":
    main()
