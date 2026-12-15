"""Item 25, descriptive group (exploratory, PREREG 25): cheapest tournament-legal printing; Game Changer reprints by
product type before and after the launch (reprint-venue confound).

  python analysis/e25_descriptive.py              # both parts (part 1 needs the laptop's Goldfish data)
  python analysis/e25_descriptive.py --venue-only  # part 2 only (metadata; runs anywhere)

How the text is read: DEVIATIONS, clarifications 2026-12-14 (item 25, descriptive group), written before this ran.

  1. Cheapest tournament-legal printing (design series 2). Panel printings are tournament-legal already (13a drops
     memorabilia: WCD, CE/IE, 30A, oversized). Per card-stack, the cheapest printing = the non-foil panel printing
     (foil only if the card has none) with the lowest median weekly price over the pre-window; fixed for the stack.
     Model (b) without moderators on those printings only (Lead, Post, Play60; additions and removals), and model (c2)
     without moderators (Listed, Play60), next to the same models on all panel printings. Estimates, no prices.
  2. Reprints by product type: paper printings from the 2026-12-06 Scryfall bulk (reveal_printings table), memorabilia
     excluded, one event per card x set. Cards: the ever-listed Game Changers vs. the donor frame, each restricted to
     cards first printed before 2023-02-11. Windows: two years before the launch (2023-02-11 .. 2025-02-10) and the
     launch to data end (2025-02-11 .. 2026-12-05). Rate = card-set events per 100 card-years, by product bucket.
Writes results/phase_e/e25_descriptive_<date>.md and .json (no prices).
"""
import argparse
import datetime as dt
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import panel as P  # noqa: E402

LAUNCH = P.EVENTS[0]
W_BEFORE = (dt.date(2023, 2, 11), LAUNCH - dt.timedelta(days=1))
W_AFTER = (LAUNCH, P.DATA_END)
OUT = P.REPO / "results/phase_e"
BUCKET = {"box": "Secret Lair / box", "commander": "Commander precon", "masters": "Masters",
          "expansion": "Booster (expansion/core/draft innovation)", "core": "Booster (expansion/core/draft innovation)",
          "draft_innovation": "Booster (expansion/core/draft innovation)", "promo": "Promo",
          "eternal": "Eternal / other product", "starter": "Eternal / other product", "duel_deck": "Eternal / other product",
          "planechase": "Eternal / other product", "archenemy": "Eternal / other product",
          "masterpiece": "Masterpiece", "from_the_vault": "Eternal / other product", "premium_deck": "Eternal / other product",
          "arsenal": "Eternal / other product", "spellbook": "Eternal / other product", "funny": "Not tournament-legal",
          "treasure_chest": "Eternal / other product"}


def say(*a):
    print(*a, flush=True)


def venue():
    rows = P.read_csv(P.REPO / "prereg/coverage/reveal_printings_2026-12-06.csv")
    first = defaultdict(lambda: dt.date.max)
    for r in rows:
        if r["memorabilia"] == "1":
            continue
        first[(r["group"], r["card"])] = min(first[(r["group"], r["card"])], P.d(r["released_at"]))
    groups = {"gc_ever": "Game Changers (ever listed)", "donor": "Donor frame"}
    out = {"windows": {"before": [str(x) for x in W_BEFORE], "after": [str(x) for x in W_AFTER]}, "groups": {}}
    for g, label in groups.items():
        cards = {c for (gg, c), d0 in first.items() if gg == g and d0 < W_BEFORE[0]}
        ev = {"before": set(), "after": set()}
        for r in rows:
            if r["group"] != g or r["card"] not in cards or r["memorabilia"] == "1":
                continue
            day = P.d(r["released_at"])
            for wn, (a, b) in (("before", W_BEFORE), ("after", W_AFTER)):
                if a <= day <= b:
                    ev[wn].add((r["card"], r["set"], BUCKET.get(r["set_type"], r["set_type"] or "unknown")))
        yrs = {wn: ((b - a).days + 1) / 365.25 for wn, (a, b) in (("before", W_BEFORE), ("after", W_AFTER))}
        tab = {}
        for wn in ("before", "after"):
            cnt = Counter(bk for _, _, bk in ev[wn])
            tab[wn] = {bk: {"events": n, "per_100_card_years": 100 * n / (len(cards) * yrs[wn]),
                            "cards_with_event": len({c for c, _, b in ev[wn] if b == bk})} for bk, n in sorted(cnt.items())}
            tab[wn]["(all)"] = {"events": len(ev[wn]), "per_100_card_years": 100 * len(ev[wn]) / (len(cards) * yrs[wn]),
                                "cards_with_event": len({c for c, _, _ in ev[wn]})}
        out["groups"][g] = {"label": label, "cards": len(cards), "years": yrs, "table": tab}
    return out


def cheapest(args):
    import confirm as C
    import robustness as RB
    import stacks as S
    D = S.Data(gc=True, say=say)
    out = {}
    log = []

    def pick(a):
        """Mask of rows on each card-stack's cheapest printing (lowest median pre-window weekly log price among
        non-foil printings; foil only if the card-stack has none)."""
        cs = np.char.add(np.char.add(a["stack"].astype(str), "|"), a["card"].astype(str))
        pre = a["k"] <= -10
        has_nf = defaultdict(bool)
        for x, fo in zip(cs, a["foil"]):
            has_nf[x] |= fo == 0
        med = defaultdict(list)
        for i in np.flatnonzero(pre):
            if a["foil"][i] == 0 or not has_nf[cs[i]]:
                med[(cs[i], a["unit"][i])].append(a["y"][i])
        best = {}
        for (x, u), ys in med.items():
            m = float(np.median(ys))
            if x not in best or m < best[x][1]:
                best[x] = (u, m)
        return np.array([best.get(x, (None,))[0] == u for x, u in zip(cs, a["unit"])])

    def post_fit(a, keep, H, label):
        k, t, d_, hc = a["k"], a["treat"], a["dir"].astype(str), a["hc"].astype(float)
        cols, names = [], []
        for d in ("add", "rem"):
            isd = (t == 1) & (d_ == d)
            cols += [(isd & (k >= -9) & (k <= -1)).astype(float), (isd & (k >= 0)).astype(float)]
            names += [f"lead_{d}", f"post_{d}"]
        Hc = np.where(d_ == "add", H["add"], np.where(d_ == "rem", H["rem"], 0))
        kp = keep & ((t == 0) | (k < np.minimum(Hc, hc)))
        f = C.fit(a, kp, cols + [a["play60"]], names + ["play60"])
        return {nm: f.row(nm, f"{label}_{nm}", ci=("95",)) for nm in ("post_add", "post_rem")}

    a = RB.build_primary(D, log, C.PRIMARY).arrays()
    horizons = {P.STACK_TAG[e]: D.horizon(e) for e in C.PRIMARY}
    H = {}
    for d in ("add", "rem"):
        sd = {s for s, t, dd in zip(a["stack"], a["treat"], a["dir"].astype(str)) if t and dd == d}
        H[d] = min(horizons[s] for s in sd)
    m = pick(a)
    out["short_window"] = {"H": H, "all_printings": post_fit(a, np.ones(len(m), bool), H, "e25_cheap_all"),
                           "cheapest": post_fit(a, m, H, "e25_cheap")}
    a6 = C.build_h6(D, log).arrays()
    m6 = pick(a6)
    li = ((a6["treat"] == 1) & (a6["k"] >= 0)).astype(float)
    res = {}
    for nm, keep in (("all_printings", np.ones(len(li), bool)), ("cheapest", m6)):
        f = C.fit(a6, keep, [li, a6["play60"]], ["listed", "play60"])
        res[nm] = f.row("listed", f"e25_cheap6_{nm}", ci=("95",))
    out["h6"] = res
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--venue-only", action="store_true")
    args = ap.parse_args()
    say("Item 25, descriptive group (exploratory).")
    out = {"rule": "PREREG 25 (exploratory); DEVIATIONS clarifications 2026-12-14 (item 25, descriptive group)",
           "run_date": dt.date.today().isoformat(), "flag_19e": "positive control FAILED validation (19e)"}
    out["venue"] = venue()
    if not args.venue_only:
        out["cheapest"] = cheapest(args)
    day = dt.date.today().isoformat()
    OUT.mkdir(parents=True, exist_ok=True)
    sfx = "_venue" if args.venue_only else ""
    (OUT / f"e25_descriptive{sfx}_{day}.json").write_text(json.dumps(out, indent=2, default=str) + "\n",
                                                          encoding="utf-8", newline="\n")
    pct = lambda x: f"{100 * (math.exp(x) - 1):+.1f}%"  # noqa: E731
    L = [f"# Item 25, descriptive group (exploratory) — run {day}", "", "Exploratory (PREREG 25; DEVIATIONS "
         "clarifications 2026-12-14). No prices.", ""]
    if "cheapest" in out:
        ch = out["cheapest"]
        L += ["## 1. Cheapest tournament-legal printing vs. all panel printings", "",
              f"Short window H = {ch['short_window']['H']}; model (b) and (c2) without moderators.", "",
              "| Model | Term | All printings: b | % | p | Cheapest: b | % | p | 95% (cheapest) |", "|---|---|---|---|---|---|---|---|---|"]
        for nm in ("post_add", "post_rem"):
            x, y = ch["short_window"]["all_printings"][nm], ch["short_window"]["cheapest"][nm]
            L.append(f"| (b) | {nm} | {x['beta']:+.4f} | {pct(x['beta'])} | {x['p_two']:.4f} | {y['beta']:+.4f} | "
                     f"{pct(y['beta'])} | {y['p_two']:.4f} | [{y['ci95'][0]:+.4f}, {y['ci95'][1]:+.4f}] |")
        x, y = ch["h6"]["all_printings"], ch["h6"]["cheapest"]
        L.append(f"| (c2) | listed | {x['beta']:+.4f} | {pct(x['beta'])} | {x['p_two']:.4f} | {y['beta']:+.4f} | "
                 f"{pct(y['beta'])} | {y['p_two']:.4f} | [{y['ci95'][0]:+.4f}, {y['ci95'][1]:+.4f}] |")
        L.append("")
    v = out["venue"]
    L += ["## 2. Reprints by product type, before vs. after the launch", "",
          f"Windows: before {v['windows']['before']}, after {v['windows']['after']}. Cards first printed before "
          "2023-02-11; memorabilia excluded; one event per card × set. Rate per 100 card-years.", ""]
    buckets = sorted({bk for g in v["groups"].values() for wn in ("before", "after") for bk in g["table"][wn]})
    L += ["| Product | " + " | ".join(f"{g['label']} ({g['cards']:,} cards): before | after" for g in v["groups"].values()) + " |",
          "|---|" + "---|---|" * len(v["groups"])]
    for bk in buckets:
        cells = []
        for g in v["groups"].values():
            for wn in ("before", "after"):
                x = g["table"][wn].get(bk)
                cells.append(f"{x['per_100_card_years']:.1f} ({x['events']})" if x else "0.0 (0)")
        L.append(f"| {bk} | " + " | ".join(cells) + " |")
    (OUT / f"e25_descriptive{sfx}_{day}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    say(f"Wrote results/phase_e/e25_descriptive{sfx}_{day}.md and .json (commit both).")


if __name__ == "__main__":
    main()
