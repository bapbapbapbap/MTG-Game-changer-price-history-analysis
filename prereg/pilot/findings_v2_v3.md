# Pilot v2–v3 — findings (2026-12-05)

Raw reports: `pilot_v2_2026-12-05.md`, `pilot_v3_2026-12-05.md`. Manifests are in `data/manifests/`. In-study output was dates and counts only.

## MTGGoldfish — the main panel source is confirmed
- **Endpoint:** `/price_history_component?card_uuid=<uuid>&selector=%23tab-paper&type=paper&price_type=card` returns 200 when requested as an XHR (`X-Requested-With: XMLHttpRequest`), with the honest research UA. Without the XHR header it returns 406. The response is a JS snippet that renders the chart.
- **UUIDs:** each card page lists every variant with its own `data-card-uuid` (and `data-card-id` such as `Name <variant> [SET] (F)`). The page's own printing is in `<input id="card_uuid">`. So one page fetch per card gives every variant's uuid, and the cost is (1 + variants) requests per card.
- **Coverage (dates only), daily series from each printing's release:**
  - Gaea's Cradle (Urza's Saga): 2010-11-02 → 2026-12-05. Judge foil: 2010-11-07 →. WCD 1999: 2021-04-21 →.
  - Smothering Tithe 2XM printings: 2022-06-24 →. CMM printings: 2023-07 →. CMM foil-etched: 2025-07 →.
  - The pre-period before every list event is fully covered for these cards.
- **Pages with no paper data:** MTGO-only promos (`magic-online-promo`) and nonexistent finishes (Urza's Saga foil) return an empty component. The scraper records these as empty and drops them.
- **Still to do:** the exact series format inside the component (pilot v4, on the test card). Also, the test card's series starts 2024-03-02, before its Aug 2024 release; this needs checking.

## PriceCharting — realized sales, capped
- Sales tables list individual dated sales per condition tab. For cards: `used` = ungraded; the other tabs are grade levels. Raw rows include TCGplayer completed sales.
- **Hard cap:** the ungraded tab shows the most recent 60 (sometimes 30) sales, with no pagination. For liquid printings that reaches back only months (e.g. 2XM Tithe ungraded: 60 rows, 2026-07 → 2026-12).
- **Graded and low-volume tabs fall under the cap and reach back years** (Urza's Saga Cradle graded tabs: 2021 →; judge Cradle graded: 2021-09 →).
- **Rule for using a tab:** a tab whose row count is below the cap (< 30) holds PriceCharting's full record for that product and condition. A tab at the cap (30 or 60) is truncated and unusable for pre-period comparisons.
- **Consequence:** PriceCharting covers realized prices for outlier and graded printings (the §6 sales model). It does not cover pre-period volume on liquid printings.

## Consequences for the design
- §3 main panel: feasible from Goldfish as designed.
- §6 outlier sales: PriceCharting for under-cap tabs, plus eBay (manual) for the rest.
- §6 volume demand-vs-supply test on liquid printings: needs eBay Product Research (manual, 3-year window). Decision for chud: keep it (manual pulls) or drop it.
- OP-i (smallest effect of interest): the Goldfish component reports a buylist **spread** per card. A market-typical spread measured on out-of-study cards could anchor the smallest effect of interest ("an effect smaller than the round-trip spread can't be traded on"), so no arbitrary fraction is needed.
