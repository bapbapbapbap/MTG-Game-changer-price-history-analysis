"""Exploratory E8 (DEVIATIONS 2026-12-15, plan committed before this code): an interval for real minus fake-date estimates.

  python analysis/e8.py

Reads committed estimates only (confirmatory, placebo_power, e4 of 2026-12-14). No prices. Writes results/phase_e/e8_<date>.*
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy import stats

OUT = Path(__file__).resolve().parent.parent / "results/phase_e"
DAY = "2026-12-15"


def load(n):
    return json.loads((OUT / n).read_text(encoding="utf-8"))


def pct(x):
    return f"{100 * (math.exp(x) - 1):+.1f}%"


def main():
    cf, pl, e4 = load("confirmatory_2026-12-14.json"), load("placebo_power_2026-12-14.json"), load("e4_2026-12-14.json")
    D = cf["delta"]
    src = {"add": (cf["model_b"]["terms"]["post_add"], pl["short"]["add"]["dates"]),
           "rem": (cf["model_b"]["terms"]["post_rem"], pl["short"]["rem"]["dates"]),
           "h6": (cf["model_c2"]["terms"]["treat_x_listed"], pl["h6"]["dates"])}
    out = {"rule": "DEVIATIONS E8 2026-12-15 (exploratory)", "run_date": DAY, "delta": D,
           "flag_19e": "positive control FAILED validation (19e)"}
    for k, (real, dates) in src.items():
        q = [r for r in dates if "beta" in r]
        b, se = np.array([r["beta"] for r in q]), np.array([r["se_cr1"] for r in q])
        d = real["beta"] - b.mean()
        dep = e4["dependence"][k]
        df = min(r["treated"] for r in q) - 1
        sm = {"a": float(se.mean()), "b": dep["exact_ar1"]["sd"] / math.sqrt(max(dep["n_eff"], 1))}
        o = {"d": float(d), "se_real": real["se_cr1"], "df": df, "n_fake": len(q)}
        for r, s in sm.items():
            t = math.hypot(real["se_cr1"], s)
            o[r] = {"se_mean": s, "se_d": t, "p_less_delta": float(stats.t.cdf((d - D) / t, df))}
            for lv in (95, 90):
                h = stats.t.ppf(0.5 + lv / 200, df) * t
                o[r][f"ci{lv}"] = [float(d - h), float(d + h)]
        out[k] = o
    (OUT / f"e8_{DAY}.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")
    nm = {"add": "Additions, weeks 0–16", "rem": "Removals, weeks 0–5", "h6": "Whole time on the list (H6)"}
    L = [f"# Exploratory E8 — an interval for real minus fake-date estimates (run {DAY})", "",
         f"Exploratory (DEVIATIONS E8; plan committed before code). No verdict changes. 19e flag applies. Δ = {D}. "
         "Real and fake estimates treated as independent. Rule (a) is the one reported.", "",
         "| Window | Rule | d | % | se | df | 95% | 90% | p(< Δ) |", "|---|---|---|---|---|---|---|---|---|"]
    for k in src:
        for r in "ab":
            o, x = out[k], out[k][r]
            L.append(f"| {nm[k]} | {r} | {o['d']:+.4f} | {pct(o['d'])} | {x['se_d']:.4f} | {o['df']} | "
                     f"{pct(x['ci95'][0])} to {pct(x['ci95'][1])} | {pct(x['ci90'][0])} to {pct(x['ci90'][1])} | "
                     f"{x['p_less_delta']:.4f} |")
    (OUT / f"e8_{DAY}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
