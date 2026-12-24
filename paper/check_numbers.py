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
    L = ["| Question | Test | Estimate | 95% interval | p | Result |", "|---|---|---|---|---|---|"]
    h1 = CF["model_b"]["H1"]
    L.append(f"| Any effect in the short window? | H1, joint test of {h1['q']} terms | | | {pv(h1['p'])} | Not rejected |")
    L.append("| Does the effect vary by card? | H2, 11 moderator terms | | | " +
             f"{pv(min(v['p_bh'] for v in CF['H2_BH'].values()))} (smallest adjusted) | None rejected |")
    a, r, l = B["post_add"], B["post_rem"], C2["treat_x_listed"]
    L.append(f"| Addition, weeks 0–16 | H3, below +Δ | {pc(a['beta'])} | {iv(a['ci95'])} | {pv(CF['model_b']['H3_p_less']['delta'])} | Supported |")
    L.append(f"| Removal, weeks 0–5 | Estimate only | {pc(r['beta'])} | {iv(r['ci95'])} | {pv(r['p_two'])} | |")
    L.append(f"| Added then removed, net | H4a, equals 0 | {pc(H4['beta'])} | {iv(H4['ci95'])} | {pv(H4['p_two'])} | Not rejected |")
    t = CF["model_c"]["H4b_TOST"]["delta"]
    L.append(f"| | H4b, inside ±Δ | | {iv(H4['ci90'])} (90%) | {pv(max(t['p_upper'], t['p_lower']))} | Supported |")
    L.append(f"| Whole time on the list | H6a, equals 0 | {pc(l['beta'])} | {iv(l['ci95'])} | {pv(l['p_two'])} | Not rejected |")
    L.append(f"| | H6b, below +Δ | | | {pv(CF['model_c2']['H6b_p_less']['delta'])} | Supported |")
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


TABLES = {"moderators": t_moderators, "missing": t_missing, "main": t_main, "growth": t_growth, "placebo": t_placebo, "robustness": t_robust}


def prose():
    """(what it is, the text the draft must contain)."""
    rem, add = PL["short"]["rem"], PL["short"]["add"]
    late = [v for k, v in EV["rem_path_no_next_list_cut"]["terms"].items() if int(k.split("_k")[1]) >= 10]
    A, perm, rr = CF["model_a"]["terms"], RB["permutation"], RB["rr"]["add"]["mbar"]
    def year(y):
        x = [q["beta"] for q in PL["short"]["rem"]["dates"] if q["date"].startswith(y) and "beta" in q]
        return pc(sum(x) / len(x))

    rem24 = [q["beta"] for q in PL["short"]["rem"]["dates"] if q["date"].startswith("2024") and "beta" in q]
    pr = lambda p, d=2: f"p = {p:.{d}f}"
    co, mo = CF["model_c2"]["by_cohort"], [CF["model_c2"]["by_month"][f"listed_month{i}"] for i in range(22)]
    top = max(range(22), key=lambda i: mo[i]["beta"])
    assert top == 13, "the peak month in the prose is the fourteenth"
    ap = [v["beta"] for v in EV["add_path_from_confirmatory"]["terms"].values()]
    ev = {g: {w: {k: v["events"] for k, v in DS["venue"]["groups"][g]["table"][w].items()} for w in ("before", "after")} for g in DS["venue"]["groups"]}
    gc = ev["gc_ever"]
    tot = lambda w: sum(v for k, v in gc[w].items() if not k.startswith("("))
    assert tot("before") == tot("after") == 52 and gc["after"].get("Masters", 0) == 0
    e2pl = E2["baseline"]["post_minus_lead"]
    ch, un, vo = DS["cheapest"]["h6"], EV["unban"]["post"], VO["ban_benchmark"]["terms"]
    out, me, rp, ls = PC["outlier"], PC["measurement"]["all"], RP["main"]["post_minus_lead"], EV["launch_short"]
    yr = {g: {y: v["mean"] for y, v in E6["placebo_by_date"][g]["by_year"].items()} for g in ("add", "h6")}
    re, fk, pe = E5["part2"]["real"], E5["part2"]["fake_dates"], E5["part2"]["permutation"]
    e3, rl, v6 = CF["model_b"]["E3_post_minus_lead"], C2["listed_x_rl"], RB["variants"]
    assert v6["plain_regular"]["h6"]["listed"]["p_two"] < 0.05, "the added variation rejects H6a"
    _mo = [CF["model_c2"]["by_month"][f"listed_month{i}"]["beta"] for i in range(22)]
    assert min(_mo) > 0 and CF["model_c2"]["by_cohort"]["listed_launch"]["beta"] > 0 and CF["model_c2"]["by_cohort"]["listed_apr25"]["beta"] > 0, "4.5: the slices point the same way"
    vol, rr_rem = E2["volume"], RB["rr"]["rem"]["mbar"]
    assert vol["post_score_bootstrap"]["p"] < 0.001 and not any(v["reject"] for v in CF["H2_BH"].values())
    assert [k for k, v in v6.items() if v.get("h6") and v["h6"]["listed"]["p_less_delta"] >= 0.05] == ["every_printing", "plain_literal"]
    assert max(CF["model_b"]["H3_p_less"]["two_delta"], CF["model_c2"]["H6b_p_less"]["two_delta"],
               CF["model_c"]["H4b_TOST"]["two_delta"]["p_upper"], CF["model_c"]["H4b_TOST"]["two_delta"]["p_lower"]) < 0.05
    fake = {"add": [q["beta"] for q in PL["short"]["add"]["dates"] if "beta" in q], "h6": [q["beta"] for q in PL["h6"]["dates"] if "beta" in q]}
    real = {"add": B["post_add"]["beta"], "h6": C2["treat_x_listed"]["beta"]}
    best = {k: f"{sum(b >= real[k] for b in v)} of the {len(v)}" for k, v in fake.items()}
    assert abs(ls["post"]["beta"] - ls["lead"]["beta"]) < 0.001, "the launch cards stood in the same place the week after"
    return [
        ("fake dates at or above, list", f"the estimate at {best['h6']} fake dates was at least as large"), ("fake dates at or above, additions", f"for additions, {best['add']} were"),
        ("before the launch", f"already stood {pc(ls['lead']['beta'])} above"), ("before later additions", f"stood only {pc(B['lead_add']['beta'])} above"),
        ("fake mean, 4.4", f"stood {pc(PL['h6']['mean'])} above theirs over 52 weeks"), ("fake additions, 4.4", f"stood {pc(PL['short']['add']['mean'])} above their baseline over 17 weeks"),
        ("control, dated reprints", f"gives {pc(E1['split']['post_A']['beta'])}, each"),
        ("control, cheapest", f"cheapest printing gives {pc(E2['cheapest']['cheapest']['post']['beta'])}"),
        ("control, after release", f"{pc(E2['late']['release_windows']['post_after_30']['beta'])} (95% interval {iv(E2['late']['release_windows']['post_after_30']['ci95'])})"),
        ("control, eBay sales", f"were {pc(vol['post']['beta'])[1:]} higher"),
        ("additions from lead", f"{pc(e3['add']['beta'])} (95% interval {iv(e3['add']['ci95'])})"),
        ("removals from lead", f"{pc(e3['rem']['beta'])} (95% interval {iv(e3['rem']['ci95'])})"),
        ("H2 Reserved List", f"{pc(rl['beta'])} above that for other cards, with a 95% interval from {pc(rl['ci95'][0])} to {pc(rl['ci95'][1])}"),
        ("H6b fails, every printing", "({}, p = {:.3f})".format(pc(v6["every_printing"]["h6"]["listed"]["beta"]), v6["every_printing"]["h6"]["listed"]["p_less_delta"])),
        ("H6b fails, plain", "({}, p = {:.3f})".format(pc(v6["plain_literal"]["h6"]["listed"]["beta"]), v6["plain_literal"]["h6"]["listed"]["p_less_delta"])),
        ("first year", f"averages {pc(E9['first_year_weighted'])}, still close to the {pc(E9['fake_mean'])} at fake dates"),
        ("RR removals", f"{iv(rr_rem['0.5']['robust_ci95'])} and {iv(rr_rem['1.0']['robust_ci95'])}"),
        ("outlier versions", f"was {pc(PCV[0]['outlier']['all']['beta'])}, and between them {pc(PCV[1]['outlier']['all']['beta'])}"),
        ("real − fake below Δ", f"{pr(E8['add']['a']['p_less_delta'], 3)} and {pr(E8['h6']['a']['p_less_delta'], 3)}"),
        ("removal, rule b", iv(E8["rem"]["b"]["ci95"])),
        ("H4b half Δ", pr(max(CF["model_c"]["H4b_TOST"]["half_delta"][k] for k in ("p_upper", "p_lower")), 3)),
        ("launch cohort", f"{pc(co['listed_launch']['beta'])} for the {co['listed_launch']['clusters_with_term']} launch cards (95% interval {iv(co['listed_launch']['ci95'])})"),
        ("April cohort", f"{pc(co['listed_apr25']['beta'])} for the {co['listed_apr25']['clusters_with_term']} added in April 2025 ({iv(co['listed_apr25']['ci95'])})"),
        ("by month", f"from {pc(mo[0]['beta'])} in the first month to a peak of {pc(mo[top]['beta'])} in the fourteenth and {pc(mo[21]['beta'])} in the twenty-second"),
        ("by month, cards", f"{mo[0]['clusters_with_term']} at the start, {mo[21]['clusters_with_term']} at the end"),
        ("pair", f"Biorhythm stood {pc(EV['pair']['Biorhythm']['post']['beta'], 0)} and Lutri {pc(EV['pair']['Lutri, the Spellchaser']['post']['beta'], 0)}"),
        ("addition path", f"between {pc(min(ap))} and {pc(max(ap))}"),
        ("market control", f"{pc(VO['market_control']['terms']['post_add']['beta'])} when"), ("market control p", pr(VO["market_control"]["terms"]["post_add"]["score_bootstrap"]["p"])),
        ("launch volume", pc(vo["post_launch"]["beta"])), ("launch volume p", pr(vo["post_launch"]["score_bootstrap"]["p"])),
        ("venues", f"masterpiece series ({gc['before']['Masterpiece']} to {gc['after']['Masterpiece']}), in Secret Lair and other box sets ({gc['before']['Secret Lair / box']} to {gc['after']['Secret Lair / box']})"),
        ("Masters", f"Masters sets stopped ({gc['before']['Masters']}, then none)"),
        ("E2 post-lead", pc(e2pl["beta"])), ("E2 post-lead 95%", iv(e2pl["ci95"])),
        ("E4 trend", pc(E4["trend"]["with_trends"]["beta"])), ("E4 trend p", pr(E4["trend"]["with_trends"]["p_two"])),
        ("launch week", pc(ls["post"]["beta"])), ("launch lead", pc(ls["lead"]["beta"])), ("launch p", pr(ls["post"]["p_two"])),
        ("cheapest", pc(ch["cheapest"]["beta"])), ("cheapest p", pr(ch["cheapest"]["p_two"], 3)), ("all, no moderators", pc(ch["all_printings"]["beta"])),
        ("unban", pc(un["beta"], 0)), ("unban p", pr(un["p_two"], 3)),
        ("volume", pc(vo["post_add"]["beta"])), ("volume p", pr(vo["post_add"]["score_bootstrap"]["p"])), ("ban volume", pc(vo["post_ban"]["beta"])),
        ("outlier", pc(out["all"]["beta"])), ("outlier p", pr(out["all"]["p_two"])), ("outlier 95%", iv(out["all"]["ci95"])),
        ("outlier sales", f"{out['all']['sales']} recorded sales"), ("outlier own", pc(out["gc_only"]["beta"])), ("outlier own p", pr(out["gc_only"]["p_two"])),
        
        ("late", pc(re["late"]["beta"])), ("late p", pr(re["late"]["p_two"], 3)), ("late-lead", pc(re["late_minus_lead"]["beta"])),
        ("late-lead 95%", iv(re["late_minus_lead"]["ci95"])), ("late-lead p", pr(re["late_minus_lead"]["p_two"], 3)),
        ("perm late p", pr(pe["late"]["p_perm_two"], 3)), ("perm late-lead p", pr(pe["late_minus_lead"]["p_perm_two"], 3)),
        ("fake late", pc(fk["late"]["mean"])), ("fake late count", f"{round(13 * fk['late']['share_at_or_below_real'])} of the 13 stood at least as low"),
        ("fake late-lead count", f"{round(13 * fk['late_minus_lead']['share_at_or_below_real'])} of the 13 did"),
        ("reprint", pc(rp["beta"])), ("reprint p", pr(rp["p_two"])),
        ("growth kept", "between {:.0f}% and {:.0f}%".format(*[100 * g(v["beta"] for s in ("add", "h6") for n, v in E7[s]["b_growth"].items() if n.startswith("growth_post")) for g in (min, max)])),
        ("listed, adjusted", f"from {pc(E7['h6']['a']['beta'])} to {pc(E7['h6']['b']['beta'])}, or {pc(E7['h6']['c']['beta'])} with matched"),
        ("fake additions, adjusted", f"{pc(E7['add']['fake']['a']['mean'])} became {pc(E7['add']['fake']['b']['mean'])}"),
        ("fake listed, adjusted", f"{pc(E7['h6']['fake']['a']['mean'])} became {pc(E7['h6']['fake']['b']['mean'])}"),
        ("growth sample", f"{E7['add']['a']['clusters_with_term']} additions and {E7['h6']['a']['clusters_with_term']} cards on the list"),
        ("fake-date cards", "{} to {} of the 58 do for whole time on the list, {} to {} of the 18 for additions, and {} to {} of the 9 for removals".format(
            *[g(q["treated"] for q in r["dates"] if "beta" in q) for r in (PL["h6"], PL["short"]["add"], PL["short"]["rem"]) for g in (min, max)])),
        ("precon test", pr(E6["test"]["p_binom_two"])), ("fake additions 2023", pc(yr["add"]["2023"])), ("fake additions 2024", pc(yr["add"]["2024"])),
        ("additions, growth continues", pc(B["post_add"]["beta"] - yr["add"]["2024"])), ("listed, growth continues", pc(C2["treat_x_listed"]["beta"] - yr["h6"]["2023"])),
        ("precon history", ", ".join(("zero", "one", "two")[r["gc_ever"]["events"]] for r in E6["history"][:3]) + " and " + ("zero", "one", "two")[E6["history"][3]["gc_ever"]["events"]]),
        ("goldfish gap", f"{-100 * (math.exp(me['mean_log_pc_minus_gf']) - 1):.1f}% below"), ("slope", f"slope {me['slope']['beta']:.2f}"),
        ("slope 95%", "{:.2f} to {:.2f}".format(*me["slope"]["ci95_cr1"])),
        ("Δ", f"Δ = {D}"), ("abstract, Δ", f"{pc(D)} up and {pc(-D)} down"), ("conclusion, Δ", f"a null result for effects of {pc(D)} or more"), ("2Δ", f"at 2Δ, {pc(2 * D)}"), ("Δ up", pc(D)), ("Δ down", pc(-D)),
        ("H3 estimate", pc(B["post_add"]["beta"])), ("H3 90% upper", pc(B["post_add"]["ci90"][1])),
        ("H3 at half Δ", f"p = {CF['model_b']['H3_p_less']['half_delta']:.3f}"),
        ("removal", pc(B["post_rem"]["beta"])),
        ("H4", pc(H4["beta"])), ("H4 90%", iv(H4["ci90"])),
        ("H6", pc(C2["treat_x_listed"]["beta"])), ("H6 95%", iv(C2["treat_x_listed"]["ci95"])), ("H6 p", f"p = {C2['treat_x_listed']['p_two']:.3f}"),
        ("H6b half Δ", f"p = {CF['model_c2']['H6b_p_less']['half_delta']:.2f}"),
        ("H1 p", f"p = {CF['model_b']['H1']['p']:.3f}"),
        ("placebo add", pc(add["mean"])), ("placebo H6", pc(PL["h6"]["mean"])),
        ("MDE additions", f"effect of {pc(add['mde'])} for additions and {pc(PL['h6']['mde'])} for whole time on the list"),
        ("MDE removals", f"only an effect of {pc(rem['mde'])}, or {rem['mde_over_delta']:.1f} Δ"),
        ("MDE ratio", f"about {add['mde_over_delta']:.1f} Δ"),
        ("MDE removals, overlap", f"and {pc(E4['dependence']['rem']['exact_ar1']['mde'])} once the overlap"),
        ("MDE with overlap", f"raises these to {pc(E4['dependence']['add']['exact_ar1']['mde'])} and {pc(E4['dependence']['h6']['exact_ar1']['mde'])}"),
        ("H3 95% upper, 4.1", f"reach {pc(B['post_add']['ci95'][1])} for additions and {pc(C2['treat_x_listed']['ci95'][1])} for whole time"),
        ("H6 p, robustness run", f"this run {RB['variants']['base']['h6']['listed']['p_two']:.4f}"),
        ("H6, conclusion", f"the estimate is {pc(C2['treat_x_listed']['beta'])} (95% interval {iv(C2['treat_x_listed']['ci95'])})"),
        ("H6, abstract", f"stood {pc(C2['treat_x_listed']['beta'])[1:]} above their baseline relative to unlisted cards (95% interval {iv(C2['treat_x_listed']['ci95'])}, p = {C2['treat_x_listed']['p_two']:.3f})"),
        ("RL upper, 4.6", f"with an interval reaching {pc(rl['ci95'][1])}"),
        ("H6 variations differing from zero", "differs from zero in {} registered variations and in the added one".format(("no", "one", "two", "three", "four", "five", "six", "seven")[sum(1 for k, v in v6.items() if k not in ("base", "plain_regular") and v.get("h6") and v["h6"]["listed"]["p_two"] < 0.05)])),
        ("additions below Δ in every variation", "below Δ in all {} variations, {} of them registered".format(sum(1 for v in v6.values() if v.get("b") and v["b"]["post_add"]["p_less_delta"] < 0.05), sum(1 for k, v in v6.items() if k != "plain_regular" and v.get("b") and v["b"]["post_add"]["p_less_delta"] < 0.05))),
        ("removal range", "from {} to {} (Table A1)".format(pc(min(v["b"]["post_rem"]["beta"] for k, v in v6.items() if k != "plain_regular" and v.get("b"))), pc(max(v["b"]["post_rem"]["beta"] for k, v in v6.items() if k != "plain_regular" and v.get("b"))))),
        ("removal at latest fake dates", f"for removals {pc(B['post_rem']['beta'] - sum(rem24) / len(rem24))} against the {pc(B['post_rem']['beta'])} measured"),
        ("2Δ all passed", "p ≤ .002" if max(CF["model_b"]["H3_p_less"]["two_delta"], CF["model_c2"]["H6b_p_less"]["two_delta"], CF["model_c"]["H4b_TOST"]["two_delta"]["p_upper"], CF["model_c"]["H4b_TOST"]["two_delta"]["p_lower"]) <= 0.002 else "MISMATCH 2Δ"),
        ("perm H6 in 3.2", f"p = {perm['h6']['segments']['RL']['p_perm_two']:.3f} in each market segment (Appendix A)"),
        ("fake removals 2023", year("2023")), ("fake removals 2024", year("2024")),
        ("leads add p", f"p = {CF['model_a']['joint_leads']['add']['p']:.2f}"), ("leads rem p", f"p = {CF['model_a']['joint_leads']['rem']['p']:.2f}"),
        ("rem wk -8", pc(A["rem_k-8"]["beta"])), ("rem wk -7", pc(A["rem_k-7"]["beta"])),
        ("without Sway", pc(RB["variants"]["drop_sway"]["b"]["post_rem"]["beta"])),
        ("late path low", pc(min(v["beta"] for v in late), 0)), ("late path high", pc(max(v["beta"] for v in late), 0)),
        ("positive control", pc(PCN["beta_pc"])), ("positive control 95%", iv(PCN["ci95"])),
        ("perm H6 RL", f"p = {perm['h6']['segments']['RL']['p_perm_two']:.3f}"),
        ("perm H6 nonRL", f"p = {perm['h6']['segments']['nonRL']['p_perm_two']:.3f}"),
        ("RR 0.5", iv(rr["0.5"]["robust_ci95"])), ("RR 1", iv(rr["1.0"]["robust_ci95"])),
        ("launch added", pc(RB["variants"]["launch_added"]["b"]["post_add"]["beta"])),
        ("launch added p", f"p = {RB['variants']['launch_added']['b']['post_add']['p_two']:.3f}"),
        ("abstract, fake H6", f"the same cards stood {pc(PL['h6']['mean'])[1:]} above their baseline"),
        ("4.3 real minus fake", f"by {pc(B['post_add']['beta'] - add['mean'])} for additions and {pc(C2['treat_x_listed']['beta'] - PL['h6']['mean'])} for whole time on the list"),
        ("Table 3 real minus fake", f"{pc(C2['treat_x_listed']['beta'] - PL['h6']['mean'])} (95% interval {iv(E8['h6']['a']['ci95'])})"),
        ("Table 3 pooled", f"{pc(v6['pooled_segment']['h6']['listed']['beta'])} with one pooled segment"),
        ("Table 3 play60", f"{pc(v6['play60_dropped']['h6']['listed']['beta'])} without it"),
        ("Table 3 price", "{} per doubling ({} to {})".format(pc(math.log(2) * C2["listed_x_preprice"]["beta"]), *[pc(math.log(2) * x) for x in C2["listed_x_preprice"]["ci95"]])),
        ("Table 3 reprint", f"{pc(v6['every_printing']['h6']['listed']['beta'])} when every new printing counts as a reprint"),
        ("4.1 reprint", f"raises the estimate to {pc(v6['every_printing']['h6']['listed']['beta'])} instead of lowering it"),
        ("H1 in 3.2", f"(H1, p = {CF['model_b']['H1']['p']:.3f})"),
        ("rows b", f"{CF['model_b']['n']:,}"), ("rows c", f"{CF['model_c']['n']:,}"), ("rows c2", f"{CF['model_c2']['n']:,}"),
    ]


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
    for what, want in checks:
        if want not in text:
            print(f"NOT IN PROSE  {what}: {want}")
            bad += 1
    print(f"{len(TABLES)} tables, {len(checks)} prose numbers; {bad} problem(s).")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
