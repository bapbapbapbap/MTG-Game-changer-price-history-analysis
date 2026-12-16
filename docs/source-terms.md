# Source access terms (checked by the author on the laptop and recorded here)

Every source must be cleared here before a scraper is written for it. Record what was read and when.

- MTGGoldfish Terms of Use: https://www.mtggoldfish.com/policies/terms-of-use
- PriceCharting Terms of Service: https://www.pricecharting.com/page/terms-of-service

| Source | robots.txt (date) | Terms of Service (date) | Status |
|---|---|---|---|
| MTGGoldfish | 2026-12-05: `User-agent: *` Allow `/`, with Cloudflare content signals `search=yes, ai-train=no, use=reference`. Disallows include `/ebay_listings`, `/deck/download*`, `/widgets/price*`, `/tcgplayer/price_widget`. AI crawlers (ClaudeBot, GPTBot, …) are disallowed by name. `/price/...` pages are not disallowed. No crawl-delay. | 2026-12-05, Terms v1.1 (Mar 17 2016): no clause on automated access. The site is "solely for personal, non-commercial use"; content may be downloaded or copied for personal use only; no reproducing, publishing, distributing, displaying, or creating derivative works. No disruption of servers. | **OK to collect for non-commercial research.** No redistribution of data; publish analysis with attribution. |
| PriceCharting | 2026-12-05: `User-agent: *` Disallow only `/stripe-connect`, `/publish-offer`, `/buy`. | 2026-12-05: no clause on automated access. "Price Data" (current and historical) is PriceCharting's property. It may be referenced on external sites with a clear citation **and** a visible hyperlink. Internal business use requires a Legendary subscription. Price Data may not be used in any software or system accessible to third parties without written permission (brady@vgpc.com). The non-binding summary says personal use is fine. | **OK to collect for personal research.** Publish only with citation + link. Optional: ask brady@vgpc.com for a research data grant (practical, not legal). |
| eBay (site + Product Research) | — | The User Agreement bans "any robot, spider, scraper or other automated means"; the Terapeak terms ban automated use. | **Manual only** |
| eBay Marketplace Insights API | — | Limited release, approval only, 90-day history. | Not usable |
| TCGplayer | — | The ToS bans crawling/scraping without permission; the API terms forbid combining its pricing with other data. | **Excluded** |
| Scryfall | — | Official API and bulk data. | OK |
| MTGTop8 | 2026-12-05: `Crawl-delay: 5`; only `/compare` disallowed; decklist pages allowed. | 2026-12-06 (Claude, web): no terms-of-use page found. The site's privacy policy has no clause on reuse, automated access, or scraping; it notes that card information is copyrighted by Wizards of the Coast. | **OK to collect** at the crawl-delay with an honest UA. Publish only derived play measures with attribution; decklists stay local. |
| MTGJSON (v5 set files: booster sheet weights; item 25 reprint analysis only) | 2026-12-14: `scrapers/mtgjson_sets.py` reads robots.txt first and stops if `/api/v5/` is disallowed; the pull completed. | 2026-12-15 (Claude, web; recorded after the pull): the project README and FAQ offer the data free under the MIT License. | **OK to collect and cite.** Derived pack-odds buckets are published; the raw files stay local like every other source. |
| EDHREC (card pages, json.edhrec.com) | 2026-12-06: edhrec.com `User-agent: *` disallows only `/articles/embed/`, `/articles/preview*`, `/deckpreview/`; `/cards/` allowed; no crawl-delay. json.edhrec.com answered **HTTP 403** to the study's User-Agent on robots.txt: treated as a refusal, not requested again live | pending: no terms page found by web search (2026-12-06); the author to check the site footer | **Not cleared.** Live capture (AMENDMENT-1 A6) waits on this row; live capture uses edhrec.com `/cards/` pages only |
| Internet Archive Wayback Machine (CDX index + archived captures) | pending: printed by `edhrec_wayback.py probe` | Public CDX and replay APIs (archive.org/help/wayback_api.php); hard rate limits enforced with HTTP 429 since 2026 (scripts throttle to 1 request / 5 s and stop on 429). The author to read archive.org's Terms of Use (https://archive.org/about/terms.php; Claude's tools could not open it, 2026-12-15) | **Terms check still pending.** Used so far: the capture index (2026-12-06) and out-of-study probe captures. The Amendment 1 G rule failed, so no in-study capture was extracted and no Wayback or EDHREC value enters any result |

## Conduct rules that follow from these
- **Nothing from Goldfish or PriceCharting is ever committed to the public repo**: no raw pages, no extracted price series, no derived per-card price tables. That covers both Goldfish's no-redistribution clause and PriceCharting's no-third-party-software clause.
- **Publications follow field practice:** analysis, estimates, and figures, including illustrative per-card charts, published with clear source attribution ("Source: MTGGoldfish"; PriceCharting cited with a visible hyperlink). The raw or extracted dataset is not redistributed; the replication package ships code plus manifests, and readers re-collect the data. Prior MTG price research (e.g. Hughes 2022) collected marketplace prices without published permission arrangements, and Goldfish charts appear in published commentary with attribution.
- The study is non-commercial. If that ever changes, every source must be cleared again.
- Scrapers run from the author's laptop with an honest User-Agent naming this project and the repo URL. Never impersonate a browser or another crawler.
- Raw content is not used to train any model (Goldfish `ai-train=no`), and it stays local (`data/raw/`, gitignored).
- Claude sessions see code, manifests, coverage metadata and, after the freeze, derived statistics. They do not see bulk raw page content.
- Requests are throttled and cached, and no URL is fetched twice.

## For the paper: access to marketplace sales data
eBay owns TCGplayer (acquisition announced 2022), the largest US singles marketplace, and eBay
itself. Both bar automated research access: TCGplayer's terms forbid scraping and combining its
pricing with other data; eBay's User Agreement and Product Research terms forbid any automated
means, and Product Research has no export. The volume layer is therefore hand-saved, eBay-only, and
a lower bound. The author's position, for the paper's discussion: sales records of a public market
square are public-interest data, and one owner closing both of the largest US venues to research
is a barrier the paper names and condemns. The author declines to request access from eBay or TCGplayer.
