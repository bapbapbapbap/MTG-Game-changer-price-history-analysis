# Commander's Game Changers List and Card Prices

**A preregistered test**

Jacob Hadjiyanis

December 2026 · ORCID [0009-0003-3482-9888](https://orcid.org/0009-0003-3482-9888)

## Abstract

In February 2025, Wizards of the Coast began calling certain Magic: The Gathering cards Game Changers, a label that limits which Commander decks may play them. In a study registered before any outcome was analyzed, I asked whether being listed affects a card's paper price. I compared listed cards with randomly drawn unlisted cards, each against its own baseline year, and tested the effects against a smallest effect of interest, Δ, half the gap between what stores charge and pay: +25.4% up and −20.3% down. The method failed its registered validation: it did not detect the price drop after reprints. In the registered models, the effect of an addition, the net change for cards added then removed, and the difference over a card's whole time on the list were each smaller than Δ, and no registered hypothesis test rejected zero. That is not a finding of no effect. Over their whole time on the list, listed cards stood 10.6% above their baseline relative to unlisted cards (95% interval −0.1% to +22.2%, p = 0.051), and a registered permutation check rejects zero. The gap survives controls for the market, play in other formats, price level and reprint timing, but at fake dates before the list existed the same cards stood 8.5% above their baseline, and the design cannot separate the two. Variation between kinds of card was neither shown nor ruled out. Effects below about 14% to 21%, effects of removal, and effects on actual sale prices were beyond these tests.

## 1. Question

On February 11, 2025, Wizards of the Coast published a list of Magic: The Gathering cards it calls Game Changers: cards that, it says, warp games of Commander. The list is part of Wizards' bracket system, in which players agree on how strong their decks should be. Of the five brackets, the lowest two allow no Game Changers, the third allows up to three, and the top two allow any number (Wizards of the Coast 2025a). No card's text was changed.

This paper asks whether being on the list affects a card's price.

There are reasons to expect an effect in either direction. A card that fewer decks may play is needed by fewer players. A card that its maker names among the strongest in the format may be wanted by more. Labels can move prices in this market: Hughes (2022) finds that cards designated rare sell for more than cards that do the same thing without the designation.

I filed the hypotheses, sample, models and decision rules before analyzing any outcome. Section 2 describes them, section 3 gives the results, section 4 asks whether the one difference they found can be credited to the label, section 5 sets out where the tests could have missed an effect, and section 6 says what it would take to find out.

## 2. What I tested

### 2.1 The list and its changes

I rebuilt the list's membership from Wizards' announcements. Four updates fall inside the data.

| Date | Added | Removed | Unbanned onto the list |
|---|---|---|---|
| February 11, 2025 (launch) | 40 | 0 | 0 |
| April 22, 2025 | 18 | 2 | 5 |
| October 21, 2025 | 0 | 10 | 0 |
| February 9, 2026 | 1 | 0 | 1 |

A fifth update, on December 14, 2026, came nine days after the data end. The list launched together with the brackets, so launch effects cannot be told apart from the effect of the bracket system. The six cards unbanned straight onto the list became legal and became Game Changers on the same day, and they are left out of every test of additions. When one of them, Sway of the Stars, came off the list in October 2025, only the label changed, so its removal counts as a removal; a registered variation leaves it out.

### 2.2 Registration

The hypotheses, sample, models and decision rules were frozen and filed with the Open Science Framework on December 6, 2026, before any outcome was analyzed (https://osf.io/2mucp). The plan follows the template of van den Akker et al. (2021) for secondary data, and it includes a log of every relevant price that I or the AI assistant had already seen. Δ is the smallest effect of interest, defined in section 2.7.

- **H1.** Status has some effect in the weeks after an announcement.
- **H2.** The effect varies with card characteristics.
- **H3.** The average effect of an addition is below +Δ.
- **H4.** For cards added and later removed, the net change is zero (H4a) or within ±Δ (H4b).
- **H6.** Over a card's whole time on the list, the average effect is zero (H6a) or below +Δ (H6b).

H5, on sales volume, was made exploratory before the plan was frozen.

Before the freeze I expected the effect to vary with card characteristics and expected no clear positive effect once the rest of the market was controlled for. H2, H3 and H6b test those expectations.

### 2.3 Data

**Prices.** MTGGoldfish publishes a daily paper price for each printing and finish of a card. On December 5, 2026, I collected the full history of all 65 cards that had ever been listed, plus Lutri, the Spellchaser, which was unbanned in February 2026 without being listed (Appendix B). That day is the end of the data for every series. A weekly price is the median of at least three daily prices. Serialized cards, judge gifts and masterpiece-series printings were set aside for a separate analysis, because their listed prices are often stale, and printings that are not tournament legal were excluded.

**Play outside Commander.** Some listed cards are also played in 60-card formats, where the list has no force. I measured that demand as the share of top-8 decks on MTGTop8 containing the card over the trailing four weeks, summed over six formats ("60-card play").

**Other sources.** Scryfall supplied legality, Reserved List status, and reveal and release dates. eBay Product Research supplied weekly sales counts, saved by hand one card at a time. PriceCharting supplied individual sales, and MTGJSON supplied booster contents.

### 2.4 Comparison cards

Listed cards were compared with "donors," cards that had not been on the list. The pool was every Commander-legal card first printed before February 2024 whose legality had not changed since 2023. I excluded extra-turn cards, nonland tutors and mass land denial, which the bracket rules restricted separately on the same days. That left 25,560 cards.

From these, 124 donors were drawn at random within strata of price and Reserved List status. Every comparison had at least 39 usable donors in each of two market segments, Reserved List and not. A donor was usable only if its price before the event lay inside the range of the listed cards, $1.23 to $3,162.31. The registered screen that was meant to do this before the draw had almost no effect, because it depended on the worst past price decline among listed cards and one implausible price for Imperial Seal set that at 99.9%. I ran it as written.

### 2.5 Windows

Each update has its own calendar. The nine weeks before it are the lead window, where anticipation would show, and up to 52 weeks before that are the baseline. The window after it closes before the next update's lead window opens, so that each contains exactly one update: 17 weeks for April 2025, 6 for October 2025 and 35 for February 2026.

Reprints also move prices. Any week from 63 days before a reprint's reveal to 30 days after its release was removed, for listed cards and donors alike. Cards whose event fell inside such a period, or that had fewer than nine baseline weeks left, were dropped from that update. This left 18 additions and 9 removals, 10 cards that were both added and removed, and 58 cards for the analysis of whole time on the list.

### 2.6 Models

The short-window model is a stacked difference-in-differences regression (Cengiz et al. 2019) of the log weekly price:

log P = printing × update effects + week × update × segment effects + Lead + Post + Post × moderators + 60-card play

Printing effects compare each printing only with itself. Week effects remove whatever donors in the same segment did that week, which is how the rest of the market is controlled for. Additions and removals have separate terms. The moderators are price before the event, foil, Reserved List status and earlier 60-card play. Every card carries the same total weight, however many printings it has.

H4 compares the weeks before a card's addition with the weeks after its removal. H6 compares the weeks before an addition with the card's time on the list, up to its first reprint, its removal or the end of the data.

Because few cards are treated, p-values and intervals come from a wild cluster restricted bootstrap by card, with Webb weights and 9,999 draws (MacKinnon and Webb 2017; Roodman et al. 2019). Tests use α = .05, and H2 is corrected across its terms (Benjamini and Hochberg 1995). Effects are reported as percentages.

**What an estimate measures.** Each estimate is the average log price of listed cards over a window, minus their average over their baseline year, minus the same difference for donors over the same weeks. Anything about a card that does not change, such as how strong it is or how much more it costs than other cards, drops out. An estimate measures the label only if listed cards would otherwise have kept the relation to donors that they had over their baseline year. An estimate does not say when, within the two windows, a difference arose.

### 2.7 Smallest effect of interest

A quoted price is only pinned down to within the gap between what stores charge and what they pay. Δ is half that gap, the usual one-way cost of trading (Roll 1984), taken as the median over 200 printings outside the study. They were drawn in an order fixed in advance from 2,503 eligible printings of cards that were never listed and were first printed after February 2024. 76 printings that came up in the draw had no spread on MTGGoldfish and were passed over, and all spreads were read on one day, December 13, 2026. Spreads on these newer cards may differ from those on the older cards in the study. This gave Δ = 0.2263 log points, or +25.4% upward and −20.3% downward. That is a wide margin. An effect "below Δ" may still be a moderate one, so the tests are also reported at Δ/2, about 12%, and at 2Δ, +57.2%.

Each estimate is read in one of four ways (Lakens et al. 2018): different from zero and not smaller than Δ, an effect of interest; different from zero but smaller than Δ, an effect too small to matter by this standard; smaller than Δ and not different from zero, the null result proper; or neither, which is inconclusive.

### 2.8 Validation

Two checks were registered in advance.

**Positive control.** A reprint adds supply and should lower the price of existing printings. The same model was run first on reprints of donor cards. If it did not find a clear drop, every later result was to be reported as coming from a method that had failed validation.

**Fake dates.** The listed cards were run through the same models at fake announcement dates, every four weeks, using only data from before the list existed. At each fake date the cards are measured as at a real one, against donors and against their own preceding year. The spread of those estimates gives the smallest effect the design could reliably detect (Bloom 1995). That was their only registered use.

### 2.9 Departures from the plan

Appendix D lists every departure from the plan and every step that was not in it, with what was known at the time, in the form recommended by Willroth and Atherton (2024). The main ones are these.

Two rules for dating reprints were corrected before any price had been seen, because some set codes in the source data span several releases and produced reprint periods that ended before they began. An analysis of Commander deck counts, added in an amendment filed after the registration, was not run, because archived coverage of the donors fell short of its own threshold. The matching of PriceCharting products to printings was corrected twice after results had been seen; it affects only the sales comparisons in Appendix B, which gives all three versions.

Two donors, Tainted Pact and Gemstone Caverns, were themselves added to the list on December 14, 2026. Dropping them moves the H6 estimate by less than 0.2 percentage points.

Several analyses were added after earlier results were known. Each was planned in writing before it was run, and each is labeled exploratory where it appears. The comparison of the results with the fake dates (section 4.3, Appendix B) was planned when both sets of numbers were known.

## 3. Results

### 3.1 The method failed its validation

Reprints of donor cards did not lower the price of existing printings within six weeks. The estimate was +3.5% (95% interval −8.6% to +17.4%, 20 reprints of 18 cards), and the rule required an interval entirely below zero. **Every result below therefore comes from a method that failed its own validation.** Either reprints do not move these prices within six weeks, or the method cannot see it when they do.

Exploratory follow-ups did not settle which. Measured from the nine weeks before the reveal, the estimate is −2.3% (95% interval −6.2% to +1.7%). Leaving out reprints in The List and Mystery Booster 2 and those with an estimated reveal date gives +0.6%, each card's cheapest printing gives −0.6%, and the weeks more than 30 days after release give −4.0% (95% interval −16.0% to +7.8%). Yet eBay sales of the same cards, with all their printings counted together, were 64.2% higher in the six weeks after the reveal (p < .001), though part of that rise is sales of the new printing itself. An unpublished study of 2,847 earlier reprints reports a drop of about 15% within days of the announcement and about 40% by 30 days after release (Mota 2026). Nothing of that size appears here.

The method does register very large changes. The six cards unbanned straight onto the list stood +466% above their baseline (Appendix B.3). That shows it can see a change of several hundred percent on a known day. It does not show that it would see one near Δ.

### 3.2 Registered tests

Table 1 gives every registered test. Table 2 reads each estimate in the four ways of section 2.7.

<!-- table:main -->
| Question | Test | Estimate | 95% interval | p | Result |
|---|---|---|---|---|---|
| Any effect in the short window? | H1, joint test of 9 terms | | | 0.067 | Not rejected |
| Does the effect vary by card? | H2, 11 moderator terms | | | 0.378 (smallest adjusted) | None rejected |
| Addition, weeks 0–16 | H3, below +Δ | +4.9% | −4.5% to +15.7% | <.001 | Supported |
| Removal, weeks 0–5 | Estimate only | −11.5% | −25.9% to +4.0% | 0.137 | |
| Added then removed, net | H4a, equals 0 | −1.3% | −18.0% to +19.9% | 0.882 | Not rejected |
| | H4b, inside ±Δ | | −14.7% to +14.8% (90%) | 0.015 | Supported |
| Whole time on the list | H6a, equals 0 | +10.6% | −0.1% to +22.2% | 0.051 | Not rejected |
| | H6b, below +Δ | | | 0.007 | Supported |
<!-- /table -->

*Table 1. Registered tests. Every result comes from a method that failed its registered validation (section 3.1). Estimates are relative to donors and to each card's own baseline. P-values for "below Δ" are one-sided. The models use 98,922 weekly prices for the short window, 62,544 for H4 and 174,180 for H6.*

| Estimate | Smaller than Δ? | Different from zero? | Reading |
|---|---|---|---|
| Addition, weeks 0–16 | Yes; not clearly below Δ/2 (p = 0.094) | No | Null result |
| Added then removed, net | Inside ±Δ; not inside ±Δ/2 (p = 0.117) | No | Null result |
| Whole time on the list | Yes; not below Δ/2 (p = 0.40) | Not by the registered bootstrap (p = 0.051); yes by the registered permutation check, at p = 0.021 in each market segment (Appendix A) | A difference smaller than Δ |
| Removal, weeks 0–5 | No bound was registered; the interval reaches −25.9% | No | Inconclusive |

*Table 2. The estimates of Table 1 read against Δ (Lakens et al. 2018). "Null result" means smaller than Δ and not different from zero.*

No registered hypothesis test rejected zero: not the joint test of the short-window effects (H1, p = 0.067), not any of the 11 moderator terms (H2), and not H4a or H6a. At 2Δ, +57.2%, every test of H3, H4b and H6b is passed (p ≤ .002).

**Additions.** Over weeks 0 to 16, added cards stood +4.9% above their baseline relative to donors, and the 90% interval reaches +13.9%. Measured from the nine weeks before the announcement instead (exploratory), the estimate is +4.3% (95% interval −2.4% to +11.3%).

**Added, then removed.** For the 10 cards that went on the list and came off again, the weeks after removal stood −1.3% from the weeks before addition. The 90% interval, −14.7% to +14.8%, lies within ±Δ.

**Whole time on the list.** Listed cards stood +10.6% above their baseline (95% interval −0.1% to +22.2%, p = 0.051). They did stand higher than unlisted cards while they were listed. Section 4 asks whether that gap can be credited to the label.

**Removals.** Over weeks 0 to 5, removed cards stood −11.5% from their baseline relative to donors. Most of that difference was already present in the nine weeks before the announcement (Figure 1). The step in the lead window, from +10.2% eight weeks before to −7.3% seven weeks before, comes from one card, Winota, Joiner of Forces. Measured from the nine weeks before (exploratory), the estimate is −6.7% (95% interval −17.0% to +4.3%). Without Sway of the Stars it is −7.3%, and across the registered variations it runs from −21.9% to +1.4% (Table A1).

![Weekly price of added and removed cards relative to donors](figures/fig1_event_paths.png)

*Figure 1. Weekly effects around announcements, with 95% intervals. The nine weeks before are not jointly different from zero for additions (p = 0.11) or removals (p = 0.33). Source: MTGGoldfish; author's estimates.*

### 3.3 Does the effect differ between cards?

I expected it to (section 2.2). None of the 11 moderator terms differs from zero after correction (Table A2), so that expectation was not supported. It was not ruled out either. Several intervals are wide enough to hold large differences: over whole time on the list, the estimate for Reserved List cards is +31.5% above that for other cards, with a 95% interval from −5.5% to +90.6%. Price before the event and foil finish are bounded more tightly (Table A2). A bound on the average effect does not bound the effect for any one kind of card.

### 3.4 How firm these are

The result for additions is below Δ in all 15 variations, 14 of them registered; the fifteenth, with regular frames kept, was added after the registered tests (Table D1). Under an approximation to the looser of the two registered bounds on a departing trend (Rambachan and Roth 2023), its interval is −17.5% to +26.6%, which is not below Δ.

The result for whole time on the list differs from zero in five registered variations and in the added one, and under the registered permutation check, and not in the other variations. In two variations it is no longer clearly below Δ: when every new printing is treated as a reprint (+17.9%, p = 0.108), and when only plain printings are kept under the strict definition (+15.9%, p = 0.080).

The result for cards added and then removed is not within ±Δ in three variations. Appendix A gives all of them.

## 4. Is the gap the label?

The registered tests found one difference: over their whole time on the list, listed cards stood about 10% above unlisted cards, relative to each card's own baseline. Other things than the label could produce that gap. Table 3 lists each one the study could test, what tested it, and where it stands.

| Rival explanation | What tested it | Result | Where it stands |
|---|---|---|---|
| Lasting differences between listed and unlisted cards (strength, price premium) | Each printing compared only with itself, against its own baseline | Removed by the design | Set aside |
| Movement of the whole market | Week effects estimated from donors in the same segment; one pooled segment instead | +13.9% with one pooled segment | Set aside |
| Demand from 60-card formats | The 60-card play control; the model without it | +9.8% without it | Does not explain the gap |
| Price level | Donors drawn within price strata; a moderator for the price before | −3.0% per doubling (−9.5% to +3.0%) | Does not explain the gap at the sizes the design can see |
| The timing of reprints | Reprint weeks removed for every card; every new printing treated as a reprint instead | +17.9% when every new printing counts as a reprint | Does not explain the gap |
| The cards' own trend before the list | The same cards at fake dates before the list existed | +8.5% at fake dates; the real estimate minus that mean, +1.9% (95% interval −12.1% to +18.2%) | Not set aside; close to the whole gap, and the difference cannot be told from zero |

*Table 3. Rival explanations of the gap over whole time on the list. The first two rows are the design itself; the others draw on registered variations, registered moderators and exploratory checks.*

### 4.1 What the design and the controls set aside

Lasting differences between cards drop out because each printing is compared only with itself (section 2.6), and the week effects remove whatever donors in the same segment did that week. Pooling the segments moves the estimate to +13.9%, not toward zero. Dropping the 60-card play control leaves +9.8%, so demand from other formats does not carry the gap. No change in the effect with the price before the event was detected (Table A2). Reprint weeks are removed for listed cards and donors alike, and counting every new printing as a reprint raises the estimate to +17.9% instead of lowering it (Table A1).

### 4.2 Reprint decisions are not set aside

Removing reprint weeks deals with the timing of reprints, not with whether a card is reprinted. If being listed changed what Wizards reprints, its effect on prices lies outside every test here (section 5.6).

### 4.3 The cards' own trend

An estimate measures the label only if listed cards would otherwise have kept the relation to donors that they had over their baseline year (section 2.6). At fake dates before the list existed, they had not. Measured the same way, the cards that would be added stood +6.0% above their baseline over 17 weeks, and the cards later listed stood +8.5% above theirs over 52 weeks (exploratory; Appendix B.1). The real estimates differ from those means by −1.0% for additions and +1.9% for whole time on the list, and neither difference can be told from zero (Table B1).

So the estimates contain the label together with whatever part of that pattern would have continued without it, and these data cannot divide the two. If, without the list, the cards would have returned to their baseline relation to donors, the label is worth the full estimates, +4.9% for additions and +10.6% for whole time on the list. If the pattern would have continued as at the latest fake dates, the label is worth −4.8% and +0.2%, and for removals −8.9% against the −11.5% measured. If they would only have held their position, the answer lies between. These cases do not cover every possibility: had the cards been about to fall back below their baseline relation to donors, the label would be worth more than the estimates. The fake dates show no such fall, but they cannot rule it out.

Two attempts to adjust for the trend do not settle it. Giving each card its own earlier trend puts whole time on the list at +3.9% (p = 0.39), but that adjustment was not run at fake dates. A related adjustment for each card's earlier growth was, and it failed: at fake dates, where there was no list, it removed almost none of the gap (Appendix B.2).

The trend does not overturn the null result. Set against the fake-date means, the real estimates are still smaller than Δ (p = 0.007 for additions and p = 0.004 for whole time on the list; Appendix B.1). That comparison was planned with both sets of numbers in view, so it supports the registered result and does not replace it.

### 4.4 Removals

For the six weeks after a removal, the design could reliably detect only an effect of +41.1%, or 1.5 Δ, and +76.0% once the overlap of fake dates is allowed for, so the six-week estimate says little. Followed past the next update (exploratory), the eight removed cards that remain sit between −19% and −29% relative to donors from the tenth week on. Over weeks 8 to 51 the estimate is −23.1% (p = 0.007), or −19.6% measured from the nine weeks before removal (95% interval −35.4% to −0.9%, p = 0.040). Two checks on it disagree.

- *Against other cards in the same weeks*, it is unusual. Random sets of eight donors rarely stand that far below (p = 0.015, or p = 0.013 from the weeks before).
- *Against the same cards in 2023*, it is not. At 13 fake dates they stood −29.4% on average, and 11 of the 13 stood at least as low as after the real removal. Measured from the weeks before, 3 of the 13 did.

Only fake dates in 2023 have 52-week windows that close before the launch. At the 2024 fake dates, over the six-week window, the same cards averaged only −2.9%. Either removal lowered these prices or a decline these cards had shown in 2023 resumed. Eight cards cannot separate the two.

Read together with the gap over whole time on the list and with H4, this fits a label that holds a card's price up only while it is listed: listed cards stood +10.6% above their baseline, removed cards stood −23.1% from theirs over weeks 8 to 51, and for cards added and later removed the weeks after removal stood −1.3% from the weeks before addition. The three use different cards and different reference weeks, so they cannot be added up. The first two are each matched by the same cards at fake dates, and no test checked the three together at fake dates. I did not add one after seeing the results.

### 4.5 What the slices add

Several cuts of the data, some reported under the registration and some exploratory, point the same way as the gap: each card's cheapest printing, at +17.7% (p = 0.018); serialized, judge-gift and masterpiece printings, at +21.7% (p = 0.15); the launch and April cohorts; and the estimates by month since listing (Appendix A, B.3). They are not independent evidence. They share cards with the main estimate, and none was run at fake dates, so each carries the trend in section 4.3. That they agree in sign is what one shared trend would also produce.

## 5. Where the tests could have missed an effect

A test that finds nothing finds nothing within its reach. These are the limits of that reach, each with the number that sets it.

### 5.1 Effects smaller than about 14% to 21%

From the spread of the fake-date estimates, the design could reliably detect an effect of +14.6% for additions and +13.9% for whole time on the list, about 0.6 Δ. The fake dates overlap, and allowing for that raises these to +20.7% and +16.9%. The intervals in Table 1 reach +15.7% for additions and +22.2% for whole time on the list. An effect of a tenth of a card's price could pass unseen; the gap in section 4 is about that size.

### 5.2 Listed prices and sales

MTGGoldfish prices are not sales, and they did not register reprints within six weeks (section 3.1). On regular printings, sales recorded by [PriceCharting](https://www.pricecharting.com) averaged 14.1% below the MTGGoldfish price in the same week, and within a printing a 10% move in the MTGGoldfish price went with a move of about 5% in sales (slope 0.50, 95% interval 0.29 to 0.71). An effect of the label on what cards sell for could be blurred or delayed in these prices.

The registration named one check on this: whether eBay sales moved with price, since both rising together would point to a change in demand. For added cards, sales changed by +3.9% (p = 0.67) against prices at +4.9%. Neither can be told from zero, so no change in demand was detected (Appendix B.3).

### 5.3 Effects in opposite directions

The label could lower demand among players in the lower brackets and raise it among players who take it as a mark of strength. A price records only the sum, and a sum near zero cannot be told apart from no change at all.

The registration used H4 to tell these apart: a label that only restricts play predicts that a card's price returns to where it was once the card leaves the list, and a label read as a mark of strength predicts that part of the change stays. After removal, prices stood within ±Δ of the weeks before addition, so no lasting change as large as Δ appeared. A restriction that lowered demand would have lowered prices while cards were listed; the gap in section 4 goes the other way, though it cannot be credited to the label.

### 5.4 Particular cards

The tests concern the average card. Some cards could respond strongly without moving the average much, and the Reserved List estimate in section 3.3, with an interval reaching +90.6%, leaves room for that.

### 5.5 The launch

Forty cards were listed on the day the brackets began. Every estimate that includes them includes whatever the bracket system did.

### 5.6 Reprint decisions

No card was reprinted in a preconstructed Commander deck after being listed, and listed cards' Masters reprints stopped, though those of unlisted cards also fell by more than four fifths (Appendix B.3). Those counts cannot say whether the list was the reason, and the price effect of any change in what Wizards reprints lies outside these tests.

## 6. What it would take to find out

Each limit above points to data or a test that this study did not have.

| What it would take | What it would settle | Why it is not here |
|---|---|---|
| Complete sales records, by card and week | Whether listed prices follow sales (5.2), and the label's effect on what cards sell for | The owners of the main venues do not release them (section 6.1) |
| Full sale histories from PriceCharting | The same, for any printing | The site shows only each printing's latest 30 to 60 sales per condition, so only thinly traded printings have complete records |
| Commander play over time | Whether the label changed which decks play a card, and which way (5.3) | Archived EDHREC pages covered too few donors to meet the threshold registered for them; EDHREC's data service refused the study's client |
| More changes to the list | Smaller effects (5.1), removals (4.4), particular cards (3.3, 5.4) | Every listed card is already in the study; more changes take time |
| Reprint decisions followed across more list changes | Effects through supply (5.6) | Too few listings and reprints so far |
| Cards listed by some rule other than Wizards' choice | Separating the label from the cards' own trend (4.3) | No such cards exist |

The study had no funding, and no data were bought.

On December 14, 2026, after the data end, Wizards listed ten more cards, two of them unbanned the same day, and removed one. The other eight additions allow the same test as section 3.2, though eight cards can show only a large effect. A test of them, registered before their later prices are examined, is the next step this study can take.

### 6.1 Who may look

Complete sales records would answer the first row of the table, and they are closed. eBay completed its purchase of TCGplayer on October 31, 2022 (eBay 2022), which put two of the main venues for single cards under one owner. eBay forbids automated access without its permission (eBay 2026), and its research tool offers no export. TCGplayer forbids scraping without permission and no longer grants new access to its data interface (TCGplayer 2023, 2026). I collected the eBay counts in this paper by saving pages by hand.

Open records would not settle every doubt: none could separate the label from the cards' own trend. But whether these prices follow sales is a question with an answer, and neither I nor a reader can look it up. That is wrong. The players make the price, and the company keeps the record. I did not ask for an exception, because a question about a public market should not need the permission of the company that owns the building. Totals by card and by week would expose no buyer and no seller. eBay should publish them.

## 7. Conclusion

Measured against the smallest effect of interest the registration set, being on the Game Changers list did not raise these cards' paper prices by that much, and the intervals exclude a fall that large: the effect of an addition, the net change for cards added and later removed, and the difference over a card's whole time on the list were each smaller than Δ, and no registered hypothesis test rejected zero. That is a null result for effects of +25.4% or more, not a finding of no effect. Over a card's whole time on the list, the estimate is +10.6% (95% interval −0.1% to +22.2%). That gap survives every rival explanation the study could test except one: the same cards stood about as high above their baseline before the list existed. Whether the effect differs between kinds of card was neither shown nor ruled out. Every result comes from a method that failed its registered check against reprints, and the tests could have missed effects smaller than about 14% to 21%, effects on what cards actually sell for, effects of removal, effects through reprint decisions, and effects in opposite directions that cancel. Complete sales records, records of Commander play over time, and more changes to the list would settle more of it.

## Statements

**Data and code.** The registration, code, file hashes, coverage tables and all estimates are at https://github.com/bapbapbapbap/MTG-Game-changer-price-history-analysis. The price data belong to their sources and are not redistributed.

**AI assistance.** Claude (Anthropic) helped design the study, wrote the code and drafted the text under my direction. I collected the data, ran every analysis of price and sales data on my own computer, and am responsible for the content. Five later exploratory calculations use only public card data and the estimates from those runs, and Claude ran them in its own workspace: the history of precon reprints, the averages of fake-date estimates by year, the intervals in Table B1, the first-year average in Appendix B, and the removal case at the latest fake dates in section 4.3.

**Competing interests.** I play Commander, own and trade some of the cards studied, and would like one of them, Rhystic Study, to be banned.

**License.** © 2026 Jacob Hadjiyanis. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Magic: The Gathering is a trademark of Wizards of the Coast, which had no part in this study.

## References

- Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B, 57*(1), 289–300.
- Bloom, H. S. (1995). Minimum detectable effects: A simple way to report the statistical power of experimental designs. *Evaluation Review, 19*(5), 547–556.
- Cengiz, D., Dube, A., Lindner, A., & Zipperer, B. (2019). The effect of minimum wages on low-wage jobs. *Quarterly Journal of Economics, 134*(3), 1405–1454.
- eBay Inc. (2022). *Form 10-Q for the quarter ended September 30, 2022.* U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/1065088/000106508822000030/ebay-20220930.htm
- eBay Inc. (2026). *User agreement*, effective February 20, 2026. https://www.ebay.com/help/policies/member-behaviour-policies/user-agreement?id=5414
- Hughes, J. E. (2022). Demand for rarity: Evidence from a collectible good. *Journal of Industrial Economics, 70*(1), 147–167. https://doi.org/10.1111/joie.12262
- Lakens, D., Scheel, A. M., & Isager, P. M. (2018). Equivalence testing for psychological research: A tutorial. *Advances in Methods and Practices in Psychological Science, 1*(2), 259–269. https://doi.org/10.1177/2515245918770963
- MacKinnon, J. G., & Webb, M. D. (2017). Wild bootstrap inference for wildly different cluster sizes. *Journal of Applied Econometrics, 32*(2), 233–254.
- Mota, A. (2026). *Reprint supply shocks and secondary market price discovery in Magic: The Gathering* [Working draft]. [Archived copy, December 7, 2026](https://web.archive.org/web/20261208000734/https://macroconvexity.github.io/arthurmota/papers/Mota%20(2026)%20-%20Reprint%20Supply%20Shocks.pdf).
- Rambachan, A., & Roth, J. (2023). A more credible approach to parallel trends. *Review of Economic Studies, 90*(5), 2555–2591.
- Roll, R. (1984). A simple implicit measure of the effective bid-ask spread in an efficient market. *Journal of Finance, 39*(4), 1127–1139.
- Roodman, D., Nielsen, M. Ø., MacKinnon, J. G., & Webb, M. D. (2019). Fast and wild: Bootstrap inference in Stata using boottest. *Stata Journal, 19*(1), 4–60.
- TCGplayer. (2023). *Terms of service*, updated September 27, 2023. https://help.tcgplayer.com/hc/en-us/articles/205004918
- TCGplayer. (2026). *Getting started with TCGplayer API.* Accessed December 15, 2026. https://docs.tcgplayer.com/docs/getting-started
- van den Akker, O. R., et al. (2021). Preregistration of secondary data analysis: A template and tutorial. *Meta-Psychology, 5*. https://doi.org/10.15626/MP.2020.2625
- Willroth, E. C., & Atherton, O. E. (2024). Best laid plans: A guide to reporting preregistration deviations. *Advances in Methods and Practices in Psychological Science, 7*(1). https://doi.org/10.1177/25152459231213802
- Wing, C., Freedman, S. M., & Hollingsworth, A. (2024). *Stacked difference-in-differences* (NBER Working Paper 32054).
- Wizards of the Coast. (2025a, February 11). *Introducing Commander Brackets beta.* https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta
- Wizards of the Coast. (2025b, October 21). *Commander Brackets beta update.* https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-october-21-2025

## Appendix A. Variations of the registered models

The result for additions is below Δ in all 15 variations of the model that test it, the registered one included (Table A1). In the one that adds the launch cards, the estimate is +7.1% and distinguishable from zero (p = 0.042).

The estimate for whole time on the list is the least stable. It differs from zero in five registered variations and the added one, is not clearly below Δ in the two named in section 3.4, and is +6.3% when printings are unweighted and +6.9% without the launch cards. A test that treats random donors as if they had been listed gives p = 0.021 in each market segment, so listed cards stood higher than randomly chosen donors would. Section 4.3 shows that the same cards also stood above their baseline at fake dates before the list. The same test finds nothing unusual for additions, removals, or cards added and then removed.

By date of listing, the estimate is +13.6% for the 40 launch cards (95% interval +1.1% to +27.3%) and +7.7% for the 17 added in April 2025 (−8.3% to +26.9%). The one card added in February 2026 allows no usable interval. The launch figure includes whatever the bracket system did. By month since listing, the estimate goes from +5.5% in the first month to a peak of +20.4% in the fourteenth and +7.1% in the twenty-second. Fewer cards are left in the later months (58 at the start, 26 at the end), so part of that path may be a change in which cards are counted.

The result for cards added and then removed fails in three variations: two that keep only six of the ten cards, and one that follows removed cards for longer.

If the trend after an addition may depart from its path by half the largest step seen before it, the interval for additions is −10.9% to +17.2%, still below Δ. If it may depart by a full step, the interval is −17.5% to +26.6%, which is not (after Rambachan and Roth 2023). For removals the same two intervals are −31.6% to +42.1% and −49.4% to +92.0%, too wide to say anything.

<!-- table:robustness -->
| Run | Addition | p(< Δ) | Removal | Added then removed | Inside ±Δ | On the list | p(= 0) | p(< Δ) |
|---|---|---|---|---|---|---|---|---|
| As registered | +4.9% | <.001 | −11.5% | −1.3% | yes | +10.6% | 0.050 | 0.008 |
| October baseline cut to weeks after April 22 | +4.9% | <.001 | −12.8% | — | — | — | — | — |
| Post-windows not cut at the next list update | +4.8% | 0.012 | −21.9% | −12.6% | no | — | — | — |
| Every new printing treated as a reprint | +1.0% | <.001 | −5.3% | −2.3% | no | +17.9% | 0.001 | 0.108 |
| Plain printings only, strict definition | +9.3% | 0.006 | +1.4% | +7.4% | no | +15.9% | 0.009 | 0.080 |
| Plain printings only, regular frames kept | +5.5% | 0.001 | −7.6% | +2.5% | yes | +13.9% | 0.009 | 0.026 |
| Unweighted | +4.6% | 0.005 | −7.2% | +3.9% | yes | +6.3% | 0.319 | 0.004 |
| Stacked weights | +4.9% | <.001 | −11.6% | −1.4% | yes | +11.1% | 0.044 | 0.010 |
| One pooled market segment | +7.4% | 0.003 | −11.9% | +3.3% | yes | +13.9% | 0.011 | 0.029 |
| Without the 60-card play control | +4.6% | 0.001 | −11.7% | — | — | +9.8% | 0.078 | 0.006 |
| 60-card play over 8 weeks | +5.0% | <.001 | −11.5% | — | — | +10.7% | 0.045 | 0.009 |
| Last daily price of the week | +5.3% | <.001 | −12.1% | −1.7% | yes | +10.6% | 0.053 | 0.008 |
| Printings with ≥ 80% of weeks | +4.9% | <.001 | −11.8% | −1.3% | yes | +10.5% | 0.051 | 0.006 |
| Without Sway of the Stars | +4.9% | <.001 | −7.3% | — | — | — | — | — |
| H4 without two short listings | — | — | — | +1.0% | yes | — | — | — |
| Launch cards added | +7.1% | <.001 | −11.6% | — | — | — | — | — |
| H6 without the launch cards | — | — | — | — | — | +6.9% | 0.401 | 0.035 |
<!-- /table -->

*Table A1. Registered variations of the models, and one added after the registered tests (plain printings with regular frames kept; Table D1). "Removal" is the six-week removal estimate, which has no registered threshold. "Inside ±Δ" is the test of H4b. Bootstrap draws differ from Table 1, so p-values can differ in the third decimal; the registered run in Table 1 gives p = 0.051 for whole time on the list, and this run 0.0504. The stacked weights follow Wing et al. (2024).*

<!-- table:moderators -->
| Window | Card characteristic | Difference in effect | 95% interval | p | Adjusted p |
|---|---|---|---|---|---|
| Addition, weeks 0–16 | Price before, per doubling | +3.1% | −3.9% to +8.3% | 0.294 | 0.418 |
| Addition, weeks 0–16 | Foil | −5.3% | −12.5% to +2.2% | 0.146 | 0.378 |
| Addition, weeks 0–16 | Reserved List | −16.7% | −35.3% to +12.9% | 0.220 | 0.403 |
| Addition, weeks 0–16 | 60-card play, per point | −0.3% | −0.7% to +0.1% | 0.095 | 0.378 |
| Removal, weeks 0–5 | Price before, per doubling | +10.8% | −7.8% to +30.1% | 0.172 | 0.378 |
| Removal, weeks 0–5 | Foil | −4.7% | −17.4% to +11.3% | 0.462 | 0.508 |
| Removal, weeks 0–5 | 60-card play, per point | +9.3% | −17.2% to +70.1% | 0.390 | 0.477 |
| Whole time on the list | Price before, per doubling | −3.0% | −9.5% to +3.0% | 0.304 | 0.418 |
| Whole time on the list | Foil | +0.7% | −4.7% to +6.3% | 0.798 | 0.798 |
| Whole time on the list | Reserved List | +31.5% | −5.5% to +90.6% | 0.103 | 0.378 |
| Whole time on the list | 60-card play, per point | −0.1% | −0.4% to +0.1% | 0.168 | 0.378 |
<!-- /table -->

*Table A2. How the effect varies by card (H2). Each estimate is the difference in the effect for a doubling of the price before the event, for foil printings over others, for Reserved List cards over others, or for one more percentage point of 60-card play, summed over formats. The adjusted p-values correct for all 11 tests. No Reserved List card was removed, so removals have no such term. The removed cards were hardly played in 60-card formats, which is why that term is so imprecise.*

## Appendix B. Exploratory results

None of these tests a registered hypothesis.

### B.1 The same cards at fake dates

The fake dates were registered only to measure precision (section 2.8). After the registered results were in, I set the estimates beside them. Section 4.3 uses the result.

<!-- table:placebo -->
| Window | Estimate | Fake dates | Mean at fake dates | Estimate − mean | 95% interval | Share of fake dates as extreme | MDE ÷ Δ |
|---|---|---|---|---|---|---|---|
| Addition, weeks 0–16 | +4.9% | 22 | +6.0% | −1.0% | −17.0% to +18.1% | 0.64 | 0.60 |
| Removal, weeks 0–5 | −11.5% | 22 | −14.9% | +3.9% | −22.7% to +39.6% | 0.55 | 1.52 |
| Whole time on the list | +10.6% | 26 | +8.5% | +1.9% | −12.1% to +18.2% | 0.38 | 0.58 |
<!-- /table -->

*Table B1. Estimates next to the same cards at fake dates before the list existed. "As extreme" means at least as large in the direction of the estimate. The last column is the smallest effect the design could reliably detect, as a multiple of Δ. Not every card has usable prices at every fake date: 38 to 52 of the 58 do for whole time on the list, 11 to 16 of the 18 for additions, and 6 to 9 of the 9 for removals. The interval for the difference treats the real and fake estimates as independent, although they share cards, and treats all the fake dates as a single draw. For removals, allowing instead for how much the fake dates differ from each other gives a wider one, −39.9% to +79.5%.*

![Estimates next to the same cards at fake dates](figures/fig2_placebo.png)

*Figure 2. Each estimate next to those the same cards give at fake dates. Dashed lines mark ±Δ. Source: MTGGoldfish; author's estimates.*

For whole time on the list, the estimate at 10 of the 26 fake dates was at least as large as the real one; for additions, 14 of the 22 were. The fake windows last 52 weeks, and a card's real time on the list up to 95; over the first twelve months alone the real estimate averages +9.7%, still close to the +8.5% at fake dates (an average of monthly estimates, with no interval). By year, the fake dates for additions average +3.3% in 2023 and +10.2% in 2024; those for removals average −22.3% in 2023 and −2.9% in 2024. Differences of Δ between the real estimates and the fake-date means are rejected for additions and whole time on the list (p = 0.007 and p = 0.004). The fake windows overlap, so each set of 22 to 26 estimates carries no more information than two or three independent ones.

In the nine weeks before the launch, the forty launch cards already stood +3.7% above their baseline, and in the week after it they stood in the same place. The cards added later stood only +0.6% above theirs in the nine weeks before. Neither can be told from zero.

### B.2 Against donors with the same earlier growth

I also compared listed cards with donors whose prices had grown as fast in the year before. This needs at least 26 baseline weeks, which 15 additions and 51 cards on the list have.

<!-- table:growth -->
| Comparison | Additions | 95% interval | At fake dates | Whole time on the list | 95% interval | At fake dates |
|---|---|---|---|---|---|---|
| All donors | +6.9% | −4.0% to +19.2% | +6.9% | +12.1% | +0.5% to +25.1% | +9.2% |
| Adjusted for earlier growth | +4.6% | −4.7% to +14.8% | +6.8% | +6.8% | −3.5% to +18.0% | +8.2% |
| Donors matched on earlier growth | +1.2% | −10.2% to +13.8% | — | +6.7% | −5.1% to +20.0% | — |
<!-- /table -->

*Table B2. Listed cards against donors with the same earlier growth. "Adjusted" gives every card a term for its earlier growth. "Matched" uses the five donors nearest in growth to each listed card. The models have no moderators, so the first row differs slightly from Table 1. Matching was not run at fake dates.*

A card that climbed steadily through its baseline and then held its price would stand above its baseline average by about half of one year's growth. The cards here stood above theirs by between 23% and 43% of a year's growth. Adjusting for earlier growth moves whole time on the list from +12.1% to +6.8%, or +6.7% with matched donors. The adjustment failed its own check: at fake dates, where there was no list, it should have removed most of the difference, and it removed almost none (+6.9% became +6.8% for additions, and +9.2% became +8.2% for whole time on the list). It therefore says nothing about the trend in section 4.3.

### B.3 Other results

**Reprints of listed cards.** A label could also move prices through supply, if Wizards stopped putting listed cards in preconstructed Commander decks, whose average it first used to describe a bracket that allows no Game Changers (Wizards of the Coast 2025a). Reprints there went from nine in the 22 months before the launch to two in the 22 months after, and neither of the two cards had been listed yet when its deck came out. In the four 22-month periods before those nine, the same cards were reprinted in such decks zero, one, two and zero times. The nine were the exception, and the difference is within chance (p = 0.13). Across all products, listed cards were reprinted 52 times in each period. Their reprints in Masters sets stopped (17, then none), but those of unlisted cards also fell by more than four fifths. Listed cards had more reprints in masterpiece series (10 to 17), in Secret Lair and other box sets (14 to 21) and in other supplemental products (none to 9).

**Cheapest printing.** On each card's cheapest printing, the estimate for time on the list is +17.7% (p = 0.018), against +11.4% for all printings in the same model.

**Unbanned cards.** The six cards unbanned straight onto the list stood +466% above their baseline (p = 0.009). Legality and the label arrived together, so this says nothing about the label alone. It shows that the method sees a change of several hundred percent on a known day, and nothing about changes near Δ. Lutri and Biorhythm were unbanned on the same day, and only Biorhythm was listed. Biorhythm stood +163% and Lutri +552% above their baselines, but one pair cannot say whether the label was the reason.

**Additions after week 17.** Only one added card is left, between −4.2% and +0.3% relative to donors.

**Sales.** eBay sales of added cards changed by +3.9% (p = 0.67), or +2.4% when sales of all Magic cards are used as the control (p = 0.78). No card in that model had approximate counts, so the planned check without them changes nothing. Sales of the launch cards changed by +16.9% in the first week (p = 0.15). Sales of the four cards banned in September 2024, meant as a benchmark, changed by −6.7%, too imprecisely to compare. Across 372 recorded sales of serialized, judge-gift and masterpiece printings, listing went with +21.7% (95% interval −5.3% to +79.1%, p = 0.15), or +4.5% with only listed cards in the model (p = 0.68). Before the two corrections to the product matching, the first figure was +23.8%, and between them +21.0%.

**The launch.** In the single week after the launch that no later update touches, listed cards stood +3.7% above their baseline, relative to donors (p = 0.26), as they had in the nine weeks before.

**Reprinted alongside unlisted cards.** Four listed cards were reprinted in products where unlisted cards had identical odds per pack. Their prices moved no differently after the reveal (−1.0%, p = 0.83). The 60-card play data for one possible comparison card, Lightning Bolt, is incomplete.

## Appendix C. What was left out

**Cards.** Seedborn Muse was dropped from the additions and from whole time on the list, because a reprint overlapped its announcement. For the same reason Deflecting Swat was dropped from the removals and from the cards added and then removed. Trinisphere and Trouble in Pairs were dropped from the removals, because ten weeks on the list left too short a baseline. Consecrated Sphinx was removed on December 14, 2026, after the data end.

**Printings.** MTGGoldfish has no price history for some paper printings, and nothing was filled in for them. Below is the number missing for each card, with foil and nonfoil counted separately and collectors' editions that are not tournament legal left out. The repository identifies each printing.

<!-- table:missing -->
*Listed cards and Lutri (136 printings of 43 cards):* Ad Nauseam 1; Ancient Tomb 4; Aura Shards 3; Biorhythm 2; Bolas's Citadel 7; Chrome Mox 4; Consecrated Sphinx 3; Crop Rotation 7; Cyclonic Rift 4; Deflecting Swat 1; Demonic Tutor 4; Drannith Magistrate 2; Enlightened Tutor 1; Farewell 6; Field of the Dead 4; Fierce Guardianship 3; Force of Will 1; Gamble 1; Grand Arbiter Augustin IV 2; Jeska's Will 3; Jin-Gitaxias, Core Augur 2; Kinnan, Bonder Prodigy 2; Lutri, the Spellchaser 2; Mana Vault 4; Narset, Parter of Veils 5; Natural Order 2; Notion Thief 2; Opposition Agent 4; Orcish Bowmasters 1; Panoptic Mirror 3; Rhystic Study 2; Smothering Tithe 2; Sway of the Stars 1; Teferi's Protection 7; Thassa's Oracle 3; The One Ring 3; Trinisphere 5; Underworld Breach 6; Urza, Lord High Artificer 3; Vampiric Tutor 1; Vorinclex, Voice of Hunger 5; Winota, Joiner of Forces 4; Yuriko, the Tiger's Shadow 4.

*Donors (155 printings of 54 cards):* Aminatou, the Fateshifter 2; Animate Dead 9; Approach of the Second Sun 5; Badlands 2; Bayou 2; Boseiju, Who Shelters All 6; Breeding Pool 6; Casal, Lurkwood Pathfinder 2; City of Brass 6; Copy Artifact 2; Damnation 5; Darksteel Monolith 3; Delighted Halfling 2; Elesh Norn, Grand Cenobite 2; Eternity Vessel 3; Gandalf the White 1; Gemstone Caverns 2; God-Eternal Rhonas 1; Greymond, Avacyn's Stalwart 2; Halo Fountain 4; Hermit Druid 2; Hunting Cheetah 2; Juzám Djinn 1; Liliana of the Dark Realms 3; Lotus Petal 10; Lu Bu, Master-at-Arms 2; Overgrown Tomb 5; Plateau 2; Portal to Phyrexia 2; Ragavan, Nimble Pilferer 6; Reki, the History of Kamigawa 1; Sakashima the Impostor 4; Sauron, the Lidless Eye 1; Savannah 2; Scrubland 2; Show and Tell 2; Sigil of Sleep 1; Solitude 4; Strip Mine 8; Sword of Feast and Famine 1; Taiga 2; Tainted Pact 2; Teferi's Puzzle Box 1; Temple of Abandon 1; Terror of the Peaks 5; The Celestial Toymaker 1; The Seedcore 2; Tribute to the World Tree 4; Ulamog, the Infinite Gyre 1; Underground Sea 2; Urborg 1; Vogar, Necropolis Tyrant 2; Wheel of Fortune 2; Wooded Foothills 1.
<!-- /table -->

## Appendix D. Departures from the plan and steps outside it

After Willroth and Atherton (2024). The repository's log gives the full entry for each row, and its commit history gives the times. The plan was frozen on December 6, 2026. The positive control ran on December 13, and the fake dates and then the registered tests ran on December 14. The text of the paper was rewritten on December 24, 2026, with no rule changed, and its results restated against the registered smallest effect of interest.

| Planned | Done instead | Why | When | What it means for the reader |
|---|---|---|---|---|
| Reveal date of a reprint: the earliest preview date in the same set | The earliest among printings with the same set *and* release date | Some set codes span years of releases | December 6, before any price was looked at | Without it, some reprint periods end before they begin |
| No limit on a late preview date | A preview date after release is set to the release date | 42 printings carry such a date, probably an error | December 6, before any price was looked at | As above |
| February 2026 window expected to last 42 weeks | 35 weeks | The plan ends each window before the next update, and one came on December 14 | December 14, before the registered tests | A rule applied, not changed. One card is affected |
| Knowledge log complete at filing | One line of my prior expectations restored | Lost in a file conflict | December 6, after filing | No rule changed |
| Amendment 1: Commander deck counts | Not run | Archived coverage fell short of the amendment's own threshold | Filed and decided by December 8, before any analysis | No result was dropped, because none existed |
| Variation with plain printings only | Run as written and again with regular frames kept | As written, it removes every printing of many legendary cards | December 14, after the registered tests | Both are in Table A1. The version as written is the less favorable |
| Bounds of Rambachan and Roth (2023) | A simpler bound that ignores the error in the largest earlier step | Not their full interval | December 14, after the registered tests | The bounds in Appendix A are approximate, and could be too narrow or too wide |
| Matching of PriceCharting products to printings | Corrected twice | Apostrophes, missing numbers and judge gifts failed to match | December 15, after its own results | Appendix B gives all three versions |

*Table D1. Departures from the plan.*

| Step not in the plan | Where | When it was planned | What was already known | What it means for the reader |
|---|---|---|---|---|
| Follow-ups to the positive control | 3.1 | December 13 | The control had failed. No result for listed cards | They cannot rescue the control |
| Estimates measured from the nine weeks before | 3.2 | December 13 | The control and its follow-ups. No result for listed cards | Chosen without knowing which way it would move the results |
| Results set beside the fake dates | 4.3, B.1 | December 14 | Both sets of numbers | The answer was in view. Reported as a limit of the registered tests, not as a test |
| A trend for each card | 4.3 | December 14 | All registered results | Can also absorb part of a gradual effect |
| Removed cards over 52 weeks, and without each card in turn; results without the two donors listed later | 4.4, 3.2, 2.9 | December 15 | Every result, including the removal estimate itself | Planned because that estimate was large |
| Fake dates by year; history of precon reprints | B.1, B.3 | December 15 | The estimate at every fake date, and the drop in reprints | The averages by year were one step from numbers already seen |
| Comparison with equally fast-growing donors | B.2 | December 15 | Every result above, but no card's earlier growth | Failed its own check |
| Intervals for the difference from the fake dates | Table B1 | December 15 | A rough version, about −9% to +14% | The wider rule was chosen for the main result |
| Average over the first year | B.1 | December 15 | The number itself | Description only |
| Weeks before the announcements; count of fake dates at or above the results | B.1 | December 17 | The numbers themselves | Earlier results, moved or counted |
| Rival explanations set side by side | 4 | December 24 | All results | Arranges committed results; no estimate added |
| Removal case at the latest fake dates | 4.3 | December 24 | All results | Arithmetic on committed estimates, so the case is applied to removals as it is to additions |
| Test of the cards added on December 14 | 6 | December 15 as a prediction; recast December 24 as a test to register | The list change, and no later price | Not registered. Needs a registration of its own, filed before those prices are examined |

*Table D2. Steps outside the plan. All are exploratory. The exploratory analyses that the plan did name are in Appendix B.*
