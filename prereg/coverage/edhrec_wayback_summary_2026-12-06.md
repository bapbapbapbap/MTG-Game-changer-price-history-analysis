# EDHREC on the Wayback Machine — coverage, pull 2026-12-06

Capture metadata only (URL, date, HTTP status, MIME type). No EDHREC value for any in-study card
was read. Captures between 20230101 and 20261205 (PREREG item 8 data end). Script:
`scrapers/edhrec_wayback.py coverage`. Per-card table: `edhrec_wayback_coverage_2026-12-06.csv`.
Captures after 20261017 are not counted (format cutoff, AMENDMENT-1 A2).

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
| frame_RL | 525 | 468 (89%) | 468 (89%) | 4 |
| frame_nonRL | 25,035 | 21,322 (85%) | 21,322 (85%) | 3 |

## Share of cards with ≥1 capture, by quarter

| Group | 2023Q1 | 2023Q2 | 2023Q3 | 2023Q4 | 2024Q1 | 2024Q2 | 2024Q3 | 2024Q4 | 2025Q1 | 2025Q2 | 2025Q3 | 2025Q4 | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gc_ever | 6% | 14% | 9% | 30% | 44% | 33% | 83% | 100% | 100% | 89% | 85% | 77% | 76% | 74% | 65% | 27% |
| frame_RL | 5% | 3% | 2% | 5% | 4% | 2% | 13% | 56% | 63% | 30% | 45% | 25% | 16% | 8% | 7% | 2% |
| frame_nonRL | 5% | 5% | 3% | 7% | 11% | 5% | 14% | 46% | 53% | 30% | 45% | 25% | 21% | 11% | 14% | 3% |

## Around each event (Game Changers at their own treated events; frame cards at every event)

Nominal windows from PREREG 13b, before card-specific supply cuts: pre = days −427…−64,
post = the stack horizon. 'Days before/after' = gap from the event day to the nearest capture.

| Event | Group | Card-events | Pre capture | Post capture | Median days before | Median days after |
|---|---|---|---|---|---|---|
| 2025-02-11 (1 wk) | gc_ever | 40 | 100% | 10% | 12.0 | 11.0 |
| 2025-02-11 (1 wk) | frame | 25,560 | 48% | 7% | 25 | 35 |
| 2025-04-22 (17 wk) | gc_ever | 20 | 100% | 90% | 19.0 | 40.0 |
| 2025-04-22 (17 wk) | frame | 25,560 | 59% | 44% | 33.0 | 99 |
| 2025-10-21 (6 wk) | gc_ever | 10 | 100% | 30% | 42.0 | 62 |
| 2025-10-21 (6 wk) | frame | 25,560 | 72% | 13% | 90.0 | 73.0 |
| 2026-02-09 (42 wk) | gc_ever | 1 | 100% | 100% | 41 | 13 |
| 2026-02-09 (42 wk) | frame | 25,560 | 76% | 30% | 173 | 51.5 |

## Measurement rule G (AMENDMENT-1 A2)

A week is covered if its last day has an HTTP-200 capture at most G days old. Cell = share of
card-events with at least one covered week in the pre-window and one in the post-window.

| Event | Group | G=14 | G=28 | G=56 | G=91 |
|---|---|---|---|---|---|
| launch | gc_ever | 30% | 100% | 100% | 100% |
| launch | frame | 11% | 28% | 34% | 43% |
| apr25 | gc_ever | 90% | 95% | 100% | 100% |
| apr25 | frame | 36% | 40% | 48% | 51% |
| oct25 | gc_ever | 40% | 50% | 80% | 100% |
| oct25 | frame | 13% | 15% | 20% | 37% |
| feb26 | gc_ever | 100% | 100% | 100% | 100% |
| feb26 | frame | 29% | 29% | 32% | 39% |

**Rule result:** G = none (no candidate reaches 70% for both groups) — the smallest candidate at which at least 70% of treated Game Changer card-events and of frame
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
- frame_RL: 57: Argothian Wurm; Aysen Highway; Barreling Attack; Chain Stasis; Covetous Dragon; Dwarven Sea Clan; Emberwilde Caliph; Energy Bolt; Escaped Shapeshifter; Eternal Flame; Exalted Dragon; Exorcist; Flow of Maggots; Forethought Amulet; Gaea's Avenger; Gravebind; Heart of Bogardan; Heart Wolf; Hot Springs; Icatian Skirmishers; Illusionary Presence; Implements of Sacrifice; Infinite Authority; Ivory Gargoyle; Jungle Patrol; Juzám Djinn; Keeper of Tresserhorn; Lady Caleria; Lichenthrope; Life Matrix; Lightning Dragon; Malignant Growth; Martyrs of Korlis; Misfortune; Mountain Titan; Mystic Might; Opal Archangel; Pillar Tombs of Aku; Rapid Fire; River Delta …
- frame_nonRL: 3,713: +2 Mace; _____ _____ _____ Trespasser; _____ _____ Rocketship; _____ Balls of Fire; _____ Bird Gets the Worm; _____ Goblin; _____-o-saurus; Ancestral Hot Dog Minotaur; Angel of Light; Angel of Renewal; Angelic Captain; Angrath, Minotaur Pirate; Animal Magnetism; Anti-Magic Aura; Anurid Scavenger; Apex Hawks; Applied Biomancy; Arashin War Beast; Arbalest Elite; Arbalest Engineers; Arboreal Alliance; Arboretum Elemental; Arc-Slogger; Arcane Subtraction; Arctic Merfolk; Ardent Dustspeaker; Ardent Recruit; Argothian Swine; Argothian Treefolk; Arm the Cathars; Arm with Aether; Armguard Familiar; Armor of Faith; Armored Kincaller; Armored Transport; Armored Whirl Turtle; Armorer Guildmage; Armory Guard; Armory Veteran; Arrester's Zeal …
