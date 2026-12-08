"""WS7: archive the Mota (2026) working draft the supply-interval rule cites (PREREG 13b; design §Sources).

  python scrapers/mota_archive.py

1. Downloads the PDF to data/raw/mota/<date>/ (local, gitignored: it is the author's work, not ours) and writes
   its SHA-256 to data/manifests/mota_<date>.sha256 (commit).
2. Asks the Wayback Machine to save the URL (Save Page Now, anonymous), then looks up the newest capture and
   prints the archive URL for docs/design.md §Sources.
Three requests to two sites; nothing else.
"""
import datetime as dt
import json
import sys
import time
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REPO, Fetcher, write_manifest  # noqa: E402

URL = ("https://macroconvexity.github.io/arthurmota/papers/"
       "Mota%20(2026)%20-%20Reprint%20Supply%20Shocks.pdf")
TODAY = dt.date.today().isoformat()


def main():
    raw = REPO / f"data/raw/mota/{TODAY}"
    f = Fetcher(raw)
    st, body = f.get(URL, "Mota_2026_Reprint_Supply_Shocks.pdf", "application/pdf")
    ok = st == 200 and body[:4] == b"%PDF"
    print(f"PDF: HTTP {st}, {len(body):,} bytes, {'is a PDF' if ok else 'NOT a PDF'}")
    if not ok:
        sys.exit("Stopping: the PDF did not download. Check the URL in a browser.")
    write_manifest(raw, REPO / f"data/manifests/mota_{TODAY}.sha256")
    print(f"Hash written: data/manifests/mota_{TODAY}.sha256")

    st, _ = f.get("https://web.archive.org/save/" + URL, "spn_response.html", "text/html", soft=True)
    print(f"Wayback Save Page Now: HTTP {st} (200 or 302 = accepted; it can take a minute to appear)")
    time.sleep(30)
    q = "https://archive.org/wayback/available?" + urllib.parse.urlencode({"url": urllib.parse.unquote(URL)})
    st, b = f.get(q, f"available_{int(time.time())}.json", "application/json", soft=True)
    snap = {}
    try:
        snap = json.loads(b).get("archived_snapshots", {}).get("closest", {})
    except ValueError:
        pass
    if snap.get("available"):
        print(f"Archive URL: {snap['url']}  (captured {snap['timestamp']})")
    else:
        print("No capture listed yet. Rerun this script in a few minutes (the PDF is cached; only the lookup repeats).")
    write_manifest(raw, REPO / f"data/manifests/mota_{TODAY}.sha256")
    print(f"Commit data/manifests/mota_{TODAY}.sha256 and paste the archive URL to Claude.")


if __name__ == "__main__":
    main()
