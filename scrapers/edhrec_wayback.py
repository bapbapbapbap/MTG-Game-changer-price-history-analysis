"""EDHREC via the Wayback Machine, for Amendment 1 (prereg/AMENDMENT-1.md).

Three steps, run in order:

  python scrapers/edhrec_wayback.py probe      # robots.txt + schema check on ONE out-of-study card
  python scrapers/edhrec_wayback.py format     # when archived pages stopped carrying stats (out of study)
  python scrapers/edhrec_wayback.py cdx        # list every Wayback capture of EDHREC card pages
  python scrapers/edhrec_wayback.py coverage   # join captures to the study's cards; coverage report

After the donor draw (PREREG 13g), the G rule (AMENDMENT-1 A2) is evaluated on the drawn donors:

  python scrapers/edhrec_wayback.py coverage --pull 2026-12-06 --until 20261017 --donors <drawn donors csv>

Blind rule: this script never reads an EDHREC value for an in-study card. `cdx` and `coverage` use
capture metadata only (URL, date, HTTP status, MIME type). `probe` opens page content for two cards
released after 2024-02-01 and never Game Changers, so no rule can put them in either sample (Mabel,
Heir to Cragflame, legendary; Pawpatch Formation, not legendary), and prints their values to learn
where the numbers sit in an archived page.

If Wayback answers 429 (too many requests) the script stops; rerun the same command (with the same
--pull date it prints) and it resumes from its cache.
"""
import argparse
import bisect
import csv
import datetime as dt
import json
import re
import statistics
import sys
import unicodedata
import urllib.parse
import urllib.robotparser
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REPO, Fetcher, write_manifest  # noqa: E402

CDX = "https://web.archive.org/cdx/search/cdx"
FROM, TO = "20230101", "20261205"            # PREREG item 8: data end 2026-12-05
PREFIXES = {                                  # key -> Wayback URL prefix
    "html": "edhrec.com/cards/",              # card pages (server-rendered)
    "json": "json.edhrec.com/pages/cards/",   # the JSON the card pages load
    "top": "edhrec.com/top/",                 # Top Cards lists (year / month / week tabs)
}
PROBE_CARDS = ["Mabel, Heir to Cragflame",   # out-of-study, legendary (also a commander page)
               "Pawpatch Formation"]        # out-of-study, non-legendary (BLB 2024, never listed)
FRAME = REPO / "prereg/coverage/donor_frame_2026-12-06.csv"
GC_EVER = REPO / "prereg/coverage/scryfall_cards_gc_ever.csv"
TIMELINE = REPO / "data/membership/timeline.csv"

# Stacks and post-horizons in weeks, from PREREG 11 and 13b (whole weeks, timeline at freeze).
EVENTS = [("2025-02-11", "launch", 1), ("2025-04-22", "apr25", 17),
          ("2025-10-21", "oct25", 6), ("2026-02-09", "feb26", 42)]
G_CANDIDATES = [14, 28, 56, 91]               # max capture age (days) for a covered week; AMENDMENT-1 A2


def say(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- slugs
def _slug(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"[\s-]+", "-", s).strip("-")
    return s


def slug_candidates(name):
    """EDHREC URL slugs a card name may use: front face, all faces joined, whole name."""
    faces = name.split(" // ")
    out = [_slug(faces[0]), _slug(" ".join(faces)), _slug(name)]
    return list(dict.fromkeys(x for x in out if x))


def parse_urlkey(urlkey):
    """'com,edhrec)/cards/sol-ring?x=1' -> ('sol-ring', '') ; '/cards/x/mono-white' -> ('x', 'mono-white')."""
    path = urlkey.split(")", 1)[1] if ")" in urlkey else urlkey
    path = path.split("?", 1)[0]
    if "/cards/" not in path:
        return None, None
    rest = path.split("/cards/", 1)[1].strip("/")
    if rest.endswith(".json"):
        rest = rest[:-5]
    parts = rest.split("/")
    return parts[0], "/".join(parts[1:])


# ---------------------------------------------------------------- probe
def find_stats(obj, path="", out=None, depth=0):
    """Paths whose key looks like a deck statistic. Used on the out-of-study card only."""
    out = [] if out is None else out
    keys = re.compile(r"^(num_decks|potential_decks|inclusion|deck_count|decks|label)$", re.I)
    if depth > 12 or len(out) > 60:
        return out
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = f"{path}.{k}" if path else k
            if keys.match(str(k)) and not isinstance(v, (dict, list)):
                out.append((p, v))
            find_stats(v, p, out, depth + 1)
    elif isinstance(obj, list):
        for i, v in enumerate(obj[:3]):
            find_stats(v, f"{path}[{i}]", out, depth + 1)
    return out


def own_stats(obj, path="", out=None, depth=0):
    """Dicts holding both num_decks and potential_decks, outside recommendation lists."""
    out = [] if out is None else out
    if depth > 14:
        return out
    if isinstance(obj, dict):
        if "num_decks" in obj and "potential_decks" in obj and not re.search(r"cardlists|cardviews", path):
            out.append((path or "(root)", {k: obj.get(k) for k in ("name", "num_decks", "potential_decks",
                                                                    "inclusion", "label") if k in obj}))
        for k, v in obj.items():
            own_stats(v, f"{path}.{k}" if path else k, out, depth + 1)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            own_stats(v, f"{path}[{i}]", out, depth + 1)
    return out


def describe_body(body, label, name="Mabel, Heir to Cragflame"):
    text = body.decode("utf-8", "replace")
    say(f"  {label}: {len(body):,} bytes")
    data = None
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', text, re.S)
    if m:
        say("    contains __NEXT_DATA__ (server-rendered data): yes")
        try:
            data = json.loads(m.group(1))
        except json.JSONDecodeError:
            say("    __NEXT_DATA__ did not parse as JSON")
    elif text.lstrip().startswith("{"):
        try:
            data = json.loads(text)
            say("    body is JSON")
        except json.JSONDecodeError:
            say("    body looks like JSON but did not parse")
    else:
        say("    contains __NEXT_DATA__: no")
    vis = re.findall(r"([\d.]+%)\s*(?:<[^>]+>\s*)*inclusion", text)
    say(f"    'NN% inclusion' text in HTML: {'yes, e.g. ' + vis[0] if vis else 'no'}")
    rsc = "self.__next_f.push" in text
    say(f"    contains streamed React payload (self.__next_f.push): {'yes' if rsc else 'no'}")
    flat = text.replace('\\"', '"')
    occ = [m.start() for m in re.finditer(r'"potential_decks":', flat)]
    say(f"    'potential_decks' occurrences in raw text: {len(occ)}")
    pat = re.escape(name.split(",")[0].split(" // ")[0])
    for m in re.finditer(r'"(?:name|sanitized)":"' + pat + r'[^"]*"', flat, re.I):
        win = flat[m.start():m.start() + 600]
        nd = re.search(r'"num_decks":(\d+)', win)
        pdk = re.search(r'"potential_decks":(\d+)', win)
        if nd and pdk:
            say(f"    probe card's own stats in raw text: num_decks={nd.group(1)} potential_decks={pdk.group(1)}")
            say(f"      context: {win[:300]}")
            break
    else:
        say("    probe card's own stats in raw text: not found next to its name")
    if data is not None:
        mine = own_stats(data)
        say(f"    own-stat dicts (not recommendation lists): {len(mine)}")
        for p_, d_ in mine[:6]:
            say(f"      {p_}: {d_}")
        hits = find_stats(data)
        say(f"    deck-statistic keys anywhere: {len(hits)} (first 5)")
        for p, v in hits[:5]:
            say(f"      {p} = {str(v)[:60]}")
    return data


def robots_ok(fetcher, host, path, outname):
    refused = fetcher.raw / f"probe/{outname}.refused"
    if refused.exists():
        say(f"\nrobots.txt for {host}: refused earlier ({refused.read_text().strip()}); not asking again")
        return False
    status, body = fetcher.get(f"https://{host}/robots.txt", f"probe/{outname}", soft=True)
    if status in (403, 429, 503):
        refused.parent.mkdir(parents=True, exist_ok=True)
        refused.write_text(f"HTTP {status} on {dt.date.today().isoformat()}")
    say(f"\nrobots.txt for {host}: HTTP {status}")
    if status in (403, 429, 503):
        say(f"  -> {host} refuses this client (HTTP {status}); treated as disallowed, not retried")
        return False
    if status != 200:
        say("  (no robots.txt served; treating as allowed)")
        return True
    txt = body.decode("utf-8", "replace")
    for line in txt.splitlines():
        say("  | " + line)
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(txt.splitlines())
    ua = "GC-price-study"
    ok = rp.can_fetch(ua, f"https://{host}{path}")
    say(f"  -> {path} allowed for our crawler: {ok}")
    delay = rp.crawl_delay(ua)
    if delay:
        say(f"  -> crawl-delay: {delay}")
    return ok


def cmd_probe(args):
    raw = REPO / f"data/raw/wayback/{args.pull}"
    f = Fetcher(raw, log=say)
    edh_ok = robots_ok(f, "edhrec.com", "/cards/", "robots_edhrec.txt")
    json_ok = robots_ok(f, "json.edhrec.com", "/pages/cards/", "robots_json_edhrec.txt")
    robots_ok(f, "web.archive.org", "/cdx/search/cdx", "robots_wayback.txt")
    for card in PROBE_CARDS:
        probe_card(f, card, edh_ok, json_ok)
    write_manifest(raw, REPO / f"data/manifests/wayback_{args.pull}.sha256")
    say(f"\nDone. Raw files in {raw.relative_to(REPO)}; manifest data/manifests/wayback_{args.pull}.sha256")
    say("Paste this output to Claude.")


def probe_card(f, name, edh_ok, json_ok):
    slug = slug_candidates(name)[0]
    say(f"\n================ Probe card (out of study): {name}  slug: {slug}")

    for key, url in [("html", f"edhrec.com/cards/{slug}"), ("json", f"json.edhrec.com/pages/cards/{slug}.json")]:
        q = f"{CDX}?url={url}&from={FROM}&to={TO}&fl=timestamp,original,statuscode,mimetype"
        status, body = f.get(q, f"probe/cdx_{key}_{slug}.txt")
        rows = [ln.split() for ln in body.decode().splitlines() if ln.strip()] if status == 200 else []
        say(f"\nWayback captures of {url} ({FROM}-{TO}): HTTP {status}, {len(rows)} captures")
        if not rows:
            continue
        say(f"  statuses: {dict(Counter(r[2] for r in rows))}  types: {dict(Counter(r[3] for r in rows))}")
        say(f"  first {rows[0][0]}  last {rows[-1][0]}")
        ok = [r for r in rows if r[2] == "200"]
        for pos, r in [("first", ok[0]), ("middle", ok[len(ok) // 2]), ("last", ok[-1])] if ok else []:
            ts, orig = r[0], r[1]
            s2, b2 = f.get(f"https://web.archive.org/web/{ts}id_/{orig}", f"probe/capture_{key}_{ts}.bin",
                           soft=True)
            say(f"  {pos} 200 capture {ts}: HTTP {s2}")
            if s2 == 200:
                describe_body(b2, f"archived {key} page ({pos})", name)

    say("\nLive EDHREC (out-of-study card only):")
    if json_ok:
        s3, b3 = f.get(f"https://json.edhrec.com/pages/cards/{slug}.json", f"probe/live_json_{slug}.json")
        say(f"  json.edhrec.com/pages/cards/{slug}.json: HTTP {s3}")
        if s3 == 200:
            describe_body(b3, "live json", name)
    if edh_ok:
        s4, b4 = f.get(f"https://edhrec.com/cards/{slug}", f"probe/live_html_{slug}.html", soft=True)
        say(f"  edhrec.com/cards/{slug}: HTTP {s4}")
        if s4 == 200:
            describe_body(b4, "live html", name)



# ---------------------------------------------------------------- format
FORMAT_CARDS = ["Mabel, Heir to Cragflame", "Pawpatch Formation", "Three Tree City",
                "Season of the Burrow", "Fear of Missing Out", "Ygra, Eater of All"]


def out_of_study(names):
    """Names that no rule can put in either sample: never a Game Changer and not in the donor frame."""
    with open(GC_EVER, encoding="utf-8") as fh:
        gc = {r["card"] for r in csv.DictReader(fh)}
    with open(FRAME, encoding="utf-8") as fh:
        fr = {r["card"] for r in csv.DictReader(fh)}
    return [n for n in names if n not in gc and n not in fr]


def page_has_stats(body, name):
    text = body.decode("utf-8", "replace")
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', text, re.S)
    if m:
        try:
            card = json.loads(m.group(1))["props"]["pageProps"]["data"]["container"]["json_dict"]["card"]
            return "num_decks" in card and "potential_decks" in card, "next_data"
        except (KeyError, TypeError, json.JSONDecodeError):
            return False, "next_data_without_card_stats"
    if "self.__next_f.push" in text:
        flat = text.replace('\\"', '"')
        return '"potential_decks":' in flat, "streamed"
    return False, "other"


def cmd_format(args):
    """For out-of-study cards, open each HTTP-200 capture from 2026-03-01 on and record whether it
    carries the card's own stats. Prints dates and yes/no only."""
    raw = REPO / f"data/raw/wayback/{args.pull}"
    f = Fetcher(raw, log=say)
    cards = out_of_study(FORMAT_CARDS)
    dropped = sorted(set(FORMAT_CARDS) - set(cards))
    if dropped:
        say(f"Dropped as possibly in study: {dropped}")
    results = []
    for name in cards:
        slug = slug_candidates(name)[0]
        q = f"{CDX}?url=edhrec.com/cards/{slug}&from=20260301&to=20261206&fl=timestamp,original,statuscode"
        st, body = f.get(q, f"format/cdx_{slug}.txt", soft=True)
        rows = [ln.split() for ln in body.decode().splitlines() if ln.strip()] if st == 200 else []
        rows = [r for r in rows if len(r) >= 3 and r[2] == "200"]
        say(f"{name}: {len(rows)} captures since 2026-03-01")
        for ts, orig, _ in rows:
            s2, b2 = f.get(f"https://web.archive.org/web/{ts}id_/{orig}", f"format/{slug}_{ts}.bin", soft=True)
            if s2 != 200:
                say(f"  {ts[:8]}  HTTP {s2}")
                continue
            ok, kind = page_has_stats(b2, name)
            results.append((ts[:8], ok, kind, name))
            say(f"  {ts[:8]}  stats {'yes' if ok else 'NO '}  ({kind})")
    yes = sorted(d for d, ok, _, _ in results if ok)
    no = sorted(d for d, ok, _, _ in results if not ok)
    last_yes = yes[-1] if yes else None
    first_no_after = next((d for d in no if last_yes is None or d > last_yes), None)
    say(f"\nLast capture with stats: {last_yes}   first capture without stats after it: {first_no_after}")
    if last_yes and first_no_after:
        say(f"Switch window: {last_yes} – {first_no_after}. Cutoff rule (AMENDMENT-1 A2): captures after "
            f"{last_yes} are not counted.  Next:  coverage --pull {args.pull} --until {last_yes}")
    elif last_yes and not no:
        say("Every capture checked carries stats; no cutoff needed (coverage without --until).")
    write_manifest(raw, REPO / f"data/manifests/wayback_{args.pull}.sha256")


# ---------------------------------------------------------------- cdx
def get_patient(f, url, relname, waits=(60, 120, 240, 480, 900)):
    """Fetch; on 429/503 wait and retry (Wayback overloads often). Stops after the last wait."""
    import time
    for i, w in enumerate((0,) + tuple(waits)):
        if w:
            say(f"    Wayback busy; waiting {w} s before retry {i}/{len(waits)}")
            time.sleep(w)
        st, body = f.get(url, relname, soft=True)
        if st not in (429, 503):
            return st, body
    say("    Wayback still busy after the last wait.")
    raise SystemExit(2)


def cmd_cdx(args):
    """Page through the Wayback index for each prefix. Tries the paged API (page count without a
    field list, which garbles it); falls back to resume-key paging if no page count comes back."""
    raw = REPO / f"data/raw/wayback/{args.pull}"
    f = Fetcher(raw, log=say)
    fl = "urlkey,timestamp,statuscode,mimetype"
    try:
        for key, prefix in PREFIXES.items():
            base = f"{CDX}?url={prefix}&matchType=prefix&from={FROM}&to={TO}"
            status, body = get_patient(f, base + "&showNumPages=true", f"cdx/{key}/numpages_v2.txt")
            txt = body.decode("utf-8", "replace").strip() if status == 200 else ""
            if txt.isdigit():
                n = int(txt)
                done = sum(1 for i in range(n) if (raw / f"cdx/{key}/page_{i:05d}.txt").exists())
                say(f"{key} ({prefix}): {n} index pages, {done} cached; about {(n - done) * 5 / 60:.0f} min left")
                lines = 0
                for i in range(n):
                    s_, b = get_patient(f, base + f"&fl={fl}&page={i}", f"cdx/{key}/page_{i:05d}.txt")
                    if s_ != 200:
                        say(f"  page {i}: HTTP {s_}; rerun later to fill it")
                        continue
                    lines += b.count(b"\n")
                    if i % 25 == 0 or i == n - 1:
                        say(f"  page {i + 1}/{n}  captures so far {lines:,}")
                continue
            say(f"{key} ({prefix}): no page count (HTTP {status}, {txt[:30]!r}); using resume-key paging")
            resume, i, lines = None, 0, 0
            while True:
                url = base + f"&fl={fl}&limit=25000&showResumeKey=true"
                if resume:
                    url += "&resumeKey=" + urllib.parse.quote(resume, safe="")
                s_, b = get_patient(f, url, f"cdx/{key}/rk_{i:05d}.txt")
                if s_ != 200:
                    say(f"  chunk {i}: HTTP {s_}; rerun later to resume")
                    break
                rows = b.decode("utf-8", "replace").split("\n")
                # the resume key, if any, is the last non-empty line after a blank line
                while rows and rows[-1] == "":
                    rows.pop()
                resume = None
                if len(rows) >= 2 and rows[-2] == "" and len(rows[-1].split()) == 1:
                    resume = rows[-1]
                    rows = rows[:-2]
                lines += len(rows)
                say(f"  chunk {i + 1}: {len(rows):,} captures (total {lines:,})" + ("" if resume else "  — end"))
                if not resume:
                    break
                i += 1
    except SystemExit:
        say(f"\nStopped politely. Resume with:  python scrapers/edhrec_wayback.py cdx --pull {args.pull}")
        raise
    write_manifest(raw, REPO / f"data/manifests/wayback_{args.pull}.sha256")
    say(f"\nDone. Manifest data/manifests/wayback_{args.pull}.sha256. Next: format, then coverage --until <date>")


# ---------------------------------------------------------------- coverage
def read_captures(raw, until=None):
    """{key: {slug: sorted [date]}} for main card pages with HTTP 200; plus status/type tallies."""
    caps = {k: defaultdict(list) for k in PREFIXES}
    tallies = {k: {"status": Counter(), "mime": Counter(), "subpages": 0, "rows": 0} for k in PREFIXES}
    top_paths = defaultdict(Counter)
    for key in PREFIXES:
        for p in sorted(list((raw / f"cdx/{key}").glob("page_*.txt")) + list((raw / f"cdx/{key}").glob("rk_*.txt"))):
            for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
                parts = ln.split()
                if len(parts) < 3:
                    continue
                urlkey, ts, st = parts[0], parts[1], parts[2]
                mime = parts[3] if len(parts) > 3 else "-"
                t = tallies[key]
                t["rows"] += 1
                t["status"][st] += 1
                t["mime"][mime] += 1
                if st != "200" or len(ts) < 8 or (until and ts[:8] > until):
                    continue
                d = dt.date(int(ts[:4]), int(ts[4:6]), int(ts[6:8]))
                if key == "top":
                    path = urlkey.split(")", 1)[-1].split("?")[0]
                    top_paths[path][f"{d.year}Q{(d.month - 1) // 3 + 1}"] += 1
                    continue
                slug, sub = parse_urlkey(urlkey)
                if slug is None:
                    continue
                if sub:
                    t["subpages"] += 1
                    continue
                caps[key][slug].append(d)
    for key in caps:
        for s in caps[key]:
            caps[key][s].sort()
    return caps, tallies, top_paths


def quarter_list():
    out = []
    for y in range(2023, 2027):
        for q in range(1, 5):
            out.append(f"{y}Q{q}")
    return out


def week_coverage(dates, start, end, g):
    """Share of 7-day weeks in [start, end] whose last day has a capture at most g days old."""
    weeks, covered = 0, 0
    wk_end = start + dt.timedelta(days=6)
    while wk_end <= end:
        weeks += 1
        i = bisect.bisect_right(dates, wk_end)
        if i and (wk_end - dates[i - 1]).days <= g:
            covered += 1
        wk_end += dt.timedelta(days=7)
    return weeks, covered


def cmd_coverage(args):
    raw = REPO / f"data/raw/wayback/{args.pull}"
    if not (raw / "cdx").exists():
        sys.exit(f"No CDX pages under {raw}. Run: python scrapers/edhrec_wayback.py cdx --pull {args.pull}")
    for key in PREFIXES:
        npf = raw / f"cdx/{key}/numpages_v2.txt"
        txt = npf.read_text().strip() if npf.exists() else ""
        if txt.isdigit():
            gone = [i for i in range(int(txt)) if not (raw / f"cdx/{key}/page_{i:05d}.txt").exists()]
            if gone:
                sys.exit(f"{key}: index pages missing {gone}. Run `cdx --pull {args.pull}` again first; "
                         "coverage needs every page (each page is an alphabetical slice of cards).")
    caps, tallies, top_paths = read_captures(raw, args.until)

    # Comparison group: the whole donor frame, or (AMENDMENT-1 A2) only the drawn donors.
    donors = None
    if args.donors:
        dpath = Path(args.donors)
        if not dpath.is_absolute():
            dpath = REPO / dpath
        with open(dpath, encoding="utf-8") as fh:
            rd = csv.DictReader(fh)
            if "card" not in (rd.fieldnames or []):
                sys.exit(f"{dpath.name}: needs a 'card' column (got {rd.fieldnames}).")
            donors = {r["card"] for r in rd if r["card"].strip()}
        if not donors:
            sys.exit(f"{dpath.name}: no donor names.")
    other = "donors" if donors is not None else "frame"

    cards = []  # (name, group)
    with open(GC_EVER, encoding="utf-8") as fh:
        cards += [(r["card"], "gc_ever") for r in csv.DictReader(fh)]
    with open(FRAME, encoding="utf-8") as fh:
        frame_rows = list(csv.DictReader(fh))
    if donors is not None:
        not_in_frame = sorted(donors - {r["card"] for r in frame_rows})
        if not_in_frame:
            sys.exit(f"{len(not_in_frame)} donor name(s) not in the frame {FRAME.name}: {not_in_frame[:10]}. "
                     "Every drawn donor comes from the frame; check the file.")
        frame_rows = [r for r in frame_rows if r["card"] in donors]
    cards += [(r["card"], f"{other}_{r['segment']}") for r in frame_rows]

    treated = defaultdict(set)  # card -> event dates where it is treated (PREREG 11; unban_to_gc excluded)
    with open(TIMELINE, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["change"] in ("add_launch", "add", "remove"):
                treated[r["card"]].add(r["date"])

    quarters = quarter_list()
    out_rows = []
    unmatched = defaultdict(list)
    ev_stats = defaultdict(lambda: defaultdict(list))   # (group, event) -> metric -> values
    g_ok = defaultdict(lambda: Counter())               # (group, event) -> G -> n card-events covered
    g_n = Counter()
    for name, group in cards:
        cands = slug_candidates(name)
        match = next((s for s in cands if s in caps["html"] or s in caps["json"]), None)
        if match is None:
            unmatched[group].append(name)
        dates = sorted(set(caps["html"].get(match, [])) | set(caps["json"].get(match, []))) if match else []
        row = {"card": name, "group": group, "slug": match or "",
               "n200_html": len(caps["html"].get(match, [])) if match else 0,
               "n200_json": len(caps["json"].get(match, [])) if match else 0,
               "capture_days": len(dates),
               "first": dates[0].isoformat() if dates else "", "last": dates[-1].isoformat() if dates else ""}
        qc = Counter(f"{d.year}Q{(d.month - 1) // 3 + 1}" for d in dates)
        for q in quarters:
            row[q] = qc.get(q, 0)
        for ev, tag, h in EVENTS:
            e = dt.date.fromisoformat(ev)
            pre_s, pre_e = e - dt.timedelta(days=427), e - dt.timedelta(days=64)
            lead_s = e - dt.timedelta(days=63)
            post_e = e + dt.timedelta(days=7 * h - 1)
            n_pre = sum(pre_s <= d <= pre_e for d in dates)
            n_lead = sum(lead_s <= d < e for d in dates)
            n_post = sum(e <= d <= post_e for d in dates)
            i = bisect.bisect_left(dates, e)
            before = (e - dates[i - 1]).days if i else ""
            after = (dates[i] - e).days if i < len(dates) else ""
            row.update({f"{tag}_pre_n": n_pre, f"{tag}_lead_n": n_lead, f"{tag}_post_n": n_post,
                        f"{tag}_days_before": before, f"{tag}_days_after": after})
            if group == "gc_ever" and ev not in treated.get(name, set()):
                continue  # Game Changers count only at their own treated events
            gk = (group if group == "gc_ever" else other, tag)
            s = ev_stats[gk]
            s["pre"].append(n_pre > 0)
            s["post"].append(n_post > 0)
            if before != "":
                s["before"].append(before)
            if after != "":
                s["after"].append(after)
            g_n[gk] += 1
            for g in G_CANDIDATES:
                _, cpre = week_coverage(dates, pre_s, pre_e, g)
                _, cpost = week_coverage(dates, e, post_e, g)
                if cpre > 0 and cpost > 0:
                    g_ok[gk][g] += 1
        out_rows.append(row)

    cov = REPO / "prereg/coverage"
    suffix = "_donors" if donors is not None else ""
    out_csv = cov / f"edhrec_wayback_coverage_{args.pull}{suffix}.csv"
    with open(out_csv, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(out_rows)

    # ---- G rule (AMENDMENT-1 A2): smallest G with >= 70% of treated card-events AND of drawn-donor
    # (or, without --donors, frame) card-events in the primary stacks (apr25, oct25, feb26) covered in
    # both pre and post windows.
    primary = ["apr25", "oct25", "feb26"]

    def share(gk, g):
        return g_ok[gk][g] / g_n[gk] if g_n[gk] else 0.0

    chosen = None
    for g in G_CANDIDATES:
        ok_gc = sum(g_ok[("gc_ever", t)][g] for t in primary) / max(1, sum(g_n[("gc_ever", t)] for t in primary))
        ok_fr = sum(g_ok[(other, t)][g] for t in primary) / max(1, sum(g_n[(other, t)] for t in primary))
        if ok_gc >= 0.70 and ok_fr >= 0.70:
            chosen = g
            break

    groups = ["gc_ever", f"{other}_RL", f"{other}_nonRL"]
    by_group = defaultdict(list)
    for r in out_rows:
        by_group[r["group"]].append(r)

    L = [f"# EDHREC on the Wayback Machine — coverage, pull {args.pull}", "",
         "Capture metadata only (URL, date, HTTP status, MIME type). No EDHREC value for any in-study card",
         "was read. Captures between " + FROM + " and " + TO + " (PREREG item 8 data end). Script:",
         "`scrapers/edhrec_wayback.py coverage`. Per-card table: `" + out_csv.name + "`.",
         (f"Captures after {args.until} are not counted (format cutoff, AMENDMENT-1 A2)." if args.until
          else "No format cutoff applied."),
         (f"Comparison group: the {len(donors):,} drawn donors in `{Path(args.donors).name}` (AMENDMENT-1 A2)."
          if donors is not None else "Comparison group: the whole donor frame."), "",
         "Capture counts follow how often people and crawlers visit a page, which tracks popularity. Do not",
         "sort or select cards by them; they are reported to fix the measurement rule (AMENDMENT-1 A2).", "",
         "## Index rows by prefix", "", "| Prefix | Rows | HTTP status | Top MIME types | Filtered-view subpages (200) |",
         "|---|---|---|---|---|"]
    for k, p in PREFIXES.items():
        t = tallies[k]
        L.append(f"| `{p}` | {t['rows']:,} | {dict(t['status'].most_common(5))} | "
                 f"{dict(t['mime'].most_common(3))} | {t['subpages']:,} |")
    L += ["", "## Cards", "", "| Group | Cards | Slug matched | ≥1 capture 2023–2026 | Median capture-days |",
          "|---|---|---|---|---|"]
    for g in groups:
        rs = by_group[g]
        n = len(rs)
        m = sum(1 for r in rs if r["slug"])
        a = sum(1 for r in rs if r["capture_days"] > 0)
        med = statistics.median([r["capture_days"] for r in rs]) if rs else 0
        L.append(f"| {g} | {n:,} | {m:,} ({m / max(1, n):.0%}) | {a:,} ({a / max(1, n):.0%}) | {med} |")
    L += ["", "## Share of cards with ≥1 capture, by quarter", "",
          "| Group | " + " | ".join(quarters) + " |", "|---|" + "---|" * len(quarters)]
    for g in groups:
        rs = by_group[g]
        cells = [f"{sum(1 for r in rs if r[q] > 0) / max(1, len(rs)):.0%}" for q in quarters]
        L.append(f"| {g} | " + " | ".join(cells) + " |")
    L += ["", f"## Around each event (Game Changers at their own treated events; {other} at every event)", "",
          "Nominal windows from PREREG 13b, before card-specific supply cuts: pre = days −427…−64,",
          "post = the stack horizon. 'Days before/after' = gap from the event day to the nearest capture.", "",
          "| Event | Group | Card-events | Pre capture | Post capture | Median days before | Median days after |",
          "|---|---|---|---|---|---|---|"]
    for ev, tag, h in EVENTS:
        for gk in [("gc_ever", tag), (other, tag)]:
            s = ev_stats[gk]
            n = g_n[gk]
            if not n:
                continue
            L.append(f"| {ev} ({h} wk) | {gk[0]} | {n:,} | {sum(s['pre']) / n:.0%} | {sum(s['post']) / n:.0%} | "
                     f"{statistics.median(s['before']) if s['before'] else '–'} | "
                     f"{statistics.median(s['after']) if s['after'] else '–'} |")
    L += ["", "## Measurement rule G (AMENDMENT-1 A2)", "",
          "A week is covered if its last day has an HTTP-200 capture at most G days old. Cell = share of",
          "card-events with at least one covered week in the pre-window and one in the post-window.", "",
          "| Event | Group | " + " | ".join(f"G={g}" for g in G_CANDIDATES) + " |",
          "|---|---|" + "---|" * len(G_CANDIDATES)]
    for ev, tag, h in EVENTS:
        for gk in [("gc_ever", tag), (other, tag)]:
            if g_n[gk]:
                L.append(f"| {tag} | {gk[0]} | " + " | ".join(f"{share(gk, g):.0%}" for g in G_CANDIDATES) + " |")
    L += ["", f"**Rule result:** G = {chosen if chosen else 'none (no candidate reaches 70% for both groups)'}"
          f" — the smallest candidate at which at least 70% of treated Game Changer card-events and of {other}",
          "card-events in the primary stacks (April 2025, October 2025, February 2026) are covered.", ""]
    L += ["## Top Cards list pages (`edhrec.com/top/`), HTTP-200 captures by quarter", ""]
    if top_paths:
        L += ["| Path | " + " | ".join(quarters) + " |", "|---|" + "---|" * len(quarters)]
        for path, qc in sorted(top_paths.items(), key=lambda kv: -sum(kv[1].values()))[:20]:
            L.append(f"| `{path}` | " + " | ".join(str(qc.get(q, 0)) for q in quarters) + " |")
    else:
        L.append("None found.")
    L += ["", "## Unmatched names (no slug candidate found in the index)", ""]
    for g in groups:
        names = unmatched.get(g, [])
        L.append(f"- {g}: {len(names):,}" + (": " + "; ".join(names[:40]) + (" …" if len(names) > 40 else "")
                                             if names else ""))
    out_md = cov / f"edhrec_wayback_summary_{args.pull}{suffix}.md"
    out_md.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")

    say(f"Wrote {out_csv.relative_to(REPO)} ({len(out_rows):,} cards)")
    say(f"Wrote {out_md.relative_to(REPO)}")
    say(f"G rule result: {chosen}")
    for g in groups:
        say(f"  {g}: unmatched names {len(unmatched.get(g, []))}")
    say("Commit both files and push.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["probe", "format", "cdx", "coverage"])
    ap.add_argument("--pull", default=dt.date.today().isoformat(),
                    help="pull date folder under data/raw/wayback/ (reuse it to resume)")
    ap.add_argument("--until", default=None, help="coverage: ignore captures after this YYYYMMDD")
    ap.add_argument("--donors", default=None,
                    help="coverage: CSV of drawn donors (needs a 'card' column); the G rule then uses them "
                         "instead of the whole frame (AMENDMENT-1 A2). Outputs get a _donors suffix.")
    args = ap.parse_args()
    {"probe": cmd_probe, "format": cmd_format, "cdx": cmd_cdx, "coverage": cmd_coverage}[args.step](args)


if __name__ == "__main__":
    main()
