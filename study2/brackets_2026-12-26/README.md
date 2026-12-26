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
| `comprehensive_banlist.csv` | The comprehensive banlist: 302 cards, each with its status in Brackets 1–5 (`banned`, `cap:<rule>`, `legal`), which lists it comes from, and how many listed combo pairs it is in | `build_comprehensive.py` from the files above; reading rules in the script's docstring |
| `comprehensive_counts.csv` | Cards banned, cards capped and pairs banned per bracket | `build_comprehensive.py` |
| `combo_pairs_banned_B1_B3.csv` | 4,009 two-card pairs banned together in Brackets 1–3, flagged infinite / wins and whether the pair is new (neither card already banned) in B1 and B3 | `spellbook_two_card_pairs.csv` via `build_comprehensive.py` |
| `spellbook_two_card_pairs.csv` | Every Commander-legal two-card combo in Commander Spellbook, flagged infinite / wins | `spellbook_pairs.py`, run on the laptop; raw file under `data/raw/commanderspellbook/`, manifest in `data/manifests/` |

Scripts: `pull.py` (Game Changers, mass land denial, extra turns), `classify.py` (extra-turn classes), `fastmana_pull.py` / `fastmana_classify.py` (first candidate pass), `petal_scan.py` (full scan; run from the repo root with the Scryfall bulk on disk). `build_comprehensive.py` (comprehensive banlist; rerun after `spellbook_pairs.py` to fold the full pair list in), `spellbook_pairs.py` (laptop only).

Comprehensive banlist counts (cards banned / capped / pairs banned): B1 and B2 261 / 41 / 4,009, B3 214 / 88 / 4,009, B4 192 / 59 / 0, B5 81 / 0 / 0. Pairs not already covered by a banned card: 3,791 in B1–B2, 3,887 in B3. Infinite only: 2,912; infinite or win: 3,025. 2,309 distinct cards sit in a banned pair, 2,237 of them on no other list. Main pair count uses every two-card combo because the December 14 text says "no two-card combos" without "infinite".

Reading rules that are Claude's, for sign-off: mass land denial = Scryfall Tagger's list; an extra-turn card counts if it can give its controller a turn (opponent-only and turn-stopping cards excluded); in B1–B3 one such card is allowed and a card that repeats on its own is banned (Wizards: "more than one extra-turn card" breaks the rule).
