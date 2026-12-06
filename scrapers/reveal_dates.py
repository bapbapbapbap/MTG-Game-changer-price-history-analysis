"""
Phase D step 5: reveal-date table and supply intervals (PREREG 13b, codebook `reveal_date`,
`supply_event`, `supply_interval`) from a saved Scryfall default_cards bulk file.

Metadata only. Bulk objects carry prices; this script never reads the `prices` field and copies
only the fields it names below. No download: it reads the bulk already on disk and checks its
SHA-256 against the committed manifest first.

Scope: every paper printing (games contains "paper", real card layouts) of
  - every card ever on the Game Changers list (data/membership/timeline.csv), group gc_ever,
  - every other timeline card (Lutri: unbanned, never listed; PREREG 11 pair), group timeline_other, and
  - every card in the donor frame (prereg/coverage/donor_frame_2026-12-06.csv).

Reveal date of a printing (frozen fallback chain, PREREG 13b):
  tier 1  the printing's own Scryfall preview.previewed_at
  tier 2  else the earliest previewed_at of any object in the same Scryfall set (set code)
  tier 3  else the set's "Collecting [Set]" article date (WS6), from data/supply/collecting_articles.csv
          (columns: set,article_date,url). If that file is absent or lacks the set, fall through.
  tier 4  else released_at - 42 days
Supply interval of a printing: [reveal_date - 63 days, released_at + 30 days].

Supply events (13b): printings of one card on one release date are one event. Its interval is the
union of its printings' intervals = [earliest reveal - 63 d, released_at + 30 d]. Two definitions:
  primary        set_type in {core, expansion, masters, draft_innovation, eternal, commander,
                 starter, duel_deck, planechase, archenemy}
  every_printing sensitivity: every paper non-memorabilia printing

Outputs (all metadata, committed)
  prereg/coverage/reveal_printings_<tag>.csv   one row per in-scope paper printing
  prereg/coverage/reveal_events_<tag>.csv      one row per card x release date x definition
  prereg/coverage/reveal_sets_<tag>.csv        one row per set touched: preview coverage, fallback tier
  prereg/coverage/reveal_dates_<tag>_summary.md  tier counts, sets needing WS6, anomalies (no prices)

Usage (PowerShell, from the repo root)
  py scrapers\\reveal_dates.py
  py scrapers\\reveal_dates.py --bulk data\\raw\\scryfall\\2026-12-06\\scryfall_default_cards.json
"""
import argparse
import csv
import datetime as dt
import hashlib
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REPO, iter_bulk  # noqa: E402

COV = REPO / "prereg" / "coverage"
DEFAULT_BULK = REPO / "data" / "raw" / "scryfall" / "2026-12-06" / "scryfall_default_cards.json"
DEFAULT_FRAME = COV / "donor_frame_2026-12-06.csv"
ARTICLES = REPO / "data" / "supply" / "collecting_articles.csv"
GC_CHANGES = {"add_launch", "add", "unban_to_gc"}
NONCARD_LAYOUTS = {"token", "double_faced_token", "emblem", "art_series", "planar", "scheme", "vanguard"}
PRIMARY_SET_TYPES = {"core", "expansion", "masters", "draft_innovation", "eternal", "commander",
                     "starter", "duel_deck", "planechase", "archenemy"}
REVEAL_FALLBACK_DAYS = 42
SUPPLY_BEFORE_REVEAL = 63
SUPPLY_AFTER_RELEASE = 30
# Reporting only (decides nothing): printings released on or after this date can touch a study window
# (launch-stack week -61 starts 2023-12-10; minus the 30-day release tail, rounded back a little).
REPORT_FROM = "2023-10-01"
TIER_NAME = {1: "own_previewed_at", 2: "set_earliest_previewed_at", 3: "ws6_article", 4: "release_minus_42"}


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, header, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def shift(iso, days):
    return (dt.date.fromisoformat(iso) + dt.timedelta(days=days)).isoformat()


def valid_date(s):
    return isinstance(s, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", s or "") is not None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bulk", default=str(DEFAULT_BULK), help="saved Scryfall default_cards file")
    ap.add_argument("--frame", default=str(DEFAULT_FRAME), help="donor frame CSV")
    ap.add_argument("--tag", default="", help="output tag (default: the bulk folder's date)")
    ap.add_argument("--skip-hash", action="store_true", help="test runs only: skip the manifest check")
    a = ap.parse_args()

    print("Reveal dates and supply intervals (PREREG 13b). Metadata only: the prices field is never read.\n")
    bulk = Path(a.bulk)
    if not bulk.is_absolute():
        bulk = REPO / bulk
    if not bulk.exists():
        print(f"STOP: bulk file not found: {bulk}")
        sys.exit(1)
    tag = a.tag or (bulk.parent.name if re.fullmatch(r"\d{4}-\d{2}-\d{2}", bulk.parent.name)
                    else dt.date.today().isoformat())

    # 1. The bulk must be the one hashed in the committed manifest
    if not a.skip_hash:
        man = REPO / "data" / "manifests" / f"scryfall_{tag}.sha256"
        if not man.exists():
            print(f"STOP: no manifest {man.relative_to(REPO)} to check the bulk against.")
            sys.exit(1)
        want = None
        rel = bulk.resolve().relative_to(REPO).as_posix() if REPO in bulk.resolve().parents else bulk.name
        for line in man.read_text(encoding="utf-8").splitlines():
            h, _, p = line.partition("  ")
            if p.strip() == rel:
                want = h.strip()
        if want is None:
            print(f"STOP: {rel} is not listed in {man.relative_to(REPO)}.")
            sys.exit(1)
        print(f"  Hashing {rel} ...")
        got = sha256(bulk)
        if got != want:
            print(f"STOP: bulk SHA-256 {got[:12]}... does not match the manifest ({want[:12]}...).")
            print("  The raw file changed after it was pulled. Do not continue; tell Claude.")
            sys.exit(1)
        print(f"  Bulk matches the manifest ({got[:12]}...).")

    # 2. In-scope cards
    tl = read_csv(REPO / "data" / "membership" / "timeline.csv")
    gc_names = {r["card"] for r in tl if r["change"] in GC_CHANGES}
    other_names = {r["card"] for r in tl} - gc_names
    frame_path = Path(a.frame) if Path(a.frame).is_absolute() else REPO / a.frame
    frame = read_csv(frame_path)
    donor_ids = {r["oracle_id"] for r in frame}
    print(f"  Timeline: {len(gc_names)} cards ever listed, {len(other_names)} other "
          f"({', '.join(sorted(other_names)) or 'none'}). Donor frame: {len(donor_ids):,} cards "
          f"({frame_path.name}).")

    articles = {}
    if ARTICLES.exists():
        for r in read_csv(ARTICLES):
            if valid_date(r.get("article_date")):
                articles[r["set"].strip().lower()] = r["article_date"]
        print(f"  WS6 article dates: {len(articles)} sets ({ARTICLES.relative_to(REPO)}).")
    else:
        print(f"  WS6 article dates: none yet ({ARTICLES.relative_to(REPO)} absent); tier 3 can't fire.")

    # 3. One pass over the bulk
    set_prev = {}                          # set -> earliest previewed_at over every object in the set
    set_info = {}                          # set -> (set_name, set_type)
    set_counts = defaultdict(lambda: [0, 0])  # set -> [objects, objects with previewed_at]
    names_by_oid = defaultdict(Counter)
    keep = []                              # candidate printings (filtered to scope after the pass)
    n_obj = 0
    for o in iter_bulk(bulk):
        n_obj += 1
        s = (o.get("set") or "").lower()
        pv = (o.get("preview") or {}).get("previewed_at")
        set_counts[s][0] += 1
        set_info.setdefault(s, (o.get("set_name", ""), o.get("set_type", "")))
        if valid_date(pv):
            set_counts[s][1] += 1
            if s not in set_prev or pv < set_prev[s]:
                set_prev[s] = pv
        if o.get("layout") in NONCARD_LAYOUTS:
            continue
        oid = o.get("oracle_id") or ((o.get("card_faces") or [{}])[0].get("oracle_id"))
        if not oid:
            continue
        nm = o.get("name", "")
        names_by_oid[oid][nm] += 0 if o.get("layout") == "reversible_card" else 1
        if "paper" not in (o.get("games") or []):
            continue
        keep.append({
            "oracle_id": oid, "id": o.get("id", ""), "name": nm, "set": s,
            "set_name": o.get("set_name", ""), "set_type": o.get("set_type", ""),
            "collector_number": o.get("collector_number", ""), "released_at": o.get("released_at", ""),
            "lang": o.get("lang", ""), "finishes": "|".join(o.get("finishes") or []),
            "promo_types": "|".join(o.get("promo_types") or []),
            "previewed_at": pv if valid_date(pv) else "",
            "preview_source": (o.get("preview") or {}).get("source", "") if valid_date(pv) else "",
        })
    print(f"  Read {n_obj:,} printing objects in {len(set_counts):,} sets; "
          f"{len(set_prev):,} sets have at least one previewed_at.")

    # 4. Resolve Game Changer names to oracle ids (full name or front face; must be unique)
    by_name = defaultdict(set)
    for oid, c in names_by_oid.items():
        for n in c:
            by_name[n].add(oid)
            by_name[n.split(" // ")[0]].add(oid)
    gc_ids, other_ids, problems = {}, {}, []
    for names, target in ((gc_names, gc_ids), (other_names, other_ids)):
        for n in sorted(names):
            hit = by_name.get(n, set())
            if len(hit) != 1:
                problems.append(f"'{n}' matches {len(hit)} oracle cards in the bulk")
            for oid in hit:
                target[oid] = n
    if problems:
        print("STOP: Game Changer names that don't resolve to exactly one card:")
        for p in problems:
            print(f"    {p}")
        print("Tell Claude.")
        sys.exit(3)
    overlap = (set(gc_ids) | set(other_ids)) & donor_ids
    if overlap:
        print(f"STOP: {len(overlap)} timeline cards are also in the donor frame. Tell Claude.")
        sys.exit(3)
    missing_donors = donor_ids - set(names_by_oid)
    if missing_donors:
        print(f"STOP: {len(missing_donors)} donor-frame oracle ids are not in this bulk. Tell Claude.")
        sys.exit(3)
    print(f"  Resolved {len(gc_ids)} Game Changer + {len(other_ids)} other timeline cards; all {len(donor_ids):,} donor ids found.")

    def card_name(oid):
        return gc_ids.get(oid) or other_ids.get(oid) or names_by_oid[oid].most_common(1)[0][0]

    # 5. Reveal date per printing
    prints = []
    bad_release = 0
    for p in keep:
        oid = p["oracle_id"]
        if oid in gc_ids:
            group = "gc_ever"
        elif oid in other_ids:
            group = "timeline_other"
        elif oid in donor_ids:
            group = "donor"
        else:
            continue
        if not valid_date(p["released_at"]):
            bad_release += 1
            continue
        if p["previewed_at"]:
            rev, tier = p["previewed_at"], 1
        elif p["set"] in set_prev:
            rev, tier = set_prev[p["set"]], 2
        elif p["set"] in articles:
            rev, tier = articles[p["set"]], 3
        else:
            rev, tier = shift(p["released_at"], -REVEAL_FALLBACK_DAYS), 4
        p.update(group=group, card=card_name(oid), reveal_date=rev, reveal_tier=tier,
                 memorabilia=int(p["set_type"] == "memorabilia"),
                 primary=int(p["set_type"] in PRIMARY_SET_TYPES),
                 supply_start=shift(rev, -SUPPLY_BEFORE_REVEAL),
                 supply_end=shift(p["released_at"], SUPPLY_AFTER_RELEASE))
        prints.append(p)
    if bad_release:
        print(f"  Note: {bad_release} in-scope printings have no valid released_at and were skipped.")
    gorder = {"gc_ever": 0, "timeline_other": 1, "donor": 2}
    prints.sort(key=lambda p: (gorder[p["group"]], p["card"], p["released_at"], p["set"],
                               p["collector_number"], p["id"]))
    pcols = ["group", "oracle_id", "card", "id", "name", "set", "set_name", "set_type", "collector_number",
             "lang", "finishes", "promo_types", "released_at", "previewed_at", "preview_source",
             "reveal_date", "reveal_tier", "memorabilia", "primary", "supply_start", "supply_end"]
    out_p = COV / f"reveal_printings_{tag}.csv"
    write_csv(out_p, pcols, [[p[c] for c in pcols] for p in prints])

    # 6. Events: one card x one release date, per definition (union of intervals = earliest reveal)
    ev = {}
    for p in prints:
        defs = []
        if p["primary"]:
            defs.append("primary")
        if not p["memorabilia"]:
            defs.append("every_printing")
        for d in defs:
            k = (d, p["oracle_id"], p["released_at"])
            e = ev.get(k)
            if e is None:
                e = ev[k] = {"definition": d, "group": p["group"], "oracle_id": p["oracle_id"],
                             "card": p["card"], "released_at": p["released_at"], "sets": set(),
                             "n_printings": 0, "reveal_date": p["reveal_date"], "reveal_tier": p["reveal_tier"]}
            e["sets"].add(p["set"])
            e["n_printings"] += 1
            if (p["reveal_date"], p["reveal_tier"]) < (e["reveal_date"], e["reveal_tier"]):
                e["reveal_date"], e["reveal_tier"] = p["reveal_date"], p["reveal_tier"]
    events = sorted(ev.values(), key=lambda e: (e["definition"] != "primary", gorder[e["group"]],
                                                e["card"], e["released_at"]))
    ecols = ["definition", "group", "oracle_id", "card", "released_at", "sets", "n_printings",
             "reveal_date", "reveal_tier", "supply_start", "supply_end"]
    out_e = COV / f"reveal_events_{tag}.csv"
    write_csv(out_e, ecols, [[e["definition"], e["group"], e["oracle_id"], e["card"], e["released_at"],
                              "|".join(sorted(e["sets"])), e["n_printings"], e["reveal_date"], e["reveal_tier"],
                              shift(e["reveal_date"], -SUPPLY_BEFORE_REVEAL),
                              shift(e["released_at"], SUPPLY_AFTER_RELEASE)] for e in events])

    # 7. Sets touched by in-scope printings
    touched = defaultdict(list)
    for p in prints:
        touched[p["set"]].append(p)
    srows = []
    for s, ps in touched.items():
        if s in set_prev:
            ft = 2
        elif s in articles:
            ft = 3
        else:
            ft = 4
        rel = min(p["released_at"] for p in ps)
        srows.append([s, set_info[s][0], set_info[s][1], rel, max(p["released_at"] for p in ps),
                      set_counts[s][0], set_counts[s][1], set_prev.get(s, ""), articles.get(s, ""),
                      ft, len(ps), int(set_info[s][1] in PRIMARY_SET_TYPES)])
    srows.sort(key=lambda r: (r[3], r[0]))
    out_s = COV / f"reveal_sets_{tag}.csv"
    write_csv(out_s, ["set", "set_name", "set_type", "first_released_at", "last_released_at",
                      "bulk_objects", "bulk_objects_with_previewed_at", "set_earliest_previewed_at",
                      "ws6_article_date", "fallback_tier_if_no_own_date", "in_scope_printings", "primary"],
              srows)

    # 8. Summary (metadata only)
    def tier_counts(rows):
        c = Counter(r["reveal_tier"] for r in rows)
        return " / ".join(f"{c.get(t, 0):,}" for t in (1, 2, 3, 4))

    recent = [p for p in prints if p["released_at"] >= REPORT_FROM]
    need_ws6 = [r for r in srows if r[9] == 4 and r[4] >= REPORT_FROM and r[2] != "memorabilia"]
    late = [p for p in prints if p["previewed_at"] and p["previewed_at"] > p["released_at"]]
    early = [p for p in prints if p["previewed_at"] and p["previewed_at"] < shift(p["released_at"], -365)]
    set_late = [r for r in srows if r[7] and r[7] > r[3]]
    gc_ev = [e for e in events if e["group"] == "gc_ever"]

    L = [f"# Reveal dates and supply intervals — {tag}", "",
         f"Script `scrapers/reveal_dates.py`, bulk `{bulk.name}` ({'hash checked against manifest' if not a.skip_hash else 'HASH NOT CHECKED'}). "
         "Metadata only; no prices read.", "",
         "## Counts", "",
         "| Rows | Game Changers (ever) | Donor frame | All (incl. timeline_other) |", "|---|---|---|---|",
         f"| Paper printings | {sum(p['group']=='gc_ever' for p in prints):,} | {sum(p['group']=='donor' for p in prints):,} | {len(prints):,} |",
         f"| Events, primary | {sum(e['group']=='gc_ever' and e['definition']=='primary' for e in events):,} | {sum(e['group']=='donor' and e['definition']=='primary' for e in events):,} | {sum(e['definition']=='primary' for e in events):,} |",
         f"| Events, every printing | {sum(e['group']=='gc_ever' and e['definition']=='every_printing' for e in events):,} | {sum(e['group']=='donor' and e['definition']=='every_printing' for e in events):,} | {sum(e['definition']=='every_printing' for e in events):,} |",
         f"| Sets touched | | | {len(srows):,} |", "",
         "## Reveal tier used (1 own previewed_at | 2 set earliest | 3 WS6 article | 4 release − 42)", "",
         "| Printings | Tiers 1 / 2 / 3 / 4 |", "|---|---|",
         f"| All in scope | {tier_counts(prints)} |",
         f"| Released ≥ {REPORT_FROM} | {tier_counts(recent)} |",
         f"| Game Changers, released ≥ {REPORT_FROM} | {tier_counts([p for p in recent if p['group']=='gc_ever'])} |",
         f"| Game Changer events (both definitions) | {tier_counts(gc_ev)} |", "",
         f"## Non-memorabilia sets released ≥ {REPORT_FROM} with no previewed_at at all (tier 3 needs a WS6 article date)", ""]
    if need_ws6:
        L += ["| set | name | set_type | released | in-scope printings | primary |", "|---|---|---|---|---|---|"]
        L += [f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[10]} | {r[11]} |" for r in need_ws6]
    else:
        L += ["None: every set in this range has a Scryfall previewed_at, so the WS6 tier never fires there."]
    L += ["", "## Anomalies (reported, not corrected: the rule uses previewed_at as given)", "",
          f"- Printings whose own previewed_at is after their released_at: {len(late)}"
          + (f" (from {REPORT_FROM}: {sum(p['released_at'] >= REPORT_FROM for p in late)})" if late else ""),
          f"- Printings whose own previewed_at is more than 365 days before release: {len(early)}",
          f"- Sets whose earliest previewed_at is after the set's first release date: {len(set_late)}", ""]
    for lab, rows in (("Late previews from " + REPORT_FROM, [p for p in late if p["released_at"] >= REPORT_FROM]),
                      ("Previews > 365 days early", early)):
        if rows:
            L += [f"### {lab} (first 40)", "", "| card | set | released | previewed_at | source |", "|---|---|---|---|---|"]
            L += [f"| {p['card']} | {p['set']} | {p['released_at']} | {p['previewed_at']} | {p['preview_source']} |"
                  for p in rows[:40]]
            L.append("")
    out_m = COV / f"reveal_dates_{tag}_summary.md"
    out_m.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")

    print("\nDone. Wrote:")
    for f in (out_p, out_e, out_s, out_m):
        print(f"  {f.relative_to(REPO).as_posix()}  ({f.stat().st_size/1e6:.1f} MB)")
    print(f"\n  Printings: {len(prints):,}   tiers 1/2/3/4: {tier_counts(prints)}")
    print(f"  Released >= {REPORT_FROM}: tiers 1/2/3/4: {tier_counts(recent)}")
    print(f"  Non-memorabilia sets >= {REPORT_FROM} with no previewed_at (WS6 needed): {len(need_ws6)}, "
          f"of them primary set types: {sum(r[11] for r in need_ws6)}")
    print("Commit those four files (stage them by name) and push.")


if __name__ == "__main__":
    main()
