"""Pull Commander Spellbook's bulk combo file and keep every two-card combo.

Run on the laptop from the repo root (Claude's cloud workspace can't reach Commander Spellbook):
    python study2/brackets_2026-12-26/spellbook_pairs.py

Raw file  -> data/raw/commanderspellbook/<date>/variants.json(.gz)   (gitignored, never edited)
Manifest  -> data/manifests/commanderspellbook_<date>.sha256         (commit it)
Derived   -> study2/brackets_2026-12-26/spellbook_two_card_pairs.csv (commit it)

Two-card combo = a Spellbook variant that uses exactly two cards and requires no template
("any creature" etc.), is Commander-legal, and has status OK. Each row keeps Spellbook's
results and bracket tag, plus two flags: infinite (a result starts with "Infinite") and
wins (a result is "Win the game"). The bracket rule's reach is reported three ways:
all two-card combos, infinite ones, and infinite-or-win ones.
One request only; reruns reuse the cached raw file for the same date.
"""
import csv, datetime, gzip, hashlib, json, pathlib, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATE = datetime.date.today().isoformat()
RAW = ROOT / "data" / "raw" / "commanderspellbook" / DATE
MAN = ROOT / "data" / "manifests" / f"commanderspellbook_{DATE}.sha256"
OUT = pathlib.Path(__file__).resolve().parent / "spellbook_two_card_pairs.csv"
URLS = ["https://json.commanderspellbook.com/variants.json.gz",
        "https://json.commanderspellbook.com/variants.json"]
UA = "MTG-Game-changer-price-history-analysis study2 (github.com/bapbapbapbap)"

RAW.mkdir(parents=True, exist_ok=True)
MAN.parent.mkdir(parents=True, exist_ok=True)

path = None
for url in URLS:
    p = RAW / url.rsplit("/", 1)[1]
    if p.exists() and p.stat().st_size > 0:
        print(f"using cached {p.relative_to(ROOT)}")
        path = p
        break
if path is None:
    for url in URLS:
        p = RAW / url.rsplit("/", 1)[1]
        try:
            print(f"downloading {url} ...")
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=300) as r, open(p, "wb") as f:
                while chunk := r.read(1 << 20):
                    f.write(chunk)
            print(f"saved {p.relative_to(ROOT)} ({p.stat().st_size:,} bytes)")
            path = p
            break
        except Exception as e:
            print(f"  failed: {e}")
            if p.exists():
                p.unlink()
if path is None:
    sys.exit("could not download the Spellbook file; tell Claude the error above")

sha = hashlib.sha256(path.read_bytes()).hexdigest()
MAN.write_text(f"{sha}  {path.relative_to(ROOT).as_posix()}\n")
print(f"wrote {MAN.relative_to(ROOT)}")

opener = gzip.open if path.suffix == ".gz" else open
with opener(path, "rt", encoding="utf-8") as f:
    data = json.load(f)
variants = data["variants"] if isinstance(data, dict) else data
print(f"file timestamp: {data.get('timestamp') if isinstance(data, dict) else 'n/a'}; variants: {len(variants):,}")
print(f"fields on a variant: {sorted(variants[0].keys())}")


def name(use):
    c = use.get("card", use)
    return c.get("name") if isinstance(c, dict) else str(c)


def feature(p):
    f = p.get("feature", p)
    return f.get("name") if isinstance(f, dict) else str(f)


rows = []
for v in variants:
    uses = v.get("uses", [])
    if len(uses) != 2 or v.get("requires"):
        continue
    if v.get("status", "OK") != "OK":
        continue
    if not v.get("legalities", {}).get("commander", True):
        continue
    results = [feature(p) for p in v.get("produces", [])]
    a, b = sorted(name(u) for u in uses)
    rows.append(dict(
        card_a=a, card_b=b,
        results="; ".join(results),
        infinite=any(r.lower().startswith("infinite") for r in results),
        wins=any(r.lower() == "win the game" for r in results),
        bracket_tag=v.get("bracketTag", ""),
        mana_value_needed=v.get("manaValueNeeded", ""),
        identity=v.get("identity", ""),
        popularity=v.get("popularity", ""),
        spellbook_id=v.get("id", ""),
    ))

with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

pairs = {(r["card_a"], r["card_b"]) for r in rows}
inf = {(r["card_a"], r["card_b"]) for r in rows if r["infinite"]}
infwin = {(r["card_a"], r["card_b"]) for r in rows if r["infinite"] or r["wins"]}
cards = {c for p in pairs for c in p}
print(f"wrote {OUT.relative_to(ROOT)}: {len(rows):,} two-card variants")
print(f"distinct pairs: {len(pairs):,} | infinite: {len(inf):,} | infinite or win: {len(infwin):,}")
print(f"distinct cards in any pair: {len(cards):,}")
print("next: git add the manifest and the csv, commit, push (or tell Claude it's done)")
