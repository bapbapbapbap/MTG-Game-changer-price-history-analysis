"""Item 25, event group (exploratory, PREREG 25): launch short window, event-time paths beyond H_dir, unban-to-list
cards, the Lutri / Biorhythm pair.

  python analysis/e25_events.py

Exploratory: reported whatever it shows; no confirmatory reading changes. How the text is read: DEVIATIONS,
clarifications 2026-12-14 (item 25, event group), written before this script ran on real data.

  1. Launch short window: the launch stack alone (13b, 1-week horizon), model (b) without moderators: Lead, Post
     (k < min(1, H_c)), Play60; WCR p and 95% interval.
  2. Paths beyond H_dir. Additions: model (a)'s lags past H_add are already in confirmatory_<date>.json (treated rows
     carry their full post-window there); tabulated here, no new fit. Removals: model (a)'s removal windows end at
     H_rem = 6, so the removal path is refitted with post-windows not cut at the next list event (as robustness
     `no_next_list_cut`), removal lags k = 0..min(52, last observed) - 1, additions as in model (a).
  3. Unban-to-list cards: every `unban_to_gc` event inside a primary stack (2025-04-22; 2026-02-09), as its own
     treated group against that stack's clean donors; Lead, Post (k < min(H_add, H_c)), Play60.
  4. Lutri / Biorhythm (both unbanned 2026-02-09; Biorhythm listed, Lutri not): each card alone as the treated card in
     the February stack against its clean donors, Lead, Post (k < min(H_add, H_c)), Play60; the two estimates and
     their difference (CR1 se from the two fits, treated as independent; descriptive).
Writes results/phase_e/e25_events_<date>.md and .json (estimates; no prices). All results carry the 19e flag.
"""
import json
import math
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import confirm as C  # noqa: E402
import panel as P  # noqa: E402
import robustness as RB  # noqa: E402
import stacks as S  # noqa: E402

LAUNCH, APR, OCT, FEB = P.EVENTS
H_ADD = C.FROZEN_H["add"]
MAX_LAG = 52


def say(*a):
    print(*a, flush=True)


def pct(x):
    return f"{100 * (math.exp(x) - 1):+.1f}%"


def group_rows(D, log, stack_events, kind):
    """Rows for treated (card, e) pairs of one kind plus the clean donors of each stack used."""
    R = S.Rows()
    for e in sorted({e for _, e in stack_events}):
        tag = P.STACK_TAG[e]
        for card, ee in stack_events:
            if ee != e:
                continue
            w = D.windows(card, e)
            why, rows = w["drop"], None
            if not why:
                rows = D.card_stack_rows(card, e, w)
                why = "" if rows else "no_printing_enters"
            log.append({"unit": f"{kind}:{tag}", "card": card, "role": "treated", "fate": why or "in"})
            if not why:
                R.add(tag, card, D.segment[card], rows, 1, hc=len(w["post"]))
        n = Counter()
        for card in sorted(D.donor_seg):
            w, _, why = D.clean_donor(card, e)
            rows = None if why else D.card_stack_rows(card, e, w)
            if not why and rows is None:
                why = "no_printing_enters"
            n[why or "clean"] += 1
            if not why:
                R.add(tag, card, D.segment[card], rows, 0, hc=len(w["post"]))
        log.append({"unit": f"{kind}:{tag}", "card": "(donors)", "role": "donors", "fate": dict(n)})
    return R


def lead_post_fit(a, H, label, only=None):
    """Lead, Post (k < min(H, H_c)), Play60 on rows a; `only`: keep just this treated card."""
    t = a["treat"].copy()
    if only is not None:
        t = t * (a["card"].astype(str) == only)
        base = (a["treat"] == 0) | (t == 1)
    else:
        base = np.ones(len(t), bool)
    k, hc = a["k"], a["hc"].astype(float)
    keep = base & ((t == 0) | (k < np.minimum(H, hc)))
    f = C.fit(a, keep, [t * ((k >= -9) & (k <= -1)), t * (k >= 0), a["play60"]], ["lead", "post", "play60"])
    return {"post": f.row("post", f"{label}_post", ci=("95",)), "lead": f.row("lead", f"{label}_lead", ci=("95",)),
            "n": f.n, "G": f.G, "treated": sorted(set(a["card"][(t == 1) & keep].astype(str)))}


def main():
    say("Item 25, event group (exploratory).")
    D = S.Data(gc=True, say=say)
    out = {"rule": "PREREG 25 (exploratory); DEVIATIONS clarifications 2026-12-14 (item 25, event group)",
           "run_date": S.today(), "flag_19e": "positive control FAILED validation (19e)"}
    log = []

    say("1. Launch short window …")
    a = RB.build_primary(D, log, (LAUNCH,)).arrays()
    out["launch_short"] = {"H": D.horizon(LAUNCH), **lead_post_fit(a, D.horizon(LAUNCH), "e25_launch")}

    say("2. Paths beyond H_dir …")
    cfs = sorted(C.OUT.glob("confirmatory_*.json"))
    if cfs:
        ma = json.loads(cfs[-1].read_text(encoding="utf-8"))["model_a"]["terms"]
        out["add_path_from_confirmatory"] = {"file": cfs[-1].name, "terms": {
            n: v for n, v in ma.items() if n.startswith("add_k+") and int(n.split("_k")[1]) >= H_ADD}}
    V = RB.variant_data(D, {"no_next": True})
    a = RB.build_primary(V, log, C.PRIMARY).arrays()
    k, treat, d_ = a["k"], a["treat"], a["dir"].astype(str)
    cols, names = [], []
    for d in ("add", "rem"):
        isd = (treat == 1) & (d_ == d)
        for j in sorted(set(k[isd & (k >= -9) & (k < MAX_LAG)])):
            cols.append((isd & (k == j)).astype(float))
            names.append(f"{d}_k{j:+d}")
    keep = (treat == 0) | (k < MAX_LAG)
    fa = C.fit(a, keep, cols + [a["play60"]], names + ["play60"])
    out["rem_path_no_next_list_cut"] = {
        "terms": {n: fa.row(n, "e25_rempath", ci=("95",), rtol=1e-3) for n in names if n.startswith("rem_k")},
        "treated_per_lag": {n: int(len(set(a["card"][keep & (np.asarray(c) > 0)].astype(str)))) for n, c in zip(names, cols)
                            if n.startswith("rem_k")},
        "n": fa.n, "G": fa.G}

    say("3. Unban-to-list cards …")
    ev = [(c, day) for c, evs in D.timeline.items() for day, ch in evs if ch == "unban_to_gc" and day in C.PRIMARY]
    out["unban_events"] = sorted([c, str(day)] for c, day in ev)
    if ev:
        a = group_rows(D, log, ev, "unban").arrays()
        out["unban"] = lead_post_fit(a, H_ADD, "e25_unban")

    say("4. Lutri / Biorhythm …")
    pair = [(c, FEB) for c in ("Lutri, the Spellchaser", "Biorhythm")]
    a = group_rows(D, log, pair, "pair").arrays()
    out["pair"] = {}
    for c, _ in pair:
        if c in set(a["card"][a["treat"] == 1].astype(str)):
            out["pair"][c] = lead_post_fit(a, H_ADD, f"e25_pair_{c[:5]}", only=c)
    if len(out["pair"]) == 2:
        b, l = out["pair"]["Biorhythm"]["post"], out["pair"]["Lutri, the Spellchaser"]["post"]
        out["pair_difference"] = {"beta": b["beta"] - l["beta"], "se_cr1_indep": math.hypot(b["se_cr1"], l["se_cr1"])}
    out["sample_log"] = log

    day = S.today()
    (C.OUT / f"e25_events_{day}.json").write_text(json.dumps(out, indent=2, default=str) + "\n", encoding="utf-8",
                                                  newline="\n")

    def line(name, r):
        return (f"| {name} | {r['beta']:+.4f} | {pct(r['beta'])} | {r['p_two']:.4f} | "
                f"[{r['ci95'][0]:+.4f}, {r['ci95'][1]:+.4f}] |")
    hdr = ["| Term | b | % | WCR p | 95% |", "|---|---|---|---|---|"]
    L = [f"# Item 25, event group (exploratory) — run {day}", "", "Exploratory (PREREG 25; DEVIATIONS clarifications "
         "2026-12-14). All results carry the 19e flag.", "", f"## 1. Launch short window (H = {out['launch_short']['H']})", "",
         f"Treated: {len(out['launch_short']['treated'])} cards; rows {out['launch_short']['n']:,}, clusters {out['launch_short']['G']}.", ""]
    L += hdr + [line("lead", out["launch_short"]["lead"]), line("post", out["launch_short"]["post"])]
    if "add_path_from_confirmatory" in out:
        L += ["", f"## 2a. Addition path past H_add = {H_ADD} (model a, from `{out['add_path_from_confirmatory']['file']}`)", ""] + hdr
        L += [line(n, r) for n, r in sorted(out["add_path_from_confirmatory"]["terms"].items(), key=lambda x: int(x[0].split("_k")[1]))]
    rp = out["rem_path_no_next_list_cut"]
    L += ["", "## 2b. Removal path, post-windows not cut at the next list event (model a)", "",
          "| Week | b | % | WCR p | 95% | treated cards |", "|---|---|---|---|---|---|"]
    for n, r in sorted(rp["terms"].items(), key=lambda x: int(x[0].split("_k")[1])):
        L.append(line(n, r)[:-1] + f" {rp['treated_per_lag'][n]} |")
    if "unban" in out:
        u = out["unban"]
        L += ["", f"## 3. Unban-to-list cards (H = {H_ADD})", "", f"Events: {out['unban_events']}; entering: {u['treated']}.", ""]
        L += hdr + [line("lead", u["lead"]), line("post", u["post"])]
    L += ["", "## 4. Lutri (unbanned, not listed) vs. Biorhythm (unbanned, listed), 2026-02-09", ""] + hdr
    for c, r in out["pair"].items():
        L.append(line(f"{c}: post", r["post"]))
    if "pair_difference" in out:
        x = out["pair_difference"]
        L += ["", f"Biorhythm − Lutri: {x['beta']:+.4f} (CR1 se {x['se_cr1_indep']:.4f}, fits treated as independent; "
              "one pair, descriptive)."]
    (C.OUT / f"e25_events_{day}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    say(f"Launch post {out['launch_short']['post']['beta']:+.4f}, p {out['launch_short']['post']['p_two']:.4f}")
    if "unban" in out:
        say(f"Unban post {out['unban']['post']['beta']:+.4f}, p {out['unban']['post']['p_two']:.4f}")
    if "pair_difference" in out:
        say(f"Biorhythm − Lutri {out['pair_difference']['beta']:+.4f}")
    say(f"Wrote results/phase_e/e25_events_{day}.md and .json (commit both).")


if __name__ == "__main__":
    main()
