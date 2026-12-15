"""Item 25, eBay group (exploratory, PREREG 19d and 25): volume model, all-MTG market control, ban benchmark.

  python analysis/e25_volume.py

Exploratory: labelled as such, reported whatever it shows, no confirmatory reading changes. How the text is read:
DEVIATIONS, clarifications 2026-12-14 (item 25, eBay group), written before this script ran on real data.

  1. Volume model (19d): weekly eBay sold counts per card, PPML (Santos Silva & Tenreyro 2006), card x stack and
     week x stack fixed effects, Lead and Post x Treat for additions; the addition card-stacks and donors of model (b)
     (stacks apr25 and feb26); calendar Monday weeks, week 0 = the calendar week containing e, the windows' week
     indices carried over; treated weeks past min(H_add, H_c) left out. CR1 by card; wild score bootstrap p for Post.
     Sensitivity: cards whose eBay counts are approximate dropped.
  2. All-MTG market control: model 1 with the week x stack effects replaced by log weekly sold count of the all-MTG
     search (`MTG OR "Magic the Gathering"`), card x stack effects kept.
  3. Ban benchmark: the 2024-09-23 Commander bans (Mana Crypt, Jeweled Lotus, Dockside Extortionist, Nadu) as a
     stack at 2024-09-23 against donors clean at that date, stacked with model 1's addition stacks and the launch
     stack, one Lead/Post pair per event type (ban, launch, regular addition); post_ban - post_add with its CR1 se.
     The banned cards are not in the reveal-date table, so no supply interval is known for them (limitation).
Writes results/phase_e/e25_volume_<date>.md and .json (coefficients, tests and counts; no prices, no sale counts).
"""
import datetime as dt
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import confirm as C  # noqa: E402
import estimate as E  # noqa: E402
import panel as P  # noqa: E402
import stacks as S  # noqa: E402

LAUNCH, APR, OCT, FEB = P.EVENTS
BAN = dt.date(2024, 9, 23)
BANNED = ("Mana Crypt", "Jeweled Lotus", "Dockside Extortionist", "Nadu, Winged Wisdom")
MARKET = 'MTG OR "Magic the Gathering"'
P.STACK_TAG.setdefault(BAN, "ban24")


def say(*a):
    print(*a, flush=True)


def key(name):
    """Search label or card name -> lookup key: first quoted phrase if any, front face, lower case."""
    m = re.search(r'"([^"]+)"', name)
    s = m.group(1) if m and name.startswith("search:") else name
    if s.startswith("search: "):
        s = s[len("search: "):]
    return s.split(" // ")[0].strip().lower()


def ebay():
    """({key: {monday: sold}}, {key: exact?}, keys with other-game titles, market {monday: sold}, files)."""
    sold, exact, other, market = defaultdict(dict), {}, set(), {}
    files = sorted((P.REPO / "data/derived/ebay").glob("weekly_sold_*.csv"))
    if not files:
        sys.exit("No data/derived/ebay/weekly_sold_*.csv. Run this on the laptop copy.")
    for f in files:
        for r in P.read_csv(f):
            day = P.d(r["week_start"])
            if day.weekday() != 0:
                continue
            if r["card"].strip() == f"search: {MARKET}":
                market[day] = float(r["sold"])
            else:
                sold[key(r["card"])][day] = float(r["sold"])
    if not market:                                          # label spelled differently: fall back to its key
        market = sold.pop(key(f'search: {MARKET}'), {})
    for f in sorted((P.REPO / "prereg/coverage").glob("ebay_2*.csv")):
        for r in P.read_csv(f):
            if r.get("status") != "ok":                     # later batch files list earlier cards as missing
                continue
            kk = key(r["card"])
            exact[kk] = r.get("exact") == "yes"
            if r.get("titles_other_game") not in (None, "", "0"):
                other.add(kk)
    return sold, exact, other, market, files


def card_stacks(D, log):
    """Model (b)'s addition card-stacks (apr25, feb26) and the launch stack's additions, plus donors clean in each;
    and the ban stack. [(stack_tag, e, card, treat, kind, pre, post_n)]."""
    out = []
    tev = C.treated_events(D)
    for e, kind in ((APR, "add"), (FEB, "add"), (LAUNCH, "launch")):
        tag = P.STACK_TAG[e]
        for card, day, ch in tev:
            if day != e or C.direction(ch) != "add":
                continue
            w = D.windows(card, e)
            ok = not w["drop"] and D.card_stack_rows(card, e, w)
            log.append({"unit": tag, "card": card, "role": "treated", "fate": "in" if ok else (w["drop"] or "no_printing_enters")})
            if ok:
                out.append((tag, e, card, 1, kind, w["pre"], len(w["post"])))
        for card in sorted(D.donor_seg):
            w, _, why = D.clean_donor(card, e)
            if not why and D.card_stack_rows(card, e, w):
                out.append((tag, e, card, 0, "", w["pre"], len(w["post"])))
    for card in BANNED:                                     # not in the price panel: 13b windows only
        w = D.windows(card, BAN)
        log.append({"unit": "ban24", "card": card, "role": "treated", "fate": w["drop"] or "in"})
        if not w["drop"]:
            out.append(("ban24", BAN, card, 1, "ban", w["pre"], len(w["post"])))
    for card in sorted(D.donor_seg):
        w, _, why = D.clean_donor(card, BAN)
        if not why and D.card_stack_rows(card, BAN, w):
            out.append(("ban24", BAN, card, 0, "", w["pre"], len(w["post"])))
    return out


def rows_for(cs, sold, drop, H):
    """Calendar-week rows. H: {kind: horizon}; treated weeks past min(H, H_c) left out; donors keep their windows."""
    R = []
    for tag, e, card, treat, kind, pre, post_n in cs:
        kk = key(card)
        if kk in drop or kk not in sold:
            continue
        m0 = e - dt.timedelta(days=e.weekday())
        hc = min(H[kind], post_n) if treat else post_n
        for k in list(pre) + list(range(-9, 0)) + list(range(hc)):
            day = m0 + dt.timedelta(days=7 * k)
            if day + dt.timedelta(days=6) > P.DATA_END or day not in sold[kk]:
                continue
            R.append((tag, card, k, sold[kk][day], treat, kind, day))
    if not R:
        return None
    st, cd, k, y, t, kind, day = map(np.array, zip(*R))
    return {"stack": st, "card": cd, "k": k.astype(int), "y": y.astype(float), "treat": t.astype(float),
            "kind": kind, "day": day}


def ppml(a, cols, names, label, cell=None, score=("post_add",)):
    cell = a["k"] if cell is None else cell
    X = np.column_stack(cols)
    keep = E.separation_keep(a["y"], a["stack"], a["card"], cell)
    keep &= np.isfinite(X).all(axis=1)
    live = [j for j in range(X.shape[1]) if np.abs(X[keep, j]).max() > 0]   # a term with no treated rows left
    dead = [names[j] for j in range(len(names)) if j not in live]
    X, names = X[:, live], [names[j] for j in live]
    try:
        f = E.PoissonFit(a["y"][keep], X[keep], names, a["stack"][keep], a["card"][keep], cell[keep], a["card"][keep])
    except np.linalg.LinAlgError as ex:
        say(f"  {label}: not estimable ({ex}); terms {names}, dropped as empty {dead}")
        return {"error": f"not estimable: {ex}", "terms": {}, "dropped_empty_terms": dead, "n": int(keep.sum()),
                "G": 0, "treated_card_stacks": {}}, None
    out = {"n": f.n, "G": f.G, "iters": f.iters, "terms": {nm: f.row(nm) for nm in names}, "dropped_empty_terms": dead,
           "treated_card_stacks": {kd: int(len({(s, c) for s, c, t, kk in zip(a["stack"][keep], a["card"][keep],
                                                                                a["treat"][keep], a["kind"][keep])
                                                if t and kk == kd})) for kd in ("add", "launch", "ban")}}
    for nm in score:
        if nm in names:
            out["terms"][nm]["score_bootstrap"] = f.score_test(nm, f"{label}_{nm}")
    return out, f


def lead_post(a, kind):
    isk = (a["treat"] == 1) & (a["kind"] == kind)
    return [(isk & (a["k"] >= -9) & (a["k"] <= -1)).astype(float), (isk & (a["k"] >= 0)).astype(float)], \
        [f"lead_{kind}", f"post_{kind}"]


def main():
    say("Item 25, eBay group (exploratory): volume model 19d, all-MTG market control, ban benchmark.")
    D = S.Data(gc=True, say=say)
    sold, exact, other, market, files = ebay()
    log = []
    cs = card_stacks(D, log)
    hz = {P.STACK_TAG[e]: D.horizon(e) for e in (APR, FEB, LAUNCH, BAN)}
    H = {"add": min(hz["apr25"], hz["feb26"]), "launch": hz["launch"], "ban": hz["ban24"]}
    say(f"Horizons {hz}; H used {H}. Other-game cards dropped: {sorted(other & {key(c) for _, _, c, *_ in cs})}")
    missing = sorted({c for _, _, c, *_ in cs if key(c) not in sold})
    out = {"rule": "PREREG 19d, 25 (exploratory); DEVIATIONS clarifications 2026-12-14 (item 25, eBay group)",
           "run_date": S.today(), "ebay_files": [f.name for f in files], "horizons": hz, "H": H,
           "cards_without_ebay_series": missing, "flag_19e": "positive control FAILED validation (19e)"}

    add_only = [x for x in cs if x[0] in ("apr25", "feb26")]
    a = rows_for(add_only, sold, other, H)
    cols, names = lead_post(a, "add")
    say("1. Volume model 19d …")
    out["volume"], f1 = ppml(a, cols, names, "e25_vol")
    approx = {kk for kk, ex in exact.items() if not ex}
    a2 = rows_for(add_only, sold, other | approx, H)
    c2, n2 = lead_post(a2, "add")
    out["volume_exact_only"], _ = ppml(a2, c2, n2, "e25_vol_exact")
    out["volume_exact_only"]["approx_cards_dropped"] = sorted({c for c in a["card"] if key(c) in approx})

    say("2. All-MTG market control …")
    lm = np.array([math.log(market[d]) if market.get(d, 0) > 0 else np.nan for d in a["day"]])
    out["market_control"], _ = ppml(a, cols + [lm], names + ["log_market"], "e25_mkt",
                                    cell=np.zeros(len(a["y"]), dtype=np.int64))
    out["market_control"]["weeks_with_market"] = int(np.isfinite(lm).sum())

    say("3. Ban benchmark …")
    b = rows_for(cs, sold, other, H)
    cols, names = [], []
    for kind in ("add", "launch", "ban"):
        cc, nn = lead_post(b, kind)
        if cc[1].any():
            cols, names = cols + cc, names + nn
    out["ban_benchmark"], fb = ppml(b, cols, names, "e25_ban", score=("post_ban", "post_add", "post_launch"))
    if fb is not None and "post_ban" in fb.names and "post_add" in fb.names:
        names = fb.names
        R = np.zeros(len(names))
        R[names.index("post_ban")], R[names.index("post_add")] = 1, -1
        out["ban_benchmark"]["ban_minus_add"] = {"beta": float(R @ fb.beta), "se_cr1": float(math.sqrt(R @ fb.V @ R))}
    out["sample_log"] = log

    day = S.today()
    C.OUT.mkdir(parents=True, exist_ok=True)
    (C.OUT / f"e25_volume_{day}.json").write_text(json.dumps(out, indent=2, default=str) + "\n", encoding="utf-8",
                                                  newline="\n")
    pct = lambda x: f"{100 * (math.exp(x) - 1):+.1f}%"  # noqa: E731

    def tbl(r, title):
        if "error" in r:
            return [f"### {title}", "", f"Not estimable: {r['error']} (empty terms: {r['dropped_empty_terms']}).", ""]
        L = [f"### {title}", "", f"Rows {r['n']:,}, card clusters {r['G']}, treated card-stacks {r['treated_card_stacks']}"
             + (f"; terms with no treated rows left out: {r['dropped_empty_terms']}" if r["dropped_empty_terms"] else "") + ".", "",
             "| Term | b (log count) | % | CR1 se | 95% (CR1) | score-bootstrap p |", "|---|---|---|---|---|---|"]
        for nm, x in r["terms"].items():
            sb = x.get("score_bootstrap", {}).get("p")
            L.append(f"| {nm} | {x['beta']:+.4f} | {pct(x['beta']) if nm != 'log_market' else '—'} | {x['se_cr1']:.4f} | "
                     f"[{x['ci95_cr1'][0]:+.4f}, {x['ci95_cr1'][1]:+.4f}] | {'—' if sb is None else f'{sb:.4f}'} |")
        return L + [""]
    L = [f"# Item 25, eBay group (exploratory) — run {day}", "",
         "Exploratory (PREREG 19d, 25; readings in DEVIATIONS, clarifications 2026-12-14). eBay Product Research weekly "
         "sold counts (lower bound; keyword search). All results carry the 19e flag.", "",
         f"Horizons: {H}. Cards without an eBay series: {missing or 'none'}.", "", "## 1. Volume model (19d)", ""]
    L += tbl(out["volume"], "Main")
    L += tbl(out["volume_exact_only"], f"Exact-count cards only (dropped: {out['volume_exact_only']['approx_cards_dropped'] or 'none'})")
    L += ["## 2. All-MTG market series as the volume control", ""] + tbl(out["market_control"], "Card × stack effects + log all-MTG count")
    L += ["## 3. Ban benchmark (2024-09-23 bans vs. Game Changer status)", ""] + tbl(out["ban_benchmark"], "Stacked: regular additions, launch, bans")
    if "ban_minus_add" in out["ban_benchmark"]:
        x = out["ban_benchmark"]["ban_minus_add"]
        L.append(f"post_ban − post_add: {x['beta']:+.4f} (CR1 se {x['se_cr1']:.4f}).")
    (C.OUT / f"e25_volume_{day}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    for sec in ("volume", "volume_exact_only", "market_control", "ban_benchmark"):
        for nm, v in out[sec]["terms"].items():
            if nm.startswith("post_"):
                sb = v.get("score_bootstrap", {}).get("p")
                say(f"{sec}: {nm} {v['beta']:+.4f} ({pct(v['beta'])})" + ("" if sb is None else f", score p {sb:.4f}"))
    say(f"Wrote results/phase_e/e25_volume_{day}.md and .json (commit both).")


if __name__ == "__main__":
    main()
