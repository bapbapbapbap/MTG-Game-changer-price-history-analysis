# Pilot v1 — findings (2026-12-05)

Raw report: `pilot_v1_2026-12-05.md`. Manifest: `data/manifests/pilot_2026-12-05.sha256`. No in-study prices were printed.

## Access
- All four sites served HTTP 200 to the honest research User-Agent. No Cloudflare block on Goldfish or PriceCharting. Response times were 0.3–0.6 s, so throughput is set by our own throttle (6 s/request means about 600 pages/hour per site).
- MTGTop8 robots.txt: `Crawl-delay: 5`; only `/compare` is disallowed. Decklist pages are allowed. ToS check still pending.

## Scryfall
- **Current Game Changers:** 53 (matches design.md). Scryfall card objects carry a `game_changer` field. This is the current list only; the membership timeline (WS1) is still needed.
- **Reserved List ∩ Game Changers = 10:** Gaea's Cradle, Grim Monolith, Humility, Intuition, Lion's Eye Diamond, Mishra's Workshop, Mox Diamond, Serra's Sanctum, Survival of the Fittest, The Tabernacle at Pendrell Vale.
- **Donor frame before price rules:** 26,111 card names that are Commander-legal, not Game Changers, and first printed in paper before 2024-02-01. 534 of them are Reserved List. An RL market segment is therefore feasible (OP-g): RL donors far outnumber the 10 RL treated cards.
- **OP-a resolved:** `set_type == "memorabilia"` marks CE, IE, WCD and 30A.
- **OP-b input:** `promo_types` has 114 values. Outlier candidates include `serialized` (299 printings), `judgegift` (176), `thick`, `gilded`, `textured`, `embossed`, and others. Set types that are not tournament cards also need exclusion rules: `funny`, `token`, `minigame`, `vanguard`, `planechase`, `archenemy`, `memorabilia`. `masterpiece` is a candidate for the outlier set.

## MTGGoldfish
- **URL scheme:** each finish/variant has its own page, `/price/<set>/<collector#>/<slug>[-<variant>][-foil]`. This maps cleanly onto printing × foil rows.
- **History is not in the card page HTML:** 0 ISO dates, 0 date-price pairs, 2 mentions of `price-history`. It probably loads from a separate endpoint. Next step: inspect those references.

## PriceCharting
- **Products:** MTG printings are separate products, `/game/magic-<set>/<slug>-<collector#>`, with foil as its own product.
- **The probe hit the wrong product.** It opened the Art Series product (first search hit), not the card. That page has `chart_data`, 72 `completed-auctions` mentions, and dated rows from 2025-04 to 2026-11, so a sales table and a chart series exist. Next step: confirm the same on the regular card page, and find how deep the sales list goes (pagination).

## Follow-up (chud, browser DevTools on the test card)
- Goldfish chart data loads from `/price_history_component?card_uuid=<uuid>&selector=%23tab-<type>&type=<paper|online>&price_type=card`. There is one `card_uuid` per printing/variant page. robots.txt does not disallow this path. Verified end to end by pilot v2.
