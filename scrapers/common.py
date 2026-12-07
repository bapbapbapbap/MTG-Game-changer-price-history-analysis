"""Shared polite fetcher: honest User-Agent, per-host throttle, on-disk cache, resume."""
import gzip
import hashlib
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
UA = ("GC-price-study/1.0 (non-commercial research; "
      "https://github.com/bapbapbapbap/MTG-Game-changer-price-history-analysis)")
DELAY = {"www.mtggoldfish.com": 6.0, "www.pricecharting.com": 6.0, "mtgtop8.com": 6.0,
         "api.scryfall.com": 0.2, "data.scryfall.io": 1.0,
         "web.archive.org": 5.0, "edhrec.com": 6.0, "json.edhrec.com": 6.0}


def _decode(body, headers):
    if body[:2] == b"\x1f\x8b" or (headers is not None and headers.get("Content-Encoding") == "gzip"):
        try:
            return gzip.decompress(body)
        except OSError:
            pass
    return body


class Fetcher:
    def __init__(self, raw_dir, log=print):
        self.raw = Path(raw_dir)
        self.raw.mkdir(parents=True, exist_ok=True)
        self.log = log
        self._last = {}
        self.n_net = 0

    def get(self, url, relname, accept="*/*", extra=None, soft=False, data=None):
        """Return (status, body). Cached 200 responses are reused (resume after interruption).
        soft=True returns a 403/429/503 to the caller instead of stopping the run.
        data: a dict sends a form POST (urlencoded) instead of a GET; the cache key is still relname."""
        url = urllib.parse.quote(url, safe=":/?&=%#+,;@'~")
        path = self.raw / relname
        if path.exists():
            return 200, path.read_bytes()
        host = urllib.parse.urlparse(url).netloc
        wait = DELAY.get(host, 6.0) - (time.time() - self._last.get(host, 0))
        if wait > 0:
            time.sleep(wait)
        hdrs = {"User-Agent": UA, "Accept": accept, "Accept-Encoding": "gzip"}
        hdrs.update(extra or {})
        try:
            body_out = None
            if data is not None:
                body_out = urllib.parse.urlencode(data, doseq=True).encode()
                hdrs["Content-Type"] = "application/x-www-form-urlencoded"
            with urllib.request.urlopen(urllib.request.Request(url, data=body_out, headers=hdrs), timeout=60) as r:
                body, status = _decode(r.read(), r.headers), r.status
        except urllib.error.HTTPError as e:
            body, status = _decode(e.read() or b"", e.headers), e.code
        except Exception as e:
            self._last[host] = time.time()
            self.log(f"    network error {type(e).__name__}: {e}")
            return None, b""
        self._last[host] = time.time()
        self.n_net += 1
        if status in (403, 429, 503) and not soft:
            self.log(f"    HTTP {status} from {host}. Stopping politely; rerun later to resume.")
            raise SystemExit(2)
        if status == 200:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(body)
        return status, body


def write_manifest(raw_dir, manifest_path):
    raw_dir, manifest_path = Path(raw_dir), Path(manifest_path)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    with open(manifest_path, "w", encoding="utf-8", newline="\n") as m:
        for p in sorted(raw_dir.rglob("*")):
            if p.is_file():
                h = hashlib.sha256()
                with open(p, "rb") as f:
                    while chunk := f.read(1 << 20):
                        h.update(chunk)
                m.write(f"{h.hexdigest()}  {p.relative_to(REPO).as_posix()}\n")


def iter_bulk(path):
    """Yield card objects from a Scryfall bulk file (one object per line, or a plain JSON array).
    Callers must copy only the fields they need: bulk objects carry prices."""
    import json
    path = Path(path)
    with open(path, "rb") as fb:
        gz = fb.read(2) == b"\x1f\x8b"

    def opener():
        return gzip.open(path, "rt", encoding="utf-8") if gz else open(path, encoding="utf-8")

    n = 0
    with opener() as f:
        for line in f:
            line = line.strip().rstrip(",")
            if line.startswith("{") and line.endswith("}"):
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue
                n += 1
                yield obj
    if n == 0:
        with opener() as f:
            yield from json.load(f)
