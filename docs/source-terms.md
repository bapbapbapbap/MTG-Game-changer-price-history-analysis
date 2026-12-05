# Source access terms (checked by chud on the laptop and recorded here)

Every source must be cleared here before a scraper is written for it. Record what was read and when.

| Source | robots.txt (date) | Terms of Service (date) | Status |
|---|---|---|---|
| MTGGoldfish | 2026-12-05: `User-agent: *` Allow `/`, with Cloudflare content signals `search=yes, ai-train=no, use=reference`. Disallows include `/ebay_listings`, `/deck/download*`, `/widgets/price*`, `/tcgplayer/price_widget`. AI crawlers (ClaudeBot, GPTBot, …) are disallowed by name. `/price/...` pages are not disallowed. No crawl-delay. | TODO | robots OK for `/price/` pages; ToS pending |
| PriceCharting | 2026-12-05: `User-agent: *` Disallow only `/stripe-connect`, `/publish-offer`, `/buy`. | TODO | robots OK; ToS pending |
| eBay (site + Product Research) | — | The User Agreement bans "any robot, spider, scraper or other automated means"; the Terapeak terms ban automated use. | **Manual only** |
| eBay Marketplace Insights API | — | Limited release, approval only, 90-day history. | Not usable |
| TCGplayer | — | The ToS bans crawling/scraping without permission; the API terms forbid combining its pricing with other data. | **Excluded** |
| Scryfall | — | Official API and bulk data. | OK |
| MTGTop8 | TODO | TODO | pending |

## Conduct rules that follow from these
- Scrapers run from chud's laptop with an honest User-Agent naming this project and the repo URL. Never impersonate a browser or another crawler.
- Raw content is not used to train any model (Goldfish `ai-train=no`), and it stays local (`data/raw/`, gitignored).
- Claude sessions see code, manifests, coverage metadata and, after the freeze, derived statistics. They do not see bulk raw page content.
- Requests are throttled and cached, and no URL is fetched twice.
