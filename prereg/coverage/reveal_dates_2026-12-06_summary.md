# Reveal dates and supply intervals — 2026-12-06

Script `scrapers/reveal_dates.py`, bulk `scryfall_default_cards.json` (hash checked against manifest). Metadata only; no prices read.

## Counts

| Rows | Game Changers (ever) | Donor frame | All (incl. timeline_other) |
|---|---|---|---|
| Paper printings | 523 | 86,395 | 86,926 |
| Events, primary | 204 | 58,490 | 58,695 |
| Events, every printing | 336 | 65,366 | 65,704 |
| Sets touched | | | 663 |

## Reveal tier used (1 own previewed_at | 2 set earliest | 3 WS6 article | 4 release − 42)

| Printings | Tiers 1 / 2 / 3 / 4 |
|---|---|
| All in scope | 13,084 / 27,868 / 0 / 45,974 |
| Released ≥ 2023-10-01 | 2,477 / 12,043 / 0 / 1,170 |
| Game Changers, released ≥ 2023-10-01 | 31 / 85 / 0 / 22 |
| Game Changer events (both definitions) | 96 / 168 / 0 / 276 |

## Non-memorabilia sets released ≥ 2023-10-01 with no previewed_at at all (tier 3 needs a WS6 article date)

| set | name | set_type | released | in-scope printings | primary |
|---|---|---|---|---|---|
| pwcs | Planeswalker Championship Promos | promo | 2019-10-01 | 34 | 0 |
| pmh2 | Modern Horizons 2 Promos | promo | 2021-05-06 | 80 | 0 |
| pmid | Innistrad: Midnight Hunt Promos | promo | 2021-09-24 | 155 | 0 |
| pvow | Innistrad: Crimson Vow Promos | promo | 2021-11-19 | 118 | 0 |
| pneo | Kamigawa: Neon Dynasty Promos | promo | 2022-02-18 | 142 | 0 |
| psnc | Streets of New Capenna Promos | promo | 2022-04-29 | 157 | 0 |
| pclb | Battle for Baldur's Gate Promos | promo | 2022-06-10 | 103 | 0 |
| slc | Secret Lair Countdown | box | 2022-11-01 | 125 | 0 |
| pl23 | Year of the Rabbit 2023 | promo | 2023-02-10 | 5 | 0 |
| pf23 | MagicFest 2023 | promo | 2023-07-01 | 4 | 0 |
| ptsr | Time Spiral Remastered Promos | promo | 2023-09-08 | 3 | 0 |
| plci | The Lost Caverns of Ixalan Promos | promo | 2023-11-17 | 136 | 0 |
| pmat | March of the Machine: The Aftermath Promos | promo | 2023-11-17 | 8 | 0 |
| pl24 | Year of the Dragon 2024 | promo | 2024-02-08 | 5 | 0 |
| pcmr | Commander Legends Promos | promo | 2024-02-09 | 6 | 0 |
| pmkm | Murders at Karlov Manor Promos | promo | 2024-02-09 | 2 | 0 |
| pss4 | MKM Standard Showdown | promo | 2024-02-10 | 5 | 0 |
| otc | Outlaws of Thunder Junction Commander | commander | 2024-04-19 | 261 | 1 |
| potj | Outlaws of Thunder Junction Promos | promo | 2024-04-19 | 14 | 0 |
| pmh3 | Modern Horizons 3 Promos | promo | 2024-06-14 | 6 | 0 |
| mb2 | Mystery Booster 2 | masters | 2024-08-02 | 236 | 1 |
| pblb | Bloomburrow Promos | promo | 2024-08-02 | 2 | 0 |
| pcbb | Cowboy Bebop | promo | 2024-08-02 | 5 | 0 |
| pdsk | Duskmourn: House of Horror Promos | promo | 2024-09-27 | 2 | 0 |
| pltc | Tales of Middle-earth Deluxe Commander Kit | promo | 2024-10-16 | 4 | 0 |
| pfdn | Foundations Promos | promo | 2024-11-15 | 34 | 0 |
| pw25 | Wizards Play Network 2025 | promo | 2025-01-01 | 8 | 0 |
| pdft | Aetherdrift Promos | promo | 2025-02-14 | 2 | 0 |
| pl25 | Year of the Snake 2025 | promo | 2025-02-14 | 5 | 0 |
| ptdm | Tarkir: Dragonstorm Promos | promo | 2025-04-11 | 2 | 0 |
| pfin | Final Fantasy Promos | promo | 2025-06-13 | 1 | 0 |
| peoe | Edge of Eternities Promos | promo | 2025-08-01 | 10 | 0 |
| ecc | Lorwyn Eclipsed Commander | commander | 2026-01-23 | 128 | 1 |
| pbig | The Big Score Promos | promo | 2026-01-23 | 3 | 0 |
| pecl | Lorwyn Eclipsed Promos | promo | 2026-01-23 | 6 | 0 |
| pl26 | Year of the Horse 2026 | promo | 2026-02-17 | 2 | 0 |
| pza | Teenage Mutant Ninja Turtles Source Material | masterpiece | 2026-03-06 | 19 | 0 |
| tmc | Teenage Mutant Ninja Turtles Eternal | eternal | 2026-03-06 | 41 | 1 |
| tmt | Teenage Mutant Ninja Turtles | expansion | 2026-03-06 | 26 | 1 |
| pf26 | MagicFest 2026 | promo | 2026-04-13 | 14 | 0 |
| psos | Secrets of Strixhaven Promos | promo | 2026-04-24 | 5 | 0 |
| pfra | Reality Fracture Promos | promo | 2026-10-02 | 7 | 0 |
| mbc | Mystery Booster Commander Edition | draft_innovation | 2026-10-19 | 10 | 1 |
| sds | Stardates | masterpiece | 2026-11-13 | 20 | 0 |
| pw27 | Wizards Play Network 2027 | promo | 2027-02-01 | 2 | 0 |
| nac | Nauctis: The Sunken Realm Commander | commander | 2027-02-05 | 2 | 1 |
| pf27 | MagicFest 2027 | promo | 2027-02-26 | 2 | 0 |

## Anomalies (reported, not corrected: the rule uses previewed_at as given)

- Printings whose own previewed_at is after their released_at: 42 (from 2023-10-01: 24)
- Printings whose own previewed_at is more than 365 days before release: 0
- Sets whose earliest previewed_at is after the set's first release date: 16

### Late previews from 2023-10-01 (first 40)

| card | set | released | previewed_at | source |
|---|---|---|---|---|
| Crop Rotation | pewk | 2024-10-12 | 2024-10-25 | Wizards of the Coast |
| Akroma's Memorial | sld | 2024-02-23 | 2024-02-26 | Wizards of the Coast |
| All Will Be One | sld | 2025-02-03 | 2025-02-05 | Wizards of the Coast |
| Animar, Soul of Elements | sld | 2024-02-03 | 2025-02-05 | Wizards of the Coast |
| Benevolent Hydra | sld | 2025-02-03 | 2025-02-05 | Wizards of the Coast |
| Dungeon Delver | sld | 2026-02-23 | 2026-03-30 | Pixie Kitten Plays |
| Forgotten Ancient | sld | 2025-02-03 | 2025-02-05 | Wizards of the Coast |
| Go-Shintai of Life's Origin | sld | 2024-12-02 | 2024-12-07 | Wizards of the Coast |
| Hylda of the Icy Crown | purl | 2025-06-06 | 2025-06-08 | Blackfire Games |
| Lay Down Arms | plg24 | 2024-04-19 | 2024-04-22 | Wizards of the Coast |
| Liliana of the Dark Realms | pmei | 2024-12-01 | 2024-12-10 | Wizards of the Coast |
| Llanowar Visionary | sld | 2024-02-23 | 2024-03-11 | Dana Fischer |
| Mulldrifter | sld | 2025-02-03 | 2025-02-05 | Wizards of the Coast |
| Price of Glory | sld | 2024-02-23 | 2024-02-26 | Wizards of the Coast |
| Reckless Fireweaver | sld | 2024-02-23 | 2024-02-26 | Wizards of the Coast |
| Regrowth | sld | 2026-02-23 | 2026-03-12 | Magic Bazar |
| Ruin Crab | sld | 2026-02-23 | 2026-03-04 | Matt Sperling |
| Sakura-Tribe Elder | plg24 | 2024-07-05 | 2024-07-06 | Wizards of the Coast |
| Secrets of the Dead | sld | 2026-02-23 | 2026-03-30 | Tukaram |
| Sheoldred's Edict | plg24 | 2024-11-15 | 2024-12-10 | Wizards of the Coast |
| Skemfar Shadowsage | sld | 2024-02-23 | 2024-03-11 | Levunga |
| Sleight of Hand | plg24 | 2024-04-19 | 2024-04-22 | Wizards of the Coast |
| Tormod, the Desecrator | sld | 2025-03-30 | 2025-03-31 | Ladee Danger |
| Varina, Lich Queen | sld | 2025-03-30 | 2025-03-31 | Face to Face Games |

