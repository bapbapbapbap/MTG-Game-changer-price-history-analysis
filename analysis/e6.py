"""Exploratory addition E6 (DEVIATIONS 2026-12-15, plan committed before this code): reprints of ever-listed cards in
Commander precons over time, and the fake-date estimates by date. Committed metadata and estimates only; runs anywhere.

  python analysis/e6.py          writes results/phase_e/e6_<date>.md and .json
"""
import datetime as dt
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import estimate as E  # noqa: E402
import panel as P  # noqa: E402
from e25_descriptive import LAUNCH, OUT, W_AFTER, W_BEFORE  # noqa: E402

REPS = 9999
DAY = dt.timedelta(days=1)


def load():
    first, ev = defaultdict(lambda: dt.date.max), defaultdict(dict)
    for r in P.read_csv(P.REPO / "prereg/coverage/reveal_printings_2026-12-06.csv"):
        if r["memorabilia"] == "1" or r["group"] not in ("gc_ever", "donor"):
            continue
        g, c, day = r["group"], r["card"], P.d(r["released_at"])
        first[g, c] = min(first[g, c], day)
        if r["set_type"] == "commander":
            ev[g, c][r["set"]] = min(day, ev[g, c].get(r["set"], dt.date.max))
    return first, ev


def count(first, ev, g, a, b, before):
    cards = [c for (gg, c), d0 in first.items() if gg == g and d0 < before]
    n = {c: sum(a <= d <= b for d in ev.get((g, c), {}).values()) for c in cards}
    yrs = ((b - a).days + 1) / 365.25
    tot = sum(n.values())
    return n, {"cards": len(cards), "events": tot, "cards_with_event": sum(v > 0 for v in n.values()),
               "rate": 100 * tot / (len(cards) * yrs)}


def history(first, ev):
    L = (W_AFTER[1] - W_AFTER[0]).days + 1
    wins, b = [W_AFTER], LAUNCH - DAY
    while b - dt.timedelta(days=L - 1) >= dt.date(2015, 1, 1):
        a = b - dt.timedelta(days=L - 1)
        wins.append((a, b))
        b = a - DAY
    out = []
    for a, b in reversed(wins):
        r = {g: count(first, ev, g, a, b, a)[1] for g in ("gc_ever", "donor")}
        out.append({"from": str(a), "to": str(b), **r, "ratio": r["gc_ever"]["rate"] / r["donor"]["rate"]})
    return L, out


def test(first, ev):
    c = {g: [count(first, ev, g, *w, W_BEFORE[0])[0] for w in (W_BEFORE, W_AFTER)] for g in ("gc_ever", "donor")}
    (gb, ga), (db, da) = c["gc_ever"], c["donor"]
    n, k = sum(gb.values()) + sum(ga.values()), sum(ga.values())
    q = sum(da.values()) / (sum(da.values()) + sum(db.values()))
    pmf = [math.comb(n, j) * q**j * (1 - q) ** (n - j) for j in range(n + 1)]
    act = [(db[x], da[x]) for x in sorted(db) if db[x] + da[x]]
    m = sum(1 for x in gb if gb[x] + ga[x])
    A, rng = np.array(act), np.random.default_rng(E.seed_for("e6_precon"))
    sh = np.empty(REPS)
    for i in range(REPS):
        s = A[rng.choice(len(A), m, replace=False)].sum(0)
        sh[i] = s[1] / s.sum()
    return {"listed_before": n - k, "listed_after": k, "donor_before": sum(db.values()), "donor_after": sum(da.values()),
            "donor_share_after": q, "p_binom_low": sum(pmf[: k + 1]), "p_binom_two": sum(p for p in pmf if p <= pmf[k] * (1 + 1e-9)),
            "cards_with_event_listed": m, "cards_with_event_donor": len(act), "p_card_draws": float(np.mean(sh <= k / n))}


def after_events(ev):
    tl, out = P.load_timeline(), []
    for (g, c), sets in ev.items():
        for s, d in sets.items():
            if g == "gc_ever" and W_AFTER[0] <= d <= W_AFTER[1]:
                last = [k for x, k in sorted(tl[c]) if x <= d]
                out.append({"card": c, "set": s, "released": str(d), "last_change_before_release": str(last[-1]) if last else "not yet listed"})
    return sorted(out, key=lambda r: r["released"])


def by_date():
    p = json.loads(sorted(OUT.glob("placebo_power_*.json"))[-1].read_text(encoding="utf-8"))
    out = {}
    for nm, r in (("add", p["short"]["add"]), ("h6", p["h6"])):
        x = [(dt.date.fromisoformat(q["date"]), q["beta"]) for q in r["dates"] if "beta" in q]
        t = np.array([(a - dt.date(2023, 1, 1)).days / 365.25 for a, _ in x])
        yrs = defaultdict(list)
        for a, v in x:
            yrs[a.year].append(v)
        out[nm] = {"slope_per_year": float(np.polyfit(t, [v for _, v in x], 1)[0]), "first": str(x[0][0]), "last": str(x[-1][0]),
                   "by_year": {y: {"n": len(v), "mean": float(np.mean(v))} for y, v in sorted(yrs.items())}}
    return out


def main():
    first, ev = load()
    L, h = history(first, ev)
    o = {"rule": "DEVIATIONS E6 (2026-12-15), exploratory", "run_date": dt.date.today().isoformat(), "window_days": L, "history": h,
         "test": test(first, ev), "after_events": after_events(ev), "placebo_by_date": by_date()}
    t = o["test"]
    M = [f"# Exploratory E6 — precon reprints over time; fake-date estimates by date (run {o['run_date']})", "",
         "Exploratory (DEVIATIONS E6; plan committed before code). Metadata and committed estimates only.", "",
         f"## 1. Commander precon reprints per 100 card-years, {L}-day windows", "",
         "| Window | Ever-listed: events / cards | rate | Donor frame: events / cards | rate | Ratio |", "|---|---|---|---|---|---|"]
    for r in h:
        g, d = r["gc_ever"], r["donor"]
        M.append(f"| {r['from']} to {r['to']} | {g['events']} / {g['cards']} | {g['rate']:.1f} | {d['events']} / {d['cards']} | {d['rate']:.1f} | {r['ratio']:.2f} |")
    M += ["", "## 2. Test on item 25's windows", "",
          f"Ever-listed {t['listed_before']} → {t['listed_after']}; donor frame {t['donor_before']} → {t['donor_after']} (share after {t['donor_share_after']:.3f}).",
          f"Exact binomial: one-sided p = {t['p_binom_low']:.4f}, two-sided p = {t['p_binom_two']:.4f}.",
          f"Card draws ({t['cards_with_event_listed']} cards from {t['cards_with_event_donor']}): p = {t['p_card_draws']:.4f} (one-sided).", "",
          "## 3. Post-launch events", "", "| Card | Set | Released | Last list change before release |", "|---|---|---|---|"]
    M += [f"| {r['card']} | {r['set']} | {r['released']} | {r['last_change_before_release']} |" for r in o["after_events"]]
    M += ["", "## 4. Fake-date estimates by year", "", "| Series | Year | n | Mean | % |", "|---|---|---|---|---|"]
    for nm, r in o["placebo_by_date"].items():
        M += [f"| {nm} | {y} | {v['n']} | {v['mean']:+.4f} | {100 * (math.exp(v['mean']) - 1):+.1f}% |" for y, v in r["by_year"].items()]
        M.append(f"| {nm} | slope per year | | {r['slope_per_year']:+.4f} | |")
    stem = OUT / f"e6_{o['run_date']}"
    stem.with_suffix(".json").write_text(json.dumps(o, indent=2) + "\n", encoding="utf-8", newline="\n")
    stem.with_suffix(".md").write_text("\n".join(M) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(M))


if __name__ == "__main__":
    main()
