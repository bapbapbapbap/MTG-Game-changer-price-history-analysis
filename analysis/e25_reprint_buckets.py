"""Item 25, Game Changer x reprint interaction (design 3), step 1 of 2: pack-odds buckets. Exploratory. No prices.

  python analysis/e25_reprint_buckets.py

How the text is read: DEVIATIONS, clarifications 2026-12-14 (item 25, GC x reprint interaction), written before this ran.

  Treated events: `primary` supply events (prereg/coverage/reveal_events_2026-12-06.csv) of ever-listed Game Changers
  whose reveal date falls while the card is on the list (timeline.csv: last change on or before the reveal is
  add_launch, add or unban_to_gc) and is on or before the data end.
  Pack odds: MTGJSON v5 booster data saved by scrapers/mtgjson_sets.py. For card c and booster type b of set file F:
      copies(c, F, b, finish) = sum_configs (weight / boostersTotalWeight) x sum_sheets count x (w_c / totalWeight),
  sheets split by their `foil` flag; within a sheet, the uuids of one Scryfall printing count once (max weight; the
  faces of a double-faced card share a Scryfall id); summed over every printing named c in the saved files.
  Bucket: product (the event's sets + release date) x the card's MTGJSON rarities in those sets x the vector of
  copies over every (set file, booster type, finish), equal to 12 significant digits. A card in no booster sheet has
  no odds and is in no bucket.
  Controls: donor-frame cards (13e frame file; never listed) with a `primary` event of the same product, in a bucket
  that holds a treated event.

Reads:  data/raw/mtgjson/<newest run>/*.json (local), the reveal tables, the frame, timeline.csv, Goldfish coverage
Writes: prereg/coverage/reprint_buckets_<run>.csv   every card-event in a treated product: role, bucket, rarity, odds
        prereg/coverage/reprint_buckets_<run>.md    counts per product and bucket
        prereg/coverage/reprint_mates_<run>.txt     bucket-mates with no Goldfish series yet (for goldfish.py, map_scryfall.py
                                                    and the MTGTop8 card search); cards already scraped are left off
All three are metadata (odds, names, dates); commit them.
"""
import csv
import datetime as dt
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
COV = REPO / "prereg/coverage"
EVENTS = COV / "reveal_events_2026-12-06.csv"
FRAME = COV / "donor_frame_2026-12-06.csv"
TIMELINE = REPO / "data/membership/timeline.csv"
RAW = REPO / "data/raw/mtgjson"
DATA_END = dt.date(2026, 12, 5)
LISTED = ("add_launch", "add", "unban_to_gc")
SCRAPED = ("goldfish_gc_ever_2026-12-05.csv", "goldfish_donors_batch1_2026-12-07.csv",
           "goldfish_donors_batch2_2026-12-08.csv")


def say(*a):
    print(*a, flush=True)


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def d(s):
    return dt.date.fromisoformat(s)


def timeline():
    out = defaultdict(list)
    for r in read(TIMELINE):
        out[r["card"]].append((d(r["date"]), r["change"]))
    return {c: sorted(v) for c, v in out.items()}


def listed_on(tl, card, day):
    prev = [ch for x, ch in tl.get(card, []) if x <= day]
    return bool(prev) and prev[-1] in LISTED


def events():
    """`primary` supply events, one dict per card-event, with `product` = (sets, release date)."""
    out = []
    for r in read(EVENTS):
        if r["definition"] != "primary":
            continue
        r = dict(r)
        r["product"] = (r["sets"], r["released_at"])
        out.append(r)
    return out


def treated_events(evs=None, tl=None):
    """(treated, off_list): reprint events of ever-listed cards revealed while listed / while not listed."""
    evs = events() if evs is None else evs
    tl = timeline() if tl is None else tl
    treated, off = [], []
    for r in evs:
        if r["group"] != "gc_ever" or d(r["reveal_date"]) > DATA_END:
            continue
        # only events inside the list's lifetime are candidates; earlier ones are pre-list history
        if d(r["reveal_date"]) < dt.date(2025, 2, 11):
            continue
        (treated if listed_on(tl, r["card"], d(r["reveal_date"])) else off).append(r)
    return treated, off


def product_set_codes(treated):
    return sorted({s for r in treated for s in r["sets"].split("|")})


# ---------------------------------------------------------------------------------------------- MTGJSON
def newest_run():
    runs = sorted(p for p in RAW.iterdir() if p.is_dir()) if RAW.exists() else []
    if not runs:
        sys.exit("No data/raw/mtgjson/<run>/ folder. Run `py scrapers\\mtgjson_sets.py` first.")
    return runs[-1]


def load_mtgjson(folder):
    """uuid -> (name, scryfallId, setCode lower, rarity), and every booster: (file code, booster name, booster)."""
    cards, boosters = {}, []
    for f in sorted(folder.glob("set_*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))["data"]
        code = data["code"]
        for c in data.get("cards", []):
            cards[c["uuid"]] = (c["name"], c.get("identifiers", {}).get("scryfallId", c["uuid"]),
                                c.get("setCode", code).lower(), c.get("rarity", ""))
        for bname, b in sorted((data.get("booster") or {}).items()):
            boosters.append((code, bname, b))
    return cards, boosters


def copies_by_name(cards, boosters):
    """{name: {(file code, booster, finish): expected copies per booster}}."""
    out = defaultdict(lambda: defaultdict(float))
    unknown = 0
    for code, bname, b in boosters:
        tot = float(b.get("boostersTotalWeight") or sum(x["weight"] for x in b["boosters"]))
        sheets = b.get("sheets", {})
        # expected count of each sheet per booster
        per_sheet = defaultdict(float)
        for cfg in b["boosters"]:
            p = cfg["weight"] / tot
            for sh, n in cfg["contents"].items():
                per_sheet[sh] += p * n
        for sh, n_exp in per_sheet.items():
            s = sheets.get(sh)
            if not s:
                continue
            tw = float(s.get("totalWeight") or sum(s["cards"].values()))
            fin = "foil" if s.get("foil") else "nonfoil"
            by_print = {}
            for uuid, wgt in s["cards"].items():
                if uuid not in cards:
                    unknown += 1
                    continue
                name, sid, _, _ = cards[uuid]
                key = (name, sid)
                by_print[key] = max(by_print.get(key, 0.0), float(wgt))
            for (name, _), wgt in by_print.items():
                out[name][(code, bname, fin)] += n_exp * wgt / tw
    return out, unknown


def sig(x):
    return float(f"{x:.12g}")


def vector_key(vec):
    return tuple(sorted((k, sig(v)) for k, v in vec.items() if v > 0))


def rarities(cards, name, sets):
    return "|".join(sorted({r for n, _, s, r in cards.values() if n == name and s in sets and r}))


def bucket_id(product, rar, vkey):
    raw = json.dumps([list(product), rar, [[list(k), v] for k, v in vkey]])
    return hashlib.sha256(raw.encode()).hexdigest()[:10]


# ---------------------------------------------------------------------------------------------- main
def main():
    folder = newest_run()
    run = folder.name
    say(f"Item 25, GC x reprint interaction: buckets from MTGJSON run {run}. Metadata only, no prices.")
    tl = timeline()
    evs = events()
    treated, off = treated_events(evs, tl)
    products = {r["product"] for r in treated}
    say(f"Treated events (listed at reveal): {len(treated)} in {len(products)} products {sorted(products)}")
    say(f"Ever-listed cards reprinted while off the list (neither treated nor control): "
        f"{sorted({(r['card'], r['sets']) for r in off})}")
    cards, boosters = load_mtgjson(folder)
    cp, unknown = copies_by_name(cards, boosters)
    say(f"MTGJSON: {len(cards):,} card objects, {len(boosters)} booster types "
        f"{sorted({(c, b) for c, b, _ in boosters})}; sheet uuids not in the saved files: {unknown}")
    frame = {r["card"] for r in read(FRAME)}
    ever = set(tl)
    scraped = set()
    for f in SCRAPED:
        scraped |= {r["card"] for r in read(COV / f)}

    rows = []
    for r in evs:
        if r["product"] not in products:
            continue
        card, g = r["card"], r["group"]
        if g == "gc_ever":
            role = "treated" if r in treated else "gc_off_list"
        elif card in frame and card not in ever:
            role = "control_candidate"
        else:
            continue
        sets = set(r["sets"].split("|"))
        vec = cp.get(card, {})
        vkey = vector_key(vec)
        rar = rarities(cards, card, sets)
        b = bucket_id(r["product"], rar, vkey) if vkey else ""
        rows.append({"card": card, "group": g, "role": role, "sets": r["sets"], "released_at": r["released_at"],
                     "reveal_date": r["reveal_date"], "reveal_tier": r["reveal_tier"],
                     "supply_start": r["supply_start"], "supply_end": r["supply_end"], "rarity": rar,
                     "bucket": b or "no_odds", "odds": ";".join(f"{c}/{bn}/{fi}={v:.6g}" for (c, bn, fi), v in vkey),
                     "has_goldfish": int(card in scraped)})
    tb = {x["bucket"] for x in rows if x["role"] == "treated" and x["bucket"] != "no_odds"}
    for x in rows:
        x["in_treated_bucket"] = int(x["bucket"] in tb)

    cols = ["card", "group", "role", "sets", "released_at", "reveal_date", "reveal_tier", "supply_start", "supply_end",
            "rarity", "bucket", "in_treated_bucket", "has_goldfish", "odds"]
    out_csv = COV / f"reprint_buckets_{run}.csv"
    with open(out_csv, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for x in sorted(rows, key=lambda x: (x["sets"], x["bucket"], x["role"], x["card"])):
            w.writerow(x)
    mates = sorted({x["card"] for x in rows if x["role"] == "control_candidate" and x["in_treated_bucket"]
                    and not x["has_goldfish"]})
    (COV / f"reprint_mates_{run}.txt").write_text("".join(m + "\n" for m in mates), encoding="utf-8", newline="\n")

    L = [f"# Item 25, GC × reprint interaction: pack-odds buckets (MTGJSON run {run})", "",
         "Exploratory (PREREG 25; DEVIATIONS clarifications 2026-12-14). Metadata only: odds, names, dates.", "",
         f"- Treated events (listed at reveal): {len(treated)}", f"- Off-list reprints of ever-listed cards (excluded): "
         f"{', '.join(sorted({r['card'] + ' (' + r['sets'] + ')' for r in off})) or 'none'}",
         f"- MTGJSON: {len(cards):,} card objects; booster types: "
         f"{', '.join(sorted({f'{c}/{b}' for c, b, _ in boosters}))}; sheet uuids not in saved files: {unknown}", "",
         "| Product | Bucket | Rarity | Treated | Control candidates | of which have Goldfish | To scrape |",
         "|---|---|---|---|---|---|---|"]
    by = defaultdict(list)
    for x in rows:
        by[(x["sets"], x["released_at"], x["bucket"], x["rarity"])].append(x)
    for (s, rel, b, rar), xs in sorted(by.items()):
        t = [x["card"] for x in xs if x["role"] == "treated"]
        if not t and b not in tb:
            continue
        c = [x for x in xs if x["role"] == "control_candidate"]
        L.append(f"| {s} {rel} | {b} | {rar} | {', '.join(sorted(t)) or '—'} | {len(c)} | "
                 f"{sum(x['has_goldfish'] for x in c)} | {sum(1 for x in c if not x['has_goldfish'])} |")
    nob = Counter(x["role"] for x in rows if x["bucket"] == "no_odds")
    L += ["", f"Card-events with no booster odds (in no bucket): {dict(nob)}",
          f"Treated events with no odds (form no stack): "
          f"{', '.join(sorted(x['card'] for x in rows if x['role'] == 'treated' and x['bucket'] == 'no_odds')) or 'none'}",
          "", f"Bucket-mates to scrape: {len(mates)} (listed in reprint_mates_{run}.txt)."]
    (COV / f"reprint_buckets_{run}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    say("\n".join(L[4:]))
    say(f"\nWrote {out_csv.relative_to(REPO)}, reprint_buckets_{run}.md and reprint_mates_{run}.txt (commit all three).")


if __name__ == "__main__":
    main()
