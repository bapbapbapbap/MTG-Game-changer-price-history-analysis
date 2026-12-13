"""Play60_ct (PREREG 12, codebook `play60`): for each 60-card format, the share of MTGTop8 top-8
decklists from events dated in the trailing window (28 days ending on the last day of week k; 56 days for
the 8-week sensitivity) that contain at least one copy of the card, main or side, summed over formats.

Reads the phase D step 6 outputs (local, gitignored):
  data/derived/mtgtop8/decks_<run>.csv        denominator: every deck in the needed format-months
  data/derived/mtgtop8/card_decks_<run>.csv   numerator: decks containing each study card
Top-8 = best place 1-8 (`scrapers/mtgtop8.py` top8(); DEVIATIONS 2026-12-07). A format-month with no
study-card top-8 deck was not fetched for the denominator; every card's share there is 0 (exact). A
top-8 deck found by a card search but missing from the deck index is added to the denominator (a deck
that contains the card is a deck); `n_added` counts them.

Defined only for windows inside the collected span: `defined(end)`. The span is events 2023-10-01 ..
2026-12-05 (phase D step 6), which every confirmatory model and the positive control use. `early=True`
adds the 2020-09-01 .. 2023-09-30 run (`card_decks_early_*`, `decks_early_*`), collected for the placebo
power check (PREREG 21) only.
"""
import bisect
import csv
import datetime as dt
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scrapers"))
from mtgtop8 import EARLY_START, END, FORMATS, START, card_deck_files, deck_files, top8  # noqa: E402



class Play60:
    def __init__(self, days=28, early=False):
        self.days = days
        self.start = EARLY_START if early else START
        spans = (False, True) if early else (False,)
        decks, card_decks = [], []
        for e in spans:
            d, c = deck_files(e), card_deck_files(e)
            if not d or not c:
                sys.exit(f"Play60: no MTGTop8 {'early ' if e else ''}deck files in data/derived/mtgtop8 "
                         f"(run scrapers/mtgtop8.py {'cards-early and decks-early' if e else 'cards and decks'}).")
            decks.append(d[-1])
            card_decks.append(c[-1])
        self.files = decks + card_decks
        seen, alld = set(), defaultdict(list)
        for path in decks:
            with open(path, encoding="utf-8", newline="") as fh:
                for r in csv.DictReader(fh):
                    key = (r["format"], r["e"], r["d"])
                    if r["top8"] != "1" or key in seen:
                        continue
                    seen.add(key)
                    alld[r["format"]].append(dt.date.fromisoformat(r["date"]).toordinal())
        self.n_top8 = len(seen)
        seen_c, card, self.n_added = set(), defaultdict(list), 0
        for path in card_decks:
            with open(path, encoding="utf-8", newline="") as fh:
                for r in csv.DictReader(fh):
                    key = (r["card"], r["format"], r["e"], r["d"])
                    if not top8(r["rank"]) or key in seen_c:
                        continue
                    seen_c.add(key)
                    o = dt.date.fromisoformat(r["date"]).toordinal()
                    card[(r["card"], r["format"])].append(o)
                    if (r["format"], r["e"], r["d"]) not in seen:     # a numerator deck is in the denominator
                        seen.add((r["format"], r["e"], r["d"]))
                        alld[r["format"]].append(o)
                        self.n_added += 1
        self.all = {f: sorted(v) for f, v in alld.items()}
        self.card = {k: sorted(v) for k, v in card.items()}
        self.cards = {c for c, _ in self.card}
        self._cache = {}

    def defined(self, end):
        """True if the whole trailing window lies inside the collected span."""
        return end - dt.timedelta(days=self.days - 1) >= self.start and end <= END

    def value(self, card, end):
        """Play60 for `card` over the window ending on date `end`; None outside the collected span."""
        key = (card, end)
        if key in self._cache:
            return self._cache[key]
        if not self.defined(end):
            self._cache[key] = None
            return None
        b = end.toordinal()
        a = b - self.days + 1
        total = 0.0
        for f in FORMATS:
            mine = self.card.get((card, f))
            if not mine:
                continue
            n_c = bisect.bisect_right(mine, b) - bisect.bisect_left(mine, a)
            if not n_c:
                continue
            allf = self.all.get(f, [])
            n_all = bisect.bisect_right(allf, b) - bisect.bisect_left(allf, a)
            total += n_c / n_all
        self._cache[key] = total
        return total
