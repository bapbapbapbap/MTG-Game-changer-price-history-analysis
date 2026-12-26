"""MTGTop8 decklist index for Play60 (PREREG 12, codebook `play60`; phase D step 6). Play data only.

Play60_ct needs, per 60-card format, (a) every top-8 decklist with its event date (the denominator) and
(b) which of those decks contain the card, main or side (the numerator). This script collects both as
deck ids; Play60 itself is computed in phase E from the two CSVs. It never stores player names.

  python scrapers/mtgtop8.py cards     # (b) every study card x 6 formats, whole period  (run first, ~1-3 h)
  python scrapers/mtgtop8.py decks     # (a) every deck, only in the format-months that need it (see below)
  python scrapers/mtgtop8.py cards-early   # the same two steps for 2020-09-01..2023-09-30, for the
  python scrapers/mtgtop8.py decks-early   #   placebo power check only (PREREG 21; see EARLY_START)

The denominator is only needed where some study card has a top-8 deck: a format-month with no study-card
top-8 deck gives every card a share of 0 there, whatever the denominator. So `decks` reads the `cards`
output and fetches only months with a study-card top-8 deck, plus the months on either side (a 28-day
window can straddle a month boundary). Exact, not an approximation. After a donor top-up, rerun `cards`
then `decks`: saved pages are reused.

Interrupted? Run the same command again: pages already saved are read from disk, not refetched.
Polite: honest User-Agent, 6 s between requests (robots.txt asks 5), stops on HTTP 403/429/503.

Raw pages:  data/raw/mtgtop8/<step>_<run>/...              (local, gitignored)
Derived:    data/derived/mtgtop8/decks_<run>.csv            format, e, d, rank, date, top8
            data/derived/mtgtop8/card_decks_<run>.csv       card, format, e, d
Coverage:   prereg/coverage/mtgtop8_<step>_<run>.md         counts only (commit)
Manifest:   data/manifests/mtgtop8_<step>_<run>.sha256       (commit)
"""
import argparse
import csv
import datetime as dt
import html
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REPO, Fetcher, write_manifest  # noqa: E402

BASE = "https://mtgtop8.com/search"
FORMATS = {"ST": "Standard", "PI": "Pioneer", "MO": "Modern", "LE": "Legacy", "VI": "Vintage", "PAU": "Pauper"}
# Earliest need: launch pre-window start (2023-12-12) minus 28 days; one extra month of margin.
START, END = dt.date(2023, 10, 1), dt.date(2026, 12, 5)            # END = data end (PREREG 8)
# Placebo power check (PREREG 21): H6 placebo dates start 2022-01-04; its pre-window can reach week -61
# (2020-11-03, week ending 2020-11-09), and the 8-week Play60 sensitivity looks back 56 days from a week's
# end (2020-09-15). The early span is collected as its own run (own cache tags, raw folder, CSVs, manifest)
# so the 2023-10-01.. run is untouched. Confirmatory models and the positive control never read it.
EARLY_START = dt.date(2020, 9, 1)
PER_PAGE = 25
RE_COUNT = re.compile(r"(\d[\d,]*)\s+decks?\s+matching", re.I)
RE_ROW = re.compile(r"<tr\b[^>]*>(.*?)</tr>", re.S | re.I)
RE_LINK = re.compile(r"\?e=(\d+)&(?:amp;)?d=(\d+)(?:&(?:amp;)?f=(\w+))?")
RE_CELL = re.compile(r"<td\b[^>]*>(.*?)</td>", re.S | re.I)
RE_DATE = re.compile(r"^(\d{2})/(\d{2})/(\d{2})$")
RUN_FILE = REPO / "data/raw/mtgtop8/{step}.run"


def span(early):
    return (EARLY_START, START - dt.timedelta(days=1)) if early else (START, END)


def say(*a):
    print(*a, flush=True)


def strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def ascii_fold(s):
    """MTGTop8 drops a card filter with accented letters and returns every deck (found 2026-12-13 on
    'Juzám Djinn': 59,634 Pauper decks). Send plain ASCII instead ('Juzam Djinn')."""
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")


def form(fmt, cards, a, b, page):
    return {"current_page": str(page) if page > 1 else "", "event_titre": "", "deck_titre": "", "player": "",
            "format": fmt, "compet_check[P]": "1", "compet_check[M]": "1", "compet_check[C]": "1",
            "compet_check[R]": "1", "MD_check": "1", "SB_check": "1", "cards": cards,
            "date_start": a.strftime("%d/%m/%Y"), "date_end": b.strftime("%d/%m/%Y")}


def parse(body):
    """(count or None, [(e, d, f, rank, date)]) from one results page."""
    page = body.decode("utf-8", "replace")
    m = RE_COUNT.search(page)
    count = int(m.group(1).replace(",", "")) if m else None
    rows = []
    for r in RE_ROW.findall(page):
        link = RE_LINK.search(r)
        if not link:
            continue
        cells = [strip(c) for c in RE_CELL.findall(r)]
        dm = RE_DATE.match(cells[-1]) if cells else None
        if not dm:
            continue
        day = dt.date(2000 + int(dm.group(3)), int(dm.group(2)), int(dm.group(1)))
        rows.append((link.group(1), link.group(2), link.group(3), cells[-2], day))
    return count, rows


def top8(rank):
    """Top-8 decklist (PREREG 12): MTGTop8 rank whose best place is 1-8 ('1', '2', '3-4', '5-8').
    Blank ranks (league 5-0 lists) and 9+ are not top-8."""
    m = re.match(r"^(\d+)", rank or "")
    return bool(m) and int(m.group(1)) <= 8


def run_id(step):
    f = Path(str(RUN_FILE).format(step=step))
    if f.exists():
        return f.read_text().strip()
    f.parent.mkdir(parents=True, exist_ok=True)
    rid = dt.date.today().isoformat()
    f.write_text(rid)
    return rid


def search_all(fx, fmt, cards, a, b, tag):
    """Every page of one search. Returns (count, rows, ok) where ok = rows found == count."""
    st, body = fx.get(BASE, f"{tag}/p1.html", "text/html", data=form(fmt, cards, a, b, 1))
    if st != 200:
        return None, [], False
    count, rows = parse(body)
    pages = math.ceil((count or 0) / PER_PAGE)
    for p in range(2, pages + 1):
        st, body = fx.get(BASE, f"{tag}/p{p}.html", "text/html", data=form(fmt, cards, a, b, p))
        if st != 200:
            return count, rows, False
        rows += parse(body)[1]
    uniq = {(e, d) for e, d, *_ in rows}
    return count, rows, (count or 0) == len(uniq)


def months(early=False):
    a, b = span(early)
    m = dt.date(a.year, a.month, 1)
    while m <= b:
        nxt = dt.date(m.year + (m.month == 12), m.month % 12 + 1, 1)
        yield max(m, a), min(nxt - dt.timedelta(days=1), b)
        m = nxt


def study_cards():
    names = []
    with open(REPO / "data/membership/timeline.csv", encoding="utf-8") as fh:
        names += [r["card"] for r in csv.DictReader(fh) if r["change"] != "unban_not_gc"]
    for f in sorted((REPO / "prereg/coverage").glob("donor_draw_batch*_*.txt")):
        names += [l.strip() for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
    # item 25 bucket-mates (exploratory GC x reprint model); appended last, so earlier cards keep their order
    for f in sorted((REPO / "prereg/coverage").glob("reprint_mates_*.txt")):
        names += [l.strip() for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
    # E10 ban benchmark (exploratory): the four cards banned in Commander on 2024-09-23; appended last
    for f in sorted((REPO / "prereg/coverage").glob("ban_benchmark_*.txt")):
        names += [l.strip() for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
    return list(dict.fromkeys(names))


def cmd_cards(fx, rid, raw, early=False):
    cards = study_cards()
    A, B = span(early)
    sfx = "_early" if early else ""
    say(f"{len(cards)} cards (every Game Changer ever + drawn donors) x {len(FORMATS)} formats, {A}..{B}")
    out = REPO / f"data/derived/mtgtop8/card_decks{sfx}_{rid}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    bad, n_rows, n_cards_hit = [], 0, Counter()
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["card", "format", "e", "d", "rank", "date"])
        for i, card in enumerate(cards, 1):
            q = ascii_fold(card.split(" // ")[0])           # front face (DFCs); ASCII (see ascii_fold)
            say(f"--- {i}/{len(cards)} {card}  (requests so far {fx.n_net})")
            for fmt in FORMATS:
                # Cache folder from the ASCII name: unchanged for ASCII names, a new folder for the
                # accented ones, so the bad unfiltered pages (cards/Juz_m_Djinn/) are kept but not reused.
                tag = f"cards{sfx}/{re.sub(r'[^A-Za-z0-9]+', '_', ascii_fold(card))[:60]}/{fmt}"
                count, rows, ok = search_all(fx, fmt, q, A, B, tag)
                for e, d, f, rank, day in rows:
                    w.writerow([card, fmt, e, d, rank, day.isoformat()])
                n_rows += len(rows)
                if rows:
                    n_cards_hit[fmt] += 1
                if not ok:
                    bad.append((card, fmt, count, len({(e, d) for e, d, *_ in rows})))
                if count:
                    say(f"  {fmt}: {count} decks, {len(rows)} rows read{'' if ok else '  (MISMATCH)'}")
            fh.flush()
    write_manifest(raw, REPO / f"data/manifests/mtgtop8_cards{sfx}_{rid}.sha256")
    L = [f"# MTGTop8 card searches{sfx} ({rid})", "", f"{len(cards)} cards x {len(FORMATS)} formats, events {A}..{B}, "
         "all levels, main or side. Counts only.", "", f"- Deck rows read: {n_rows:,}",
         f"- Cards with ≥ 1 deck, by format: {dict(n_cards_hit)}",
         f"- Searches where rows read ≠ site count: {len(bad)}"] + [f"  - {c} · {f} · site {n} · read {r}" for c, f, n, r in bad]
    (REPO / f"prereg/coverage/mtgtop8_cards{sfx}_{rid}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    say(f"\nDone: {n_rows:,} card-deck rows; {len(bad)} mismatches. Network requests: {fx.n_net}.")
    say(f"Commit prereg/coverage/mtgtop8_cards{sfx}_{rid}.md and data/manifests/mtgtop8_cards{sfx}_{rid}.sha256")


def card_deck_files(early=False):
    """card_decks CSVs of one span: `card_decks_<run>.csv` (main) or `card_decks_early_<run>.csv`."""
    fs = sorted((REPO / "data/derived/mtgtop8").glob("card_decks_*.csv"))
    return [f for f in fs if f.name.startswith("card_decks_early_") == early]


def deck_files(early=False):
    fs = sorted((REPO / "data/derived/mtgtop8").glob("decks_*.csv"))
    return [f for f in fs if f.name.startswith("decks_early_") == early]


def needed_months(early=False):
    """{format: set of month starts} with a study-card top-8 deck, plus neighbouring months."""
    files = card_deck_files(early)
    if not files:
        sys.exit(f"Run `python scrapers/mtgtop8.py cards{'-early' if early else ''}` first: "
                 "`decks` fetches only the months it needs.")
    ms = [a for a, _ in months(early)]
    idx = {(m.year, m.month): i for i, m in enumerate(ms)}
    need = defaultdict(set)
    with open(files[-1], encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if not top8(r["rank"]):
                continue
            day = dt.date.fromisoformat(r["date"])
            i = idx.get((day.year, day.month))
            if i is None:
                continue
            for j in (i - 1, i, i + 1):
                if 0 <= j < len(ms):
                    need[r["format"]].add(ms[j])
    return need, files[-1].name


def cmd_decks(fx, rid, raw, early=False):
    sfx = "_early" if early else ""
    A, B = span(early)
    out = REPO / f"data/derived/mtgtop8/decks{sfx}_{rid}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    tally, bad = defaultdict(lambda: [0, 0]), []
    need, src = needed_months(early)
    plan = {f: [(a, b) for a, b in months(early) if a in need.get(f, ())] for f in FORMATS}
    if early:
        # The seam: a 28- or 56-day window can straddle 2023-09 / 2023-10, so both sides need a denominator.
        # Always fetch 2023-09; fetch 2023-10 for any format the main run did not (a format-month with a
        # study-card deck in 2023-09 would otherwise lose part of its denominator).
        sep = (dt.date(2023, 9, 1), dt.date(2023, 9, 30))
        oct_ = (START, dt.date(2023, 10, 31))
        main_oct = set()
        for fm in deck_files(False):
            with open(fm, encoding="utf-8") as fh:
                main_oct |= {r["format"] for r in csv.DictReader(fh) if r["date"].startswith("2023-10")}
        for f in FORMATS:
            if sep not in plan[f]:
                plan[f].append(sep)
            if f not in main_oct:
                plan[f].append(oct_)
            plan[f].sort()
    total = len(list(months(early)))
    say(f"Denominator months needed (from {src}): " +
        ", ".join(f"{f} {len(need.get(f, ()))}/{total}" for f in FORMATS))
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["format", "e", "d", "rank", "date", "top8"])
        for fmt in FORMATS:
            for a, b in plan[fmt]:
                tag = f"decks/{fmt}/{a:%Y-%m}"
                count, rows, ok = search_all(fx, fmt, "", a, b, tag)
                seen = set()
                for e, d, f, rank, day in rows:
                    if (e, d) in seen:
                        continue
                    seen.add((e, d))
                    t8 = top8(rank)
                    w.writerow([fmt, e, d, rank, day.isoformat(), int(t8)])
                    tally[(fmt, a)][0] += 1
                    tally[(fmt, a)][1] += t8
                if not ok:
                    bad.append((fmt, a, count, len(seen)))
                say(f"  {fmt} {a:%Y-%m}: {count} decks, {tally[(fmt, a)][1]} top-8"
                    f"{'' if ok else '  (MISMATCH: read ' + str(len(seen)) + ')'}  (requests so far {fx.n_net})")
                fh.flush()
    write_manifest(raw, REPO / f"data/manifests/mtgtop8_decks{sfx}_{rid}.sha256")
    L = [f"# MTGTop8 deck index{sfx} ({rid})", "", f"Every deck in the format-months that have a study-card top-8 deck "
         f"(plus neighbours; from {src}), events {A}..{B}, all levels. "
         "Top-8 = best place 1–8 (blank ranks and 9+ are not). Counts only.", "",
         "| Format | Month | Decks | Top-8 |", "|---|---|---|---|"]
    L += [f"| {f} | {a:%Y-%m} | {n} | {t} |" for (f, a), (n, t) in sorted(tally.items())]
    L += ["", f"Searches where rows read ≠ site count: {len(bad)}"] + [f"- {f} {a:%Y-%m} · site {n} · read {r}" for f, a, n, r in bad]
    (REPO / f"prereg/coverage/mtgtop8_decks{sfx}_{rid}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    say(f"\nDone: {sum(n for n, _ in tally.values()):,} decks, {sum(t for _, t in tally.values()):,} top-8; "
        f"{len(bad)} mismatches. Network requests: {fx.n_net}.")
    say(f"Commit prereg/coverage/mtgtop8_decks{sfx}_{rid}.md and data/manifests/mtgtop8_decks{sfx}_{rid}.sha256")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["cards", "decks", "cards-early", "decks-early"])
    a = ap.parse_args()
    step = a.step.replace("-", "_")
    early = step.endswith("_early")
    rid = run_id(step)
    raw = REPO / f"data/raw/mtgtop8/{step}_{rid}"
    say(f"MTGTop8 {a.step}, run {rid}, events {span(early)[0]}..{span(early)[1]}. Raw pages: {raw.relative_to(REPO)}")
    fx = Fetcher(raw)
    (cmd_cards if step.startswith("cards") else cmd_decks)(fx, rid, raw, early)


if __name__ == "__main__":
    main()
