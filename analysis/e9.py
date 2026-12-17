"""Exploratory E9 (DEVIATIONS 2026-12-15): the first 12 months on the list against the 52-week fake windows.

  python analysis/e9.py

Reads committed estimates only (confirmatory, placebo_power of 2026-12-14). No prices. Writes results/phase_e/e9_<date>.*
"""
import json
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "results/phase_e"
DAY = "2026-12-15"


def load(n):
    return json.loads((OUT / n).read_text(encoding="utf-8"))


def pct(x):
    return f"{100 * (math.exp(x) - 1):+.1f}%"


def main():
    bm = load("confirmatory_2026-12-14.json")["model_c2"]["by_month"]
    fake = load("placebo_power_2026-12-14.json")["h6"]["mean"]
    m = [bm[f"listed_month{i}"] for i in range(len(bm))]

    def mean(rows, w):
        return sum(a * r["beta"] for a, r in zip(w, rows)) / sum(w)

    cards = [r["clusters_with_term"] for r in m]
    out = {"rule": "DEVIATIONS E9 2026-12-15 (exploratory)", "run_date": DAY, "flag_19e": "positive control FAILED validation (19e)",
           "first_year_weighted": mean(m[:12], cards[:12]), "first_year_unweighted": mean(m[:12], [1] * 12),
           "all_months_weighted": mean(m, cards), "months": len(m), "fake_mean": fake}
    out["first_year_minus_fake"] = out["first_year_weighted"] - fake
    (OUT / f"e9_{DAY}.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")
    L = [f"# Exploratory E9 — the first year on the list against the 52-week fake windows (run {DAY})", "",
         "Exploratory (DEVIATIONS E9). Averages of committed monthly estimates, no interval. 19e flag applies.", "",
         "| Quantity | b | % |", "|---|---|---|"]
    for k, nm in (("first_year_weighted", "Months 0–11, weighted by cards"), ("first_year_unweighted", "Months 0–11, unweighted"),
                  ("all_months_weighted", f"All {len(m)} months, weighted by cards"), ("fake_mean", "Mean at fake dates (52 weeks)"),
                  ("first_year_minus_fake", "Months 0–11 minus fake dates")):
        L.append(f"| {nm} | {out[k]:+.4f} | {pct(out[k])} |")
    (OUT / f"e9_{DAY}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
