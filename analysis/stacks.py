"""Phase E panel builder: the printing-week rows every model in PREREG 19 regresses.

One place for the rules all phase E models share, each cited:
  12   weekly printing price (median of >= 3 daily points), v_ct, pre-price, Play60
  13a/c panel printings (panel.panel_printings)
  13b  windows and drops (panel.windows), applied to every card in a stack, treated or donor
  13f  common support [F, C] from phase D step 2
  14   a printing enters a stack with >= 1 observed pre-window week and >= 1 observed post-window week
  16   weight w = 1 / (printings of the card entering the stack)
  19   fixed effects printing x stack and week x stack x segment (analysis/estimate.py)

Data window. A week belongs to a window only if every model input exists for it: Goldfish to the data
end 2026-12-05 (PREREG 8, already in panel.windows) and Play60, whose MTGTop8 collection starts with
events on 2023-10-01, so a week's trailing Play60 window must start on or after that day. Pre-window weeks
outside it are not in the window; the 13b drop rules then apply as written. No confirmatory stack is
affected (the earliest pre-window, the launch stack's, starts 2023-12-12). DEVIATIONS, 2026-12-13.

Prints nothing about prices.
"""
import csv
import datetime as dt
import hashlib
import json
import math
import sys
import warnings
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import panel as P  # noqa: E402
from play60 import Play60  # noqa: E402

COV = P.REPO / "prereg/coverage"
DRAW = COV / "donor_draw_all_2026-12-08.csv"
STEP2 = COV / "step2_support_2026-12-05.json"
GOLD = P.REPO / "data/derived/goldfish"


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


class Data:
    """Everything a phase E model reads, loaded once."""

    def __init__(self, gc=True, donors=True, supply_definition="primary", play60_days=28, play60_early=False,
                 say=print, extra_tags=()):
        st2 = json.loads(STEP2.read_text(encoding="utf-8"))
        self.F, self.C = st2["F_log"], st2["C_log"]
        self.donor_seg = {r["card"]: r["segment"] for r in P.read_csv(DRAW)}
        maps, series = [], []
        if gc:
            maps += P.read_csv(COV / "scryfall_map_gc_ever.csv")
            gcs = sorted((GOLD / "gc_ever").glob("series_*.csv"))
            if not gcs:
                sys.exit("No data/derived/goldfish/gc_ever/series_*.csv. Run this on the laptop copy.")
            match = [f for f in gcs if sha(f) == st2["series_sha256"]]
            if not match:
                sys.exit("No Game Changer series file matches the sha256 recorded by phase D step 2. Stopping.")
            series.append(match[0])
        if donors:
            for f in sorted(COV.glob("scryfall_map_donors_batch*.csv")):
                maps += P.read_csv(f)
            ds = sorted(GOLD.glob("donors_batch*/series_*.csv"))
            if not ds:
                sys.exit("No data/derived/goldfish/donors_batch*/series_*.csv. Run this on the laptop copy.")
            series += ds
        for tag in extra_tags:                  # item 25 extra card sets (e.g. reprint_mates); none in confirmatory runs
            mf = COV / f"scryfall_map_{tag}.csv"
            xs = sorted((GOLD / tag).glob("series_*.csv"))
            if not mf.exists() or not xs:
                sys.exit(f"Extra card set `{tag}`: need {mf.relative_to(P.REPO)} and data/derived/goldfish/{tag}/series_*.csv.")
            maps += P.read_csv(mf)
            series += xs
        self.series = series
        self.panel, self.panel_log = P.panel_printings(maps)
        self.urls = sorted(self.panel)
        self.url_id = {u: i for i, u in enumerate(self.urls)}
        self.daily = {}
        for f in series:
            for u, pts in P.load_daily(f, self.panel).items():
                self.daily[u] = (np.array([d.toordinal() for d, _ in pts], dtype=np.int64),
                                 np.array([p for _, p in pts], dtype=float))
        self.by_card = defaultdict(list)
        for u in self.urls:
            self.by_card[self.panel[u]["card"]].append(u)
        self.segment = {}
        for card, us in self.by_card.items():
            if card in self.donor_seg:
                self.segment[card] = self.donor_seg[card]
            else:
                self.segment[card] = "RL" if any(self.panel[u]["reserved"] for u in us) else "nonRL"
        self.timeline = P.load_timeline()
        # List events = every date in timeline.csv (each row is a Game Changers status change). Read from the file,
        # so a later update (e.g. 2026-12-14) is a "next list event" for 13b as soon as it is entered there.
        self.list_events = sorted({day for evs in self.timeline.values() for day, _ in evs})
        self.supply_definition = supply_definition
        self.supply = P.load_supply(supply_definition)
        self.play60 = Play60(days=play60_days, early=play60_early)
        self._wk = {}
        say(f"List events (timeline.csv): {[str(x) for x in self.list_events]}")
        say(f"Data: {len(self.panel)} panel printings of {len(self.by_card)} cards "
            f"({sum(1 for c in self.by_card if c in self.donor_seg)} donors); {len(self.daily)} with daily points; "
            f"series files {[str(f.relative_to(P.REPO)) for f in series]}; supply `{supply_definition}`; "
            f"Play60 {play60_days} days ({self.play60.n_top8:,} top-8 decks, {self.play60.n_added} added from card searches).")

    # -------------------------------------------------------------- weekly prices (PREREG 12)
    def weekly(self, url, e):
        """(base, med): the price of week k of stack e is med[base + k] if 0 <= base + k < len(med) and
        finite. Weeks are cached per weekday grid, so every stack on the same weekday shares them."""
        g = e.toordinal() % 7
        key = (url, g)
        if key not in self._wk:
            o, p = self.daily.get(url, (np.array([], np.int64), np.array([])))
            if len(o) == 0:
                self._wk[key] = (0, np.array([]))
            else:
                widx = (o - g) // 7
                w0 = int(widx[0])
                rel = widx - w0
                n = int(rel[-1]) + 1
                cnt = np.bincount(rel, minlength=n)
                start = np.concatenate([[0], np.cumsum(cnt)[:-1]])
                pos = np.arange(len(o)) - start[rel]
                pad = np.full((n, max(int(cnt.max()), 1)), np.nan)
                pad[rel, pos] = p
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore", RuntimeWarning)       # all-NaN rows: weeks with no point
                    med = np.nanmedian(pad, axis=1)
                med[cnt < 3] = np.nan                          # >= 3 daily points (12)
                self._wk[key] = (w0, med)
        w0, med = self._wk[key]
        return (e.toordinal() - g) // 7 - w0, med

    def price(self, url, e, k):
        base, med = self.weekly(url, e)
        i = base + k
        if 0 <= i < len(med) and np.isfinite(med[i]):
            return float(med[i])
        return None

    def use_urls(self, card):
        """Non-foil panel printings; foil ones only if the card has none (12)."""
        us = self.by_card.get(card, [])
        nf = [u for u in us if not self.panel[u]["foil"]]
        return nf or us

    def v(self, card, e, k):
        vals = [x for x in (self.price(u, e, k) for u in self.use_urls(card)) if x is not None]
        return float(np.median(vals)) if vals else None

    def preprice(self, card, e, pre):
        logs = [math.log(x) for x in (self.v(card, e, k) for k in pre) if x is not None and x > 0]
        return float(np.median(logs)) if logs else None

    # -------------------------------------------------------------- windows (13b) + data window
    def windows(self, card, e, exempt=(), next_list="auto", supply=None):
        """13b windows of `card` in the stack at e. `exempt`: supply intervals that are this stack's own
        treatment (19e) and so trigger nothing. `next_list`: the next list event (default: the next
        one after e). The pre-window is cut to the data window (module docstring)."""
        sup = self.supply if supply is None else supply
        if exempt:
            sup = dict(sup)
            sup[card] = [iv for iv in sup.get(card, []) if iv not in set(exempt)]
        nxt = self.next_list(e) if next_list == "auto" else next_list
        w = P.windows(card, e, self.timeline, sup, nxt)
        w["pre"] = [k for k in w["pre"] if self.play60.defined(P.week_days(e, k)[1])]
        if w["drop"] is None and len(w["pre"]) < P.MIN_PRE_WEEKS:
            w["drop"] = "pre_window_under_9_weeks"
        if w["drop"] is None and not w["post"]:
            w["drop"] = "no_full_post_week"
        return w

    def next_list(self, e):
        later = [x for x in self.list_events if x > e]
        return min(later) if later else None

    def horizon(self, e):
        """Whole weeks from e to the stack's end: the day before the next list event's lead window, or data end."""
        end = P.DATA_END
        nxt = self.next_list(e)
        if nxt:
            end = min(end, nxt - dt.timedelta(days=P.LEAD_DAYS + 1))
        n = 0
        while P.week_days(e, n)[1] <= end:
            n += 1
        return n

    def clean_donor(self, card, e, **kw):
        """13b + 13f for a donor in the stack at e: (windows, pre-price, reason or '')."""
        w = self.windows(card, e, **kw)
        if w["drop"]:
            return w, None, w["drop"]
        pp = self.preprice(card, e, w["pre"])
        if pp is None:
            return w, None, "no_pre_price"
        if not (self.F <= pp <= self.C):
            return w, pp, "outside_common_support"
        return w, pp, ""

    # -------------------------------------------------------------- rows
    def card_stack_rows(self, card, e, w, keep_post=None, min_post_share=None):
        """Rows of one card-stack: every panel printing that enters (14) x its window weeks (pre, lead,
        post; post cut to `keep_post` weeks if given). Returns a dict of numpy arrays or None if no
        printing enters. `min_post_share`: the 80%-of-weeks sensitivity (14), else None."""
        pre, lead, post = w["pre"], w["lead"], w["post"]
        post_rows = post if keep_post is None else [k for k in post if k < keep_post]
        weeks = pre + lead + post_rows
        enter = []
        for u in self.by_card.get(card, []):
            base, med = self.weekly(u, e)

            def obs(ks):
                return [k for k in ks if 0 <= base + k < len(med) and np.isfinite(med[base + k])]
            op, oq = obs(pre), obs(post)
            if not op or not oq:
                continue
            if min_post_share is not None:
                allw = pre + lead + post
                if len(obs(allw)) < min_post_share * len(allw):
                    continue
            enter.append(u)
        if not enter:
            return None
        wt = 1.0 / len(enter)                                   # item 16
        ks = np.array(weeks, dtype=np.int64)
        p60 = np.array([np.nan if (x := self.play60.value(card, P.week_days(e, int(k))[1])) is None else x
                        for k in ks])
        out = defaultdict(list)
        for u in enter:
            base, med = self.weekly(u, e)
            idx = base + ks
            okk = (idx >= 0) & (idx < len(med))
            y = np.full(len(ks), np.nan)
            y[okk] = med[idx[okk]]
            fin = np.isfinite(y) & (y > 0)
            n = int(fin.sum())
            out["k"].append(ks[fin])
            out["y"].append(np.log(y[fin]))
            out["unit"].append(np.full(n, self.url_id[u], dtype=np.int64))
            out["foil"].append(np.full(n, float(self.panel[u]["foil"])))
            out["play60"].append(p60[fin])
        rows = {k: np.concatenate(v) for k, v in out.items()}
        rows["w"] = np.full(len(rows["y"]), wt)
        rows["n_printings"] = len(enter)
        return rows


class Rows:
    """Accumulates card-stack rows into the arrays estimate.Fit reads."""

    COLS = ("stack", "card", "unit", "k", "seg", "y", "w", "treat", "play60", "foil")

    def __init__(self):
        self.parts = defaultdict(list)
        self.meta = []

    def add(self, stack, card, segment, rows, treat, **extra):
        n = len(rows["y"])
        self.parts["stack"].append(np.full(n, stack, dtype=object))
        self.parts["card"].append(np.full(n, card, dtype=object))
        self.parts["seg"].append(np.full(n, segment, dtype=object))
        self.parts["treat"].append(np.full(n, float(treat)))
        for c in ("unit", "k", "y", "w", "play60", "foil"):
            self.parts[c].append(rows[c])
        for c, v in extra.items():
            self.parts[c].append(np.full(n, v) if np.isscalar(v) or v is None else np.asarray(v))
        self.meta.append({"stack": stack, "card": card, "segment": segment, "treat": treat,
                          "n_printings": rows["n_printings"], "n_rows": n, **{k: v for k, v in extra.items()
                                                                              if np.isscalar(v)}})

    def arrays(self):
        a = {c: np.concatenate(v) for c, v in self.parts.items()}
        a["cell"] = np.char.add(np.char.add(a["k"].astype(str), "|"), a["seg"].astype(str))   # week x segment
        return a


def write_csv(path, rows, cols):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(c, "") for c in cols])


def today():
    return dt.date.today().isoformat()
