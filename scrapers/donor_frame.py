"""
Phase D step 1: build the donor frame (PREREG 13e) from a Scryfall default_cards bulk file.

Metadata only. Bulk objects carry prices; this script never reads the `prices` field and copies
only the fields it names below. The donor screen (13g) that uses Scryfall prices is a separate,
later step.

Frame rules (PREREG 13e), one row per Scryfall oracle card:
  1. Commander-legal on the frame date (legalities.commander == "legal").
  2. No Commander legality change since 2023-01-01 (data/membership/commander_legality_changes.csv).
  3. Never on the Game Changers list (data/membership/timeline.csv: add_launch, add, unban_to_gc;
     plus anything Scryfall flags `game_changer` now, which must already be in the timeline).
  4. First printed in paper before 2024-02-01 (earliest released_at over printings with "paper" in games).
  5. Not in a bracket-restricted category: extra-turn, non-land tutor, mass land denial, by the
     oracle-text patterns in prereg/codebook.md, applied to every face's oracle text.
     Corrections from prereg/coverage/donor_category_corrections.csv are applied last
     (PREREG 13e: plain fit or misfit only, logged with a reason, no prices visible).

Outputs (all metadata, all committed)
  prereg/coverage/donor_frame_<tag>.csv               THE FRAME: oracle_id, card, segment, first_paper.
                                                      Its SHA-256 is the draw seed (13g). Sorted, LF endings.
  prereg/coverage/donor_frame_<tag>_excluded.csv      cards removed by rules 2, 3 and 5, with reasons
  prereg/coverage/donor_category_<cat>_<tag>.csv      pattern match list per category (rule 5), with the
                                                      matched clause, for the check against the definitions
  prereg/coverage/donor_nearmiss_<cat>_<tag>.csv      loose-pattern hits the strict pattern missed (review aid)
  prereg/coverage/donor_frame_<tag>_summary.md        counts per step and segment, cross-checks
  data/manifests/scryfall_<tag>.sha256                hashes of the raw bulk pull (new downloads only)

Usage (PowerShell, from the repo root)
  py scrapers\\donor_frame.py                  # download today's bulk, build the frame
  py scrapers\\donor_frame.py --bulk data\\raw\\scryfall\\2026-12-15\\scryfall_default_cards.json
                                              # rebuild offline from a saved bulk (e.g. after corrections)
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import re
import sys
import time
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REPO, UA, iter_bulk, write_manifest  # noqa: E402

PAPER_CUTOFF = "2024-02-01"          # rule 4
LEGALITY_SINCE = "2023-01-01"        # rule 2
GC_CHANGES = {"add_launch", "add", "unban_to_gc"}
NONCARD_LAYOUTS = {"token", "double_faced_token", "emblem", "art_series", "planar", "scheme", "vanguard"}
COV = REPO / "prereg" / "coverage"

# ---------------------------------------------------------------- codebook patterns (frozen)
I = re.IGNORECASE
EXTRA_TURN = [("ET1", re.compile(r"(?<!would )\btakes? (an|one|two|\w+) extra turns?\b", I))]
TUTOR = re.compile(r"\bsearch(es)? (your|their|his or her|target player's|target opponent's|an opponent's|"
                   r"that player's|its owner's) library( and/or graveyard)? for", I)
LANDWORD = re.compile(r"\b(lands?|basic|plains|islands?|swamps?|mountains?|forests?|deserts?|gates?|locus|"
                      r"caves?|spheres?)\b", I)
MLD = [
    ("MLD1", re.compile(r"\bdestroy all\b[^.]*\blands\b", I)),
    ("MLD2", re.compile(r"\b(each|all) (players?|opponents?) sacrifices?\b[^.]*\blands?\b", I)),
    ("MLD3", re.compile(r"\b(all|each|players'?|opponents'?) [^.]*\blands? (don't|doesn't|can't) untap", I)),
    ("MLD4", re.compile(r"\bcan't untap more than \w+ lands?", I)),
    ("MLD5", re.compile(r"\b(return|exile|put) all\b[^.]*\blands\b", I)),
]
CATS = ("extra_turn", "tutor", "mld")

# Near-miss (review aid only; never excludes anything)
NEAR = {
    "extra_turn": re.compile(r"extra turn", I),
    "tutor": re.compile(r"\bsearch(es|ing)?\b[^.]*?\blibrar(y|ies)\b[^.]*", I),
    "mld": re.compile(r"[^.]*\b(lands|plains|islands|swamps|mountains|forests)\b[^.]*", I),
}
NEAR_MLD_VERB = re.compile(r"\b(destroy|sacrifice|exile|return|untap|tapped|tap)\b", I)
# Second MLD net (added 2026-12-06): the definition's "change what mana lands produce" clause has no
# action verb (e.g. "Nonbasic lands are Mountains."), so the net above misses it.
NEAR_MLD_MANA = re.compile(r"[^.]*\blands?\b[^.]*\b(produces?|tapped for mana|(are|is) (an? )?(plains|islands?|swamps?|mountains?|forests?))\b[^.]*", I)


def clause(text, start, end):
    """The matched span plus the rest of its sentence (to the next '.')."""
    stop = text.find(".", end)
    return text[start: (stop + 1 if stop >= 0 else len(text))].replace("\n", " ").strip()


def match_categories(faces):
    """faces: list of oracle texts. Returns {cat: [(pattern_id, clause)]} for strict matches."""
    hits = defaultdict(list)
    for t in faces:
        for pid, rx in EXTRA_TURN:
            for m in rx.finditer(t):
                hits["extra_turn"].append((pid, clause(t, m.start(), m.end())))
        for m in TUTOR.finditer(t):
            stop = t.find(".", m.end())
            tail = t[m.end(): stop if stop >= 0 else len(t)]
            if not LANDWORD.search(tail):
                hits["tutor"].append(("T1", clause(t, m.start(), m.end())))
        for pid, rx in MLD:
            for m in rx.finditer(t):
                hits["mld"].append((pid, clause(t, m.start(), m.end())))
    return hits


def near_misses(faces, strict):
    out = defaultdict(list)
    for t in faces:
        if "extra_turn" not in strict:
            for m in NEAR["extra_turn"].finditer(t):
                s = t.rfind(".", 0, m.start()) + 1
                out["extra_turn"].append(clause(t, s, m.end()))
        if "tutor" not in strict:
            for m in NEAR["tutor"].finditer(t):
                if not LANDWORD.search(m.group(0)):
                    out["tutor"].append(clause(t, m.start(), m.end()))
        if "mld" not in strict:
            for m in NEAR["mld"].finditer(t):
                if NEAR_MLD_VERB.search(m.group(0)):
                    out["mld"].append(clause(t, m.start(), m.end()))
            for m in NEAR_MLD_MANA.finditer(t):
                cl = clause(t, m.start(), m.end())
                if cl not in out["mld"]:
                    out["mld"].append(cl)
    return out


# ---------------------------------------------------------------- inputs
def download_bulk(tag):
    raw = REPO / "data" / "raw" / "scryfall" / tag
    raw.mkdir(parents=True, exist_ok=True)
    path = raw / "scryfall_default_cards.json"
    if path.exists():
        print(f"  Bulk already saved today: {path.relative_to(REPO)} ({path.stat().st_size:,} B). Reusing it.")
        return path, json.loads((raw / "scryfall_bulk_index.json").read_text(encoding="utf-8"))
    req = urllib.request.Request("https://api.scryfall.com/bulk-data",
                                 headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        idx_bytes = r.read()
    (raw / "scryfall_bulk_index.json").write_bytes(idx_bytes)
    entry = next(b for b in json.loads(idx_bytes)["data"] if b.get("type") == "default_cards")

    def find_download(obj):  # same lookup as pilot.py: the link's key name has varied
        for k, v in obj.items():
            if "download" in k and isinstance(v, str) and v.startswith("http"):
                return v
        return None

    uri = find_download(entry)
    if uri is None and isinstance(entry.get("uri"), str):
        time.sleep(1.0)
        req = urllib.request.Request(entry["uri"], headers={"User-Agent": UA, "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=60) as r:
            meta_bytes = r.read()
        (raw / "scryfall_bulk_default_cards_meta.json").write_bytes(meta_bytes)
        meta = json.loads(meta_bytes)
        uri = find_download(meta)
        entry = {**entry, **meta}
    if uri is None:
        print(f"  No download link in the bulk entry. Keys seen: {sorted(entry.keys())}. Tell Claude.")
        sys.exit(4)
    print(f"  Scryfall default_cards updated_at {entry.get('updated_at')}; downloading (~500 MB) ...")
    time.sleep(1.0)
    req = urllib.request.Request(uri, headers={"User-Agent": UA, "Accept": "*/*"})
    n, t0 = 0, time.time()
    with urllib.request.urlopen(req, timeout=300) as r, open(path.with_suffix(".part"), "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
            n += len(chunk)
            if n % (50 << 20) < (1 << 20):
                print(f"    ... {n >> 20} MB", flush=True)
    path.with_suffix(".part").rename(path)
    print(f"  Saved {n:,} B in {time.time() - t0:.0f}s -> {path.relative_to(REPO)}")
    manifest = REPO / "data" / "manifests" / f"scryfall_{tag}.sha256"
    write_manifest(raw, manifest)
    print(f"  Manifest written: {manifest.relative_to(REPO)} (commit it)")
    return path, {"default_cards": entry}


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, header, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def face_texts(o):
    faces = o.get("card_faces") or []
    texts = [f.get("oracle_text") or "" for f in faces if f.get("oracle_text")]
    if not texts and o.get("oracle_text"):
        texts = [o["oracle_text"]]
    return texts


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bulk", default="", help="existing Scryfall default_cards file (skip download)")
    ap.add_argument("--tag", default="", help="output tag (default: the bulk folder's date, else today)")
    a = ap.parse_args()

    today = dt.date.today().isoformat()
    print("Donor frame (PREREG 13e). Metadata only: the prices field is never read.\n")
    if a.bulk:
        bulk = Path(a.bulk)
        if not bulk.exists():
            print(f"Bulk file not found: {bulk}")
            sys.exit(1)
        tag = a.tag or (bulk.parent.name if re.fullmatch(r"\d{4}-\d{2}-\d{2}", bulk.parent.name) else today)
        print(f"  Using saved bulk {bulk} (tag {tag}).")
    else:
        tag = a.tag or today
        bulk, _ = download_bulk(tag)

    # Membership and legality inputs
    tl = read_csv(REPO / "data" / "membership" / "timeline.csv")
    gc_ever_names = {r["card"] for r in tl if r["change"] in GC_CHANGES}
    lc = [r for r in read_csv(REPO / "data" / "membership" / "commander_legality_changes.csv")
          if r["date"] >= LEGALITY_SINCE]
    lc_names = {r["card"] for r in lc}
    print(f"  Timeline: {len(gc_ever_names)} cards ever on the Game Changers list.")
    print(f"  Commander legality changes since {LEGALITY_SINCE}: {len(lc_names)} cards "
          f"(latest dated {max(r['date'] for r in lc)}).")
    print("  Reminder: a Commander update was scheduled for 2026-12-14. If it changed the banned list or the\n"
          "  Game Changers list, add those rows to data/membership/ before trusting this frame.\n")

    # One pass over the bulk: aggregate per oracle card
    cards = {}
    n_obj = 0
    for o in iter_bulk(bulk):
        n_obj += 1
        if o.get("layout") in NONCARD_LAYOUTS:
            continue
        oid = o.get("oracle_id") or ((o.get("card_faces") or [{}])[0].get("oracle_id"))
        if not oid:
            continue
        c = cards.get(oid)
        if c is None:
            c = cards[oid] = {"names": Counter(), "legal": set(), "first_paper": "9999-99-99",
                              "reserved": False, "gc_now": False, "faces": None}
        name = o.get("name", "")
        c["names"][name] += 0 if o.get("layout") == "reversible_card" else 1  # reversible names: last resort
        c["legal"].add((o.get("legalities") or {}).get("commander"))
        if "paper" in (o.get("games") or []):
            c["first_paper"] = min(c["first_paper"], o.get("released_at") or "9999-99-99")
        c["reserved"] = c["reserved"] or bool(o.get("reserved"))
        c["gc_now"] = c["gc_now"] or bool(o.get("game_changer"))
        if c["faces"] is None or (o.get("layout") != "reversible_card" and o.get("lang", "en") == "en"):
            t = face_texts(o)
            if t:
                c["faces"] = t
    for c in cards.values():
        c["name"] = c["names"].most_common(1)[0][0]
    print(f"  Read {n_obj:,} printing objects -> {len(cards):,} oracle cards.")

    # Name lookup (full name and front face) for the membership files
    by_name = defaultdict(set)
    for oid, c in cards.items():
        for n in c["names"]:
            by_name[n].add(oid)
            by_name[n.split(" // ")[0]].add(oid)

    problems = []

    def resolve(names, label):
        out = set()
        for n in sorted(names):
            hit = by_name.get(n, set())
            if len(hit) != 1:
                problems.append(f"{label}: '{n}' matches {len(hit)} oracle cards in the bulk")
            out |= hit
        return out

    gc_ever = resolve(gc_ever_names, "timeline")
    lc_ids = resolve(lc_names, "legality changes")
    gc_now = {oid for oid, c in cards.items() if c["gc_now"]}
    unknown_gc = gc_now - gc_ever
    if unknown_gc:
        print("STOP: Scryfall flags these cards as Game Changers but the timeline never lists them:")
        for oid in sorted(unknown_gc, key=lambda x: cards[x]["name"]):
            print(f"    {cards[oid]['name']}")
        print("Add the new list event to data/membership/timeline.csv (with its WotC source), then rerun.")
        sys.exit(3)
    # Legality cross-check against the change file's latest status
    latest = {}
    for r in sorted(lc, key=lambda r: r["date"]):
        latest[r["card"]] = r["change"]
    for n, ch in sorted(latest.items()):
        for oid in by_name.get(n, set()):
            st = cards[oid]["legal"]
            want = "banned" if ch == "banned" else "legal"
            if st != {want}:
                problems.append(f"legality: '{n}' last change '{ch}' but Scryfall commander status is {sorted(map(str, st))}")
    for p in problems:
        print(f"  CHECK: {p}")

    # Apply rules 1-4
    steps = Counter()
    eligible, excluded = [], []
    for oid, c in cards.items():
        if c["legal"] != {"legal"}:
            steps["1 not Commander-legal"] += 1
            continue
        if not c["first_paper"] < PAPER_CUTOFF:
            steps["4 first paper printing on/after cutoff (or none)"] += 1
            continue
        reasons = []
        if oid in lc_ids:
            reasons.append("legality_change_since_2023")
        if oid in gc_ever:
            reasons.append("game_changer_ever")
        if reasons:
            steps["2/3 legality change or ever a Game Changer"] += 1
            excluded.append((oid, c, reasons, {}))
            continue
        eligible.append(oid)
    print(f"\n  Before category patterns: {len(eligible):,} cards "
          f"({sum(cards[o]['reserved'] for o in eligible):,} Reserved List).")

    # Rule 5: categories
    corr_path = COV / "donor_category_corrections.csv"
    corrections = {}
    if corr_path.exists():
        for r in read_csv(corr_path):
            if r.get("oracle_id"):
                corrections[(r["oracle_id"], r["category"])] = r
    match_rows = {k: [] for k in CATS}
    near_rows = {k: [] for k in CATS}
    pat_counts = Counter()
    frame, applied = [], []
    for oid in eligible:
        c = cards[oid]
        faces = c["faces"] or []
        hits = match_categories(faces)
        for cat, lst in hits.items():
            for pid, cl in lst:
                pat_counts[pid] += 1
            match_rows[cat].append([oid, c["name"], ";".join(sorted({p for p, _ in lst})), " | ".join(cl for _, cl in lst)])
        for cat, lst in near_misses(faces, hits).items():
            near_rows[cat].append([oid, c["name"], " | ".join(lst)])
        cats = set(hits)
        for cat in CATS:
            r = corrections.get((oid, cat))
            if r is None:
                continue
            if r["action"] == "keep" and cat in cats:
                cats.discard(cat)
                applied.append((c["name"], cat, "keep", r["reason"]))
            elif r["action"] == "exclude" and cat not in cats:
                cats.add(cat)
                applied.append((c["name"], cat, "exclude", r["reason"]))
        if cats:
            excluded.append((oid, c, [f"category:{x}" for x in sorted(cats)], hits))
        else:
            frame.append(oid)
    elig = set(eligible)
    for k in sorted(corrections):
        if k[0] not in elig:
            problems.append(f"correction for {k} names no card eligible under rules 1-4")

    # Write outputs
    COV.mkdir(parents=True, exist_ok=True)
    key = lambda oid: (cards[oid]["name"].casefold(), oid)  # noqa: E731
    frame.sort(key=key)
    fpath = COV / f"donor_frame_{tag}.csv"
    write_csv(fpath, ["oracle_id", "card", "segment", "first_paper"],
              [[o, cards[o]["name"], "RL" if cards[o]["reserved"] else "nonRL", cards[o]["first_paper"]] for o in frame])
    seed = hashlib.sha256(fpath.read_bytes()).hexdigest()
    excluded.sort(key=lambda e: key(e[0]))
    write_csv(COV / f"donor_frame_{tag}_excluded.csv", ["oracle_id", "card", "segment", "reasons"],
              [[o, c["name"], "RL" if c["reserved"] else "nonRL", ";".join(rs)] for o, c, rs, _ in excluded])
    for cat in CATS:
        write_csv(COV / f"donor_category_{cat}_{tag}.csv", ["oracle_id", "card", "patterns", "matched_clause"],
                  sorted(match_rows[cat], key=lambda r: (r[1].casefold(), r[0])))
        write_csv(COV / f"donor_nearmiss_{cat}_{tag}.csv", ["oracle_id", "card", "clause"],
                  sorted(near_rows[cat], key=lambda r: (r[1].casefold(), r[0])))

    seg = Counter("RL" if cards[o]["reserved"] else "nonRL" for o in frame)
    cat_cards = Counter(x for _, _, rs, _ in excluded for x in rs)
    lines = [
        f"# Donor frame {tag} (PREREG 13e)", "",
        f"Bulk: `{bulk.resolve().relative_to(REPO).as_posix() if REPO in bulk.resolve().parents else bulk.name}`; "
        f"{n_obj:,} printing objects, {len(cards):,} oracle cards. Metadata only; no price field read.", "",
        "## Steps", "| Step | Cards removed |", "|---|---|",
        *[f"| {k} | {v:,} |" for k, v in sorted(steps.items())],
        f"| 5 category patterns (after corrections) | {sum(1 for _, _, rs, _ in excluded if any(r.startswith('category') for r in rs)):,} |",
        "", f"**Frame: {len(frame):,} cards** — RL {seg['RL']:,}, nonRL {seg['nonRL']:,}.", "",
        f"Draw seed (SHA-256 of `{fpath.name}`): `{seed}`", "",
        "## Category matches (cards eligible under rules 1-4)", "| Category | Cards matched | Near-miss cards (review aid) |", "|---|---|---|",
        *[f"| {cat} | {len(match_rows[cat]):,} | {len(near_rows[cat]):,} |" for cat in CATS],
        "", "Pattern hits (matches, not cards): " + ", ".join(f"{k} {v:,}" for k, v in sorted(pat_counts.items())),
        "", "Cards excluded per reason (a card can carry several): " + ", ".join(f"{k} {v:,}" for k, v in sorted(cat_cards.items())),
        "", "## Corrections applied (PREREG 13e)",
        *([f"- {n} — {cat}: {act} ({why})" for n, cat, act, why in applied] or ["- none"]),
        "", "## Cross-checks",
        f"- Timeline cards ever listed: {len(gc_ever_names)} names -> {len(gc_ever)} oracle cards found.",
        f"- Scryfall `game_changer` now: {len(gc_now)} cards, all in the timeline.",
        f"- Legality-change cards: {len(lc_names)} names -> {len(lc_ids)} oracle cards.",
        "- Pilot v1 (2026-12-05, name-based, no legality-change or category rule): 26,111 names, 534 RL.",
        *([f"- CHECK: {p}" for p in problems] or ["- No problems."]),
    ]
    (COV / f"donor_frame_{tag}_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    print("  Category matches: " + ", ".join(f"{cat} {len(match_rows[cat]):,}" for cat in CATS)
          + f"; corrections applied: {len(applied)}")
    print(f"\n  FRAME: {len(frame):,} cards (RL {seg['RL']:,}, nonRL {seg['nonRL']:,})")
    print(f"  Draw seed (SHA-256 of {fpath.name}): {seed}")
    print(f"\n  Wrote to prereg/coverage/: donor_frame_{tag}.csv, _excluded.csv, _summary.md,")
    print(f"  donor_category_<cat>_{tag}.csv and donor_nearmiss_<cat>_{tag}.csv for {', '.join(CATS)}.")
    if problems:
        print(f"\n  {len(problems)} cross-check problem(s) listed above and in the summary. Claude reviews them.")
    print("\nNext: commit and push these files. Claude checks the match lists before the draw.")


if __name__ == "__main__":
    main()
