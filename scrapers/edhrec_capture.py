"""Live EDHREC captures around the 2026-12-14 Commander update (AMENDMENT-1 A6).

  python scrapers/edhrec_capture.py               # capture the A6 card list now
  python scrapers/edhrec_capture.py --add "Card A" "Card B"   # also capture cards changed on Dec 14

Card list: the 66 ever-listed Game Changers, the A6 reference sample (drawn once, by rule, from the
donor frame and written to prereg/coverage/edhrec_reference_sample.csv), and any --add names, which
are appended to prereg/coverage/edhrec_capture_added.csv so later captures keep them.

Each card's EDHREC page (edhrec.com/cards/<slug>, server-rendered HTML) is saved under data/raw/edhrec/<YYYY-MM-DD>/ (gitignored) and hashed into
data/manifests/edhrec_<YYYY-MM-DD>.sha256. Nothing is parsed and no value is printed: only HTTP status
and byte counts. robots.txt is checked first; a disallowed path is skipped.
"""
import argparse
import csv
import datetime as dt
import hashlib
import random
import sys
import urllib.robotparser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REPO, Fetcher, write_manifest  # noqa: E402
from edhrec_wayback import FRAME, GC_EVER, slug_candidates  # noqa: E402

REF = REPO / "prereg/coverage/edhrec_reference_sample.csv"
ADDED = REPO / "prereg/coverage/edhrec_capture_added.csv"
REF_N = 200
REF_SALT = b"AMENDMENT-1 A6 EDHREC reference sample|"


def say(*a):
    print(*a, flush=True)


def reference_sample():
    """Drawn once. Seed = SHA-256(salt + SHA-256 of the frame file); 200 frame cards in oracle_id order."""
    if REF.exists():
        with open(REF, encoding="utf-8") as fh:
            return [r["card"] for r in csv.DictReader(fh)]
    frame_sha = hashlib.sha256(FRAME.read_bytes()).hexdigest()
    seed = hashlib.sha256(REF_SALT + frame_sha.encode()).hexdigest()
    with open(FRAME, encoding="utf-8") as fh:
        rows = sorted(csv.DictReader(fh), key=lambda r: r["oracle_id"])
    pick = random.Random(int(seed, 16)).sample(rows, REF_N)
    pick.sort(key=lambda r: r["card"])
    with open(REF, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["oracle_id", "card", "segment"])
        for r in pick:
            w.writerow([r["oracle_id"], r["card"], r["segment"]])
    say(f"Drew the reference sample: {REF_N} cards, frame SHA-256 {frame_sha[:12]}…, seed {seed[:12]}… "
        f"-> {REF.relative_to(REPO)} (commit it; it is never redrawn)")
    return [r["card"] for r in pick]


def added_cards(new):
    have = []
    if ADDED.exists():
        with open(ADDED, encoding="utf-8") as fh:
            have = [r["card"] for r in csv.DictReader(fh)]
    fresh = [n for n in new if n not in have]
    if fresh:
        write_header = not ADDED.exists()
        with open(ADDED, "a", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            if write_header:
                w.writerow(["card", "added_on"])
            for n in fresh:
                w.writerow([n, dt.date.today().isoformat()])
        say(f"Added to the capture list: {', '.join(fresh)}")
    return have + fresh


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--add", nargs="*", default=[], help="card names changed by the Dec 14 update")
    ap.add_argument("--date", default=dt.date.today().isoformat(), help="capture folder (reuse to resume)")
    args = ap.parse_args()

    with open(GC_EVER, encoding="utf-8") as fh:
        gc = [r["card"] for r in csv.DictReader(fh)]
    cards = list(dict.fromkeys(gc + reference_sample() + added_cards(args.add)))
    say(f"Capture list: {len(gc)} ever-listed Game Changers + reference sample + added = {len(cards)} cards")

    raw = REPO / f"data/raw/edhrec/{args.date}"
    f = Fetcher(raw, log=say)
    st, body = f.get("https://edhrec.com/robots.txt", "robots_edhrec.txt")
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(body.decode("utf-8", "replace").splitlines() if st == 200 else [])

    ok, missing = 0, []
    try:
        for i, name in enumerate(cards, 1):
            got = False
            for slug in slug_candidates(name):
                url = f"https://edhrec.com/cards/{slug}"
                if st == 200 and not rp.can_fetch("GC-price-study", url):
                    say(f"  robots.txt disallows {url}; stopping")
                    raise SystemExit(3)
                s, b = f.get(url, f"cards/{slug}.html", accept="text/html")
                if s == 200:
                    got = True
                    say(f"  [{i}/{len(cards)}] {name}: HTTP 200, {len(b):,} bytes")
                    break
            if got:
                ok += 1
            else:
                missing.append(name)
                say(f"  [{i}/{len(cards)}] {name}: not found under {slug_candidates(name)}")
    except SystemExit:
        say(f"\nStopped. Resume with:  python scrapers/edhrec_capture.py --date {args.date}")
        raise
    write_manifest(raw, REPO / f"data/manifests/edhrec_{args.date}.sha256")
    say(f"\nDone: {ok}/{len(cards)} captured, {len(missing)} not found. "
        f"Manifest data/manifests/edhrec_{args.date}.sha256 — commit it with any new prereg/coverage/edhrec_*.csv.")
    if missing:
        say("Not found (slug to fix): " + "; ".join(missing))


if __name__ == "__main__":
    main()
