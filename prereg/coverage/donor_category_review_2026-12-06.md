# Category review for the donor frame (PREREG 13e), 2026-12-06

Reviewer: Claude (phase-D session). Inputs: the match and near-miss lists from the
2026-12-06 Scryfall bulk (oracle text only). No price was visible at any point.

## Definitions checked against
WotC, "Introducing Commander Brackets Beta" (2025-02-11), the source of the three categories:
- **Mass land denial:** cards that destroy, exile, or bounce several lands, keep lands tapped, or
  change what mana four or more lands per player produce, without replacing them. Named examples:
  Armageddon, Ruination, Sunder, Winter Orb, Blood Moon.
- **Tutors:** "tutors (for things other than lands)". No fuller definition. Read here as a card
  that searches a library and gives you a nonland card (to hand, battlefield, graveyard, top of
  library, or exile you can use).
- **Extra turns:** named only as a category. Read as cards that give you extra turns.

## Rule for corrections (13e)
Only plain fits or plain misfits, by the card's own text. Gray cases stay as the pattern left them.
Examples: Bribery or Praetor's Grasp give you a card from an opponent's library and stay matched.
Destroying all of one basic type (Flashfires, Tsunami) or a one-time tap stays unmatched.
Popularity lists (tutor staples, EDHREC) were not used: they measure demand and are not in the prereg.

## Method note
The first MLD near-miss net needed an action verb, so it could not catch the definition's
"change what mana lands produce" clause (Blood Moon, "Nonbasic lands are Mountains", was missing).
A second net for mana-changing text was added to `scrapers/donor_frame.py` (review aid only; it
excludes nothing) before the review was finished.

## Rounds
- Round 1: all extra-turn and tutor matches and near-misses; MLD matches; MLD near-misses from the first net. 53 corrections.
- Round 2 (after the rerun with the second net): all 368 MLD near-misses. 6 more corrections. Review closed.

## Corrections
`donor_category_corrections.csv`, one row per card, each with its reason.
