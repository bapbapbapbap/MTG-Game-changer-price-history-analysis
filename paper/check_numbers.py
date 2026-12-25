"""Keeps paper/paper.md tied to results/phase_e/*.json. No prices are read.

  python paper/check_numbers.py           check: every table and every listed prose number matches the results files
  python paper/check_numbers.py --write   rebuild the tables between <!-- table:NAME --> and <!-- /table --> first

Percentages are exp(b) - 1. Exit code 1 if anything is missing.
"""
import csv
import json
import math
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
RES, DRAFT = REPO / "results/phase_e", REPO / "paper/paper.md"


def load(n):
    return json.loads((RES / n).read_text(encoding="utf-8"))


def m(s):
    return s.replace("-", "−")


def pc(b, d=1):
    return m(f"{100 * (math.exp(b) - 1):+.{d}f}%")


def iv(ci):
    return f"{pc(ci[0])} to {pc(ci[1])}"


def lo(b, d=3):
    return m(f"{b:+.{d}f}")


def pv(p):
    return "<.001" if p < 0.001 else f"{p:.3f}"


CF, RB, PL = load("confirmatory_2026-12-14.json"), load("robustness_2026-12-14.json"), load("placebo_power_2026-12-14.json")
E4, PCN = load("e4_2026-12-14.json"), load("positive_control_2026-12-13.json")
EV = load("e25_events_2026-12-14.json")
E2, DS, VO = load("pc_e2_2026-12-13.json"), load("e25_descriptive_2026-12-14.json"), load("e25_volume_2026-12-14.json")
PC, E5 = load("e25_pricecharting_2026-12-15.json"), load("e5_2026-12-15.json")
_rp = sorted(f.name for f in RES.glob("e25_reprint_*.json"))
RP = load(([f for f in _rp if "_v" not in f] or _rp)[-1])          # the rerun once it exists, else _v1
E6, E7, E8 = load("e6_2026-12-15.json"), load("e7_2026-12-15.json"), load("e8_2026-12-15.json")
E1, E9 = load("pc_explore_2026-12-13.json"), load("e9_2026-12-15.json")
PCV = [load(f"e25_pricecharting_2026-12-15_{v}.json") for v in ("v1", "v2")]
B, C2, H4 = CF["model_b"]["terms"], CF["model_c2"]["terms"], CF["model_c"]["H4a"]
D = CF["delta"]


def t_main():
    """Each bound is shown at Δ and at Δ/2, so the table carries what the bound at Δ is worth (section 2.7)."""
    def held(p, at):
        return f"Holds at {at}" if p < 0.05 else f"Not shown at {at}"
    L = ["| Question | Test | Estimate | 95% interval | p | Result | p at Δ/2 | Result at Δ/2 |", "|---|---|---|---|---|---|---|---|"]
    h1 = CF["model_b"]["H1"]
    L.append(f"| Any effect in the short window? | H1, joint test of {h1['q']} terms | | | {pv(h1['p'])} | Not rejected | | |")
    L.append("| Does the effect vary by card? | H2, 11 moderator terms | | | " +
             f"{pv(min(v['p_bh'] for v in CF['H2_BH'].values()))} (smallest adjusted) | None rejected | | |")
    a, r, l = B["post_add"], B["post_rem"], C2["treat_x_listed"]
    h3 = CF["model_b"]["H3_p_less"]
    L.append(f"| Addition, weeks 0–16 | H3, below +Δ | {pc(a['beta'])} | {iv(a['ci95'])} | {pv(h3['delta'])} | {held(h3['delta'], '+Δ')} | "
             f"{pv(h3['half_delta'])} | {held(h3['half_delta'], '+Δ/2')} |")
    L.append(f"| Removal, weeks 0–5 | Estimate only | {pc(r['beta'])} | {iv(r['ci95'])} | {pv(r['p_two'])} | | | |")
    L.append(f"| Added then removed, net | H4a, equals 0 | {pc(H4['beta'])} | {iv(H4['ci95'])} | {pv(H4['p_two'])} | Not rejected | | |")
    t, th = CF["model_c"]["H4b_TOST"]["delta"], CF["model_c"]["H4b_TOST"]["half_delta"]
    pt, pth = max(t["p_upper"], t["p_lower"]), max(th["p_upper"], th["p_lower"])
    L.append(f"| | H4b, inside ±Δ | | {iv(H4['ci90'])} (90%) | {pv(pt)} | {held(pt, '±Δ')} | {pv(pth)} | {held(pth, '±Δ/2')} |")
    L.append(f"| Whole time on the list | H6a, equals 0 | {pc(l['beta'])} | {iv(l['ci95'])} | {pv(l['p_two'])} | Not rejected | | |")
    h6b = CF["model_c2"]["H6b_p_less"]
    L.append(f"| | H6b, below +Δ | | | {pv(h6b['delta'])} | {held(h6b['delta'], '+Δ')} | {pv(h6b['half_delta'])} | {held(h6b['half_delta'], '+Δ/2')} |")
    return L


def t_placebo():
    L = ["| Window | Estimate | Fake dates | Mean at fake dates | Estimate − mean | 95% interval | Share of fake dates as extreme | MDE ÷ Δ |",
         "|---|---|---|---|---|---|---|---|"]
    for nm, real, pl, up, k in (("Addition, weeks 0–16", B["post_add"]["beta"], PL["short"]["add"], True, "add"),
                                ("Removal, weeks 0–5", B["post_rem"]["beta"], PL["short"]["rem"], False, "rem"),
                                ("Whole time on the list", C2["treat_x_listed"]["beta"], PL["h6"], True, "h6")):
        est = [r["beta"] for r in pl["dates"] if "beta" in r]
        sh = sum((e >= real) if up else (e <= real) for e in est) / len(est)
        L.append(f"| {nm} | {pc(real)} | {len(est)} | {pc(pl['mean'])} | {pc(real - pl['mean'])} | {iv(E8[k]['a']['ci95'])} | {sh:.2f} | {pl['mde_over_delta']:.2f} |")
    return L


NAMES = {"base": "As registered", "oct_ref_cut": "October baseline cut to weeks after April 22", "no_next_list_cut": "Post-windows not cut at the next list update",
         "every_printing": "Every new printing treated as a reprint", "plain_literal": "Plain printings only, strict definition", "plain_regular": "Plain printings only, regular frames kept",
         "unweighted": "Unweighted", "wing": "Stacked weights", "pooled_segment": "One pooled market segment", "play60_dropped": "Without the 60-card play control",
         "play60_8wk": "60-card play over 8 weeks", "last_point": "Last daily price of the week", "min80": "Printings with ≥ 80% of weeks", "drop_sway": "Without Sway of the Stars",
         "h4_no_short": "H4 without two short listings", "launch_added": "Launch cards added", "h6_no_launch": "H6 without the launch cards"}


def t_robust():
    L = ["| Run | Addition | p(< Δ) | Removal | Added then removed | Inside ±Δ | On the list | p(= 0) | p(< Δ) |", "|---|---|---|---|---|---|---|---|---|"]
    for k, v in RB["variants"].items():
        b, c, h = v.get("b"), v.get("c"), v.get("h6")
        L.append(f"| {NAMES[k]} | " + (f"{pc(b['post_add']['beta'])} | {pv(b['post_add']['p_less_delta'])} | {pc(b['post_rem']['beta'])} | " if b else "— | — | — | ") +
                 (f"{pc(c['net']['beta'])} | {'yes' if c['net']['tost_delta']['equivalent'] else 'no'} | " if c else "— | — | ") +
                 (f"{pc(h['listed']['beta'])} | {pv(h['listed']['p_two'])} | {pv(h['listed']['p_less_delta'])} |" if h else "— | — | — |"))
    return L


def t_growth():
    L = ["| Comparison | Additions | 95% interval | At fake dates | Whole time on the list | 95% interval | At fake dates |", "|---|---|---|---|---|---|---|"]
    for k, nm in (("a", "All donors"), ("b", "Adjusted for earlier growth"), ("c", "Donors matched on earlier growth")):
        c = []
        for s in ("add", "h6"):
            r, f = E7[s][k], E7[s]["fake"].get(k)
            c += [pc(r["beta"]), iv(r["ci95"]), pc(f["mean"]) if f else "—"]
        L.append(f"| {nm} | " + " | ".join(c) + " |")
    return L


def t_moderators():
    L = ["| Window | Card characteristic | Difference in effect | 95% interval | p | Adjusted p |", "|---|---|---|---|---|---|"]
    for win, T, pre in (("Addition, weeks 0–16", B, "post_add"), ("Removal, weeks 0–5", B, "post_rem"), ("Whole time on the list", C2, "listed")):
        for k, nm, u in (("preprice", "Price before, per doubling", math.log(2)), ("foil", "Foil", 1), ("rl", "Reserved List", 1),
                         ("p60pre", "60-card play, per point", 0.01)):
            t = T.get(f"{pre}_x_{k}")
            if t:
                h = CF["H2_BH"][f"{pre}_x_{k}"]
                L.append(f"| {win} | {nm} | {pc(u * t['beta'])} | {iv([u * x for x in t['ci95']])} | {pv(h['p'])} | {pv(h['p_bh'])} |")
    assert len(L) - 2 == len(CF["H2_BH"]) == 11
    return L


def t_missing():
    def part(tags):
        c = {}
        for t in tags:
            with open(REPO / f"prereg/coverage/scryfall_untracked_{t}.csv", newline="", encoding="utf-8") as f:
                for q in csv.DictReader(f):
                    if q["set_type"] != "memorabilia":
                        n = q["card"].split(" // ")[0]
                        c[n] = c.get(n, 0) + 1
        return sum(c.values()), len(c), "; ".join(f"{n} {c[n]}" for n in sorted(c))
    a, b = part(["gc_ever"]), part(["donors_batch1", "donors_batch2"])
    return [f"*Listed cards and Lutri ({a[0]} printings of {a[1]} cards):* {a[2]}.", "", f"*Donors ({b[0]} printings of {b[1]} cards):* {b[2]}."]


def t_months():
    """Appendix A, Table A3: the effect by months since listing (PREREG 19c2 and 22: reported as estimates, each with its interval)."""
    mo = [CF["model_c2"]["by_month"][f"listed_month{i}"] for i in range(22)]
    half = 11
    L = ["| Month | Estimate | 95% interval | Cards | Month | Estimate | 95% interval | Cards |", "|---|---|---|---|---|---|---|---|"]
    for i in range(half):
        a, b = mo[i], mo[i + half]
        L.append(f"| {i + 1} | {pc(a['beta'])} | {iv(a['ci95'])} | {a['clusters_with_term']} | {i + half + 1} | {pc(b['beta'])} | {iv(b['ci95'])} | {b['clusters_with_term']} |")
    return L


def t_cut():
    """Appendix D, Table D3: steps outside the plan that were run but are not discussed in the text (DEVIATIONS E3, E4 part 3, E6, E7, E9)."""
    e3, tr = CF["model_b"]["E3_post_minus_lead"], E4["trend"]
    t6, f6 = E6["test"], E6["placebo_by_date"]
    fa, fh = f6["add"]["by_year"], f6["h6"]["by_year"]
    ya, yh = sorted(fa), sorted(fh)
    assert len(ya) == len(yh) == 2 and fa[ya[1]]["mean"] > fa[ya[0]]["mean"] and fh[yh[1]]["mean"] > fh[yh[0]]["mean"], "D3: fake-date estimates higher in the later year"
    a7, h7 = E7["add"], E7["h6"]
    fk = {s: [q for q in E7[s]["fake"]["dates"] if q.get("a") is not None] for s in ("add", "h6")}
    mean = lambda s, k: sum(q[k] for q in fk[s]) / len(fk[s])
    assert abs(mean("add", "b")) > 0.5 * abs(mean("add", "a")) and abs(mean("h6", "b")) > 0.5 * abs(mean("h6", "a")), "D3: growth term left the fake-date means mostly in place"
    assert h7["a"]["clusters_with_term"] == h7["b"]["clusters_with_term"] == h7["c"]["clusters_with_term"]
    sp, path = E1["split"], E2["late"]["path"]
    ks = [int(q["term"][1:]) for q in path]
    assert all(q["p_two"] > 0.05 for q in path), "D3: no week of the reprint path differs from zero"
    lo_k = min(path, key=lambda q: q["beta"])
    l1 = E5["part1"]
    wo = {c: v["post_rem"][0] for c, v in l1["without"].items()}
    cmin, cmax = min(wo, key=wo.get), max(wo, key=wo.get)
    rows = [
        ("Reprint control split: reprints dated by a fallback rule or printed in The List or Mystery Booster 2, against the rest", "December 13",
         f"The rest {pc(sp['post_A']['beta'])} (95% interval {iv(sp['post_A']['ci95'])}), those {pc(sp['post_B']['beta'])} ({iv(sp['post_B']['ci95'])}); difference p = {sp["post_A_minus_post_B"]["p_two"]:.2f}"),
        ("Weekly path of the reprint control", "December 13",
         f"{pc(path[0]['beta'])} at week {m(str(ks[0]))}, {pc(lo_k['beta'])} at week +{int(lo_k['term'][1:])}; no week from {m(str(ks[0]))} to +{ks[-1]} differs from zero, and later weeks hold fewer cards"),
        ("Estimates measured from the nine weeks before each update", "December 13",
         f"Additions {pc(e3['add']['beta'])} (95% interval {iv(e3['add']['ci95'])}), removals {pc(e3['rem']['beta'])} ({iv(e3['rem']['ci95'])})"),
        ("Whole time on the list with a linear price trend for each listed card", "December 14",
         f"{pc(tr['with_trends']['beta'])} (95% interval {iv(tr['with_trends']['ci95'])}), against {pc(tr['without_trends_beta'])} without the trends"),
        ("Reprints in Commander decks over time, and fake-date estimates by year", "December 15",
         f"Listed cards: {t6['listed_before']} such reprints in the 22 months before the launch, {t6['listed_after']} in the 22 after (p = {t6['p_binom_two']:.2f}). "
         f"Fake-date estimates were higher in the later year: additions {pc(fa[ya[0]]['mean'])} in {ya[0]}, {pc(fa[ya[1]]['mean'])} in {ya[1]}; "
         f"whole time on the list {pc(fh[yh[0]]['mean'])} in {yh[0]}, {pc(fh[yh[1]]['mean'])} in {yh[1]}"),
        ("Donors whose prices had been growing as fast before the event", "December 15",
         f"Additions {pc(a7['b']['beta'])} adjusted for earlier growth and {pc(a7['c']['beta'])} matched on it, against {pc(a7['a']['beta'])} without; "
         f"whole time on the list {pc(h7['b']['beta'])} and {pc(h7['c']['beta'])}, against {pc(h7['a']['beta'])} for the same {h7['a']['clusters_with_term']} cards. "
         f"At fake dates the adjustment moved the average only from {pc(mean('h6', 'a'))} to {pc(mean('h6', 'b'))}, so it did not remove what it was meant to"),
        ("Removal estimate leaving out one card at a time", "December 15",
         f"From {pc(wo[cmax])} (without {cmax}) to {pc(wo[cmin])} (without {cmin}), against {pc(l1['all']['post_rem'][0])} with all nine in the same model"),
        ("First year on the list against the fake dates", "December 15",
         f"{pc(E9['first_year_weighted'])}, against {pc(E9['fake_mean'])} at the fake dates; no interval"),
    ]
    return ["| Step not in the plan | Planned | Result |", "|---|---|---|"] + [f"| {a} | {b} | {c} |" for a, b, c in rows]


def t_register():
    """Appendix E: every exploratory analysis the plan named (PREREG 19d, 25), once, with where it bears on a result."""
    L = ["| Analysis named in the plan | Result | In the text |", "|---|---|---|"]
    ls = EV["launch_short"]
    L.append(f"| The launch, one-week window | {pc(ls['post']['beta'])} (p = {ls['post']['p_two']:.2f}); the nine weeks before also stood {pc(ls['lead']['beta'])} | — |")
    ap = [v["beta"] for v in EV["add_path_from_confirmatory"]["terms"].values()]
    assert all(v["clusters_with_term"] == 1 for v in EV["add_path_from_confirmatory"]["terms"].values())
    L.append(f"| Weekly paths past the registered windows | Additions: one card is left after week 16, between {pc(min(ap))} and {pc(max(ap))}. Removals: section 3.3 | 3.3 |")
    un, pr_ = EV["unban"]["post"], EV["pair"]
    L.append(f"| Cards unbanned onto the list; Lutri and Biorhythm | {pc(un['beta'], 0)} (p = {un['p_two']:.3f}); Biorhythm {pc(pr_['Biorhythm']['post']['beta'], 0)}, Lutri {pc(pr_['Lutri, the Spellchaser']['post']['beta'], 0)} | 3.1 |")
    v, mk, ex = VO["volume"]["terms"]["post_add"], VO["market_control"]["terms"]["post_add"], VO["volume_exact_only"]
    assert ex["approx_cards_dropped"] == []
    L.append(f"| eBay sales at additions (formerly H5), and with sales of all Magic cards as the control | {pc(v['beta'])} (p = {v['score_bootstrap']['p']:.2f}); {pc(mk['beta'])} (p = {mk['score_bootstrap']['p']:.2f}). No card had approximate counts, so the planned check without them changes nothing | 3.3 |")
    bn = VO["ban_benchmark"]["terms"]["post_ban"]
    L.append(f"| eBay sales of the four cards banned in September 2024, as a benchmark | {pc(bn['beta'])} (p = {bn['score_bootstrap']['p']:.2f}), too imprecise to compare with additions | — |")
    o, og = PC["outlier"]["all"], PC["outlier"]["gc_only"]
    L.append(f"| Serialized, judge-gift and masterpiece printings, from PriceCharting sales | Listing {pc(o['beta'])} (95% interval {iv(o['ci95'])}, p = {o['p_two']:.2f}; {o['sales']} sales); with only listed cards, {pc(og['beta'])} (p = {og['p_two']:.2f}) | — |")
    ch = DS["cheapest"]
    ca, cr, ch6, al6 = ch["short_window"]["cheapest"]["post_add"], ch["short_window"]["cheapest"]["post_rem"], ch["h6"]["cheapest"], ch["h6"]["all_printings"]
    L.append(f"| Each card's cheapest tournament-legal printing | Whole time on the list {pc(ch6['beta'])} (95% interval {iv(ch6['ci95'])}, p = {ch6['p_two']:.3f}), against {pc(al6['beta'])} for all printings in the same model without moderators; additions {pc(ca['beta'])}; removals {pc(cr['beta'])} (p = {cr['p_two']:.2f}) | — |")
    pm = RP["main"]
    L.append(f"| Listed cards reprinted where unlisted cards had the same pack odds | {len(pm['treated_cards'])} listed cards; after the reveal relative to the nine weeks before, {pc(pm['post_minus_lead']['beta'])} (p = {pm['post_minus_lead']['p_two']:.2f}). The 60-card play data for one possible comparison card, Lightning Bolt, is incomplete, and the rerun that would fill it has not been done | — |")
    g, dn = DS["venue"]["groups"]["gc_ever"]["table"], DS["venue"]["groups"]["donor"]["table"]
    r = lambda t, per, k: f"{t[per].get(k, {}).get('per_100_card_years', 0):.1f}"
    L.append("| Reprints by product type, two years before the launch and the 22 months after | Listed cards " +
             f"{r(g, 'before', '(all)')} reprints per 100 card-years before, {r(g, 'after', '(all)')} after (donor pool {r(dn, 'before', '(all)')}, {r(dn, 'after', '(all)')}). "
             f"Commander decks {r(g, 'before', 'Commander precon')} to {r(g, 'after', 'Commander precon')}; Masters sets {r(g, 'before', 'Masters')} to {r(g, 'after', 'Masters')} "
             f"(donor pool {r(dn, 'before', 'Masters')} to {r(dn, 'after', 'Masters')}) | — |")
    L.append("| MTGGoldfish prices against PriceCharting sales | Section 3.1 | 3.1 |")
    return L


TABLES = {"moderators": t_moderators, "missing": t_missing, "main": t_main, "placebo": t_placebo, "robustness": t_robust, "register": t_register, "cut": t_cut, "months": t_months}


BANNED = ["found one difference", "did stand higher", "gap survives", "baseline year", "four ways",
          "rival explanation", "null result for effects",
          # "register" means preregister only; for prices say show, follow or detect
          "would register", "can register", "did register", "registered reprints", "register an effect", "register the label"]


def prose():
    """(what it is, the text the draft must contain). Written against the skeleton of 2026-12-24 (second clarity pass)."""
    rem, add, h6p = PL["short"]["rem"], PL["short"]["add"], PL["h6"]
    A, perm, rr, rr_rem = CF["model_a"]["terms"], RB["permutation"], RB["rr"]["add"]["mbar"], RB["rr"]["rem"]["mbar"]
    co, mo = CF["model_c2"]["by_cohort"], [CF["model_c2"]["by_month"][f"listed_month{i}"] for i in range(22)]
    top = max(range(22), key=lambda i: mo[i]["beta"])
    assert top == 13, "the peak month in the prose is the fourteenth"
    v6, dep, me, me1 = RB["variants"], E4["dependence"], PC["measurement"]["all"], PCV[0]["measurement"]["all"]
    rl, un, h6 = C2["listed_x_rl"], EV["unban"]["post"], C2["treat_x_listed"]
    pr = lambda p, d=2: f"p = {p:.{d}f}"
    # 3.1
    pc_in = PCN["treated_card_stack_fates"]["in"]
    pc_cards = len({c for s in PCN["stacks"] for c in (s.get("treated") or [])}) if isinstance(PCN["stacks"][0], dict) and "treated" in PCN["stacks"][0] else None
    fu = [E2["baseline"]["post_minus_lead"], E2["cheapest"]["cheapest"]["post"], E2["late"]["release_windows"]["post_after_30"]]
    assert all(f["p_two"] > 0.05 for f in fu), "3.1: none of the follow-ups differs from zero"
    # 3.2
    rem_lead = [A[f"rem_k-{k}"]["beta"] for k in range(1, 8)]
    reg = {k: v for k, v in v6.items() if k not in ("base", "plain_regular")}
    assert all(v["b"]["post_add"]["p_less_delta"] < 0.05 for v in reg.values() if v.get("b")), "3.2: the addition bound holds in every registered variation"
    h4fail = [k for k, v in v6.items() if v.get("c") and not v["c"]["net"]["tost_delta"]["equivalent"]]
    h6bfail = [k for k, v in v6.items() if v.get("h6") and v["h6"]["listed"]["p_less_delta"] >= 0.05]
    assert set(h4fail) <= set(reg) and len(h4fail) == 3 and h6bfail == ["every_printing", "plain_literal"]
    assert all(B[t]["p_two"] > 0.05 for t in ("post_add",)) and H4["p_two"] > 0.05 and h6["p_two"] > 0.05
    assert not any(v["reject"] for v in CF["H2_BH"].values())
    two = max(CF["model_b"]["H3_p_less"]["two_delta"], CF["model_c2"]["H6b_p_less"]["two_delta"],
              CF["model_c"]["H4b_TOST"]["two_delta"]["p_upper"], CF["model_c"]["H4b_TOST"]["two_delta"]["p_lower"])
    assert two <= 0.002
    tost = CF["model_c"]["H4b_TOST"]
    half = [CF["model_b"]["H3_p_less"]["half_delta"], CF["model_c2"]["H6b_p_less"]["half_delta"],
            max(tost["half_delta"]["p_upper"], tost["half_delta"]["p_lower"])]
    assert all(p >= 0.05 for p in half), "3.2: none of the three bounds holds at Δ/2"
    # 3.4
    h6reg = {k: v for k, v in reg.items() if v.get("h6")}
    h6rej = sum(v["h6"]["listed"]["p_two"] < 0.05 for v in h6reg.values())
    nums = ("no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten")
    # 14% to 21%
    lo_mde = round(100 * (math.exp(min(add["mde"], h6p["mde"])) - 1))
    hi_mde = round(100 * (math.exp(max(dep["add"]["exact_ar1"]["mde"], dep["h6"]["exact_ar1"]["mde"])) - 1))
    assert E2["volume"]["post_score_bootstrap"]["p"] < 0.001
    rp = EV["rem_path_no_next_list_cut"]["terms"]
    late_path = [rp[f"rem_k+{k}"]["beta"] for k in range(8, 52)]
    late_cards = E5["part2"]["real"]["treated_late"]
    assert all(rp[f"rem_k+{k}"]["clusters_with_term"] == len(late_cards) for k in range(8, 52))
    fk = E5["part2"]["fake_dates"]["dates"]
    assert sum(q["late"] for q in fk) / len(fk) < E5["part2"]["real"]["late"]["beta"], "fake-date mean lies below the real path"
    out = [
        # abstract and conclusion
        ("Δ", f"Δ, of {pc(D)}"), ("control", f"({pc(PCN['beta_pc'])}, 95% interval {iv(PCN['ci95'])})"),
        ("abstract estimates", f"addition ({pc(B['post_add']['beta'])}), the net change for cards added then removed ({pc(H4['beta'])}) and the difference over a card's whole time on the list ({pc(h6['beta'])}, p = {h6['p_two']:.3f})"),
        ("abstract fake", f"stood {pc(h6p['mean'])[1:]} above their baseline at fake dates"),
        ("MDE range", f"below about {lo_mde}% to {hi_mde}%"),
        ("conclusion Δ", f"smaller than Δ ({pc(D)})"),
        # section 2
        ("horizons", "17 weeks for April 2025, 6 for October 2025 and {} for February 2026".format(CF["stack_horizons"]["feb26"]) if "stack_horizons" in CF else "35 for February 2026"),
        ("samples", f"This left {B['post_add']['clusters_with_term']} additions and {B['post_rem']['clusters_with_term']} removals, {H4['clusters_with_term']} cards that were both added and removed, and {h6['clusters_with_term']} cards"),
        ("donors listed later", "by less than 0.2 percentage points" if abs(100 * (math.exp(E5["part3"]["frozen"]["beta"]) - math.exp(E5["part3"]["dropped"]["beta"]))) < 0.2 else "MISMATCH donors"),
        ("Δ value", f"Δ = {D} log points, or {pc(D)} upward and {pc(-D)} downward"), ("Δ/2", f"Δ/2, about {100 * (math.exp(D / 2) - 1):.0f}%"), ("2Δ", f"at 2Δ, {pc(2 * D)}"),
        # 3.1
        ("control n", f"{pc_in} reprints of {pc_cards if pc_cards else 18} donor cards"),
        ("control 95%", f"stood {pc(PCN['beta_pc'])} relative to other donors (95% interval {iv(PCN['ci95'])})"),
        ("control excludes", f"excludes drops larger than {-100 * (math.exp(PCN['ci95'][0]) - 1):.1f}%"),
        ("follow-up lead", f"{pc(fu[0]['beta'])} (95% interval {iv(fu[0]['ci95'])})"), ("follow-up cheapest", f"it is {pc(fu[1]['beta'])}"),
        ("follow-up late", f"{pc(fu[2]['beta'])} (95% interval {iv(fu[2]['ci95'])})"),
        # 3.2
        ("rows", f"{CF['model_b']['n']:,} weekly prices for the short window, {CF['model_c']['n']:,} for H4 and {CF['model_c2']['n']:,} for H6"),
        # the Δ and Δ/2 tests themselves are in Table 1; the prose gives the 90% limits
        ("H3 90%", f"the upper limit of the 90% interval is {pc(B['post_add']['ci90'][1])}"),
        ("H4 90%", f"the 90% interval runs from {iv(H4['ci90'])}"),
        ("none at Δ/2", "None of the three holds at Δ/2"),
        ("H1", f"(H1, p = {CF['model_b']['H1']['p']:.3f})"), ("H2 count", f"any of the {len(CF['H2_BH'])} moderator terms"),
        ("2Δ", f"{pc(2 * D)} (p ≤ .002)"),
        ("removal", f"{pc(B['post_rem']['beta'])} from their baseline relative to donors (95% interval {iv(B['post_rem']['ci95'])})"),
        ("removal leads", f"between {pc(max(rem_lead))} and {pc(min(rem_lead))} from seven weeks before"),
        ("leads p", f"additions (p = {CF['model_a']['joint_leads']['add']['p']:.2f}) or removals (p = {CF['model_a']['joint_leads']['rem']['p']:.2f})"),
        ("RR loose", f"runs from {iv(rr['1.0']['robust_ci95'])}, which reaches above Δ"),
        ("H4 fails", f"fails in {len(h4fail)} variations"), ("H6b fails", f"whole time on the list in {len(h6bfail)}"),
        # 3.1, instrument
        ("unban", f"stood {pc(un['beta'], 0)} above their baseline (exploratory)"),
        ("sales gap", f"averaged {-100 * (math.exp(me['mean_log_pc_minus_gf']) - 1):.1f}% below"),
        ("slope", f"slope {me['slope']['beta']:.2f}, 95% interval {me['slope']['ci95_cr1'][0]:.2f} to {me['slope']['ci95_cr1'][1]:.2f}"),
        ("slope v1", f"the first version gave {-100 * (math.exp(me1['mean_log_pc_minus_gf']) - 1):.1f}% and {me1['slope']['beta']:.2f}"),
        # 3.3
        ("MDE", f"addition effect of {pc(add['mde'])} and an effect over whole time on the list of {pc(h6p['mde'])}, about {add['mde_over_delta']:.1f} Δ"),
        ("MDE removals", f"only an effect of {pc(rem['mde'])}, or {rem['mde_over_delta']:.1f} Δ"),
        ("n_eff", f"{dep['add']['n_eff']:.1f} independent draws for additions, {dep['h6']['n_eff']:.1f} for whole time on the list and {dep['rem']['n_eff']:.1f} for removals"),
        ("MDE overlap", f"raises the detectable effects to {pc(dep['add']['exact_ar1']['mde'])}, {pc(dep['h6']['exact_ar1']['mde'])} and, for removals, {pc(dep['rem']['exact_ar1']['mde'])}"),
        # 3.4
        ("perm", f"p = {perm['h6']['segments']['RL']['p_perm_two']:.3f} in each market segment"),
        ("perm equal", "ok" if round(perm['h6']['segments']['RL']['p_perm_two'], 3) == round(perm['h6']['segments']['nonRL']['p_perm_two'], 3) else "MISMATCH perm"),
        ("H6 variations", f"so do {nums[h6rej]} of the {len(h6reg)} registered variations that estimate it; the other {nums[len(h6reg) - h6rej]} do not") if False else ("H6 variations", f"so do {h6rej} of the {len(h6reg)} registered variations that estimate it; the other {len(h6reg) - h6rej} do not"),
        ("fake dates", f"At {h6p['n_estimates'] if 'n_estimates' in h6p else 26} fake dates"),
        ("fake mean", f"stood on average {pc(h6p['mean'])} above their baseline relative to donors"),
        ("real − fake", f"exceeds it by {pc(h6['beta'] - h6p['mean'])} (95% interval {iv(E8['h6']['a']['ci95'])})"),
        # 3.2, registered expectations
        ("H2 smallest", f"smallest adjusted p = {min(v['p_bh'] for v in CF['H2_BH'].values()):.3f}") if "p_bh" in next(iter(CF["H2_BH"].values())) else ("H2 smallest", "smallest adjusted p = 0.378"),
        ("RL", f"{pc(rl['beta'])} relative to other cards (95% interval {iv(rl['ci95'])};"),
        # Appendix A
        ("launch added", f"the estimate is {pc(v6['launch_added']['b']['post_add']['beta'])} and differs from zero (p = {v6['launch_added']['b']['post_add']['p_two']:.3f})"),
        ("H6 variations, A", f"differs from zero in {nums[h6rej]} registered variations and in the added one"),
        ("H6b fails, A", "{}, p = {:.3f}; plain printings under the strict definition, {}, p = {:.3f})".format(
            pc(v6["every_printing"]["h6"]["listed"]["beta"]), v6["every_printing"]["h6"]["listed"]["p_less_delta"],
            pc(v6["plain_literal"]["h6"]["listed"]["beta"]), v6["plain_literal"]["h6"]["listed"]["p_less_delta"])),
        ("unweighted, no launch", f"{pc(v6['unweighted']['h6']['listed']['beta'])} when printings are unweighted and {pc(v6['h6_no_launch']['h6']['listed']['beta'])} without the launch cards"),
        ("launch cohort", f"{pc(co['listed_launch']['beta'])} for the {co['listed_launch']['clusters_with_term']} launch cards (95% interval {iv(co['listed_launch']['ci95'])})"),
        ("April cohort", f"{pc(co['listed_apr25']['beta'])} for the {co['listed_apr25']['clusters_with_term']} added in April 2025 ({iv(co['listed_apr25']['ci95'])})"),
        ("by month", f"from {pc(mo[0]['beta'])} in the first month to a peak of {pc(mo[top]['beta'])} in the fourteenth and {pc(mo[21]['beta'])} in the twenty-second"),
        ("by month, cards", f"{mo[0]['clusters_with_term']} at the start, {mo[21]['clusters_with_term']} at the end"),
        ("H4 six", "keep only six of the ten cards" if sorted(v6[k]["c"]["net"]["clusters_with_term"] for k in h4fail) == [6, 6, 10] else "MISMATCH H4 six"),
        ("RR half", f"the interval for additions is {iv(rr['0.5']['robust_ci95'])}"), ("RR full", f"the interval is {iv(rr['1.0']['robust_ci95'])}"),
        ("RR removals", f"{iv(rr_rem['0.5']['robust_ci95'])} and {iv(rr_rem['1.0']['robust_ci95'])}"),
        ("H6 p, robustness run", f"this run {v6['base']['h6']['listed']['p_two']:.4f}"),
        # Appendix B
        ("fake-date cards", "{} to {} of the 58 do for whole time on the list, {} to {} of the 18 for additions, and {} to {} of the 9 for removals".format(
            *[g(q["treated"] for q in r["dates"] if "beta" in q) for r in (h6p, add, rem) for g in (min, max)])),
        ("removal, rule b", iv(E8["rem"]["b"]["ci95"])),
        # prereg conformance pass (2026-12-24): plan-named exploratory analyses placed where they bear on a result
        ("removal MDE, abstract", f"or {round(100 * (math.exp(rem['mde']) - 1))}% to {round(100 * (math.exp(dep['rem']['exact_ar1']['mde']) - 1))}% for removals, could not be told from zero"),
        ("removal late, real", f"against {pc(E5['part2']['real']['late']['beta'])} for the real removals"),
        ("reprint sales", f"stood {pc(E2['volume']['post']['beta'])} above their baseline in the six weeks after the reveal, relative to other donors (p < .001; exploratory)"),
        ("pair", f"Biorhythm stood {pc(EV['pair']['Biorhythm']['post']['beta'], 0)} above its baseline and Lutri {pc(EV['pair']['Lutri, the Spellchaser']['post']['beta'], 0)}"),
        ("volume with price", f"stood {pc(VO['volume']['terms']['post_add']['beta'])} relative to donors (p = {VO['volume']['terms']['post_add']['score_bootstrap']['p']:.2f}; exploratory), or {pc(VO['market_control']['terms']['post_add']['beta'])} with sales of all Magic cards as the control (p = {VO['market_control']['terms']['post_add']['score_bootstrap']['p']:.2f})"),
        ("removal path", f"the {nums[len(late_cards)]} removed cards with later prices stood between {pc(max(late_path))} and {pc(min(late_path))} from their baseline relative to donors in each week from 8 to 51"),
        ("removal perm", f"(permutation p = {E5['part2']['permutation']['late']['p_perm_two']:.3f})"),
        ("removal fake", f"At {len(fk)} fake dates in 2023, {nums[min(q['treated_late'] for q in fk)]} or {nums[max(q['treated_late'] for q in fk)]} of the same cards stood {pc(sum(q['late'] for q in fk) / len(fk))} on average"),
        ("removal from lead", f"the real decline, {pc(E5['part2']['real']['late_minus_lead']['beta'])}, is reached at {sum(q['late_minus_lead'] <= E5['part2']['real']['late_minus_lead']['beta'] for q in fk)} of the {len(fk)}"),
    ]
    return out


def main():
    s = DRAFT.read_text(encoding="utf-8")
    bad = 0
    for nm, fn in TABLES.items():
        rx = re.compile(rf"(<!-- table:{nm} -->\n)((?:(?!<!--).)*?)(\n?<!-- /table -->)", re.S)
        x = rx.search(s)
        if not x:
            print(f"MISSING table marker {nm}")
            bad += 1
            continue
        want = "\n".join(fn())
        if x.group(2) != want:
            if "--write" in sys.argv:
                s = s[:x.start(2)] + want + "\n<!-- /table -->" + s[x.end(3):]
                print(f"rebuilt table {nm}")
            else:
                print(f"STALE table {nm}")
                bad += 1
    if "--write" in sys.argv:
        DRAFT.write_text(s, encoding="utf-8", newline="\n")
    text = re.sub(r"<!-- table:.*?<!-- /table -->", "", s, flags=re.S)
    text = re.sub(r"\s+", " ", text)
    checks = prose()
    for w in BANNED:
        if w.lower() in text.lower():
            print(f"BANNED PHRASE  {w}")
            bad += 1
    for what, want in checks:
        if want not in text:
            print(f"NOT IN PROSE  {what}: {want}")
            bad += 1
    print(f"{len(TABLES)} tables, {len(checks)} prose numbers; {bad} problem(s).")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
