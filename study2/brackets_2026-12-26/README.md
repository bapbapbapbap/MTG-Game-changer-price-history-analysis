# Bracket card lists (2026-12-26)

Card lists that turn the Commander bracket rules (Wizards of the Coast, Commander Brackets Beta Update, December 14, 2026) into lists, for study 2. Card names and Scryfall oracle ids only; no prices.

| File | What it is | Source |
|---|---|---|
| `game_changers.csv` | 59 Game Changers with Wizards' category (`wotc_category`: Disruption 17, Tutors 15, Permanent Fast Mana 12, Resource Advantage 11, Combo Pieces 4) | Scryfall `is:gamechanger`; categories from the December 14 announcement |
| `mass_land_denial.csv` | 122 cards (116 legal) | Scryfall Tagger `otag:mass-land-denial` (community-curated; Wizards publishes no list), plus 5 by the even standard (`add_even_standard.py`) |
| `extra_turns.csv` | Cards that grant or stop extra turns, classified by what happens after use (graveyard, exiles itself, shuffles in, returns to hand, repeats) | Scryfall Tagger `otag:extra-turn` plus oracle text "extra turn"; classification by hand from rules text |
| `fast_mana.csv` | 63 cards (Irencrag Feat added by `add_even_standard.py`; scan rebuild pending, see below) by the Lotus Petal rule: at least one mana ahead on the turn played, one-shot cards count. `tier` = unconditional or conditional; `named_by_community` gives the sources that name the card | Scan of every Commander card in the 2026-12-06 Scryfall bulk (`petal_scan.py`), then a hand pass; Mana Drain and Mana Sculpt included, Scattering Stroke excluded, by the author's call |
| `edhrec_early_combos.csv` | 100 early-game two-card combos with EDHREC's bracket marks (inclusion rates left out) | Parsed from a saved copy of edhrec.com/combos/early-game-2-card-combos (data from Commander Spellbook and EDHREC's combo vote) |
| `commander_banned.csv` | 81 cards banned in Commander | Scryfall `banned:commander` |
| `comprehensive_banlist.csv` | The comprehensive banlist: 347 cards, each with its status in Brackets 1–5 (`banned`, `cap:<rule>`, `legal`), which lists it comes from (Game Changers with Wizards' category; fast mana tagged), and how many listed combo pairs it is in. 307 are restricted somewhere; 40 are fast mana legal in every bracket | `build_comprehensive.py` from the files above; reading rules in the script's docstring |
| `comprehensive_counts.csv` | Cards banned, cards capped and pairs banned per bracket | `build_comprehensive.py` |
| `combo_pairs_banned_B1_B3.csv` | 4,009 two-card pairs banned together in Brackets 1–3, flagged infinite / wins and whether the pair is new (neither card already banned) in B1 and B3 | `spellbook_two_card_pairs.csv` via `build_comprehensive.py` |
| `spellbook_two_card_pairs.csv` | Every Commander-legal two-card combo in Commander Spellbook, flagged infinite / wins | `spellbook_pairs.py`, run on the laptop; raw file under `data/raw/commanderspellbook/`, manifest in `data/manifests/` |

Scripts: `pull.py` (Game Changers, mass land denial, extra turns), `classify.py` (extra-turn classes), `fastmana_pull.py` / `fastmana_classify.py` (first candidate pass), `petal_scan.py` (full scan; run from the repo root with the Scryfall bulk on disk). `build_comprehensive.py` (comprehensive banlist; rerun after `spellbook_pairs.py` to fold the full pair list in), `spellbook_pairs.py` (laptop only).

Comprehensive banlist counts (cards banned / capped / pairs banned): B1 and B2 268 / 39 / 4,009, B3 221 / 86 / 4,009, B4 197 / 59 / 0, B5 81 / 0 / 0. Fast mana legal in Bracket 1: 40 cards (21 with no setup). Pairs not already covered by a banned card: 3,791 in B1–B2, 3,887 in B3. Infinite only: 2,912; infinite or win: 3,025. 2,309 distinct cards sit in a banned pair, 2,230 of them on no other list. Main pair count uses every two-card combo because the December 14 text says "no two-card combos" without "infinite".

Reading rules that are Claude's, for sign-off: mass land denial = Scryfall Tagger's list; an extra-turn card counts if it can give its controller a turn (opponent-only and turn-stopping cards excluded); in B1–B3 one such card is allowed (two could be cast in one game, even self-exiling ones), and a card that can give a second turn by itself is banned: it repeats, returns to hand, or shuffles itself back in (Nexus of Fate, Beacon of Tomorrows) (Wizards: "more than one extra-turn card" breaks the rule).

## Even standard (2026-12-26)

One bar for every list, taken from the panel's own reasoning (December 14 article): Gemstone Caverns counts as Permanent Fast Mana because it is "a Chrome Mox" in "75% of games", and Mox Opal because in decks built around it it is "not that different from a Mox."

- **Fast mana, conditional:** a card counts if, in a deck built around it, it plays like its no-setup twin (Petal math: at least one mana ahead) in at least 75% of games, judged on the turn it would normally be played, by turn 4 at the latest. Sensitivity: turn 3 and turn 5. Under this rule Scattering Stroke stays out (the clash is a coin flip), Mana Drain and Mana Sculpt stay in, and Temple of the False God and Shrine of the Forsaken Gods drop (never ahead by turn 4).
- **Mass land denial:** a card counts if it keeps lands tapped, changes their mana, or makes players lose them for as long as it stays (Tagger's Static Orb / Winter Orb / Choke / Pox class). One-turn effects and enters-tapped hosers stay out.

**Scan rebuild pending.** `petal_scan.py` misses four wordings ("Add seven {R}", "Add X mana ... where X is", abilities where "Add" is not the first word, "add ... instead") and never models Treasure, untapping lands, or mana doublers. Known misses that pass the bar include Burnt Offering, Metamorphosis, Food Chain, Nykthos, Three Tree City, Urza's Tower / Mine / Power Plant, Ugin's Labyrinth, Castle Garenbrig, Xenagos the Reveler, Carpet of Flowers, High Tide; the full pass replaces the conditional tier.
