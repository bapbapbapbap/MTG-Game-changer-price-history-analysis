# Reveal dates and supply intervals — 2026-12-06

Script `scrapers/reveal_dates.py`, bulk `scryfall_default_cards.json` (hash checked against manifest). Metadata only; no prices read. Rules: PREREG 13b with deviations D2 (tier 2 per set × release date) and D3 (reveal capped at release); see `prereg/DEVIATIONS.md`.

## Counts

| Rows | Game Changers (ever) | Donor frame | All (incl. timeline_other) |
|---|---|---|---|
| Paper printings | 523 | 86,395 | 86,926 |
| Events, primary | 204 | 58,490 | 58,695 |
| Events, every_printing | 336 | 65,366 | 65,704 |
| Set × release-date groups touched | | | 1,419 |

## Reveal tier used (1 own previewed_at / 2 set × date earliest / 3 WS6 article / 4 release − 42)

| Printings | Tiers 1 / 2 / 3 / 4 |
|---|---|
| All in scope | 13,084 / 21,497 / 0 / 52,345 |
| Released ≥ 2023-10-01 | 2,477 / 9,847 / 0 / 3,366 |
| Game Changers, released ≥ 2023-10-01 | 31 / 63 / 0 / 44 |
| Game Changer events (both definitions) | 95 / 97 / 0 / 348 |

## Effect of the deviations (metadata only)

- Printings whose reveal date differs from the frozen-text reading: 8,043 (Game Changers: 75)
- Inverted supply intervals (start after end): frozen-text reading 3,748 (Game Changers 20); now 0
- Reveal capped at release (D3): 408 (Game Changers 2)

## Primary set × release-date groups released ≥ 2023-10-01 with no previewed_at (WS6 tier 3 candidates)

| set | name | set_type | released | in-scope printings without own preview |
|---|---|---|---|---|
| plst | The List | masters | 2023-11-11 | 1 |
| plst | The List | masters | 2023-11-17 | 45 |
| plst | The List | masters | 2024-01-25 | 58 |
| plst | The List | masters | 2024-02-09 | 32 |
| otc | Outlaws of Thunder Junction Commander | commander | 2024-04-19 | 261 |
| mb2 | Mystery Booster 2 | masters | 2024-08-02 | 236 |
| plst | The List | masters | 2024-09-30 | 69 |
| plst | The List | masters | 2024-12-02 | 64 |
| plst | The List | masters | 2025-04-11 | 9 |
| plst | The List | masters | 2025-05-12 | 67 |
| fic | Final Fantasy Commander | commander | 2025-12-05 | 7 |
| ecc | Lorwyn Eclipsed Commander | commander | 2026-01-23 | 128 |
| tmc | Teenage Mutant Ninja Turtles Eternal | eternal | 2026-03-06 | 41 |
| tmt | Teenage Mutant Ninja Turtles | expansion | 2026-03-06 | 26 |
| fdn | Foundations | core | 2026-04-24 | 34 |
| plst | The List | masters | 2026-05-18 | 47 |
| plst | The List | masters | 2026-08-10 | 56 |
| plst | The List | masters | 2026-09-28 | 66 |
| fdc | Foundations Commander | commander | 2026-10-02 | 284 |
| mbc | Mystery Booster Commander Edition | draft_innovation | 2026-10-19 | 10 |
| plst | The List | masters | 2026-10-19 | 378 |
| nac | Nauctis: The Sunken Realm Commander | commander | 2027-02-05 | 2 |

Non-primary groups in the same range with no previewed_at (sensitivity definition only): 234.

## Anomalies (reported)

- Printings whose own previewed_at is after their released_at: 42

### Reveals capped at release (D3)

| card | set | released | reveal before cap | tier |
|---|---|---|---|---|
| Crop Rotation | pewk | 2024-10-12 | 2024-10-25 | 1 |
| Smothering Tithe | sld | 2025-03-30 | 2025-03-31 | 2 |
| Acidic Slime | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Act of Aggression | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Aetherize | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Aethersnatch | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Ajani's Chosen | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Akroma's Memorial | sld | 2024-02-23 | 2024-02-26 | 1 |
| All Will Be One | sld | 2025-02-03 | 2025-02-05 | 1 |
| Altar's Reap | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Ambition's Cost | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Ancient Amphitheater | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Ancient Craving | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Angel of Serenity | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Animar, Soul of Elements | sld | 2024-02-03 | 2025-02-05 | 1 |
| Anowon, the Ruin Thief | znc | 2020-09-25 | 2020-09-26 | 1 |
| Anya, Merciless Angel | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Arachnogenesis | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Arbiter of Knollridge | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Arbor Colossus | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Arjun, the Shifting Flame | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Atsushi, the Blazing Sky | pw22 | 2022-03-05 | 2022-11-05 | 2 |
| Aura of Silence | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Awaken the Sky Tyrant | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Bane of Progress | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Banishing Light | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Banshee of the Dread Choir | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Barren Moor | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Barter in Blood | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Basalt Monolith | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Bastion Protector | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Beastmaster Ascension | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Benevolent Hydra | sld | 2025-02-03 | 2025-02-05 | 1 |
| Bident of Thassa | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Biomantic Mastery | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Black Market | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Blade of Selves | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Blasted Landscape | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Blatant Thievery | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Blood Bairn | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Bloodspore Thrinax | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Blue Sun's Zenith | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Blustersquall | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Bonehoard | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Borderland Behemoth | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Boros Cluestone | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Boros Garrison | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Boros Guildgate | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Boros Signet | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Brainstorm | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Breath of Darigaaz | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Broodbirth Viper | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Burnished Hart | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Butcher of Malakir | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Cage of Hands | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Call the Skybreaker | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Caller of the Claw | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Caller of the Pack | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Celestial Ancient | c15 | 2015-11-13 | 2016-10-25 | 2 |
| Celestial Archon | c15 | 2015-11-13 | 2016-10-25 | 2 |

