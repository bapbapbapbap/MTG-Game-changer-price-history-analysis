"""MTGJSON v5 set files for the pack-odds buckets of item 25 (GC x reprint interaction, design 3). No prices.

  py scrapers\\mtgjson_sets.py

Which files: every set of a treated reprint event (analysis/e25_reprint_buckets.py: a Game Changer reprinted while
listed), its parent set (SetList `parentCode`), every set whose parent is one of those, and every set named in a
saved booster's `sourceSetCodes`. Token and memorabilia sets are skipped (no booster odds for study cards).
MTGJSON set files carry card data and booster sheet weights only; this script reads neither prices nor anything else.

Polite: checks robots.txt first and stops if it disallows /api/v5/; honest User-Agent; 2 s between requests;
saved files are reused, so an interrupted run resumes.

Raw:      data/raw/mtgjson/<run>/SetList.json, set_<CODE>.json   (local, gitignored)
Manifest: data/manifests/mtgjson_<run>.sha256                     (commit)
Coverage: prereg/coverage/mtgjson_sets_<run>.md                  (commit: files, sizes, booster types)
"""
import datetime as dt
import json
import sys
import urllib.robotparser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "analysis"))
import common  # noqa: E402
from common import REPO, UA, Fetcher, write_manifest  # noqa: E402
import e25_reprint_buckets as RB  # noqa: E402

API = "https://mtgjson.com/api/v5"
common.DELAY.setdefault("mtgjson.com", 2.0)
SKIP_TYPES = ("token", "memorabilia")


def say(*a):
    print(*a, flush=True)


def main():
    base = REPO / "data/raw/mtgjson"
    runf = base / "sets.run"
    base.mkdir(parents=True, exist_ok=True)
    rid = runf.read_text().strip() if runf.exists() else dt.date.today().isoformat()
    runf.write_text(rid)
    raw = base / rid
    fx = Fetcher(raw)
    say(f"MTGJSON set files, run {rid}. Raw: {raw.relative_to(REPO)}. No prices are read.")

    st, body = fx.get("https://mtgjson.com/robots.txt", "robots.txt", "text/plain", soft=True)
    if st == 200:
        rp = urllib.robotparser.RobotFileParser()
        rp.parse(body.decode("utf-8", "replace").splitlines())
        if not rp.can_fetch(UA, f"{API}/SetList.json"):
            sys.exit("robots.txt disallows /api/v5/ for this client. Stopping; nothing fetched.")
        say("robots.txt: /api/v5/ allowed.")
    else:
        say(f"robots.txt: HTTP {st} (none served); continuing with the throttle.")

    treated, _ = RB.treated_events()
    seeds = [c.upper() for c in RB.product_set_codes(treated)]
    say(f"Treated reprint events: {len(treated)}; their sets: {seeds}")

    st, body = fx.get(f"{API}/SetList.json", "SetList.json", "application/json")
    if st != 200:
        sys.exit(f"SetList.json: HTTP {st}. Stopping.")
    setlist = {s["code"]: s for s in json.loads(body)["data"]}
    missing = [c for c in seeds if c not in setlist]
    if missing:
        sys.exit(f"Not in MTGJSON SetList: {missing}. Stopping; tell Claude.")
    want = set(seeds)
    for c in seeds:
        if setlist[c].get("parentCode"):
            want.add(setlist[c]["parentCode"])
    fam = set(want)
    want |= {k for k, s in setlist.items() if s.get("parentCode") in fam}
    want = {k for k in want if setlist[k].get("type") not in SKIP_TYPES}

    got, rows = set(), []
    while want - got:
        for code in sorted(want - got):
            st, body = fx.get(f"{API}/{code}.json", f"set_{code}.json", "application/json")
            got.add(code)
            if st != 200:
                say(f"  {code}: HTTP {st} (skipped)")
                rows.append((code, st, 0, "", 0))
                continue
            data = json.loads(body)["data"]
            bst = data.get("booster") or {}
            src = {s for b in bst.values() for s in b.get("sourceSetCodes", [])}
            new = {s for s in src if s in setlist and setlist[s].get("type") not in SKIP_TYPES} - want
            want |= new
            rows.append((code, st, len(body), ", ".join(sorted(bst)), len(data.get("cards", []))))
            say(f"  {code}: {len(body):,} B, {len(data.get('cards', [])):,} cards, booster types {sorted(bst) or 'none'}"
                + (f"; adds source sets {sorted(new)}" if new else ""))

    write_manifest(raw, REPO / f"data/manifests/mtgjson_{rid}.sha256")
    L = [f"# MTGJSON set files, run {rid}", "", "For the item 25 pack-odds buckets (DEVIATIONS 2026-12-14). Metadata only.",
         "", f"Seed sets (treated reprint events): {', '.join(seeds)}", "",
         "| Set | HTTP | Bytes | Cards | Booster types |", "|---|---|---|---|---|"]
    L += [f"| {c} | {s} | {n:,} | {k:,} | {b or '—'} |" for c, s, n, b, k in sorted(rows)]
    (REPO / f"prereg/coverage/mtgjson_sets_{rid}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    say(f"\nDone: {len(rows)} set files, {fx.n_net} network requests.")
    say(f"Commit prereg/coverage/mtgjson_sets_{rid}.md and data/manifests/mtgjson_{rid}.sha256")


if __name__ == "__main__":
    main()
