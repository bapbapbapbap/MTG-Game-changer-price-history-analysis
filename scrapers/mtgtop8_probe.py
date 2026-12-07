"""MTGTop8 probe (phase D step 6, before the Play60 scraper is written). Saves the real search page and
two test searches, and prints the form fields, result-table shape and paging, so the scraper can be
written against the live site. Play data only: nothing here is a price.

  python scrapers/mtgtop8_probe.py

Polite: honest User-Agent, 6 s between requests (robots.txt asks 5), 5 requests in all.
Raw pages: data/raw/mtgtop8/probe_<date>/ (local). Manifest: data/manifests/mtgtop8_probe_<date>.sha256.
"""
import datetime as dt
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REPO, Fetcher, write_manifest  # noqa: E402

BASE = "https://mtgtop8.com"
TODAY = dt.date.today().isoformat()
RAW = REPO / f"data/raw/mtgtop8/probe_{TODAY}"


def text(b):
    return b.decode("utf-8", "replace")


def strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def show_forms(page):
    for m in re.finditer(r"<form\b([^>]*)>(.*?)</form>", page, re.S | re.I):
        attrs, body = m.group(1), m.group(2)
        print(f"  FORM {strip(attrs) or attrs.strip()}")
        for t in re.finditer(r"<(input|select|textarea)\b([^>]*)>", body, re.I):
            tag, a = t.group(1).lower(), t.group(2)
            name = re.search(r'name\s*=\s*["\']?([^"\'\s>]+)', a, re.I)
            typ = re.search(r'type\s*=\s*["\']?([^"\'\s>]+)', a, re.I)
            val = re.search(r'value\s*=\s*["\']([^"\']*)["\']', a, re.I)
            print(f"    <{tag}> name={name.group(1) if name else '-'} type={typ.group(1) if typ else '-'} "
                  f"value={val.group(1) if val else '-'}")
            if tag == "select" and name:
                sel = body[t.end(): body.find("</select>", t.end())]
                opts = re.findall(r'<option[^>]*value\s*=\s*["\']([^"\']*)["\'][^>]*>([^<]*)', sel, re.I)
                print("      options: " + ", ".join(f"{v}={l.strip()}" for v, l in opts[:60]))


def show_results(label, page):
    print(f"\n== {label}: {len(page):,} chars")
    for pat in (r"(\d[\d,]*)\s+decks? match", r"(\d[\d,]*)\s+decks?\b", r"(\d[\d,]*)\s+results?"):
        m = re.search(pat, page, re.I)
        if m:
            print(f"  count text: '{strip(page[max(0, m.start() - 60): m.end() + 20])}'")
            break
    rows = re.findall(r"<tr\b[^>]*>(.*?)</tr>", page, re.S | re.I)
    deck_rows = [r for r in rows if re.search(r"\?e=\d+&(amp;)?d=\d+", r)]
    print(f"  table rows: {len(rows)}, rows with a deck link: {len(deck_rows)}")
    for r in deck_rows[:4]:
        cells = [strip(c) for c in re.findall(r"<td\b[^>]*>(.*?)</td>", r, re.S | re.I)]
        link = re.search(r'href\s*=\s*["\']([^"\']*\?e=\d+[^"\']*)', r)
        print(f"   cells: {cells}")
        print(f"   link: {html.unescape(link.group(1)) if link else '-'}")
    paging = sorted(set(re.findall(r"(PageSubmit\(\d+\)|current_page[^\"'<>]{0,40}|page=\d+)", page)))[:12]
    print(f"  paging markers: {paging}")
    scripts = re.findall(r"function\s+(\w*[Pp]age\w*)\s*\(([^)]*)\)\s*\{(.{0,200})", page, re.S)
    for name, args, body in scripts[:3]:
        print(f"  js {name}({args}): {strip(body)[:160]}")


def main():
    print(f"MTGTop8 probe {TODAY}. Raw pages in {RAW.relative_to(REPO)}")
    f = Fetcher(RAW)
    st, robots = f.get(BASE + "/robots.txt", "robots.txt", "text/plain")
    print(f"robots.txt HTTP {st}: {text(robots).strip()!r}")
    st, sp = f.get(BASE + "/search", "search.html", "text/html")
    print(f"\n/search HTTP {st}")
    page = text(sp)
    show_forms(page)

    test = {"current_page": "", "event_titre": "", "deck_titre": "", "player": "", "format": "LE",
            "compet_check[P]": "1", "compet_check[M]": "1", "compet_check[C]": "1", "compet_check[R]": "1",
            "MD_check": "1", "SB_check": "1", "cards": "Brainstorm", "date_start": "01/11/2025",
            "date_end": "30/11/2025"}
    st, b = f.get(BASE + "/search", "post_legacy_brainstorm_2025-11.html", "text/html", data=test)
    print(f"\nPOST /search (Legacy, Brainstorm, Nov 2025) HTTP {st}")
    show_results("card search", text(b))

    test2 = dict(test, cards="", current_page="2")
    st, b = f.get(BASE + "/search", "post_legacy_nocard_2025-11_p2.html", "text/html", data=test2)
    print(f"\nPOST /search (Legacy, no card, Nov 2025, page 2) HTTP {st}")
    show_results("no-card search, page 2", text(b))

    st, b = f.get(BASE + "/format?f=LE", "format_LE.html", "text/html")
    print(f"\nGET /format?f=LE HTTP {st}")
    page = text(b)
    ev = sorted(set(re.findall(r'href=["\'](event\?e=\d+[^"\']*)', page)))[:5]
    print(f"  event links (first 5): {[html.unescape(e) for e in ev]}")
    dates = re.findall(r"\b\d{2}/\d{2}/\d{2,4}\b", page)[:5]
    print(f"  date-like strings (first 5): {dates}")

    write_manifest(RAW, REPO / f"data/manifests/mtgtop8_probe_{TODAY}.sha256")
    print(f"\nDone: {f.n_net} requests. Paste this whole output to Claude. "
          f"Commit data/manifests/mtgtop8_probe_{TODAY}.sha256.")


if __name__ == "__main__":
    main()
