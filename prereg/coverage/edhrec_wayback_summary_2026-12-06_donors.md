# EDHREC on the Wayback Machine — coverage, pull 2026-12-06

Capture metadata only (URL, date, HTTP status, MIME type). No EDHREC value for any in-study card
was read. Captures between 20230101 and 20261205 (PREREG item 8 data end). Script:
`scrapers/edhrec_wayback.py coverage`. Per-card table: `edhrec_wayback_coverage_2026-12-06_donors.csv`.
Captures after 20261017 are not counted (format cutoff, AMENDMENT-1 A2).
Only edhrec.com card-page (HTML) captures are counted (AMENDMENT-1 A2); json.edhrec.com rows are
tallied below but not measured.
Comparison group: the drawn donors in `prereg/coverage/donor_draw_all_2026-12-08.csv` (the rule's own group).

Capture counts follow how often people and crawlers visit a page, which tracks popularity. Do not
sort or select cards by them; they are reported to fix the measurement rule (AMENDMENT-1 A2).

## Index rows by prefix

| Prefix | Rows | HTTP status | Top MIME types | Filtered-view subpages (200) |
|---|---|---|---|---|
| `edhrec.com/cards/` | 303,133 | {'200': 193014, '404': 75604, '301': 21478, '-': 9866, '308': 2856} | {'text/html': 289897, 'warc/revisit': 9866, 'unk': 3370} | 186 |
| `json.edhrec.com/pages/cards/` | 419 | {'200': 410, '403': 8, '-': 1} | {'application/json': 410, 'application/xml': 8, 'warc/revisit': 1} | 0 |
| `edhrec.com/top/` | 1,081 | {'200': 872, '404': 173, '307': 15, '-': 8, '301': 8} | {'text/html': 1046, 'unk': 27, 'warc/revisit': 8} | 0 |

## Cards

| Group | Cards | Slug matched | ≥1 capture 2023–2026 | Median capture-days |
|---|---|---|---|---|
| gc_ever | 66 | 66 (100%) | 66 (100%) | 30.5 |
| donors_RL | 44 | 43 (98%) | 43 (98%) | 10.0 |
| donors_nonRL | 80 | 76 (95%) | 76 (95%) | 14.5 |

## Share of cards with ≥1 capture, by quarter

| Group | 2023Q1 | 2023Q2 | 2023Q3 | 2023Q4 | 2024Q1 | 2024Q2 | 2024Q3 | 2024Q4 | 2025Q1 | 2025Q2 | 2025Q3 | 2025Q4 | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gc_ever | 6% | 12% | 9% | 30% | 44% | 33% | 83% | 100% | 100% | 89% | 85% | 77% | 76% | 74% | 65% | 27% |
| donors_RL | 14% | 11% | 2% | 9% | 2% | 11% | 25% | 89% | 91% | 55% | 59% | 43% | 30% | 18% | 20% | 5% |
| donors_nonRL | 5% | 14% | 8% | 20% | 38% | 15% | 39% | 78% | 82% | 61% | 61% | 44% | 36% | 36% | 31% | 11% |

## Around each event (Game Changers at their own treated events; donors cards at every event)

Nominal windows from PREREG 13b, before card-specific supply cuts: pre = days −427…−64,
post = the stack horizon. 'Days before/after' = gap from the event day to the nearest capture.

| Event | Group | Card-events | Pre capture | Post capture | Median days before | Median days after |
|---|---|---|---|---|---|---|
| 2025-02-11 (1 wk) | gc_ever | 40 | 100% | 10% | 12.0 | 11.0 |
| 2025-02-11 (1 wk) | donors | 124 | 83% | 14% | 13 | 13.0 |
| 2025-04-22 (17 wk) | gc_ever | 20 | 100% | 90% | 19.0 | 40.0 |
| 2025-04-22 (17 wk) | donors | 124 | 87% | 64% | 23.0 | 75.5 |
| 2025-10-21 (6 wk) | gc_ever | 10 | 100% | 30% | 42.0 | 62 |
| 2025-10-21 (6 wk) | donors | 124 | 91% | 23% | 80 | 56 |
| 2026-02-09 (42 wk) | gc_ever | 1 | 100% | 100% | 41 | 13 |
| 2026-02-09 (42 wk) | donors | 124 | 92% | 50% | 134.0 | 34.0 |

## Measurement rule G (AMENDMENT-1 A2)

A week is covered if its last day has an HTTP-200 capture at most G days old. Cell = share of
card-events with at least one covered week in the pre-window and one in the post-window.

| Event | Group | G=14 | G=28 | G=56 | G=91 |
|---|---|---|---|---|---|
| launch | gc_ever | 30% | 100% | 100% | 100% |
| launch | donors | 25% | 68% | 76% | 81% |
| apr25 | gc_ever | 90% | 95% | 100% | 100% |
| apr25 | donors | 64% | 73% | 84% | 84% |
| oct25 | gc_ever | 40% | 50% | 80% | 100% |
| oct25 | donors | 27% | 33% | 40% | 62% |
| feb26 | gc_ever | 100% | 100% | 100% | 100% |
| feb26 | donors | 50% | 50% | 52% | 60% |

**Rule result:** G = none (no candidate reaches 70% for both groups) — the smallest candidate at which at least 70% of treated Game Changer card-events and of donors
card-events in the primary stacks (April 2025, October 2025, February 2026) are covered.

## Top Cards list pages (`edhrec.com/top/`), HTTP-200 captures by quarter

| Path | 2023Q1 | 2023Q2 | 2023Q3 | 2023Q4 | 2024Q1 | 2024Q2 | 2024Q3 | 2024Q4 | 2025Q1 | 2025Q2 | 2025Q3 | 2025Q4 | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `/top/salt` | 3 | 3 | 1 | 2 | 6 | 5 | 5 | 5 | 6 | 3 | 9 | 9 | 3 | 9 | 7 | 3 |
| `/top` | 4 | 1 | 2 | 3 | 2 | 3 | 5 | 5 | 6 | 3 | 6 | 2 | 6 | 3 | 9 | 1 |
| `/top/blue` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 1 | 5 | 8 | 12 | 5 | 5 | 0 |
| `/top/colorless` | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 2 | 21 | 2 | 4 | 4 | 0 |
| `/top/game-changers` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 11 | 4 | 6 | 5 | 4 | 5 | 1 |
| `/top/red` | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 1 | 2 | 4 | 9 | 2 | 5 | 4 | 0 |
| `/top/creatures` | 1 | 0 | 1 | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 3 | 5 | 4 | 4 | 5 | 0 |
| `/top/multicolor` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 8 | 5 | 3 | 4 | 5 | 0 |
| `/top/black` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 3 | 1 | 1 | 2 | 3 | 2 | 7 | 4 | 1 |
| `/top/lands` | 0 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 3 | 6 | 1 | 4 | 3 | 1 |
| `/top/artifacts` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 4 | 3 | 1 | 5 | 5 | 1 |
| `/top/color-fixing-lands` | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 7 | 1 | 5 | 3 | 1 |
| `/top/green` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 3 | 6 | 2 | 3 | 6 | 1 |
| `/top/mana-artifacts` | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 5 | 3 | 2 | 4 | 5 | 0 |
| `/top/utility-lands` | 1 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 3 | 6 | 2 | 3 | 4 | 1 |
| `/top/equipment` | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 3 | 5 | 1 | 4 | 4 | 1 |
| `/top/utility-artifacts` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 6 | 1 | 3 | 8 | 1 |
| `/top/white` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 3 | 5 | 1 | 4 | 3 | 1 |
| `/top/planeswalkers` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 4 | 3 | 2 | 5 | 1 |
| `/top/sorceries` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 3 | 3 | 2 | 4 | 4 | 0 |

## Unmatched names (no slug candidate found in the index)

- gc_ever: 0
- donors_RL: 1: Juzám Djinn
- donors_nonRL: 4: Risen Riptide; Slashing Tiger; Yellow Scarves General; Zodiac Snake
