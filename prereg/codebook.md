# Codebook (prereg item 10)

Definitions every script must follow. Item numbers refer to `prereg/PREREG.md`. Raw files stay local;
derived files go to `data/derived/` (gitignored unless they hold no values).

## Keys
| Name | Definition |
|---|---|
| `card` | Scryfall oracle name; for double-faced cards, the full name `Front // Back` |
| `oracle_id` | Scryfall `oracle_id` (join key across printings) |
| `scry_id` | Scryfall printing `id` |
| `finish` | `nonfoil`, `foil`, `etched` |
| `printing` | `scry_id` × `finish`; one Goldfish series per printing (item 13a) |
| `stack` | Event date *e* of the stack (`2025-02-11`, `2025-04-22`, `2025-10-21`, `2026-02-09`) or a donor reprint reveal date for the positive control |
| `k` | Stack week: week *k* covers days [e + 7k, e + 7k + 6] |
| `segment` | `RL` if Scryfall `reserved` is true, else `nonRL` |

## Treatment
| Name | Definition |
|---|---|
| `change` | From `data/membership/timeline.csv`: `add_launch`, `add`, `remove`, `unban_to_gc`, `unban_not_gc` |
| `treat` | 1 for the card whose status changed at *e* (`add_launch`, `add`, `remove`), 0 for donors. `unban_*` rows are never `treat = 1` in confirmatory models (item 11) |
| `dir` | `add` or `remove` |
| `lead` | `treat` × 1[−9 ≤ k ≤ −1] |
| `post` | `treat` × 1[0 ≤ k ≤ min(H_dir, H_c) − 1]; H_add = 17, H_remove = 6; H_c = the card's own post-window length. Treated weeks beyond it are dropped from model (b) |

## Outcome and prices
| Name | Definition |
|---|---|
| `price_day` | Goldfish daily paper price (USD), dropped if dated before Scryfall `released_at` |
| `price_week` | Median of `price_day` within week *k*; missing if fewer than 3 daily points |
| `y` | log(`price_week`) |
| `v` | Weekly card price (USD): median of `price_week` across the card's panel non-foil printings observed that week (foil if it has none) |
| `preprice` | Median of log(`v`) over the card-stack's pre-window weeks |
| `F`, `C` | Floor and ceiling: min and max `preprice` over treated card-stacks in any confirmatory test; dollar band [e^F, e^C] |
| `w` | 1 / number of panel printings of the card in the stack |

## Windows (item 13b)
Applied to every card in a stack, treated or donor. A week is in a window only if all 7 days are inside it and none touches one of the card's supply intervals.

| Name | Definition |
|---|---|
| `lead_window` | k = −9 … −1 |
| `pre_window` | k = −61 … −10, starting at the latest of: week −61; the first full week on or after the card's previous own status change; the first full week after the end of its latest supply interval that ends before week −9 |
| `post_window` | k = 0 … H_c − 1, ending the day before the earliest of: next list event's lead window, the card's next status change's lead window, its next supply interval; or at data end 2026-12-05 |
| `clean` | A card-stack that passes the 13b drop checks (and, for donors, common support 13f) |
| `listed_window` | H6: from the addition date to the earliest of the day before the removal lead window, the day before the first supply interval after the addition, and data end; not cut at other list events |
| `h6_cohort` | launch, Apr 2025, Feb 2026 additions: own stack of calendar weeks (addition stack's pre-window + listed windows) |
| `h4_cohort` | launch→Oct, launch→Apr, Apr→Oct: its own stack of calendar weeks (addition stack's pre-window + removal stack's post-window), donors clean in both source stacks |
| `supply_event` | New paper printing in `set_type` ∈ {core, expansion, masters, draft_innovation, eternal, commander, starter, duel_deck, planechase, archenemy}; same release date = one event |
| `reveal_date` | Scryfall `preview.previewed_at` → earliest `previewed_at` in the set → WS6 article date → `released_at` − 42 days |
| `supply_interval` | [reveal_date − 63 days, released_at + 30 days] |

## Covariates and moderators
| Name | Definition |
|---|---|
| `foil` | 1 if `finish` ∈ {foil, etched} |
| `rl` | Scryfall `reserved` |
| `play60` | Σ over formats {standard, pioneer, modern, legacy, vintage, pauper} of: decks containing ≥ 1 copy of the card (main or side) ÷ all decks, over MTGTop8 top-8 decklists from events dated in the 28 days ending on the last day of week *k* |
| `play60_pre` | Mean of `play60` over the pre-window |
| `outlier` | `promo_types` contains `serialized` or `judgegift`, or `set_type == masterpiece` |
| `memorabilia` | `set_type == memorabilia` (excluded everywhere) |

## Donor-frame category patterns (item 13e)
Applied case-insensitively to the card's full oracle text (all faces). A card matching any pattern is
excluded from the donor frame.

| Category | Pattern |
|---|---|
| Extra turn | `(?<!would )\btakes? (an\|one\|two\|\w+) extra turns?\b` |
| Non-land tutor | `\bsearch(es)? (your\|their\|his or her\|target player's\|target opponent's\|an opponent's\|that player's\|its owner's) library( and/or graveyard)? for`, where the text from the match to the next `.` matches none of `\b(lands?\|basic\|plains\|islands?\|swamps?\|mountains?\|forests?\|deserts?\|gates?\|locus\|caves?\|spheres?)\b` (word boundaries, so `nonland` does not count as a land) |
| Mass land denial | `\bdestroy all\b[^.]*\blands\b`; `\b(each\|all) (players?\|opponents?) sacrifices?\b[^.]*\blands?\b`; `\b(all\|each\|players'?\|opponents'?) [^.]*\blands? (don't\|doesn't\|can't) untap`; `\bcan't untap more than \w+ lands?`; `\b(return\|exile\|put) all\b[^.]*\blands\b` |

Case-insensitive; one card matches if any face's oracle text matches. In this table `\|` stands for the regex `|`. Each pattern's match list is written to `prereg/coverage/` (names only) when the frame is built and checked against the category definitions before the draw; corrections follow PREREG 13e (logged, no prices visible).

## eBay volume
| Name | Definition |
|---|---|
| `sold_week` | Weekly sold count from the Product Research "Total sold" chart, one search per card (OPEN-17 rule) |
| `ebay_exact` | 1 if the chart scale allows an exact count (`docs/ebay-volume-method.md`) |
| `other_game` | 1 if any of the 50 saved top listings is another game's card; such cards leave the volume model |

## Smallest effect of interest (item 20)
| Name | Definition |
|---|---|
| `spread` | Goldfish "Spread" for a printing: (retail − highest buylist) ÷ retail |
| `half_spread_log` | −log(1 − `spread`/2) |
| `Delta` | Median of `half_spread_log` over the 200-printing out-of-study reference sample |
