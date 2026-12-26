# Bracket card lists (2026-12-26)

Card lists that turn the Commander bracket rules (Wizards of the Coast, Commander Brackets Beta Update, December 14, 2026) into lists, for study 2. Card names and Scryfall oracle ids only; no prices.

| File | What it is | Source |
|---|---|---|
| `game_changers.csv` | 59 Game Changers; the 12 Permanent Fast Mana flagged | Scryfall `is:gamechanger`; Permanent Fast Mana from the December 14 announcement |
| `mass_land_denial.csv` | 117 cards (111 legal) | Scryfall Tagger `otag:mass-land-denial` (community-curated; Wizards publishes no list) |
| `extra_turns.csv` | Cards that grant or stop extra turns, classified by what happens after use (graveyard, exiles itself, shuffles in, returns to hand, repeats) | Scryfall Tagger `otag:extra-turn` plus oracle text "extra turn"; classification by hand from rules text |
| `fast_mana.csv` | 62 cards by the Lotus Petal rule: at least one mana ahead on the turn played, one-shot cards count. `tier` = unconditional or conditional; `named_by_community` gives the sources that name the card | Scan of every Commander card in the 2026-12-06 Scryfall bulk (`petal_scan.py`), then a hand pass; Mana Drain and Mana Sculpt included, Scattering Stroke excluded, by the author's call |
| `edhrec_early_combos.csv` | 100 early-game two-card combos with EDHREC's bracket marks (inclusion rates left out) | Parsed from a saved copy of edhrec.com/combos/early-game-2-card-combos (data from Commander Spellbook and EDHREC's combo vote) |
| `commander_banned.csv` | 81 cards banned in Commander | Scryfall `banned:commander` |

Scripts: `pull.py` (Game Changers, mass land denial, extra turns), `classify.py` (extra-turn classes), `fastmana_pull.py` / `fastmana_classify.py` (first candidate pass), `petal_scan.py` (full scan; run from the repo root with the Scryfall bulk on disk). Still missing: the full two-card combo list from Commander Spellbook.
