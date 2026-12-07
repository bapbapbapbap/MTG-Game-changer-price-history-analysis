# Knowledge log (feeds prereg item 18)

Append-only. One line for every exposure to outcome data (prices, sales, directional claims about
in-study cards) before the prereg is frozen: date, who saw it, what was seen, and where.

## Before the repo existed (design work up to Dec 5 2026)
- 2026-12-05 · chud + Claude (design sessions) · Gaea's Cradle current Goldfish prices: WCD 1999 ≈ $157, Urza's Saga ≈ $838 · MTGGoldfish
- 2026-12-05 · chud + Claude · Judge foil Gaea's Cradle: Goldfish $2,990; dealer asks $6,500–9,500; graded eBay sales 2023–24 $1,825–3,299; 4 graded eBay sales Nov 2023–Mar 2024 · Goldfish, dealers, eBay/PriceCharting
- 2026-12-05 · chud + Claude · Directional claim: TCGplayer price-trend posts (Mar 2025) say listed cards rose after the Feb 11 launch · TCGplayer articles
- 2026-12-05 · chud + Claude · Anecdotes of banned cards rising (Oko, Field of the Dead) · StarCityGames
- 2026-12-05 · chud + Claude · Mota (2026) reprint effect sizes. Different data, but it shapes expectations.
- standing · chud · General knowledge of the MTG market as an active player and collector. Price moves of specific cards around list events: **none recalled** (stated 2026-12-06).
- within ~2 years before 2026-12-06, date not recalled · chud · Smothering Tithe at about $50, checked to see the gain on his own copy bought at about $7; not tied to any list event · personal check (printing and site not recalled)
- standing · chud · Player position: has described Game Changers as soft-banned by convention; cut Worldly Tutor and Rhystic Study from his The Ur-Dragon and Estrid, the Masked decks, but still runs Game Changers in other decks; would like Rhystic Study banned · personal (stated 2026-12-06)
- standing · chud · Holdings: owns in-study cards, including Rhystic Study (in trade binder); trades singles · personal (stated 2026-12-06)

## Since the repo was created
- 2026-12-06 · chud · eBay Product Research summaries and charts for the 66 ever-listed Game Changers were on screen during the hand-saves; not studied · eBay Seller Hub

- 2026-12-07 · chud · EDHREC (Amendment 1, A8): no inclusion numbers or deck counts recalled for any in-study card; uses EDHREC mainly for its "similar cards" view, not as a deck template · own play (stated 2026-12-07)

- 2026-12-07 · chud + Claude (phase-D session) · step 2 data check (`analysis/diagnose_d.py`): pre-treatment weekly prices of Game Changers before 2024-12-10, as ratios to each card's peak, no dollar levels — the 12 largest peak-to-trough declines (Imperial Seal 0.999, Yuriko 0.959, Narset 0.925, Sway of the Stars 0.920, Grand Arbiter Augustin IV 0.918, Winota 0.886, Urza 0.875, Ad Nauseam 0.863, Mana Vault 0.846, Glacial Chasm 0.836, Vorinclex 0.829, Jin-Gitaxias 0.815), per-printing ratios at peak and trough for Imperial Seal, Yuriko and Narset, and that Notion Thief / Yuriko / Narset set the floor and Gaea's Cradle / Mishra's Workshop / The Tabernacle the ceiling. Also the step 2 rule outputs F $1.23, C $3,162.31, d 0.999 and the strata edges. Purpose: the troughs cluster in Aug–Nov 2023; a follow-up aggregate check (`analysis/diagnose_glitch.py`: 371 of 912,822 pre-treatment printing-days flagged, no day above 2%) found no source-wide fault — the cluster matches the Commander Masters reprint (Aug 2023) and printings entering or leaving v. No post-treatment price seen · terminal output (stated 2026-12-07)

## Recovered after the freeze
- 2026-12-06 · chud · Prior expectations, written after the eBay hand-saves above (pages on screen, not studied): expected the list to raise demand and prices a lot; believes prices have not uniformly jumped, and some probably fell with reprints; believes the list now works as a soft ban by convention (he no longer brews with listed cards online unless building with best-in-slot everything). · own play and observation
  - Provenance: written by chud on 2026-12-06 before the freeze, in his local copy. A git autostash conflict kept it out of the frozen commit (d19d24b, tag `prereg-v1`). Recovered unchanged from that stash on 2026-12-06 and logged in `prereg/DEVIATIONS.md`.
