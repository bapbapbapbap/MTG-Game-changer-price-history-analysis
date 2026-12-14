"""Exploratory E4 (DEVIATIONS 2026-12-14, plan committed f90d3eb before this code): placebo-referenced reading of H6
and H3. Exploratory; no confirmatory test, verdict or rule changes on its basis.

  python analysis/e4.py

Reads the latest results/phase_e/placebo_power_<date>.json and confirmatory_<date>.json (run both first).
  1. Placebo-referenced estimates: H6 (Treat x Listed, c2), post_add (H3, model b) and post_rem (model b), each minus
     the mean of that direction's placebo estimates; one-sided placebo p = share of placebo estimates at or above the
     real one (at or below for a negative real estimate). The short-window placebo fits are moderator-free; model (b)'s
     moderators are centred at the treated mean, so post_d is the effect at the mean moderator values.
  2. Dependence of the placebo estimates (descriptive): lag-1 autocorrelation rho of each series in fake-date order
     (fake dates without an estimate are skipped), n_eff = n(1 - rho)/(1 + rho), MDE with the SD divided by
     sqrt(1 - 2 rho/(n - 1)) as planned, and (DEVIATIONS clarification 2026-12-14, before E4 ran) by the exact AR(1)
     factor sqrt(1 - 2/(n(n-1)) * sum_k (n-k) rho^k), since the planned first-order factor understates the bias at
     high rho.
  3. Pre-listing trend: model (c2) as frozen (Treat x Listed, moderators, Play60) plus one linear time trend per treated
     card-stack (column = k on that card-stack's rows, 0 elsewhere), as E2 2b did for the positive control; WCR test and
     95% interval on Treat x Listed (label e4_trend).
Writes results/phase_e/e4_<date>.md and .json (estimates and counts; no prices).
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import confirm as C  # noqa: E402
import stacks as S  # noqa: E402


def say(*a):
    print(*a, flush=True)


def latest(prefix):
    fs = sorted(C.OUT.glob(f"{prefix}_*.json"))
    if not fs:
        sys.exit(f"No results/phase_e/{prefix}_*.json: run analysis/{prefix.split('_')[0]}*.py first.")
    return fs[-1], json.loads(fs[-1].read_text(encoding="utf-8"))


def pct(x):
    return f"{100 * (math.exp(x) - 1):+.1f}%"


def placebo_ref(real, est):
    est = np.asarray(est, float)
    m = float(np.mean(est))
    share = float(np.mean(est >= real)) if real >= 0 else float(np.mean(est <= real))
    return {"real": real, "placebo_mean": m, "real_minus_mean": real - m, "placebo_p_one_sided": share,
            "side": "at or above" if real >= 0 else "at or below", "n_placebo": int(len(est))}


def dependence(est):
    x = np.asarray(est, float)
    n = len(x)
    out = {"n": n}
    if n < 3:
        return out
    xc = x - x.mean()
    rho = float(np.sum(xc[1:] * xc[:-1]) / np.sum(xc * xc))
    sd = float(np.std(x, ddof=1))
    f1 = 1 - 2 * rho / (n - 1)
    fx = 1 - 2 / (n * (n - 1)) * sum((n - k) * rho ** k for k in range(1, n))
    out.update({"rho1": rho, "n_eff": n * (1 - rho) / (1 + rho), "sd": sd, "mde": 2.8 * sd})
    for key, f in (("first_order", f1), ("exact_ar1", fx)):
        if f > 0:
            s = sd / math.sqrt(f)
            out[key] = {"factor": f, "sd": s, "mde": 2.8 * s}
        else:
            out[key] = {"factor": f, "sd": None, "mde": None, "note": "factor <= 0: correction undefined"}
    return out


def main():
    pf, pl = latest("placebo_power")
    cf, cr = latest("confirmatory")
    delta = cr["delta"]
    say(f"E4 (exploratory). Placebo: {pf.name}; confirmatory: {cf.name}. Δ = {delta}.")
    out = {"rule": "DEVIATIONS E4 2026-12-14 (exploratory)", "run_date": S.today(), "delta": delta,
           "inputs": [pf.name, cf.name], "flag_19e": "positive control FAILED validation (19e)"}

    series = {"add": [r["beta"] for r in pl["short"]["add"]["dates"] if "beta" in r],
              "rem": [r["beta"] for r in pl["short"]["rem"]["dates"] if "beta" in r],
              "h6": [r["beta"] for r in pl["h6"]["dates"] if "beta" in r]}
    tb = cr["model_b"]["terms"]
    real = {"add": tb["post_add"]["beta"] if "post_add" in tb else None,
            "rem": tb["post_rem"]["beta"] if "post_rem" in tb else None,
            "h6": cr["model_c2"]["terms"]["treat_x_listed"]["beta"]}

    say("1. Placebo-referenced estimates; 2. dependence …")
    out["placebo_ref"], out["dependence"] = {}, {}
    for d in ("add", "rem", "h6"):
        if real[d] is not None and series[d]:
            out["placebo_ref"][d] = placebo_ref(real[d], series[d])
        out["dependence"][d] = dependence(series[d])

    say("3. H6 with a linear trend per treated card-stack …")
    D = S.Data(gc=True, say=say)
    log = []
    a6 = C.build_h6(D, log).arrays()
    listed = (a6["treat"] == 1) & (a6["k"] >= 0)
    keep6 = np.ones(len(listed), bool)
    mc, mn, _ = C.moderator_columns(a6, listed, "listed", keep6)
    mn = [nm.replace("post_listed_x_", "listed_x_") for nm in mn]
    cs = np.char.add(np.char.add(a6["stack"].astype(str), "|"), a6["card"].astype(str))
    tcs = sorted(set(cs[a6["treat"] == 1]))
    trends = [np.where(cs == x, a6["k"], 0).astype(float) for x in tcs]
    names = ["treat_x_listed"] + mn + ["play60"]
    f0 = C.fit(a6, keep6, [listed.astype(float)] + mc + [a6["play60"]], names)
    f = C.fit(a6, keep6, [listed.astype(float)] + mc + [a6["play60"]] + trends,
              names + [f"trend{i}" for i in range(len(tcs))])
    b0, _ = f0.coef("treat_x_listed")
    out["trend"] = {"without_trends_beta": b0, "with_trends": f.row("treat_x_listed", "e4_trend", ci=("95",)),
                    "n_trends": len(tcs), "n": f.n, "G": f.G}

    day = S.today()
    C.OUT.mkdir(parents=True, exist_ok=True)
    (C.OUT / f"e4_{day}.json").write_text(json.dumps(out, indent=2, default=str) + "\n", encoding="utf-8", newline="\n")
    lab = {"add": "Additions (post_add, H3)", "rem": "Removals (post_rem)", "h6": "H6 (Treat × Listed)"}
    L = [f"# Exploratory E4 — placebo-referenced H6 and H3 (run {day})", "",
         "Exploratory (DEVIATIONS E4, 2026-12-14; plan committed before code). No confirmatory test or verdict changes. "
         f"All results carry the 19e flag. Inputs: `{pf.name}`, `{cf.name}`. Δ = {delta}.", "",
         "## 1. Real estimate against the placebo estimates", "",
         "| Test | Real b | Placebo mean | Real − mean | % | Placebo p (one-sided) | Placebo n |", "|---|---|---|---|---|---|---|"]
    for d, r in out["placebo_ref"].items():
        L.append(f"| {lab[d]} | {r['real']:+.4f} | {r['placebo_mean']:+.4f} | {r['real_minus_mean']:+.4f} | "
                 f"{pct(r['real_minus_mean'])} | {r['placebo_p_one_sided']:.3f} ({r['side']}) | {r['n_placebo']} |")
    L += ["", "## 2. Dependence of the placebo estimates (descriptive)", "",
          "| Series | n | ρ₁ | n_eff | SD | MDE | MDE, first-order (planned) | MDE, exact AR(1) |", "|---|---|---|---|---|---|---|---|"]
    for d, r in out["dependence"].items():
        if "rho1" not in r:
            L.append(f"| {lab[d]} | {r['n']} | — | — | — | — | — | — |")
            continue
        fm = lambda z: f"{z['mde']:.4f}" if z["mde"] is not None else "undefined"  # noqa: E731
        L.append(f"| {lab[d]} | {r['n']} | {r['rho1']:+.3f} | {r['n_eff']:.1f} | {r['sd']:.4f} | {r['mde']:.4f} | "
                 f"{fm(r['first_order'])} | {fm(r['exact_ar1'])} |")
    t = out["trend"]["with_trends"]
    L += ["", "## 3. H6 with a linear trend per treated card-stack", "",
          f"Treat × Listed without trends {out['trend']['without_trends_beta']:+.4f}; with {out['trend']['n_trends']} "
          f"card-stack trends {t['beta']:+.4f} ({pct(t['beta'])}), WCR p {t['p_two']:.4f}, "
          f"95% [{t['ci95'][0]:+.4f}, {t['ci95'][1]:+.4f}]. Rows {out['trend']['n']:,}, clusters {out['trend']['G']}."]
    (C.OUT / f"e4_{day}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    for d, r in out["placebo_ref"].items():
        say(f"{d}: real {r['real']:+.4f} − placebo mean {r['placebo_mean']:+.4f} = {r['real_minus_mean']:+.4f}; "
            f"placebo p {r['placebo_p_one_sided']:.3f}")
    for d, r in out["dependence"].items():
        if "rho1" in r:
            ex = r["exact_ar1"]["mde"]
            say(f"{d}: rho1 {r['rho1']:+.3f}, n_eff {r['n_eff']:.1f}, MDE {r['mde']:.4f} → exact AR(1) "
                f"{'undefined' if ex is None else f'{ex:.4f}'}")
    say(f"H6 with trends: {t['beta']:+.4f} ({pct(t['beta'])}), p {t['p_two']:.4f}, 95% [{t['ci95'][0]:+.4f}, {t['ci95'][1]:+.4f}]")
    say(f"Wrote results/phase_e/e4_{day}.md and .json (commit both).")


if __name__ == "__main__":
    main()
