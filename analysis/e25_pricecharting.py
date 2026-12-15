"""Item 25, PriceCharting pair (exploratory, PREREG 25): measurement check and outlier-printing sales model.

  python analysis/e25_pricecharting.py

How the text is read: DEVIATIONS, clarifications 2026-12-14 (item 25, PriceCharting pair), written before this ran.

  1. Measurement check. Game Changers' 13a panel printings matched to a PriceCharting product (same Scryfall printing
     and finish); the ungraded (`used`) tab; calendar Monday weeks from the first full week on or after the tab's first
     saved sale to the data end. Week values: median log sale price (>= 1 sale) and the Goldfish weekly price (median
     of >= 3 daily points, item 12). Reported: printing-weeks, mean and median log PC - log GF, within-printing
     correlation, slope of log PC on log GF with printing effects (CR1 by card, 95% CR1 interval); also by venue.
  2. Outlier-printing model (13c). Outlier products of Game Changers and donors, tabs under the cap (< 30 rows, the
     pilot rule), sales 2024-02-11..2026-12-05. y = log sale price; unit = product x tab; Listed = card on the list on
     the sale date (timeline.csv); unit effects and month x segment effects; CR1 by card, WCR p and 95% interval
     (estimate.Fit). Also Game Changers only. Sales counts per group before / after the launch.
Reads data/derived/pricecharting/sales_<run>.csv and the Goldfish series (laptop only). Writes
results/phase_e/e25_pricecharting_<date>.md and .json: estimates and counts, no prices.
"""
import datetime as dt
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import estimate as E  # noqa: E402
import panel as P  # noqa: E402
import stacks as S  # noqa: E402

COV = P.REPO / "prereg/coverage"
OUT = P.REPO / "results/phase_e"
LISTED = ("add_launch", "add", "unban_to_gc")
CAP = 30
OUT_START = dt.date(2024, 2, 11)
LAUNCH = dt.date(2025, 2, 11)


def say(*a):
    print(*a, flush=True)


def pct(x):
    return f"{100 * (math.exp(x) - 1):+.1f}%"


def latest(pattern, where):
    fs = sorted(where.glob(pattern))
    if not fs:
        sys.exit(f"No {pattern} in {where.relative_to(P.REPO)}. Run `py scrapers\\pricecharting.py` first.")
    return fs[-1]


def monday(day):
    return day - dt.timedelta(days=day.weekday())


def listed(tl, card, day):
    prev = [ch for x, ch in tl.get(card, []) if x <= day]
    return bool(prev) and prev[-1] in LISTED


def fit_one(y, x, names, unit, cell, cluster, label, wcr=True):
    f = E.Fit(y, x, names, np.full(len(y), "all", dtype=object), unit, cell, np.ones(len(y)), cluster)
    if wcr:
        return f.row(names[0], label, ci=("95",)) | {"n": f.n, "G": f.G}
    b, se = f.coef(names[0])
    return {"beta": b, "se_cr1": se, "ci95_cr1": (b - 1.959964 * se, b + 1.959964 * se), "n": f.n, "G": f.G}


def measurement(D, sales):
    m = P.read_csv(COV / "scryfall_map_gc_ever.csv")
    url_of = {(r["scry_id"], r["finish"]): r["printing_url"] for r in m if r["scry_id"] and r["printing_url"] in D.panel}
    first = {}
    wk = defaultdict(lambda: defaultdict(list))            # (url) -> week -> [(venue, log price)]
    card_of = {}
    for r in sales:
        if r["group"] != "gc" or r["outlier"] == "1" or r["tab"] != "used":
            continue
        u = url_of.get((r["scry_id"], r["finish"]))
        if u is None:
            continue
        day = P.d(r["date"])
        first[u] = min(first.get(u, day), day)
        wk[u][monday(day)].append((r["venue"], math.log(float(r["price_usd"]))))
        card_of[u] = r["card"]
    last_week = monday(P.DATA_END) if P.DATA_END.weekday() == 6 else monday(P.DATA_END) - dt.timedelta(days=7)
    rows = {"all": [], "ebay": [], "tcgplayer": []}
    for u, weeks in wk.items():
        start = monday(first[u]) + (dt.timedelta(days=7) if first[u].weekday() else dt.timedelta(0))
        if u not in D.daily:
            continue
        o, p = D.daily[u]
        for w0, vals in weeks.items():
            if w0 < start or w0 > last_week:
                continue
            a = w0.toordinal()
            sel = p[(o >= a) & (o <= a + 6)]
            if len(sel) < 3 or not np.all(sel > 0):
                continue
            g = math.log(float(np.median(sel)))
            for key in ("all", "ebay", "tcgplayer"):
                v = [lp for ven, lp in vals if key == "all" or ven == key]
                if v:
                    rows[key].append((u, card_of[u], float(np.median(v)), g))
    out = {}
    for key, rs in rows.items():
        if len(rs) < 3:
            out[key] = {"pairs": len(rs), "error": "too few printing-weeks"}
            continue
        u = np.array([r[0] for r in rs], dtype=object)
        c = np.array([r[1] for r in rs], dtype=object)
        pc = np.array([r[2] for r in rs])
        gf = np.array([r[3] for r in rs])
        diff = pc - gf
        def dm(x):
            s_, n_ = defaultdict(float), Counter(u)
            for k, v in zip(u, x):
                s_[k] += v
            return x - np.array([s_[k] / n_[k] for k in u])
        pcd, gfd = dm(pc), dm(gf)
        corr = float(np.corrcoef(pcd, gfd)[0, 1]) if pcd.std() > 0 and gfd.std() > 0 else float("nan")
        res = {"pairs": len(rs), "printings": len(set(u)), "cards": len(set(c)),
               "mean_log_pc_minus_gf": float(diff.mean()), "median_log_pc_minus_gf": float(np.median(diff)),
               "median_abs_log_diff": float(np.median(np.abs(diff))), "within_printing_corr": corr}
        try:
            res["slope"] = fit_one(pc, gf.reshape(-1, 1), ["log_gf"], u, np.full(len(u), "0", dtype=object), c,
                                   f"e25_pc_meas_{key}", wcr=False)
        except np.linalg.LinAlgError as e:
            res["slope"] = {"error": str(e)}
        out[key] = res
    return out


def outlier_model(sales, cov, tl, seg):
    full = set()
    for r in cov:
        if r["status"] != "ok" or not r["tabs"]:
            continue
        for t in r["tabs"].split(";"):
            tab, n, _, state = t.split(":")
            if state == "full":
                full.add((r["product"], tab))
    rs = [r for r in sales if r["outlier"] == "1" and (r["product"], r["tab"]) in full
          and OUT_START <= P.d(r["date"]) <= P.DATA_END]
    counts = Counter((r["group"], "before" if P.d(r["date"]) < LAUNCH else "after") for r in rs)
    out = {"sales_by_group_period": {f"{g}_{p}": n for (g, p), n in sorted(counts.items())},
           "units": len({(r["product"], r["tab"]) for r in rs}),
           "cards": {g: len({r["card"] for r in rs if r["group"] == g}) for g in ("gc", "donor")}}
    for lab, sub in (("all", rs), ("gc_only", [r for r in rs if r["group"] == "gc"])):
        if len(sub) < 3:
            out[lab] = {"error": "too few sales"}
            continue
        y = np.array([math.log(float(r["price_usd"])) for r in sub])
        x = np.array([[float(r["group"] == "gc" and listed(tl, r["card"], P.d(r["date"])))] for r in sub])
        unit = np.array([f"{r['product']}|{r['tab']}" for r in sub], dtype=object)
        cell = np.array([f"{r['date'][:7]}|{seg.get(r['card'], 'nonRL')}" for r in sub], dtype=object)
        cl = np.array([r["card"] for r in sub], dtype=object)
        try:
            out[lab] = fit_one(y, x, ["listed"], unit, cell, cl, f"e25_pc_outlier_{lab}")
            out[lab]["sales"] = len(sub)
            out[lab]["listed_sales"] = int(x.sum())
        except np.linalg.LinAlgError as e:
            out[lab] = {"error": str(e), "sales": len(sub)}
    return out


def main():
    say("Item 25, PriceCharting pair (exploratory). No prices printed.")
    sf = latest("sales_*.csv", P.REPO / "data/derived/pricecharting")
    cf = COV / f"pricecharting_{sf.stem.split('_', 1)[1]}.csv"
    sales, cov = P.read_csv(sf), P.read_csv(cf)
    D = S.Data(gc=True, donors=False, say=say)
    tl = P.load_timeline()
    seg = {r["card"]: r["segment"] for r in P.read_csv(COV / "donor_draw_all_2026-12-08.csv")}
    for card, us in D.by_card.items():
        seg.setdefault(card, D.segment[card])
    out = {"rule": "PREREG 25 (exploratory); DEVIATIONS clarifications 2026-12-14 (item 25, PriceCharting pair)",
           "run_date": S.today(), "sales_file": sf.name, "flag_19e": "positive control FAILED validation (19e)"}
    say("1. Measurement check …")
    out["measurement"] = measurement(D, sales)
    say("2. Outlier-printing model …")
    out["outlier"] = outlier_model(sales, cov, tl, seg)
    day = S.today()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"e25_pricecharting_{day}.json").write_text(json.dumps(out, indent=2, default=str) + "\n",
                                                       encoding="utf-8", newline="\n")
    L = [f"# Item 25, PriceCharting pair (exploratory) — run {day}", "",
         "Exploratory (PREREG 25; DEVIATIONS clarifications 2026-12-14). Source: PriceCharting "
         "(https://www.pricecharting.com), realized sales; MTGGoldfish. No prices.", "",
         "## 1. Measurement check: Goldfish weekly vs. PriceCharting ungraded sales (Game Changers' panel printings)", "",
         "| Venue | Printing-weeks | Printings | Mean log PC−GF | Median | Median abs | Within-printing r | Slope (CR1 95%) |",
         "|---|---|---|---|---|---|---|---|"]
    for k, r in out["measurement"].items():
        if "error" in r:
            L.append(f"| {k} | {r['pairs']} | — | {r['error']} | | | | |")
            continue
        s = r["slope"]
        sl = f"{s['beta']:.3f} [{s['ci95_cr1'][0]:.3f}, {s['ci95_cr1'][1]:.3f}]" if "beta" in s else s.get("error", "")
        L.append(f"| {k} | {r['pairs']} | {r['printings']} | {r['mean_log_pc_minus_gf']:+.3f} ({pct(r['mean_log_pc_minus_gf'])}) | "
                 f"{r['median_log_pc_minus_gf']:+.3f} | {r['median_abs_log_diff']:.3f} | {r['within_printing_corr']:.3f} | {sl} |")
    o = out["outlier"]
    L += ["", "## 2. Outlier printings (13c): sale-level model, under-cap tabs", "",
          f"Units (product × tab): {o['units']}; cards: {o['cards']}; sales by group and period: {o['sales_by_group_period']}", "",
          "| Sample | b listed | % | p (WCR) | 95% | sales (listed) | G |", "|---|---|---|---|---|---|---|"]
    for lab in ("all", "gc_only"):
        r = o[lab]
        if "error" in r:
            L.append(f"| {lab} | {r['error']} | | | | {r.get('sales', '')} | |")
            continue
        L.append(f"| {lab} | {r['beta']:+.4f} | {pct(r['beta'])} | {r['p_two']:.4f} | [{r['ci95'][0]:+.4f}, {r['ci95'][1]:+.4f}] | "
                 f"{r['sales']} ({r['listed_sales']}) | {r['G']} |")
    (OUT / f"e25_pricecharting_{day}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    say("\n".join(L[4:]))
    say(f"\nWrote results/phase_e/e25_pricecharting_{day}.md and .json (commit both).")


if __name__ == "__main__":
    main()
