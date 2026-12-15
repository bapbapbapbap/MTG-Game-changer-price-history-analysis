"""Shared panel code for the frozen plan (prereg-v1): panel printings (13a, 13c), weekly prices (12),
supply intervals and windows (13b). Every rule here cites the PREREG item it implements; nothing here
is a choice of its own. Used by phase D (floor, draw) and phase E (models).

All dates are datetime.date. Stack weeks: week k of stack e covers [e + 7k, e + 7k + 6] (PREREG 12).
"""
import csv
import datetime as dt
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scrapers"))

TIMELINE = REPO / "data/membership/timeline.csv"
REVEAL_EVENTS = REPO / "prereg/coverage/reveal_events_2026-12-06.csv"
DATA_END = dt.date(2026, 12, 5)                       # PREREG 8 / codebook post_window
EVENTS = [dt.date(2025, 2, 11), dt.date(2025, 4, 22), dt.date(2025, 10, 21), dt.date(2026, 2, 9)]
STACK_TAG = {EVENTS[0]: "launch", EVENTS[1]: "apr25", EVENTS[2]: "oct25", EVENTS[3]: "feb26", dt.date(2026, 12, 14): "dec26"}
TREAT_CHANGES = ("add_launch", "add", "remove")       # codebook `treat`; unban_* never treated (11)
LEAD_DAYS = 63                                        # 13b lead window: weeks -9..-1
PRE_FIRST_K, PRE_LAST_K = -61, -10                    # 13b pre-window
MIN_PRE_WEEKS = 9                                     # 13b: dropped if pre-window shorter than lead window
CLAIMED = ("exact", "judge", "mb1_in_plst", "set_only", "cn_only", "duplicate_other_set",
           "exact_by_elimination", "judge_by_elimination", "set_only_by_elimination",
           "cn_only_by_elimination")                  # map_scryfall.CLAIMS: a printing is identified
EXACT_TIER = ("exact", "judge", "mb1_in_plst")        # 13a tie-break, first key


def d(s):
    return dt.date.fromisoformat(s)


def week_days(e, k):
    s = e + dt.timedelta(days=7 * k)
    return s, s + dt.timedelta(days=6)


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


# ------------------------------------------------------------------ timeline and supply
def load_timeline(path=TIMELINE):
    """{card: sorted [(date, change)]}"""
    out = defaultdict(list)
    for r in read_csv(path):
        out[r["card"]].append((d(r["date"]), r["change"]))
    for c in out:
        out[c].sort()
    return out


def load_supply(definition="primary", path=REVEAL_EVENTS, groups=None):
    """{card: sorted [(supply_start, supply_end)]} from the phase D step 5 table (13b)."""
    out = defaultdict(list)
    for r in read_csv(path):
        if r["definition"] != definition or (groups and r["group"] not in groups):
            continue
        out[r["card"]].append((d(r["supply_start"]), d(r["supply_end"])))
    for c in out:
        out[c].sort()
    return out


def touches(a, b, intervals):
    return any(s <= b and a <= t for s, t in intervals)


# ------------------------------------------------------------------ panel printings
def panel_printings(map_rows):
    """13a + 13c. Returns {goldfish printing_url: info} for the kept series, plus a log of drops."""
    groups, log = defaultdict(list), []
    for r in map_rows:
        why = None
        if r.get("gf_status") != "ok":
            why = f"goldfish_{r.get('gf_status')}"
        elif r.get("match") not in CLAIMED:
            why = f"unmapped_{r.get('match')}"
        elif r.get("set_type") == "memorabilia":
            why = "memorabilia"                                            # 13a
        elif (r.get("set_type") == "masterpiece"
              or {"serialized", "judgegift"} & set((r.get("promo_types") or "").split("|"))):
            why = "outlier_13c"                                            # 13c -> item 25
        if why:
            log.append((r["card"], r["printing_url"], why))
            continue
        groups[(r["scry_id"], r["finish"])].append(r)
    keep = {}
    for (sid, fin), rs in groups.items():
        rs.sort(key=lambda r: (r["match"] not in EXACT_TIER, -int(r.get("gf_n_days") or 0), r["printing_url"]))
        for r in rs[1:]:
            log.append((r["card"], r["printing_url"], f"duplicate_of {rs[0]['printing_url']}"))
        r = rs[0]
        keep[r["printing_url"]] = {"card": r["card"], "scry_id": sid, "finish": fin,
                                   "foil": fin in ("foil", "etched"), "released_at": d(r["released_at"]),
                                   "reserved": r.get("reserved") == "True", "set_type": r["set_type"]}
    return keep, log


def load_daily(series_path, panel):
    """{printing_url: sorted [(date, price)]}, panel series only, preorder points dropped (12)."""
    out = defaultdict(list)
    with open(series_path, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            p = panel.get(r["printing_url"])
            if p is None:
                continue
            day = d(r["date"])
            if day < p["released_at"] or day > DATA_END:
                continue
            out[r["printing_url"]].append((day, float(r["price_usd"])))
    for u in out:
        out[u].sort()
    return out


# ------------------------------------------------------------------ weekly prices
def weekly(daily, e):
    """{k: price_week} for one printing on stack e's grid: median daily price in week k, kept only
    with at least 3 daily points (12). One pass over the daily series."""
    buckets = defaultdict(list)
    for day, p in daily:
        buckets[(day - e).days // 7].append(p)
    return {k: statistics.median(v) for k, v in buckets.items() if len(v) >= 3}


def card_printings(panel):
    by = defaultdict(list)
    for u, p in panel.items():
        by[p["card"]].append(u)
    return by


class Weekly:
    """Cache of weekly printing prices per stack grid, and the weekly card price v_ct (12)."""

    def __init__(self, panel, daily):
        self.panel, self.daily, self._w = panel, daily, {}
        self.by_card = card_printings(panel)

    def printing(self, url, e):
        key = (url, e)
        if key not in self._w:
            self._w[key] = weekly(self.daily.get(url, []), e)
        return self._w[key]

    def use_urls(self, card):
        """Non-foil panel printings; foil ones only if the card has no non-foil panel printing (12)."""
        urls = self.by_card.get(card, [])
        nonfoil = [u for u in urls if not self.panel[u]["foil"]]
        return nonfoil if nonfoil else urls

    def v(self, card, e, k):
        vals = [w[k] for w in (self.printing(u, e) for u in self.use_urls(card)) if k in w]
        return statistics.median(vals) if vals else None


# ------------------------------------------------------------------ windows (13b)
def k_of_first_full_week_on_or_after(e, day):
    return math.ceil((day - e).days / 7)


def windows(card, e, timeline, supply, next_list_event):
    """13b windows for card c in stack e. Returns dict with pre/post week lists and drop reason (or None).
    `next_list_event` is the next list event date after e, or None."""
    sup = supply.get(card, [])
    lead_a = e - dt.timedelta(days=LEAD_DAYS)
    out = {"drop": None, "pre": [], "post": [], "lead": list(range(-9, 0))}
    if touches(lead_a, e, sup):
        out["drop"] = "supply_overlaps_event_or_lead"
    # pre-window start: latest of week -61, own previous status change, end of latest supply interval
    # ending before week -9
    start_k = PRE_FIRST_K
    prev = [day for day, _ in timeline.get(card, []) if day < e]
    if prev:
        start_k = max(start_k, k_of_first_full_week_on_or_after(e, max(prev)))
    ended = [t for s, t in sup if t < lead_a]
    if ended:
        start_k = max(start_k, k_of_first_full_week_on_or_after(e, max(ended) + dt.timedelta(days=1)))
    for k in range(start_k, PRE_LAST_K + 1):
        a, b = week_days(e, k)
        if not touches(a, b, sup):
            out["pre"].append(k)
    if out["drop"] is None and len(out["pre"]) < MIN_PRE_WEEKS:
        out["drop"] = "pre_window_under_9_weeks"
    # post-window end: earliest of next list event's lead window, own next change's lead window,
    # next supply interval, data end
    ends = [DATA_END]
    if next_list_event:
        ends.append(next_list_event - dt.timedelta(days=LEAD_DAYS + 1))
    nxt = [day for day, _ in timeline.get(card, []) if day > e]
    if nxt:
        ends.append(min(nxt) - dt.timedelta(days=LEAD_DAYS + 1))
    later = [s for s, t in sup if s > e]
    if later:
        ends.append(min(later) - dt.timedelta(days=1))
    end = min(ends)
    k = 0
    while week_days(e, k)[1] <= end:
        out["post"].append(k)
        k += 1
    out["post_end"] = end
    return out


def next_event(e):
    later = [x for x in EVENTS if x > e]
    return min(later) if later else None


def preprice(W, card, e, pre_weeks):
    """Median of log v_ct over the pre-window weeks with an observed v (12). (None, 0) if none."""
    logs = [math.log(v) for v in (W.v(card, e, k) for k in pre_weeks) if v is not None and v > 0]
    return (statistics.median(logs) if logs else None), len(logs)
