"""Find stretches of broken values in the Goldfish source (data check before step 2 is fixed).

For every panel printing and day, ratio = that day's price / the printing's median over its previous 28
observed days. A day is flagged if the ratio is below 0.2 or above 5 (an 80% drop or a 5x jump in a
day). Prints, per calendar day, how many printings were observed and what share were flagged, merged into
runs of days. Aggregate counts only: no card, no price. Days before 2024-12-10 only (pre-treatment).

  python analysis/diagnose_glitch.py
"""
import datetime as dt
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import panel as P  # noqa: E402
import floor_strata as FS  # noqa: E402

LOW, HIGH, LOOKBACK, SHARE = 0.2, 5.0, 28, 0.05


def main():
    series = max(FS.SERIES_DIR.glob("series_*.csv"))
    panel, _ = P.panel_printings(P.read_csv(FS.MAP))
    daily = P.load_daily(series, panel)
    n_obs, n_flag, cards_flag = Counter(), Counter(), defaultdict(set)
    for u, pts in daily.items():
        pts = [(d, p) for d, p in pts if d < FS.D_CUTOFF and p > 0]
        for i in range(LOOKBACK, len(pts)):
            d, p = pts[i]
            ref = statistics.median(x for _, x in pts[i - LOOKBACK:i])
            n_obs[d] += 1
            r = p / ref
            if r < LOW or r > HIGH:
                n_flag[d] += 1
                cards_flag[d].add(panel[u]["card"])
    days = sorted(n_obs)
    print(f"{len(daily)} printings, {days[0]} .. {days[-1]}; flag = day price < {LOW}x or > {HIGH}x the printing's "
          f"median over its previous {LOOKBACK} points.")
    tot = sum(n_flag.values())
    print(f"Flagged printing-days: {tot:,} of {sum(n_obs.values()):,}")

    runs, cur = [], None
    for d in days:
        hit = n_flag[d] / n_obs[d] >= SHARE
        if hit and cur and (d - cur[1]).days <= 3:
            cur[1] = d
        elif hit:
            cur = [d, d]
            runs.append(cur)
    print(f"\nRuns of days where ≥ {SHARE:.0%} of observed printings are flagged (gaps ≤ 3 days merged):")
    for a, b in runs:
        span = [x for x in days if a <= x <= b]
        f = sum(n_flag[x] for x in span)
        o = sum(n_obs[x] for x in span)
        c = len(set().union(*(cards_flag[x] for x in span)))
        print(f"  {a} .. {b}  ({(b - a).days + 1} days): {f:,}/{o:,} printing-days flagged ({f / o:.0%}), {c} cards")
    print("\nTop 15 days by flagged share:")
    for d in sorted(days, key=lambda x: -n_flag[x] / n_obs[x])[:15]:
        print(f"  {d}  {n_flag[d]}/{n_obs[d]} ({n_flag[d] / n_obs[d]:.0%}), {len(cards_flag[d])} cards")


if __name__ == "__main__":
    main()
