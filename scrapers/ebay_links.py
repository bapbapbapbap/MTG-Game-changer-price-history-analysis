"""
Writes scrapers/ebay_links.html: one eBay Product Research link per card ever on the Game Changers
list, for saving by hand (eBay forbids automated access; OPEN-16). Nothing here touches eBay.

Each link fixes the search: the card's exact name in quotes (front face only for double-faced
cards), category CCG Individual Cards (183454), Sold tab, last 3 years ending today. The links are
written into the file with today's dates; rebuild the page on the day you save.

Usage (PowerShell, from the repo root)
  py scrapers\\ebay_links.py
  py scrapers\\ebay_links.py --cards list.txt --out scrapers\\ebay_links_donors.html   # later batches
"""
import argparse
import html
import urllib.parse
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from ebay_parse import load_cards, search_name, REPO

def pacific_offset_hours(d):
    """UTC offset of US Pacific time on date d (no tz database needed on Windows)."""
    mar1, nov1 = date(d.year, 3, 1), date(d.year, 11, 1)
    dst_start = mar1 + timedelta(days=(6 - mar1.weekday()) % 7 + 7)   # 2nd Sunday of March
    dst_end = nov1 + timedelta(days=(6 - nov1.weekday()) % 7)          # 1st Sunday of November
    return -7 if dst_start <= d < dst_end else -8


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>eBay saves: __TITLE__</title>
<style>
 body{font:15px/1.45 system-ui,sans-serif;max-width:760px;margin:24px auto;padding:0 16px;color:#1a1a1a}
 h1{font-size:20px;margin:0 0 4px} .sub{color:#555;margin:0 0 16px}
 ol{padding-left:2.2em} li{margin:3px 0} a{color:#1a56db} li.done a{color:#888;text-decoration:line-through}
 .bar{position:sticky;top:0;background:#fff;padding:10px 0;border-bottom:1px solid #ddd;display:flex;gap:10px;align-items:center}
 button{font:inherit;padding:6px 14px;border:1px solid #1a56db;background:#1a56db;color:#fff;border-radius:6px;cursor:pointer}
 button.alt{background:#fff;color:#1a56db} .steps{background:#f5f7fb;border-radius:8px;padding:10px 14px;margin:12px 0}
 .steps p{margin:4px 0} code{background:#eef;padding:0 4px;border-radius:3px}
 .url{font:12px/1.35 ui-monospace,Consolas,monospace;color:#555;word-break:break-all;user-select:all;margin:1px 0 8px}
</style></head><body>
<h1>eBay Product Research: __TITLE__ (__N__ searches)</h1>
<p class="sub">Range: __START__ to __END__ (built __END__; rebuild with <code>py scrapers\\ebay_links.py</code> on another day).
Category CCG Individual Cards, Sold tab.</p>
<div class="steps">
 <p><b>First save only:</b> Ctrl+S, set "Save as type" to <b>Webpage, Single File</b>, and pick
 <code>Documents\\MTG-Game-changer-price-history-analysis\\data\\raw\\ebay\\__END__</code>. Chrome remembers both.</p>
 <p><b>Every tab:</b> if the charts aren't showing, switch on <i>Show sales trends</i>. Then <b>Ctrl+S, Enter, Ctrl+W</b>.
 File names don't matter.</p>
 <p>Allow pop-ups for this page once, or the batch button opens only one tab.</p>
</div>
<div class="bar"><button id="next">Open next 10</button><button class="alt" id="reset">Reset progress</button>
<span id="left"></span></div>
<ol id="list">
__LINKS__
</ol>
<script>
const KEY = "ebay_links___KEY_____END__", BATCH = 10;
const links = [...document.querySelectorAll("#list a")];
function load() { try { return new Set(JSON.parse(localStorage.getItem(KEY) || "[]")); } catch (e) { return new Set(); } }
function save(s) { try { localStorage.setItem(KEY, JSON.stringify([...s])); } catch (e) {} }
let done = load();
function render() {
  links.forEach((a, i) => a.parentElement.className = done.has(i) ? "done" : "");
  document.getElementById("left").textContent = (links.length - done.size) + " left";
}
links.forEach((a, i) => a.addEventListener("click", () => { done.add(i); save(done); render(); }));
document.getElementById("next").onclick = () => {
  let n = 0;
  for (let i = 0; i < links.length && n < BATCH; i++) {
    if (done.has(i)) continue;
    window.open(links[i].href, "_blank"); done.add(i); n++;
  }
  save(done); render();
};
document.getElementById("reset").onclick = () => { done = new Set(); save(done); render(); };
render();
</script></body></html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cards", help="text file, one card name per line (default: every Game Changer ever)")
    ap.add_argument("--out", default=str(REPO / "scrapers" / "ebay_links.html"))
    ap.add_argument("--title", default="every card ever on the Game Changers list")
    a = ap.parse_args()
    if a.cards:
        cards = [l.strip() for l in open(a.cards, encoding="utf-8") if l.strip()]
    else:
        cards = load_cards()
    # eBay's own links use midnight Pacific time for both dates
    now = datetime.now(timezone.utc)
    today = (now + timedelta(hours=pacific_offset_hours(now.date()))).date()
    end = datetime(today.year, today.month, today.day, tzinfo=timezone(timedelta(hours=pacific_offset_hours(today))))
    start = end - timedelta(days=1095)
    ms = lambda d: str(int(d.timestamp() * 1000))
    items = []
    for c in cards:
        q = urllib.parse.urlencode({"marketplace": "EBAY-US", "keywords": f'"{search_name(c)}"',
                                    "dayRange": "1095", "endDate": ms(end), "startDate": ms(start),
                                    "categoryId": "183454", "offset": "0", "limit": "50",
                                    "tabName": "SOLD", "tz": "America/Chicago"})
        url = f"https://www.ebay.com/sh/research?{q}"
        items.append(f'<li><a href="{html.escape(url)}" target="_blank">{html.escape(c)}</a>'
                     f'<div class="url">{html.escape(url)}</div></li>')
    out = Path(a.out)
    page = (PAGE.replace("__TITLE__", html.escape(a.title)).replace("__N__", str(len(items)))
            .replace("__KEY__", out.stem).replace("__START__", start.date().isoformat())
            .replace("__END__", end.date().isoformat()).replace("__LINKS__", "\n".join(items)))
    out.write_text(page, encoding="utf-8")
    print(f"wrote {out} with {len(items)} searches, range {start.date()} to {end.date()}")


if __name__ == "__main__":
    main()
