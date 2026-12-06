# Donor frame 2026-12-06 (PREREG 13e)

Bulk: `data/raw/scryfall/2026-12-06/scryfall_default_cards.json`; 120,283 printing objects, 35,421 oracle cards. Metadata only; no price field read.

## Steps
| Step | Cards removed |
|---|---|
| 1 not Commander-legal | 2,769 |
| 2/3 legality change or ever a Game Changer | 65 |
| 4 first paper printing on/after cutoff (or none) | 6,526 |
| 5 category patterns (after corrections) | 510 |

**Frame: 25,551 cards** — RL 527, nonRL 25,024.

Draw seed (SHA-256 of `donor_frame_2026-12-06.csv`): `9fe69aed00a04b24e73ff534f339944b6ba38c266c21a397b4d861ab52e64a8d`

## Category matches (cards eligible under rules 1-4)
| Category | Cards matched | Near-miss cards (review aid) |
|---|---|---|
| extra_turn | 48 | 2 |
| tutor | 424 | 51 |
| mld | 39 | 308 |

Pattern hits (matches, not cards): ET1 48, MLD1 20, MLD2 15, MLD4 2, MLD5 4, T1 430

Cards excluded per reason (a card can carry several): category:extra_turn 48, category:mld 39, category:tutor 424, game_changer_ever 64, legality_change_since_2023 7

## Corrections applied (PREREG 13e)
- none

## Cross-checks
- Timeline cards ever listed: 65 names -> 65 oracle cards found.
- Scryfall `game_changer` now: 53 cards, all in the timeline.
- Legality-change cards: 11 names -> 11 oracle cards.
- Pilot v1 (2026-12-05, name-based, no legality-change or category rule): 26,111 names, 534 RL.
- No problems.
