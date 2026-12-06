# Donor frame 2026-12-06 (PREREG 13e)

Bulk: `data/raw/scryfall/2026-12-06/scryfall_default_cards.json`; 120,283 printing objects, 35,421 oracle cards. Metadata only; no price field read.

## Steps
| Step | Cards removed |
|---|---|
| 1 not Commander-legal | 2,769 |
| 2/3 legality change or ever a Game Changer | 65 |
| 4 first paper printing on/after cutoff (or none) | 6,526 |
| 5 category patterns (after corrections) | 501 |

**Frame: 25,560 cards** — RL 525, nonRL 25,035.

Draw seed (SHA-256 of `donor_frame_2026-12-06.csv`): `a08f8edd20534dd458171365fe5cd9eb92aa01384c950ad058cd5dc3f998dbf0`

## Category matches (cards eligible under rules 1-4)
| Category | Cards matched | Near-miss cards (review aid) |
|---|---|---|
| extra_turn | 48 | 2 |
| tutor | 424 | 51 |
| mld | 39 | 368 |

Pattern hits (matches, not cards): ET1 48, MLD1 20, MLD2 15, MLD4 2, MLD5 4, T1 430

Cards excluded per reason (a card can carry several): category:extra_turn 46, category:mld 40, category:tutor 416, game_changer_ever 64, legality_change_since_2023 7

## Corrections applied (PREREG 13e)
- Earwig Squad — tutor: keep (searches another player's library only to exile or mill cards; no card reaches you, so it is disruption, not a tutor)
- Infernal Darkness — mld: exclude (every land (or every nonbasic land) produces only one kind of mana; definition: 'change what mana is produced by four or more lands per player')
- Blood Moon — mld: exclude (named as mass land denial in WotC's 'Introducing Commander Brackets Beta' (2025-02-11))
- Dark Supplicant — tutor: exclude (searches your library (with other zones) for a nonland card that you get; the strict pattern misses the 'graveyard, hand, and/or library' or 'library and graveyard' wording)
- Back to Basics — mld: exclude (keeps every nonbasic land tapped, the same scope as Blood Moon, which WotC names; definition: 'keep lands tapped')
- Jester's Cap — tutor: keep (searches another player's library only to exile or mill cards; no card reaches you, so it is disruption, not a tutor)
- Ecological Appreciation — tutor: exclude (searches your library (with other zones) for a nonland card that you get; the strict pattern misses the 'graveyard, hand, and/or library' or 'library and graveyard' wording)
- Storm Cauldron — mld: exclude (returns every land tapped for mana to its owner's hand; definition: 'regularly ... bounce lands')
- Doomsday — tutor: exclude (searches your library (with other zones) for a nonland card that you get; the strict pattern misses the 'graveyard, hand, and/or library' or 'library and graveyard' wording)
- Denying Wind — tutor: keep (searches another player's library only to exile or mill cards; no card reaches you, so it is disruption, not a tutor)
- Myr Incubator — tutor: keep (exiles artifact cards from your library to make tokens; no card reaches you)
- Reality Twist — mld: exclude (changes the mana every basic-typed land produces; definition: 'change what mana is produced by four or more lands per player')
- Invasion of Arcavios // Invocation of the Founders — tutor: exclude (searches your library (with other zones) for a nonland card that you get; the strict pattern misses the 'graveyard, hand, and/or library' or 'library and graveyard' wording)
- Chandra, Heart of Fire — tutor: exclude (searches your library (with other zones) for a nonland card that you get; the strict pattern misses the 'graveyard, hand, and/or library' or 'library and graveyard' wording)
- Runed Crown — tutor: exclude (searches your library (with other zones) for a nonland card that you get; the strict pattern misses the 'graveyard, hand, and/or library' or 'library and graveyard' wording)
- Magus of the Moon — mld: exclude ('Nonbasic lands are Mountains', the same text as Blood Moon, which WotC names as mass land denial)
- Arachnus Spinner — tutor: exclude (searches your library (with other zones) for a nonland card that you get; the strict pattern misses the 'graveyard, hand, and/or library' or 'library and graveyard' wording)
- Bitter Ordeal — tutor: keep (searches another player's library only to exile or mill cards; no card reaches you, so it is disruption, not a tutor)
- Catch // Release — mld: keep (each player (or opponent) sacrifices one land; the WotC definition requires several lands, or four or more per player)
- Haunting Echoes — tutor: keep (searches another player's library only to exile or mill cards; no card reaches you, so it is disruption, not a tutor)
- Emrakul, the Promised End — extra_turn: keep (gives an opponent the extra turn as a drawback; the bracket category is extra turns for yourself)
- Burning of Xinye — mld: exclude (target opponent destroys four of their lands; definition: destroy 'four or more lands per player')
- Cyclone Summoner — mld: keep (destroys or bounces all permanents except lands; lands are spared, so it is not land denial)
- Grim Reminder — tutor: keep (reveals a card and leaves it in the library; no card reaches you)
- Rootwater Thief — tutor: keep (searches another player's library only to exile or mill cards; no card reaches you, so it is disruption, not a tutor)
- Ritual of Subdual — mld: exclude (every land (or every nonbasic land) produces only one kind of mana; definition: 'change what mana is produced by four or more lands per player')
- Neverending Torment — tutor: keep (searches another player's library only to exile or mill cards; no card reaches you, so it is disruption, not a tutor)
- Elesh Norn // The Argent Etchings — mld: keep (destroys or bounces all permanents except lands; lands are spared, so it is not land denial)
- From the Ashes — mld: keep (each destroyed land is replaced by a basic land; the WotC definition covers denial 'without replacing them')
- Gate to the Afterlife — tutor: exclude (searches your library (with other zones) for a nonland card that you get; the strict pattern misses the 'graveyard, hand, and/or library' or 'library and graveyard' wording)
- Selective Memory — tutor: keep (exiles cards from your own library with no way to use them (deck thinning); no card reaches you)
- Contamination — mld: exclude (every land (or every nonbasic land) produces only one kind of mana; definition: 'change what mana is produced by four or more lands per player')
- Elspeth Tirel — mld: keep (destroys or bounces all permanents except lands; lands are spared, so it is not land denial)
- Hokori, Dust Drinker — mld: exclude (lands don't untap during their controllers' untap steps; definition: 'keep lands tapped')
- Manipulate Fate — tutor: keep (exiles cards from your own library with no way to use them (deck thinning); no card reaches you)
- Naked Singularity — mld: exclude (changes the mana every basic-typed land produces; definition: 'change what mana is produced by four or more lands per player')
- Jester's Mask — tutor: keep (picks cards from an opponent's library for that opponent's hand; disruption, no card reaches you)
- Mungha Wurm — mld: keep (restricts only its controller's untapping; denies no other player's lands)
- Hurloon Shaman — mld: keep (each player (or opponent) sacrifices one land; the WotC definition requires several lands, or four or more per player)
- Head Games — tutor: keep (picks cards from an opponent's library for that opponent's hand; disruption, no card reaches you)
- Akki Blizzard-Herder — mld: keep (each player (or opponent) sacrifices one land; the WotC definition requires several lands, or four or more per player)
- Tremble — mld: keep (each player (or opponent) sacrifices one land; the WotC definition requires several lands, or four or more per player)
- Boonweaver Giant — tutor: exclude (searches your library (with other zones) for a nonland card that you get; the strict pattern misses the 'graveyard, hand, and/or library' or 'library and graveyard' wording)
- Supreme Inquisitor — tutor: keep (searches another player's library only to exile or mill cards; no card reaches you, so it is disruption, not a tutor)
- Boldwyr Heavyweights — tutor: keep (only opponents may search; no card reaches you)
- Aether Searcher — tutor: exclude (searches your library (with other zones) for a nonland card that you get; the strict pattern misses the 'graveyard, hand, and/or library' or 'library and graveyard' wording)
- Extract — tutor: keep (searches another player's library only to exile or mill cards; no card reaches you, so it is disruption, not a tutor)
- Foresight — tutor: keep (exiles cards from your own library with no way to use them (deck thinning); no card reaches you)
- Hide // Seek — tutor: keep (searches another player's library only to exile or mill cards; no card reaches you, so it is disruption, not a tutor)
- Eon Frolicker — extra_turn: keep (gives an opponent the extra turn as a drawback; the bracket category is extra turns for yourself)
- Scourglass — mld: keep (destroys or bounces all permanents except lands; lands are spared, so it is not land denial)
- Mana Vortex — mld: exclude (each player sacrifices a land every upkeep; definition: 'regularly destroy' lands)
- Razing Snidd — mld: keep (each player (or opponent) sacrifices one land; the WotC definition requires several lands, or four or more per player)
- Mishra, Artificer Prodigy — tutor: exclude (searches your library (with other zones) for a nonland card that you get; the strict pattern misses the 'graveyard, hand, and/or library' or 'library and graveyard' wording)
- Rising Waters — mld: exclude (lands don't untap during their controllers' untap steps; definition: 'keep lands tapped')
- Verdant Crescendo — tutor: exclude (searches your library (with other zones) for a nonland card that you get; the strict pattern misses the 'graveyard, hand, and/or library' or 'library and graveyard' wording)
- Sadistic Sacrament — tutor: keep (searches another player's library only to exile or mill cards; no card reaches you, so it is disruption, not a tutor)
- Yawning Fissure — mld: keep (each player (or opponent) sacrifices one land; the WotC definition requires several lands, or four or more per player)
- Life's Finale — tutor: keep (searches another player's library only to exile or mill cards; no card reaches you, so it is disruption, not a tutor)

## Cross-checks
- Timeline cards ever listed: 65 names -> 65 oracle cards found.
- Scryfall `game_changer` now: 53 cards, all in the timeline.
- Legality-change cards: 11 names -> 11 oracle cards.
- Pilot v1 (2026-12-05, name-based, no legality-change or category rule): 26,111 names, 534 RL.
- No problems.
