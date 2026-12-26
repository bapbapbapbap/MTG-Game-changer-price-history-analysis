# Reveal dates and supply intervals — ban_benchmark_2026-12-26

Script `scrapers/reveal_dates.py`, bulk `scryfall_default_cards.json` (HASH NOT CHECKED). Metadata only; no prices read. Rules: PREREG 13b with deviations D2 (tier 2 per set × release date) and D3 (reveal capped at release); see `prereg/DEVIATIONS.md`.

## Counts

| Rows | Game Changers (ever) | Donor frame | All (incl. timeline_other) |
|---|---|---|---|
| Paper printings | 594 | 30 | 632 |
| Events, primary | 231 | 10 | 242 |
| Events, every_printing | 382 | 14 | 398 |
| Set × release-date groups touched | | | 242 |

## Reveal tier used (1 own previewed_at / 2 set × date earliest / 3 WS6 article / 4 release − 42)

| Printings | Tiers 1 / 2 / 3 / 4 |
|---|---|
| All in scope | 162 / 134 / 1 / 335 |
| Released ≥ 2023-10-01 | 40 / 77 / 1 / 54 |
| Game Changers, released ≥ 2023-10-01 | 36 / 70 / 1 / 52 |
| Game Changer events (both definitions) | 106 / 109 / 2 / 396 |

## Effect of the deviations (metadata only)

- Printings whose reveal date differs from the frozen-text reading: 85 (Game Changers: 83)
- Inverted supply intervals (start after end): frozen-text reading 23 (Game Changers 21); now 0
- Reveal capped at release (D3): 2 (Game Changers 2)

## Primary set × release-date groups released ≥ 2023-10-01 with no previewed_at (WS6 tier 3 candidates)

| set | name | set_type | released | in-scope printings without own preview |
|---|---|---|---|---|
| plst | The List | masters | 2023-11-17 | 1 |
| mb2 | Mystery Booster 2 | masters | 2024-08-02 | 8 |
| plst | The List | masters | 2024-12-02 | 1 |

Non-primary groups in the same range with no previewed_at (sensitivity definition only): 25.

## Anomalies (reported)

- Printings whose own previewed_at is after their released_at: 1

### Reveals capped at release (D3)

| card | set | released | reveal before cap | tier |
|---|---|---|---|---|
| Crop Rotation | pewk | 2024-10-12 | 2024-10-25 | 1 |
| Smothering Tithe | sld | 2025-03-30 | 2025-03-31 | 2 |

