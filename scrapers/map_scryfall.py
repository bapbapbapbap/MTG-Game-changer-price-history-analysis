"""
Map every Goldfish printing page to a Scryfall printing (set + collector number + finish).
Metadata only: Scryfall bulk objects carry prices, so only the fields in KEEP are copied, and
nothing else is read. No network: it reads the Scryfall bulk file the pilot already saved.

Why: the memorabilia filter (OP-a), the paper-only rule, the foil moderator, the outlier list
(OP-b) and the untracked-printing check (OPEN-13) all work on Scryfall fields.

Matching, per Goldfish row:
  1. The card's Scryfall printings (same name or same front face), with the Goldfish finish
     ((F) foil, (FE) etched, else nonfoil) among the printing's finishes.
  2. Set: the Goldfish label code or URL set slug equals the Scryfall set code or set-name slug,
     or that set's promo companion (code "p"+code, name "... Promos").
  3. Collector number: equal, or equal once Scryfall's suffix letters/symbols are dropped
     (13s, 13p, 37★), or The List's "NPH-37" form.
  4. Variant features from the Goldfish label (<showcase>, <extended>, <prerelease>, ...) must
     equal the Scryfall printing's features. One survivor -> "exact"; several -> "ambiguous";
     set + number agree but features differ -> "feature_diff" (review, not counted).
  5. Set recognized but no number match (e.g. World Championship decks number cards "ml321"):
     one printing in that set with the same finish and features -> "set_only".
  6. Set not recognized at all (e.g. Goldfish "judge-promos"): number + finish + features unique
     across the card's printings -> "cn_only".
  Fallbacks (5, 6) never take a printing that an exact match already holds ("..._conflict").
Ambiguous and none rows are listed for review; nothing is resolved by guesswork.

Outputs (metadata only; commit all three)
  prereg/coverage/scryfall_map_<tag>.csv        one row per Goldfish row, with its match
  prereg/coverage/scryfall_untracked_<tag>.csv  Scryfall paper printing x finish with no Goldfish series
  prereg/coverage/scryfall_cards_<tag>.csv      per card: paper printing-finishes (memorabilia excluded, OP-a), tracked, share
  prereg/coverage/scryfall_printings_<tag>.csv  every Scryfall printing of these cards, metadata only (lets
                                                --printings re-run the match without the bulk file)

Usage (PowerShell, from the repo root)
  py scrapers\\map_scryfall.py
  py scrapers\\map_scryfall.py --tag donors_batch1     # later, for donor coverage files
"""
import argparse
import csv
import html
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REPO, iter_bulk  # noqa: E402

EXACT_TIER = ("exact", "judge", "mb1_in_plst")
CLAIMS = ("exact", "judge", "mb1_in_plst", "set_only", "cn_only", "duplicate_other_set") + tuple(
    k + "_by_elimination" for k in ("exact", "judge", "set_only", "cn_only"))
LISTS = ("finishes", "games", "promo_types", "frame_effects")
BOOLS = ("digital", "full_art", "oversized", "variation", "reserved")
KEEP = ["id", "name", "set", "set_name", "set_type", "collector_number", "released_at", "lang",
        "finishes", "games", "digital", "promo_types", "frame", "frame_effects", "border_color",
        "full_art", "oversized", "variation", "reserved"]

# Goldfish label word -> test on a Scryfall printing. Only these words count as features.
FEATURES = {
    "showcase":   lambda c: "showcase" in (c["frame_effects"] or []),
    "extended":   lambda c: "extendedart" in (c["frame_effects"] or []),
    "borderless": lambda c: c["border_color"] == "borderless",
    "prerelease": lambda c: bool({"prerelease", "datestamped"} & set(c["promo_types"] or [])),
    "stamp":      lambda c: bool({"stamped", "planeswalkerstamped", "promopack", "playpromo"}
                                 & set(c["promo_types"] or [])) and "prerelease" not in (c["promo_types"] or []),
    "surge":      lambda c: "surgefoil" in (c["promo_types"] or []),
    "halo":       lambda c: "halofoil" in (c["promo_types"] or []),
    "galaxy":     lambda c: "galaxyfoil" in (c["promo_types"] or []),
    "confetti":   lambda c: "confettifoil" in (c["promo_types"] or []),
    "japanese":   lambda c: c["lang"] == "ja",
    "serialized": lambda c: "serialized" in (c["promo_types"] or []),
}
# Goldfish promo codes whose set name carries the feature that the label leaves out
IMPLIED = {"PRM-PRE": {"prerelease"}}
WORD = {"showcase": "showcase", "extended": "extended", "borderless": "borderless",
        "prerelease": "prerelease", "planeswalker stamp": "stamp", "surge foil": "surge",
        "halo foil": "halo", "galaxy foil": "galaxy", "confetti foil": "confetti",
        "japanese": "japanese", "serialized": "serialized"}


def slug(s):
    s = (s or "").lower().replace("'", "").replace("’", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def latest_bulk():
    hits = sorted((REPO / "data" / "raw").glob("pilot/*/scryfall_default_cards.json"))
    return hits[-1] if hits else None


def parse_goldfish(row):
    parts = row["printing_url"].split("/")          # ['', 'price', set, cn, rest] or no cn
    gf_set = parts[2] if len(parts) > 2 else ""
    gf_cn = parts[3] if len(parts) == 5 else ""
    lab = html.unescape(row["label"] or "")
    code = (re.search(r"\[([^\]]+)\]", lab) or [None, ""])[1]
    fin_m = re.search(r"\((FE|F)\)\s*$", lab)
    finish = {"F": "foil", "FE": "etched"}.get(fin_m.group(1) if fin_m else "", "nonfoil")
    inner = (re.search(r"<([^>]*)>", lab) or [None, ""])[1].lower()
    feats = {f for w, f in WORD.items() if w in inner}
    words = [w.strip() for w in re.split(r"\s+-\s+|,", inner) if w.strip()]
    unknown = [w for w in words if not any(k in w for k in WORD)
               and w not in ("foil", "foil-etched", "foil etched", "etched")]
    return gf_set, gf_cn, code, finish, feats, unknown


def cn_ok(scry_cn, gf_cn):
    if not gf_cn:
        return False
    s = scry_cn.lower()
    g = gf_cn.lower()
    return (s == g or re.sub(r"[^0-9]+$", "", s) == g or s.split("-")[-1] == g
            or ("-" in s and re.sub(r"[^0-9]", "", s) == g))   # The List: Goldfish 1852 = Scryfall C18-52


def set_ok(c, gf_set, code):
    codes = {code.lower(), "p" + code.lower()} if code else set()
    names = {gf_set, gf_set + "-promos"} if gf_set else set()
    return c["set"] in codes or slug(c["set_name"]) in names


def feat_of(c):
    return {f for f, test in FEATURES.items() if test(c)}


def pick(cands, feats, prefer=lambda c: True):
    """One candidate, or the unique best by (feature distance, not the preferred set).
    Goldfish often omits features its set implies (Secret Lair cards are not labeled borderless),
    so features rank candidates; they do not veto a unique set + number + finish match."""
    if len(cands) == 1:
        return cands[0]
    key = [(len(feat_of(c) ^ feats), not prefer(c)) for c in cands]
    best = [c for c, k in zip(cands, key) if k == min(key)]
    return best[0] if len(best) == 1 else None


def with_finish(cands, finish):
    """Strict finish first. Only if nothing fits: Goldfish omits (F) on foil-only products
    (From the Vault, Expeditions, box toppers), so a single-finish printing may stand in."""
    strict = [c for c in cands if finish in (c["finishes"] or [])]
    return strict or [c for c in cands if len(c["finishes"] or []) == 1]


def eff_finish(c, finish):
    return finish if finish in (c["finishes"] or []) else (c["finishes"] or [finish])[0]


def initials(words):
    """'Kai Budde' -> 'kb', 'Tom van de Logt' -> 'tvdl' (Scryfall World Championship numbers)."""
    return ["".join(p[0] for p in w.split()) for w in words if len(w.split()) >= 2]


def match(row, prints):
    gf_set, gf_cn, code, finish, feats, unknown = parse_goldfish(row)
    out = lambda how, c, n: (how, c, eff_finish(c, finish) if c else finish, unknown, n)
    base = lambda c: c["set"] == (code or "").lower() or slug(c["set_name"]) == gf_set

    if code == "PRM-JUD":
        # judge gifts sit in yearly Scryfall sets (g08, j20, pj21); Goldfish gives the base number or a year
        cands = with_finish([c for c in prints if "judgegift" in (c["promo_types"] or [])], finish)
        year = next((w for w in unknown if re.fullmatch(r"(19|20)\d\d|j\d\d|g\d\d", w)), "")
        if year:
            yy = year[-2:]
            cands = [c for c in cands if c["set"][-2:] == yy or (c["released_at"] or "")[:4].endswith(yy)]
        by_cn = [c for c in cands if cn_ok(c["collector_number"], gf_cn)]
        c = pick(by_cn or cands, feats) if (by_cn or cands) else None
        return out("judge", c, len(cands)) if c else out("ambiguous" if cands else "none", None, len(cands))
    if code == "MB1":
        # Scryfall folded Mystery Booster 1 into The List (plst, released 2019-11-07)
        cands = with_finish([c for c in prints if c["set"] == "plst" and c["released_at"] == "2019-11-07"], finish)
        return out("mb1_in_plst", cands[0], 1) if len(cands) == 1 else out("ambiguous" if cands else "none", None, len(cands))

    feats = feats | IMPLIED.get(code, set())
    in_set = [c for c in prints if set_ok(c, gf_set, code)]
    if in_set:
        cands = with_finish([c for c in in_set if cn_ok(c["collector_number"], gf_cn)], finish)
        if cands:
            c = pick(cands, feats, base)
            return out("exact", c, len(cands)) if c else out("ambiguous", None, len(cands))
        # set recognized, number differs (World Championship "kb315", old sets with no number)
        cands = with_finish(in_set, finish)
        ini = [c for c in cands if any(re.match(i + r"\d", c["collector_number"].lower()) for i in initials(unknown))]
        pool = ini if len(ini) == 1 else cands
        if len(pool) == 1:                    # only when the set leaves one printing (or one player's)
            return out("set_only", pool[0], len(cands))
        return out("ambiguous" if cands else "none", None, len(cands))
    # set not recognized (Goldfish promo groupings): number + finish, features break ties
    cands = with_finish([c for c in prints if cn_ok(c["collector_number"], gf_cn)], finish)
    c = pick(cands, feats) if cands else None
    return out("cn_only", c, len(cands)) if c else out("ambiguous" if cands else "none", None, len(cands))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="gc_ever")
    ap.add_argument("--run", default="2026-12-05", help="run id of the Goldfish coverage file")
    ap.add_argument("--bulk", default="", help="Scryfall default_cards file (default: newest pilot copy)")
    ap.add_argument("--printings", action="store_true", help="re-match from scryfall_printings_<tag>.csv instead of the bulk file")
    a = ap.parse_args()

    cov_path = REPO / "prereg" / "coverage" / f"goldfish_{a.tag}_{a.run}.csv"
    bulk = Path(a.bulk) if a.bulk else latest_bulk()
    if not cov_path.exists() or (not a.printings and (bulk is None or not bulk.exists())):
        print(f"Missing input. Coverage: {cov_path} ({cov_path.exists()}). Bulk: {bulk}.")
        sys.exit(1)
    rows = list(csv.DictReader(open(cov_path, encoding="utf-8")))
    names = {r["card"] for r in rows}
    fronts = {n.split(" // ")[0]: n for n in names}
    src = f"scryfall_printings_{a.tag}.csv" if a.printings else bulk.name
    print(f"Mapping {len(rows)} Goldfish rows for {len(names)} cards to Scryfall ({src}). Metadata only.")

    prints = defaultdict(list)
    out = REPO / "prereg" / "coverage"
    pr_path = out / f"scryfall_printings_{a.tag}.csv"
    if a.printings:                       # offline re-match from an earlier export (no bulk needed)
        for r in csv.DictReader(open(pr_path, encoding="utf-8")):
            c = {k: r[k] for k in KEEP}
            for k in LISTS:
                c[k] = r[k].split("|") if r[k] else []
            for k in BOOLS:
                c[k] = r[k] == "True"
            prints[r["card"]].append(c)
    else:
        for obj in iter_bulk(bulk):
            n = obj.get("name", "")
            card = n if n in names else fronts.get(n.split(" // ")[0])
            if card:
                prints[card].append({k: obj.get(k) for k in KEEP})   # prices never copied
            del obj
        with open(pr_path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["card"] + KEEP)
            for card in sorted(prints):
                for c in sorted(prints[card], key=lambda c: (c["set"], c["collector_number"])):
                    w.writerow([card] + ["|".join(c[k] or []) if k in LISTS else c[k] for k in KEEP])
    print(f"  Scryfall printings found: {sum(len(v) for v in prints.values())} "
          f"(cards with none: {sorted(names - set(prints)) or 'none'})")

    claimed = defaultdict(list)     # (scryfall id, finish) -> Goldfish rows
    stats = Counter()
    with open(out / f"scryfall_map_{a.tag}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["card", "printing_url", "gf_status", "gf_n_days", "gf_first", "gf_last", "finish", "match",
                    "n_candidates", "unknown_label_words", "scry_id", "set", "set_name", "set_type",
                    "collector_number", "released_at", "lang", "digital", "paper", "promo_types",
                    "frame_effects", "border_color", "reserved", "duplicate_page"])
        mapped = []
        for r in rows:
            if r["status"] == "other_card":
                mapped.append([r, "other_card", None, "", [], 0])
                continue
            mapped.append([r, *match(r, prints.get(r["card"], []))])
        # Claim order: exact tier before fallbacks. A fallback row that lands on a printing an
        # exact-tier row already holds is a "_conflict" (not counted). Rows of the same tier on one
        # printing are Goldfish duplicate pages (e.g. a plain and a "-foil" page for a foil-only
        # card) and share it; the printing is tracked if any of them has a series.
        def rank(m):
            return (0 if m[1] in EXACT_TIER else 1,), m[0]["status"] != "ok"
        best = {}
        for m in sorted((m for m in mapped if m[1] in CLAIMS), key=rank):
            key, rk = (m[2]["id"], m[3]), rank(m)[0]
            if key in best and best[key] < rk:
                # a fallback whose label names the distinguishing feature (stamp, prerelease, borderless)
                # and matches it exactly is a duplicate page filed under another Goldfish set: it shares
                # the printing. Anything weaker is a conflict and is not counted.
                _, _, code, _, feats, _ = parse_goldfish(m[0])
                feats = feats | IMPLIED.get(code, set())
                if feats and feat_of(m[2]) == feats:
                    m[1] = "duplicate_other_set"
                    claimed[key].append(m[0])
                else:
                    m[1] = m[1] + "_conflict"
                continue
            best.setdefault(key, rk)
            claimed[key].append(m[0])
        for m in mapped:                      # ambiguous: retry without printings other rows already hold
            if m[1] == "ambiguous":
                held = {k[0] for k in claimed}
                how, c, fin, unk, n = match(m[0], [p for p in prints.get(m[0]["card"], []) if p["id"] not in held])
                if c:
                    m[1:] = [how + "_by_elimination", c, fin, unk, n]
                    claimed[(c["id"], fin)].append(m[0])
        for r, how, c, fin, unk, n in mapped:
            stats[how] += 1
            dup = ""
            if c and how in CLAIMS and len(claimed[(c["id"], fin)]) > 1:
                others = [o for o in claimed[(c["id"], fin)] if o is not r]
                dup = "; ".join(f"{o['printing_url']} ({o['status']})" for o in others)
                stats["rows_sharing_a_printing"] += 1
            c = c or {}
            w.writerow([r["card"], r["printing_url"], r["status"], r["n_days"], r["first"], r["last"], fin, how, n,
                        "|".join(unk), c.get("id", ""), c.get("set", ""), c.get("set_name", ""),
                        c.get("set_type", ""), c.get("collector_number", ""), c.get("released_at", ""),
                        c.get("lang", ""), c.get("digital", ""), "paper" in (c.get("games") or []) if c else "",
                        "|".join(c.get("promo_types") or []), "|".join(c.get("frame_effects") or []),
                        c.get("border_color", ""), c.get("reserved", ""), dup])

    tracked = {k for k, rs in claimed.items() if any(x["status"] == "ok" for x in rs)}
    per_card = Counter()
    with open(out / f"scryfall_untracked_{a.tag}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["card", "scry_id", "set", "set_name", "set_type", "collector_number", "finish",
                    "released_at", "lang", "promo_types", "frame_effects", "border_color", "goldfish"])
        for card in sorted(names):
            for c in prints.get(card, []):
                if "paper" not in (c["games"] or []) or c["digital"]:
                    continue
                memo = c["set_type"] == "memorabilia"      # OP-a: not a legal printing; listed, not counted
                for fin in c["finishes"] or []:
                    if not memo:
                        per_card[(card, "paper")] += 1
                    if (c["id"], fin) in tracked:
                        per_card[(card, "tracked")] += 0 if memo else 1
                        continue
                    gf = "empty_page" if (c["id"], fin) in claimed else "no_page_matched"
                    w.writerow([card, c["id"], c["set"], c["set_name"], c["set_type"], c["collector_number"], fin,
                                c["released_at"], c["lang"], "|".join(c["promo_types"] or []),
                                "|".join(c["frame_effects"] or []), c["border_color"], gf])
                    stats["untracked_" + gf] += 1
    with open(out / f"scryfall_cards_{a.tag}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["card", "paper_printing_finishes_excl_memorabilia", "tracked_by_goldfish", "share_tracked"])
        for card in sorted(names):
            p, t = per_card[(card, "paper")], per_card[(card, "tracked")]
            w.writerow([card, p, t, f"{t / p:.3f}" if p else ""])

    print("\nMatch results (Goldfish rows):")
    for k in ("exact", "judge", "mb1_in_plst", "set_only", "cn_only", "set_only_conflict", "cn_only_conflict",
              "mb1_in_plst_conflict", "exact_by_elimination", "judge_by_elimination", "set_only_by_elimination",
              "cn_only_by_elimination", "duplicate_other_set", "ambiguous", "none", "other_card"):
        print(f"  {k:12} {stats[k]}")
    print(f"  rows sharing a Scryfall printing+finish with another row: {stats['rows_sharing_a_printing']}")
    print(f"Scryfall paper printing-finishes with no Goldfish series: "
          f"{stats['untracked_empty_page'] + stats['untracked_no_page_matched']} "
          f"(Goldfish page empty: {stats['untracked_empty_page']}, no page matched: {stats['untracked_no_page_matched']})")
    print(f"\nCommit: prereg/coverage/scryfall_*_{a.tag}.csv (map, untracked, cards, printings)")


if __name__ == "__main__":
    main()
