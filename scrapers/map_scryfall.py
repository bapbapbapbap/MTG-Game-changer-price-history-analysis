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
  prereg/coverage/scryfall_cards_<tag>.csv      per card: paper printing-finishes, tracked, share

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

CLAIMS = ("exact", "set_only", "cn_only")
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
    "retro":      lambda c: c["frame"] == "1997" and (c["released_at"] or "") >= "2021",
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
WORD = {"showcase": "showcase", "extended": "extended", "borderless": "borderless", "retro": "retro",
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
    return s == g or re.sub(r"[^0-9]+$", "", s) == g or s.split("-")[-1] == g


def set_ok(c, gf_set, code):
    codes = {code.lower(), "p" + code.lower()} if code else set()
    names = {gf_set, gf_set + "-promos"} if gf_set else set()
    return c["set"] in codes or slug(c["set_name"]) in names


def feat_of(c):
    return {f for f, test in FEATURES.items() if test(c)}


def match(row, prints):
    gf_set, gf_cn, code, finish, feats, unknown = parse_goldfish(row)
    pool = [c for c in prints if finish in (c["finishes"] or [])]
    in_set = [c for c in pool if set_ok(c, gf_set, code)]
    set_known = any(set_ok(c, gf_set, code) for c in prints)

    cands = [c for c in in_set if cn_ok(c["collector_number"], gf_cn)]
    same = [c for c in cands if feat_of(c) == feats]
    if len(same) == 1:
        return "exact", same[0], finish, unknown, len(cands)
    if len(same) > 1:
        return "ambiguous", None, finish, unknown, len(same)
    if set_known:
        # the set is recognized: never fall back to number-only matching across sets
        same = [c for c in in_set if feat_of(c) == feats]
        if len(cands) == 1:
            return "feature_diff", cands[0], finish, unknown, 1
        if len(same) == 1 and not cands:
            return "set_only", same[0], finish, unknown, len(in_set)
        return ("ambiguous" if cands or len(same) > 1 else "none"), None, finish, unknown, len(cands) or len(same)
    cands = [c for c in pool if cn_ok(c["collector_number"], gf_cn)]
    same = [c for c in cands if feat_of(c) == feats]
    if len(same) == 1:
        return "cn_only", same[0], finish, unknown, len(cands)
    return ("ambiguous" if len(same) > 1 else "none"), None, finish, unknown, len(same)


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
        for m in mapped:                      # exact matches claim first
            if m[1] == "exact":
                claimed[(m[2]["id"], m[3])].append(m[0])
        for m in mapped:                      # a fallback never takes an exactly matched printing
            if m[1] in ("set_only", "cn_only"):
                if (m[2]["id"], m[3]) in claimed and m[0] not in claimed[(m[2]["id"], m[3])]:
                    m[1] = m[1] + "_conflict"
                else:
                    claimed[(m[2]["id"], m[3])].append(m[0])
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
                for fin in c["finishes"] or []:
                    per_card[(card, "paper")] += 1
                    if (c["id"], fin) in tracked:
                        per_card[(card, "tracked")] += 1
                        continue
                    gf = "empty_page" if (c["id"], fin) in claimed else "no_page_matched"
                    w.writerow([card, c["id"], c["set"], c["set_name"], c["set_type"], c["collector_number"], fin,
                                c["released_at"], c["lang"], "|".join(c["promo_types"] or []),
                                "|".join(c["frame_effects"] or []), c["border_color"], gf])
                    stats["untracked_" + gf] += 1
    with open(out / f"scryfall_cards_{a.tag}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["card", "paper_printing_finishes", "tracked_by_goldfish", "share_tracked"])
        for card in sorted(names):
            p, t = per_card[(card, "paper")], per_card[(card, "tracked")]
            w.writerow([card, p, t, f"{t / p:.3f}" if p else ""])

    print("\nMatch results (Goldfish rows):")
    for k in ("exact", "set_only", "cn_only", "set_only_conflict", "cn_only_conflict", "feature_diff",
              "ambiguous", "none", "other_card"):
        print(f"  {k:12} {stats[k]}")
    print(f"  rows sharing a Scryfall printing+finish with another row: {stats['rows_sharing_a_printing']}")
    print(f"Scryfall paper printing-finishes with no Goldfish series: "
          f"{stats['untracked_empty_page'] + stats['untracked_no_page_matched']} "
          f"(Goldfish page empty: {stats['untracked_empty_page']}, no page matched: {stats['untracked_no_page_matched']})")
    print(f"\nCommit: prereg/coverage/scryfall_*_{a.tag}.csv (map, untracked, cards, printings)")


if __name__ == "__main__":
    main()
