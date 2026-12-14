"""Item 25, Game Changer x reprint interaction (design 3), step 2 of 2: the model. Exploratory (PREREG 25).

  python analysis/e25_reprint.py

How the text is read: DEVIATIONS, clarifications 2026-12-14 (item 25, GC x reprint interaction), written before this ran.

Stacks: one per treated event (a Game Changer reprinted while listed) in a pack-odds bucket
(prereg/coverage/reprint_buckets_<run>.csv, analysis/e25_reprint_buckets.py). Controls: the donor-frame cards in the
same bucket (same product, rarity and expected copies per booster in every booster type and finish), repeated across
the bucket's stacks (stacked DiD, Cengiz et al. 2019). Every card is aligned on its own reveal date (design 3): week k
counts from the card's own reveal; its own reprint's supply interval is exempt from 13b (as 19e). Treated card-stacks:
13b; controls: 13b + 13f (as donors). Model (b) without moderators:

    y = printing x stack FE + k x stack x segment FE + b_lead Treat x Lead + b_post Treat x Post + g Play60 + e

Post = all post-window weeks. b_post is Game Changer status x reprint (design 3), not the main effect. CR1 by card, WCR
p and 95% interval (estimate.Fit). Few treated clusters: read as descriptive (MacKinnon & Webb 2017).
Sensitivities fixed in the clarification: (i) post-windows not cut at the next list event; (ii) controls restricted to
prior paper printing count (distinct earlier sets, memorabilia excluded) within [0.5x, 2x] of the stack's treated card.
Also an event path k = -9..12 on the main sample (weeks no treated card reaches left out).

Needs the laptop data: Goldfish series for gc_ever, donors and the bucket-mates (tag reprint_mates), and MTGTop8 rerun
with the mates. Writes results/phase_e/e25_reprint_<date>.md and .json (estimates, counts, card names; no prices).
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

OUT = P.REPO / "results/phase_e"
COV = P.REPO / "prereg/coverage"
PATH_K = list(range(-9, 13))
TAG = "reprint_mates"


def say(*a):
    print(*a, flush=True)


def pct(x):
    return f"{100 * (math.exp(x) - 1):+.1f}%"


def buckets_file():
    fs = sorted(COV.glob("reprint_buckets_*.csv"))
    if not fs:
        sys.exit("No prereg/coverage/reprint_buckets_*.csv. Run `py analysis\\e25_reprint_buckets.py` first.")
    return fs[-1]


def prior_counts():
    """{(card, release date): distinct earlier paper sets, memorabilia excluded} from the 2026-12-06 printings table."""
    sets = defaultdict(list)
    for r in P.read_csv(COV / "reveal_printings_2026-12-06.csv"):
        if r["memorabilia"] != "1":
            sets[r["card"]].append((P.d(r["released_at"]), r["set"]))
    return lambda card, rel: len({s for day, s in sets.get(card, []) if day < rel})


def build(D, bk, next_list="auto"):
    """Rows and a log. `bk`: bucket rows. Returns (Rows, log, stacks)."""
    pc = prior_counts()
    treated = [x for x in bk if x["role"] == "treated" and x["bucket"] != "no_odds"]
    mates = defaultdict(list)
    for x in bk:
        if x["role"] == "control_candidate" and x["bucket"] != "no_odds":
            mates[x["bucket"]].append(x)
    R, log, stacks = S.Rows(), [], []

    def ev(x):
        return P.d(x["reveal_date"]), [(P.d(x["supply_start"]), P.d(x["supply_end"]))]

    for t in treated:
        tag = f"rp:{t['card']}|{t['sets']}|{t['reveal_date']}"
        r, iv = ev(t)
        why = ""
        if t["card"] not in D.by_card:
            why = "no_goldfish_series"
        else:
            w = D.windows(t["card"], r, exempt=iv, next_list=next_list)
            why = w["drop"] or ""
            if not why and D.preprice(t["card"], r, w["pre"]) is None:
                why = "no_pre_price"
            rows = None if why else D.card_stack_rows(t["card"], r, w)
            if not why and rows is None:
                why = "no_printing_enters"
        n_t = pc(t["card"], P.d(t["released_at"]))
        log.append({"stack": tag, "card": t["card"], "role": "treated", "fate": why or "in", "prior_sets": n_t,
                    "pre_weeks": 0 if why == "no_goldfish_series" else len(w["pre"]),
                    "post_weeks": 0 if why == "no_goldfish_series" else len(w["post"])})
        if why:
            continue
        ctrl, fate = [], Counter()
        for m in mates[t["bucket"]]:
            if m["card"] not in D.by_card:
                fate["no_goldfish_series"] += 1
                continue
            rm, ivm = ev(m)
            wm, _, whym = D.clean_donor(m["card"], rm, exempt=ivm, next_list=next_list)
            rowsm = None if whym else D.card_stack_rows(m["card"], rm, wm)
            if not whym and rowsm is None:
                whym = "no_printing_enters"
            fate[whym or "clean"] += 1
            if not whym:
                n_m = pc(m["card"], P.d(m["released_at"]))
                ctrl.append((m["card"], rowsm, wm, n_m))
        if not ctrl:
            log[-1]["fate"] = "no_clean_control"
            stacks.append({"stack": tag, "treated": t["card"], "product": f"{t['sets']} {t['released_at']}",
                           "bucket": t["bucket"], "rarity": t["rarity"], "controls": 0, "control_fates": dict(fate)})
            continue
        R.add(tag, t["card"], D.segment[t["card"]], rows, 1, hc=len(w["post"]), pc_ok=1)
        for card, rowsm, wm, n_m in ctrl:
            R.add(tag, card, D.segment[card], rowsm, 0, hc=len(wm["post"]),
                  pc_ok=int(0.5 * n_t <= n_m <= 2 * n_t))
        stacks.append({"stack": tag, "treated": t["card"], "product": f"{t['sets']} {t['released_at']}",
                       "bucket": t["bucket"], "rarity": t["rarity"], "reveal": t["reveal_date"],
                       "controls": len(ctrl), "controls_pc_ok": sum(0.5 * n_t <= n <= 2 * n_t for *_, n in ctrl),
                       "control_fates": dict(fate)})
    return R, log, stacks


def fit(a, keep, cols, names):
    return E.Fit(a["y"][keep], np.column_stack(cols)[keep], names, a["stack"][keep], a["unit"][keep],
                 a["cell"][keep], a["w"][keep], a["card"][keep])


def lead_post(a, keep, label):
    t, k = a["treat"], a["k"]
    try:
        f = fit(a, keep, [t * ((k >= -9) & (k <= -1)), t * (k >= 0), a["play60"]], ["lead", "post", "play60"])
    except np.linalg.LinAlgError as e:
        return {"error": str(e)}
    return {"post": f.row("post", f"{label}_post", ci=("95",)), "lead": f.row("lead", f"{label}_lead", ci=("95",)),
            "post_minus_lead": f.combo([[-1.0, 1.0, 0.0]], f"{label}_pml"), "n": f.n, "G": f.G,
            "treated_cards": sorted(set(a["card"][(t == 1) & keep].astype(str))),
            "control_cards": len(set(a["card"][(t == 0) & keep].astype(str)))}


def path(a, label):
    t, k = a["treat"], a["k"]
    keep = (t == 0) | (k <= PATH_K[-1])
    ks = [j for j in PATH_K if np.any(keep & (t == 1) & (k == j))]   # event weeks no treated card reaches are left out
    cols = [t * (k == j) for j in ks] + [a["play60"]]
    names = [f"k{j:+d}" for j in ks] + ["play60"]
    try:
        f = fit(a, keep, cols, names)
    except np.linalg.LinAlgError as e:
        return {"error": str(e)}
    return {nm: {"beta": float(f.beta[i]), "se_cr1": float(math.sqrt(f.V[i, i])),
                 "clusters_with_term": f.n_clusters_with_x[nm]} for i, nm in enumerate(names[:-1])}


def main():
    say("Item 25, GC x reprint interaction (exploratory). No prices printed.")
    bf = buckets_file()
    bk = P.read_csv(bf)
    mf = sorted(COV.glob("reprint_mates_*.txt"))
    need = bool(mf) and bool(mf[-1].read_text(encoding="utf-8").strip())
    if need and not (COV / f"scryfall_map_{TAG}.csv").exists():
        sys.exit(f"{mf[-1].name} lists bucket-mates but scryfall_map_{TAG}.csv is missing: run goldfish.py and "
                 f"map_scryfall.py with --tag {TAG} first.")
    D = S.Data(gc=True, donors=True, say=say, extra_tags=(TAG,) if need else ())
    out = {"rule": "PREREG 25 (exploratory); DEVIATIONS clarifications 2026-12-14 (item 25, GC x reprint interaction)",
           "run_date": S.today(), "flag_19e": "positive control FAILED validation (19e)", "buckets_file": bf.name}

    say("Main sample (13b as written) …")
    R, log, stacks = build(D, bk)
    out["log"], out["stacks"] = log, stacks
    if not R.meta:
        say("No stack has a clean treated card and a clean control. Nothing to fit.")
        out["main"] = {"error": "no stack"}
    else:
        a = R.arrays()
        allr = np.ones(len(a["y"]), bool)
        out["main"] = lead_post(a, allr, "e25_reprint")
        out["path"] = path(a, "e25_reprint_path")
        out["sens_prior_printings"] = lead_post(a, (a["treat"] == 1) | (a["pc_ok"] == 1), "e25_reprint_pc")
    say("Sensitivity: post-windows not cut at the next list event …")
    R2, log2, stacks2 = build(D, bk, next_list=None)
    out["sens_no_next_cut"] = {"log": log2, "stacks": stacks2}
    if R2.meta:
        a2 = R2.arrays()
        out["sens_no_next_cut"]["fit"] = lead_post(a2, np.ones(len(a2["y"]), bool), "e25_reprint_nonext")

    day = S.today()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"e25_reprint_{day}.json").write_text(json.dumps(out, indent=2, default=str) + "\n", encoding="utf-8",
                                                 newline="\n")
    L = [f"# Item 25, Game Changer × reprint interaction (exploratory) — run {day}", "",
         "Exploratory (PREREG 25; DEVIATIONS clarifications 2026-12-14). Flagged per 19e (positive control failed). "
         f"Buckets: `{bf.name}`. No prices. Few treated clusters: descriptive.", "",
         "Post = Game Changer status × reprint: how much more (or less) a listed Game Changer's price moves after its "
         "reprint's reveal than bucket-mates given the same copies per booster.", "",
         "## Stacks", "", "| Treated | Product | Bucket | Rarity | Fate | Pre wks | Post wks | Clean controls | Control fates |",
         "|---|---|---|---|---|---|---|---|---|"]
    st = {s["stack"]: s for s in stacks}
    for x in log:
        s = st.get(x["stack"], {})
        L.append(f"| {x['card']} | {s.get('product', '')} | {s.get('bucket', '')} | {s.get('rarity', '')} | {x['fate']} | "
                 f"{x['pre_weeks']} | {x['post_weeks']} | {s.get('controls', '')} | {s.get('control_fates', '')} |")
    L += ["", "## Estimates", "", "| Sample | Term | b | % | p (WCR) | 95% | treated / control cards | G |",
          "|---|---|---|---|---|---|---|---|"]
    for lab, res in (("Main", out.get("main", {})), ("Controls by prior printings", out.get("sens_prior_printings", {})),
                     ("No next-list cut", out["sens_no_next_cut"].get("fit", {"error": "no stack"}))):
        if "error" in res:
            L.append(f"| {lab} | — | {res['error']} | | | | | |")
            continue
        for nm in ("post", "lead"):
            r = res[nm]
            L.append(f"| {lab} | {nm} | {r['beta']:+.4f} | {pct(r['beta'])} | {r['p_two']:.4f} | "
                     f"[{r['ci95'][0]:+.4f}, {r['ci95'][1]:+.4f}] | {len(res['treated_cards'])} / {res['control_cards']} | {res['G']} |")
        r = res["post_minus_lead"]
        L.append(f"| {lab} | post − lead | {r['beta']:+.4f} | {pct(r['beta'])} | {r['p_two']:.4f} | "
                 f"[{r['ci95'][0]:+.4f}, {r['ci95'][1]:+.4f}] | | |")
    if isinstance(out.get("path"), dict) and "error" not in out["path"]:
        L += ["", "## Event path (main sample; CR1 se)", "", "| k | b | se | treated clusters |", "|---|---|---|---|"]
        for nm, r in out["path"].items():
            L.append(f"| {nm} | {r['beta']:+.4f} | {r['se_cr1']:.4f} | {r['clusters_with_term']} |")
    (OUT / f"e25_reprint_{day}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    say("\n".join(L[8:]))
    say(f"\nWrote results/phase_e/e25_reprint_{day}.md and .json (commit both).")


if __name__ == "__main__":
    main()
