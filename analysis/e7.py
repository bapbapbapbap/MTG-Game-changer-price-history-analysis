"""Exploratory addition E7 (DEVIATIONS 2026-12-15, plan committed before this code): listed cards against donors that had
been growing as fast before the event.

  python analysis/e7.py

  (a) the model without moderators; (b) plus growth x Post for every card, by stack; (c) donors matched on growth.
  Samples: additions (weeks 0-16) and H6 (whole time on the list). Then (a) and (b) at item 21's fake dates.
Uses the data already on the laptop (no downloads). Writes results/phase_e/e7_<date>.md and .json (no prices).
"""
import copy
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import confirm as C  # noqa: E402
import placebo_power as PP  # noqa: E402
import stacks as S  # noqa: E402
from play60 import Play60  # noqa: E402

MIN_BASE, N_MATCH = 26, 5


def say(*a):
    print(*a, flush=True)


def growth(a):
    """(G per row, {(stack, card): (G, treated, segment)}); NaN where the baseline has under MIN_BASE distinct weeks."""
    key = np.char.add(np.char.add(a["stack"].astype(str), "|"), a["card"].astype(str))
    uk, inv = np.unique(key, return_inverse=True)
    G, info = np.full(len(key), np.nan), {}
    order = np.argsort(inv, kind="stable")
    for j, idx in enumerate(np.split(order, np.cumsum(np.bincount(inv))[:-1])):
        base = idx[a["k"][idx] < -9]
        k, y, u = a["k"][base].astype(float), a["y"][base], a["unit"][base]
        if len(set(k)) < MIN_BASE:
            continue
        _, ui = np.unique(u, return_inverse=True)
        n = np.bincount(ui)
        kd, yd = k - (np.bincount(ui, k) / n)[ui], y - (np.bincount(ui, y) / n)[ui]
        g = 52 * float(kd @ yd / (kd @ kd))
        G[idx] = g
        info[uk[j]] = (g, int(a["treat"][idx[0]]), str(a["seg"][idx[0]]), str(a["stack"][idx[0]]))
    return G, info


def masks(a, kind):
    """(rows kept, lead mask, post mask) for every card: the sample's windows by week, treated and donors alike."""
    k, t = a["k"], a["treat"] == 1
    if kind == "h6":
        return np.ones(len(k), bool), np.zeros(len(k), bool), k >= 0
    end = np.where(t, np.minimum(C.FROZEN_H["add"], a["hc"].astype(float)), np.inf)
    return k < end, (k >= -9) & (k <= -1), k >= 0


def cols_a(a, kind, lead, post):
    t = a["treat"] == 1
    c, n = [(t & post).astype(float)], ["listing"]
    if kind == "add":
        c, n = c + [(t & lead).astype(float)], n + ["lead"]
    return c + [a["play60"]], n + ["play60"]


def cols_g(a, G, keep, kind, lead, post):
    c, n = [], []
    for s in sorted(set(a["stack"][keep].astype(str))):
        m = a["stack"].astype(str) == s
        c.append(np.where(m & post, G, 0.0))
        n.append(f"growth_post|{s}")
        if kind == "add":
            c.append(np.where(m & lead, G, 0.0))
            n.append(f"growth_lead|{s}")
    return c, n


def match_weights(a, info):
    cnt = Counter()
    for key, (g, t, seg, stack) in info.items():
        if t:
            pool = sorted((abs(v[0] - g), k2) for k2, v in info.items() if not v[1] and v[2] == seg and v[3] == stack)
            for _, k2 in pool[:N_MATCH]:
                cnt[k2] += 1
    key = np.char.add(np.char.add(a["stack"].astype(str), "|"), a["card"].astype(str))
    uk, inv = np.unique(key, return_inverse=True)
    f = np.array([1.0 if info.get(u, (0, 0))[1] else cnt.get(u, 0) / N_MATCH for u in uk])
    return a["w"] * f[inv], len(cnt)


def row(f, label, delta):
    r = f.row("listing", label, ci=("95", "90"))
    r["p_less_delta"] = f.test(["listing"], delta, "less", label)["p"]
    r["p_less_half_delta"] = f.test(["listing"], delta / 2, "less", label)["p"]
    return {**r, "n": f.n, "G": f.G}


def sample(a, kind, delta):
    G, info = growth(a)
    keep, lead, post = masks(a, kind)
    keep &= np.isfinite(G)
    G0 = np.where(np.isfinite(G), G, 0.0)
    ca, na = cols_a(a, kind, lead, post)
    cg, ng = cols_g(a, G0, keep, kind, lead, post)
    out = {"growth": {}}
    by = defaultdict(lambda: ([], []))
    for g, t, seg, s in info.values():
        by[s][0 if t else 1].append(g)
    for s, (t, d) in sorted(by.items()):
        out["growth"][s] = {"treated": len(t), "treated_mean": float(np.mean(t)) if t else None, "donors": len(d),
                            "donor_mean": float(np.mean(d)) if d else None, "donor_sd": float(np.std(d, ddof=1)) if len(d) > 1 else None}
    fa = C.fit(a, keep, ca, na)
    out["a"] = row(fa, f"e7_{kind}_a", delta)
    fb = C.fit(a, keep, ca + cg, na + ng)
    out["b"] = row(fb, f"e7_{kind}_b", delta)
    out["b_growth"] = {n: dict(zip(("beta", "se_cr1"), fb.coef(n))) for n in ng}
    w, nd = match_weights(a, info)
    out["c"] = {**row(C.fit(a, keep & (w > 0), ca, na, weights=w), f"e7_{kind}_c", delta), "donor_stacks": nd}
    for m in "abc":
        say(f"  {kind} ({m}): {out[m]['beta']:+.4f}, p {out[m]['p_two']:.4f}")
    return out


def placebo(D, kind, tc):
    W = copy.copy(D)
    W.play60 = Play60(early=True)
    first, weeks = (C.dt.date(2023, 1, 3), 17) if kind == "add" else (C.dt.date(2022, 1, 4), 52)
    res = []
    for e in PP.fake_dates(first, weeks):
        if kind == "h6":
            R = C.build_h6(W, [], fake=e, listed_weeks=52)
        else:
            R = S.Rows()
            for card in tc + sorted(W.donor_seg):
                if card in W.donor_seg:
                    w, _, why = W.clean_donor(card, e)
                else:
                    w = W.windows(card, e)
                    why = w["drop"]
                rows = None if why else W.card_stack_rows(card, e, w)
                if rows:
                    t = card not in W.donor_seg
                    R.add("pl", card, W.segment[card], rows, int(t), hc=min(17, len(w["post"])) if t else 0)
        a = R.arrays()
        G, info = growth(a)
        keep, lead, post = masks(a, kind)
        r = {"date": str(e), "treated": sum(v[1] for v in info.values())}
        ca, na = cols_a(a, kind, lead, post)
        if kind == "h6":
            r["registered"] = C.fit(a, keep, ca, na).coef("listing")[0]
        keep &= np.isfinite(G)
        G0 = np.where(np.isfinite(G), G, 0.0)
        cg, ng = cols_g(a, G0, keep, kind, lead, post)
        if r["treated"]:
            r["a"] = C.fit(a, keep, ca, na).coef("listing")[0]
            fb = C.fit(a, keep, ca + cg, na + ng)
            r["b"] = fb.coef("listing")[0]
            r["growth_post"] = fb.coef(next(n for n in ng if n.startswith("growth_post")))[0]
            say(f"  {kind} {e}: treated {r['treated']}, (a) {r['a']:+.4f}, (b) {r['b']:+.4f}, growth {r['growth_post']:+.3f}")
        res.append(r)
    out = {"dates": res}
    for m in ("a", "b", "growth_post"):
        x = [r[m] for r in res if m in r]
        yr = defaultdict(list)
        for r in res:
            if m in r:
                yr[r["date"][:4]].append(r[m])
        out[m] = {"n": len(x), "mean": float(np.mean(x)), "sd": float(np.std(x, ddof=1)),
                  "by_year": {y: {"n": len(v), "mean": float(np.mean(v))} for y, v in sorted(yr.items())}}
    return out


def report(o):
    p = C.pct
    L = [f"# Exploratory E7 — listed cards against donors that had been growing as fast (run {o['run_date']})", "",
         "Exploratory (DEVIATIONS E7; plan committed before code). No verdict changes. All results carry the 19e flag.", "",
         "(a) model without moderators; (b) plus growth × Post by stack; (c) donors matched on growth. "
         f"Card-stacks with at least {MIN_BASE} baseline weeks.", ""]
    for kind, title in (("add", "Additions, weeks 0–16"), ("h6", "Whole time on the list (H6)")):
        q = o[kind]
        L += [f"## {title}", "", "| Fit | b | % | WCR p | 95% | 90% | p(< Δ) | p(< Δ/2) | cards |", "|---|---|---|---|---|---|---|---|---|"]
        for m in "abc":
            r = q[m]
            L.append(f"| ({m}) | {r['beta']:+.4f} | {p(r['beta'])} | {r['p_two']:.4f} | [{r['ci95'][0]:+.4f}, {r['ci95'][1]:+.4f}] | "
                     f"[{r['ci90'][0]:+.4f}, {r['ci90'][1]:+.4f}] | {r['p_less_delta']:.4f} | {r['p_less_half_delta']:.4f} | {r['G']} |")
        L += ["", "| Stack | Listed cards | mean growth | Donors | mean growth | SD | growth × Post (se) |", "|---|---|---|---|---|---|---|"]
        for s, g in q["growth"].items():
            c = q["b_growth"].get(f"growth_post|{s}")
            L.append(f"| {s} | {g['treated']} | " + (f"{g['treated_mean']:+.3f}" if g["treated"] else "—") +
                     f" | {g['donors']} | {g['donor_mean']:+.3f} | {g['donor_sd']:.3f} | " + (f"{c['beta']:+.3f} ({c['se_cr1']:.3f}) |" if c else "— |"))
        f = q["fake"]
        L += ["", "Fake dates:", "", "| Fit | n | Mean | % | SD | By year |", "|---|---|---|---|---|---|"]
        for m in ("a", "b", "growth_post"):
            r = f[m]
            L.append(f"| {m} | {r['n']} | {r['mean']:+.4f} | {p(r['mean']) if m != 'growth_post' else '—'} | {r['sd']:.4f} | " +
                     "; ".join(f"{y}: {v['mean']:+.4f} ({v['n']})" for y, v in r["by_year"].items()) + " |")
        L.append("")
    return "\n".join(L) + "\n"


def main():
    delta = C.read_delta()
    say(f"E7 (exploratory). Δ = {delta}.")
    D = S.Data(gc=True, say=say)
    out = {"rule": "DEVIATIONS E7 (2026-12-15), exploratory", "run_date": S.today(), "delta": delta,
           "flag_19e": "positive control FAILED validation (19e)"}
    a = C.build_primary(D, []).arrays()
    use = a["dir"].astype(str) != "rem"
    a = {c: v[use] for c, v in a.items()}
    tc = sorted(set(a["card"][a["treat"] == 1].astype(str)))
    st = sorted(set(a["stack"][a["treat"] == 1].astype(str)))            # a stack with no addition says nothing here
    use = np.isin(a["stack"].astype(str), st)
    a = {c: v[use] for c, v in a.items()}
    say("Additions …")
    out["add"] = sample(a, "add", delta)
    say("Whole time on the list …")
    out["h6"] = sample(C.build_h6(D, []).arrays(), "h6", delta)
    say("Fake dates, additions …")
    out["add"]["fake"] = placebo(D, "add", tc)
    say("Fake dates, H6 …")
    out["h6"]["fake"] = placebo(D, "h6", tc)
    stem = C.OUT / f"e7_{S.today()}"
    stem.with_suffix(".json").write_text(json.dumps(out, indent=2, default=str) + "\n", encoding="utf-8", newline="\n")
    stem.with_suffix(".md").write_text(report(out), encoding="utf-8", newline="\n")
    say("\n" + report(out))
    say(f"Wrote results/phase_e/{stem.name}.md and .json (commit both).")


if __name__ == "__main__":
    main()
