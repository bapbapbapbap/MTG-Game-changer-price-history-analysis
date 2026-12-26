# Study 2 — chud's rhetoric, with the evidence behind it (collected 2026-12-26)

Working notes for the next paper. Section 1 is chud's claims, in his words where possible. Section 2 is what the data and sources show for each one. Section 3 lists where a claim is weak, each noted once. Data: `study2/brackets_2026-12-26/` (scripts beside each list). The living copy of these notes is the mtg project doc `claude/study2-rhetoric-and-evidence.md`.

## 1. The claims (chud's)

**Brackets are formats.**
- "A format is a set of legal cards. Rhystic Study is banned in Brackets 1 and 2, counts against the Game Changer cap in 3 and 4, and is fully legal in 5. Different sets of legal cards make different formats, and the list that decides them is a banlist."
- "'Brackets aren't enforced.' Neither is the banlist: a banned card has always been legal if the table agrees."
- "When the panel declined to ban Rhystic Study, it was already banned in two formats and soft banned in another."
- Opening line: "Congratulations to Wizards on designing five official Commander formats."

**The ask.** Make our own "comprehensive banlist" that interprets the Game Changer and bracket rules into card lists per bracket, and goad Wizards into publishing its internal list. Wizards should be upfront that the bracket rules are formats. This is maybe the center of the next paper's rhetoric.

**The format map chud proposes (final version so far).** Four formats:
- *Kitchen table* = Brackets 1 and 2 ("both kitchen table magic"). Game Changers banned.
- *Battlecruiser* = Bracket 3. At most three Game Changers "from the comprehensive list."
- *EDH* = "EDH before splitting, most akin to Bracket 4."
- *cEDH* = Bracket 5. "There isn't bracket 5 decks that aren't cEDH." "5 doesn't exist, it's just 6, which is cEDH."

**Wizards is fracturing EDH.** "They're wrong to try and fracture EDH" with unlimited Game Changers but no more than three fast mana in 4, and also 5.

**The panel already bans and unbans by bracket.** The panel has said it's willing to ban cards that upset cEDH (Dack Fayden, Helping Hand). It said Fayden wasn't worrying enough, then unbanned Griselbrand — as a Game Changer, so legal only in the higher brackets.

**Every bracket officially gets fast mana.** "Every bracket gets at least 1 fast mana piece officially. We'll have to make a fast mana list."

**Fast mana, defined.** "Anything that's Lotus Petal math or better." Mana Drain is fast mana. Mana Sculpt is fast mana, because every deck that runs it will trivially satisfy its condition. Scattering Stroke is not. Crystal Vein is fast mana.

**Extra turns.** The concern is "any extra turn spell that doesn't exile itself," especially.

**Method.** "See community standards for agreed upon lists of all these categories. The community doesn't hide."

**On study 1.** "If our shit is failing validity measures, we need a better design." A toy ban is needed to discuss bans; Jeweled Lotus is the example (E10). Personal positions, already in the paper's competing-interests statement: ban Rhystic Study; leave Jeweled Lotus banned.

## 2. Evidence collected

**Wizards publishes no list for most of the rules.** The December 14, 2026 brackets update gives no definition or official list of mass land denial cards and no official list of two-card combos (magic.wizards.com, Commander Brackets Beta Update, December 14, 2026). But EDHREC's community combo-vote data is made available to the Commander Format Panel (EDHREC, "Introducing the Commander Bracket Combo Vote"). The panel works from a list it doesn't publish: "publish what you already use."

**Most of the banlist is unwritten.** Of the top 100 early-game two-card combos on EDHREC, 96 contain no Game Changer. Under the December 14 rules those pairs are out of Brackets 1–3 by the combo rule alone, and no published list names them. (`edhrec_early_combos.csv`, parsed from chud's saved EDHREC page.)

**Partial unbans are routine.** Study 1 counts six cards unbanned straight onto the Game Changers list, plus Biorhythm (February 2026). Griselbrand and Sylvan Primordial (December 14, 2026) were unbanned as Game Changers. Nine partial unbans: legal in some brackets and not others.

**Fast mana by Lotus Petal math** (`fast_mana.csv`; all 32,734 Commander cards in the December 6 Scryfall file scanned; rule = at least one mana ahead on the turn played, one-shot cards count):
- 35 cards pass with no setup (27 legal, 8 banned); 27 pass conditionally, including Mana Drain and Mana Sculpt by chud's call.
- 20 legal no-setup cards are on no list, so they are allowed in every bracket, Bracket 1 included: Sol Ring, Lotus Petal, both Spirit Guides, Dark Ritual and nine other rituals, Tinder Wall, City of Traitors, Crystal Vein, Scorched Ruins, Lake of the Dead.
- 5 of Wizards' 12 "Permanent Fast Mana" cards fail the no-setup test: Gaea's Cradle, Serra's Sanctum, Gemstone Caverns, Mox Amber, Mox Opal.
- Lotus Petal is a permanent that makes mana for zero and is not on the "Permanent Fast Mana" list.
- Mana Drain is a Game Changer (out of Brackets 1–2); Mana Sculpt does the same with a Wizard and is legal in every bracket.

**The panel and cEDH.** Dack Fayden, Helping Hand avoided a ban; the panel will watch its competitive impact and may make it a Game Changer later (coopboardgames.com summary of the December 14 update). Verhey cited the Flash ban as precedent for action that helps Bracket 5 (EDHREC, "How Does the Commander Update Affect cEDH?"). Card Kingdom: the panel isn't interested in cutting cards with broad casual appeal to suit cEDH. A panel that bans for one bracket and not another is running separate formats.

**Rhystic Study.** About 30% of survey respondents backed a ban (about 50% counting neutral); the panel has no plans to act.

**Other lists in hand:** Game Changers (59, with the 12 Permanent Fast Mana flagged), mass land denial (117, Scryfall Tagger), extra turns (54 legal cards that grant one, classified by how they come back: 16 to the graveyard, 8 repeat from the battlefield, 2 return to hand, 2 shuffle in, 12 exile themselves), Commander banlist (81).

**Still missing:** the full two-card combo list (Commander Spellbook; `backend.commanderspellbook.com` is blocked in Claude's sessions until allowed under Settings > Capabilities). EDHREC's vote results are not publicly released; asking EDHREC directly is an option.

## 3. Weak points (each flagged once)

- **Format count.** Under the December 14 rules, Brackets 1 and 2 have identical deck rules, and Bracket 5 has no restrictions, the same pool cEDH uses. By card legality: four pools (1+2, 3, 4, 5). chud's four-format map matches this count.
- **Definition.** Combos ban pairs and the caps limit counts, so "a set of legal cards" doesn't cover them. "A set of legal decks" does (Vintage's restricted list is the precedent). Claude's suggestion, not chud's.
- **"No Bracket 5 decks that aren't cEDH."** Per EDHREC's summary, Wizards says the new Bracket 5 includes cEDH but not every Bracket 5 deck is cEDH. Naming the open format by its rule (Wizards' "Unlimited") avoids the fight.
- **"EDH before splitting" = Bracket 4.** Pre-split EDH was banlist-only, which is Bracket 5's pool; Bracket 4 adds caps EDH never had.
- **Names.** Wizards already uses "Battlecruiser" for Bracket 2 and "Clash" for Bracket 3.
- **"Cards hold their prices because price history is resilient."** Study 1 doesn't show prices held: effects below about 14–21% were out of reach and the positive control failed. Phrase as "if prices held, here's why." A mechanism that fits the format argument (untested): one copy serves Brackets 3–5 and players move between brackets, so the split doesn't split ownership.
