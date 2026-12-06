# Weekly eBay sales counts from Product Research, by hand

eBay keeps three years of sold-item data and shows it to any seller in Seller Hub → Research →
Product research. It offers no export, its terms forbid automated access, and its owner also owns
TCGplayer, whose terms forbid scraping too. This note shows how to get a weekly sales series for any
search at the cost of one manual save, so nobody has to page through listings.

## Why the results table doesn't work
Each table row is a *listing*, not a sale: one row can hold dozens of sales with a single
"date last sold". The summary box no longer reports units sold (removed around May 2024). Paging
the table can't give sales per week.

## What does work
With **Show sales trends** on, the page draws a "Total sold" column chart over the chosen range,
one column per week for a 3-year range (157 columns: a partial first week starting on the range's
start date, then Monday-to-Sunday weeks). Chrome's **Webpage, Single File** save (.mhtml) keeps the
chart as SVG, so every column's pixel height is in the file.

- **Counts:** the y-axis labels give pixels per sale; height ÷ that = sales. While the axis tops out
  under the plot height (~280 px, so under ~280 sales/week) a count is exact: in our test every
  column landed within 0.17 px of a whole number. Above that, error is about axis max ÷ 560 per week.
- **Dates:** the x-axis month labels give pixels per day; each column's centre lands within ~1 day
  of its bucket start.
- **Search:** the saved file carries its own search URL (`Snapshot-Content-Location`), so file names
  don't matter. The URL is fully parametric (keywords, categoryId, dayRange, startDate/endDate in
  ms at midnight Pacific, tabName=SOLD), so a list of searches becomes a page of links.

## Tools in this repo
- `scrapers/ebay_links.py` → `scrapers/ebay_links.html`: one link per search; a button opens
  batches of tabs. Per tab: Ctrl+S, Enter, Ctrl+W.
- `scrapers/ebay_parse.py`: reads a folder of .mhtml files, writes `card, week_start, sold, exact`,
  a values-free coverage file, and a SHA-256 manifest.

## Limits
Counts cover eBay only and only what a keyword search matches (a lower bound; title noise from
longer names, other games, proxies). OR-searches work (`"A" OR "B"`) but merge the items into one series.
