"""Check the local data folder against every committed manifest. Reads only; changes nothing.

  python scrapers/verify_data.py            # every file present, and its SHA-256 equal to the manifest's
  python scrapers/verify_data.py --fast     # presence only (no hashing)

For each data/manifests/*.sha256: how many files it lists, how many are missing, how many have a different hash.
Then: raw files that no manifest lists (by folder), and the size of each data/ subfolder.
"""
import argparse
import hashlib
import sys
import time
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fast", action="store_true", help="presence only, no hashing")
    a = ap.parse_args()
    mans = sorted((REPO / "data/manifests").glob("*.sha256"))
    entries = []
    for m in mans:
        for line in m.read_text(encoding="utf-8").splitlines():
            if line.strip():
                h, rel = line.split("  ", 1)
                entries.append((m.name, h, rel))
    listed = {rel for _, _, rel in entries}
    total = sum((REPO / rel).stat().st_size for rel in listed if (REPO / rel).is_file())
    print(f"{len(mans)} manifests, {len(entries):,} entries, {total / 1e9:.1f} GB on disk"
          + ("" if a.fast else f"; hashing (≈ {max(1, round(total / 150e6 / 60))} min) ..."), flush=True)

    stats = defaultdict(lambda: [0, 0, 0])            # listed, missing, hash differs
    bad, t0, done = [], time.time(), 0
    for i, (m, h, rel) in enumerate(entries, 1):
        p = REPO / rel
        stats[m][0] += 1
        if not p.is_file():
            stats[m][1] += 1
            bad.append(("missing", rel))
        elif not a.fast:
            if sha(p) != h:
                stats[m][2] += 1
                bad.append(("hash differs", rel))
            done += p.stat().st_size
        if not a.fast and i % 5000 == 0:
            print(f"  {i:,}/{len(entries):,} files, {done / 1e9:.1f}/{total / 1e9:.1f} GB", flush=True)

    print(f"\n{'manifest':55s} {'listed':>8s} {'missing':>8s} {'hash≠':>6s}")
    for m in sorted(stats):
        n, miss, diff = stats[m]
        print(f"{m:55s} {n:8,d} {miss:8d} {'-' if a.fast else diff:>6}")
    if bad:
        print(f"\nProblems ({len(bad)}), first 30:")
        for kind, rel in bad[:30]:
            print(f"  {kind}: {rel}")

    unl = defaultdict(int)
    for p in (REPO / "data/raw").rglob("*"):
        if p.is_file() and p.relative_to(REPO).as_posix() not in listed:
            unl["/".join(p.relative_to(REPO).parts[:4])] += 1
    print("\nRaw files that no manifest lists, by folder:" + ("" if unl else " none"))
    for k, v in sorted(unl.items()):
        print(f"  {k}: {v}")

    print("\ndata/ folders:")
    for d in sorted((REPO / "data").iterdir()):
        if d.is_dir():
            files = [p for p in d.rglob("*") if p.is_file()]
            print(f"  {d.name:12s} {len(files):8,d} files  {sum(p.stat().st_size for p in files) / 1e9:6.2f} GB")
    ok = not bad
    print(f"\n{'OK: every manifest file is present' + ('' if a.fast else ' and unchanged') if ok else 'NOT OK: see problems above'}"
          f"  ({time.time() - t0:.0f} s)")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
