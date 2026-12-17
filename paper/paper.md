# The List Came Second

**Card prices before and after Commander's Game Changers list**

Jacob Hadjiyanis

December 2026 · ORCID [0009-0003-3482-9888](https://orcid.org/0009-0003-3482-9888)

## Abstract

On February 11, 2025, Wizards of the Coast published a list of Magic: The Gathering cards it calls Game Changers. No card was altered. Under a plan registered in advance, I followed the paper prices of 58 listed cards against those of randomly drawn unlisted cards. While they were on the list, the listed cards stood 10.6% higher against the unlisted ones than they had over roughly the year before (95% interval −0.1% to +22.2%). The registered tests did not show that the list moved prices, and they put the average rise below 25.4%, a wide margin. With those results in hand, I made a comparison that was not in the plan. Measured the same way at 26 dates before the list existed, those of the same cards that had usable prices gained 8.5% on average over the following year. The difference is +1.9%, with a 95% interval from −12.1% to +18.2%. A gain of this size is therefore not, by itself, evidence that the list caused it: these cards had been making such gains without one. Nor is the list cleared. The method failed a registered control and would miss a modest effect, and the cards may have been chosen partly because they had been rising. Cards taken off the list stood about 23% lower against unlisted cards over weeks 8 to 51, and two checks on whether the removal did that disagree.

## 1. Introduction

The words printed on a Magic card do not change. On February 11, 2025, the company that prints them changed what forty of the cards were called.

They are now Game Changers: cards that Wizards of the Coast says warp games of Commander, the format in which players agree among themselves how strong their decks should be. The name has consequences. Of the five brackets Wizards offers for reaching that agreement, the lowest two allow no Game Changers, the third allows up to three, and the top two allow any number (Wizards of the Coast 2025a). Any table may ignore all of it. The cardboard is the same cardboard.

Suppose you own one. You watch its price climb in the months after the announcement, and you know why it climbed: they put it on the list. This paper is about whether you know that.

There are good reasons to think the list should matter, and they point in opposite directions. A card that fewer decks may play should lose buyers. A card that its own maker has named among the strongest in the format should gain them. Names do move prices in this market. Hughes (2022) shows that cards designated as rare sell for more than cards that do the same thing without the designation. But rarity is a claim about supply, and supply is something a buyer can run out of. "Game Changer" is only a claim about the card. If a claim alone can move a price, it should show here.

If the list made these cards climb, then they climbed after it. That much is necessary, and it is the easy half. It is not sufficient, because a card can climb for other reasons. What would be sufficient is that they climbed further than they would have with no list at all.

That other history cannot be watched, and there is reason to worry about it. Nobody draws up a list of the strongest cards in a format by lot. They pick cards that players already fear, and players tend to want the cards they fear. If those cards were already climbing, then a chart that starts on the day of the announcement will show a rise, and the rise will be real, and the list may have had nothing to do with it.

I filed my predictions and methods before analyzing a single outcome. The plan compared listed cards with unlisted ones drawn at random, and asked whether the difference was zero and whether it was large. It did not ask whether the same cards had done as well before the list. It did run them at dates when there was no list to announce, but only to learn how small an effect the method could detect.

Those runs should have centered on zero if the cards had been keeping pace with the market. They did not. Only then, with both sets of numbers in front of me, did I set the one beside the other. The cards had done nearly as well without the list. I found no earlier study that tests the list against a comparison group.

**What this paper claims.** Two things, and they do not have the same standing. The registered tests did not show that the list moved prices, and they put the average rise below about a quarter. The second claim came after those results, and it is exploratory: as a group, listed cards gained about as much on comparable unlisted cards before the list existed as they did while they were on it. So a rise in their prices after the announcement is not, by itself, evidence that the list caused it. The title rests on the second claim, which still needs a test of its own.

**What it does not claim.** It does not show that the list had no effect. A rise of a quarter or more from being listed looks unlikely, although two of the registered variations do not exclude it. A smaller change, up or down, could have been missed. What happened to cards taken off the list is left open. So is the reason these cards were rising in the first place. The paper says nothing about any single card. It covers paper prices on one site from 2022 to 2026. It does not cover sales or online play.

## 2. Methods

### 2.1 The list and its changes

I rebuilt the list's membership from Wizards' announcements. Four updates fall inside the data.

| Date | Added | Removed | Unbanned onto the list |
|---|---|---|---|
| February 11, 2025 (launch) | 40 | 0 | 0 |
| April 22, 2025 | 18 | 2 | 5 |
| October 21, 2025 | 0 | 10 | 0 |
| February 9, 2026 | 1 | 0 | 1 |

A fifth update, on December 14, 2026, came nine days after the data end. The list launched together with the brackets, so launch effects cannot be told apart from the effect of the bracket system. The six cards unbanned straight onto the list became legal and became Game Changers on the same day, and they are left out of every test of additions.

### 2.2 Registration

The hypotheses, sample, models and decision rules were frozen and filed with the Open Science Framework on December 6, 2026, before any outcome was analyzed (https://osf.io/2mucp). The plan follows the template of van den Akker et al. (2021) for secondary data, and it includes a log of every relevant price that I or the AI assistant had already seen. Δ is the smallest effect of interest, defined in section 2.7.

- **H1.** Status has some effect in the weeks after an announcement.
- **H2.** The effect varies with card characteristics. This was also my expectation.
- **H3.** The average effect of an addition is below +Δ. This was my expectation.
- **H4.** For cards added and later removed, the net change is zero (H4a) or within ±Δ (H4b).
- **H6.** Over a card's whole time on the list, the average effect is zero (H6a) or below +Δ (H6b).

H5, on sales volume, was made exploratory before the plan was frozen.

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

**How to read an estimate.** Every estimate answers one question: against donors, how much higher or lower did these cards stand than they had over their own baseline, roughly the year before? So each is a gain or a loss, and not a level. A card that had always cost more than the donors, and moved with them, would show zero. A card that climbed through its baseline year and then only held its price would show a gain, because it would stand above its own average for that year.

### 2.7 Smallest effect of interest

A quoted price is only pinned down to within the gap between what stores charge and what they pay. Δ is half that gap, the usual one-way cost of trading (Roll 1984), taken as the median over 200 randomly drawn printings outside the study. This gave Δ = 0.2263 log points, or +25.4% upward and −20.3% downward. That is a wide margin. An effect "below Δ" may still be a moderate one, so the tests are also reported at Δ/2, about 12%. Every test that passes at Δ also passes at 2Δ.

### 2.8 Validation

Two checks were registered in advance.

**Positive control.** A reprint adds supply and should lower the price of existing printings. The same model was run first on reprints of donor cards. If it did not find a clear drop, every later result was to be reported as coming from a method that had failed validation.

**Fake dates.** The listed cards were run through the same models at fake announcement dates, every four weeks, using only data from before the list existed. At each fake date the cards are measured as at a real one, against donors and against their own preceding year. The spread of those estimates gives the smallest effect the design could reliably detect (Bloom 1995). That was their only registered use.

### 2.9 Departures from the plan

Appendix D lists every departure from the plan and every step that was not in it, with what was known at the time, in the form recommended by Willroth and Atherton (2024). The main ones are these.

Two rules for dating reprints were corrected before any price had been seen, because some set codes in the source data span several releases and produced reprint periods that ended before they began. An analysis of Commander deck counts, added in an amendment filed after the registration, was not run, because archived coverage of the donors fell short of its own threshold. The matching of PriceCharting products to printings was corrected twice after results had been seen; it affects only the sales comparisons in Appendix B, which gives all three versions.

Two donors, Tainted Pact and Gemstone Caverns, were themselves added to the list on December 14, 2026. Dropping them moves the H6 estimate by less than 0.2 percentage points.

Several analyses were added after earlier results were known. Each was planned in writing before it was run, and each is labeled exploratory where it appears. For three of them the answer was already in view when the plan was written. The comparison with fake dates in section 3.3 was planned when both sets of numbers were known, so only the subtraction was left. For the intervals in Table 2 and the first-year average, a rough version had been worked out.

## 3. Results

### 3.1 The positive control failed

Reprints of donor cards did not lower the price of existing printings within six weeks. The estimate was +3.5% (95% interval −8.6% to +17.4%, 20 reprints of 18 cards), and the rule required an interval entirely below zero. **Every result below therefore comes from a method that failed its own validation.** Either reprints do not move these prices within six weeks, or the method cannot see it when they do.

Exploratory follow-ups did not settle which. Measured from the nine weeks before the reveal, the estimate is −2.3% (95% interval −6.2% to +1.7%). Leaving out reprints in The List and Mystery Booster 2 and those with an estimated reveal date gives +0.6%, each card's cheapest printing gives −0.6%, and the weeks more than 30 days after release give −4.0% (95% interval −16.0% to +7.8%). Yet eBay sales of the same cards, with all their printings counted together, rose by 64.2% in the six weeks after the reveal (p < .001). Something happened in this market that the listed prices do not clearly show. An unpublished study of 2,847 earlier reprints reports a drop of about 15% within days of the announcement (Mota 2026). Nothing of that size appears here.

### 3.2 Registered tests

The registered tests do not show that the list moved prices. They do not show that it left them alone.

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

*Table 1. Registered tests. Estimates are relative to donors and to each card's own baseline. P-values for "below Δ" are one-sided. The models use 98,922 weekly prices for the short window, 62,544 for H4 and 174,180 for H6.*

**Any effect.** The joint test of all short-window effects does not reject (p = 0.067).

**Additions.** Cards added to the list gained +4.9% on donors over 17 weeks. That is below Δ, as I expected. It is not clearly below Δ/2 (p = 0.094), and the 90% interval reaches +13.9%. Measured from the nine weeks before the announcement instead (exploratory), the gain is +4.3% (95% interval −2.4% to +11.3%).

**Removals.** Removed cards stood at −11.5% over six weeks, and most of that gap was there before the announcement (Figure 1). The sharp step in the lead window, from +10.2% to −7.3%, is the work of one card, Winota, Joiner of Forces. Without another, Sway of the Stars, the estimate for the six weeks after removal is also −7.3%. Measured from the nine weeks before (exploratory), it is −6.7% (95% interval −17.0% to +4.3%).

**Added, then removed.** The 10 cards that went on the list and came off again ended −1.3% from where they began. The 90% interval, −14.7% to +14.8%, lies within ±Δ. It does not lie within ±Δ/2 (p = 0.117).

**Whole time on the list.** Listed cards averaged +10.6% (p = 0.051). That is below Δ but not below Δ/2 (p = 0.40).

**Variation between cards.** I expected the effect to depend on the card, and the tests do not support that. None of the 11 terms differs from zero after correction (Table A2). They do not show that the effect is the same for every card either, because some are very imprecise. Over whole time on the list, the estimate for Reserved List cards is +31.5% above that for other cards, with a 95% interval from −5.5% to +90.6%.

**How firm these are.** The result for additions holds in all 15 models that test it. The result for whole time on the list is the least stable: it differs from zero in six variations and fades in others. In two variations it is no longer clearly below Δ: when every new printing is treated as a reprint (+17.9%, p = 0.108), and when only plain printings are kept under the strict definition (+15.9%, p = 0.080). Appendix A gives all of them.

![Weekly price of added and removed cards relative to donors](figures/fig1_event_paths.png)

*Figure 1. Weekly effects around announcements, with 95% intervals. The nine weeks before are not jointly different from zero for additions (p = 0.11) or removals (p = 0.33). Source: MTGGoldfish; author's estimates.*

### 3.3 The same cards before there was a list

This comparison is exploratory. The fake dates were registered as a measure of precision and nothing more, and I set the results beside them after I had seen both. It is also the comparison the paper turns on. If the list lifted these cards, they should do better with it than without it.

<!-- table:placebo -->
| Window | Estimate | Fake dates | Mean at fake dates | Estimate − mean | 95% interval | Share of fake dates as extreme | MDE ÷ Δ |
|---|---|---|---|---|---|---|---|
| Addition, weeks 0–16 | +4.9% | 22 | +6.0% | −1.0% | −17.0% to +18.1% | 0.64 | 0.60 |
| Removal, weeks 0–5 | −11.5% | 22 | −14.9% | +3.9% | −22.7% to +39.6% | 0.55 | 1.52 |
| Whole time on the list | +10.6% | 26 | +8.5% | +1.9% | −12.1% to +18.2% | 0.38 | 0.58 |
<!-- /table -->

*Table 2. Estimates next to the same cards at fake dates before the list existed. "As extreme" means at least as large in the direction of the estimate. MDE is the smallest effect the design could reliably detect. Not every card has usable prices at every fake date: 38 to 52 of the 58 do for whole time on the list, 11 to 16 of the 18 for additions, and 6 to 9 of the 9 for removals. The interval for the difference is exploratory. It treats the real and fake estimates as independent, although they share cards, and it treats all the fake dates as a single draw. For removals, allowing instead for how much the fake dates differ from each other gives a wider one, −39.9% to +79.5%.*

![Estimates next to the same cards at fake dates](figures/fig2_placebo.png)

*Figure 2. Each estimate next to those the same cards give at fake dates. Dashed lines mark ±Δ. Source: MTGGoldfish; author's estimates.*

**They did not do clearly better.** On the list, the cards gained +10.6%. In the year after a fake date, with no list, they gained +8.5% on average, and at 10 of the 26 fake dates they gained at least as much as they did on the list. Over 17 weeks the fake dates average +6.0%, slightly more than the real additions, and 14 of the 22 did at least as well. Each of these gains is measured from the card's own preceding year. So the fake dates do not show cards that were merely expensive. They show cards that, on average, went on getting more expensive against the market before anyone had listed them.

**How close is close.** Net of the fake dates, the estimates for additions and for whole time on the list become −1.0% and +1.9%. Those differences are not measured finely. The second could be as low as −12.1% or as high as +18.2%, so "about as much" means that no difference was found, not that a modest one was ruled out. A gain of Δ, about a quarter, is rejected for both (p = 0.007 and p = 0.004). Nor are the windows the same length: a fake one lasts 52 weeks, and a card's real time on the list up to 95. Over the first twelve months alone the real gain averages +9.7%, still close to the +8.5% at fake dates. That figure is exploratory, an average of monthly estimates with no interval. Letting each card keep its own earlier trend lowers the estimate for whole time on the list from +10.6% to +3.9% (p = 0.39).

**The last weeks before.** The weeks just before the announcements say less. In the nine weeks before the launch, the forty launch cards already stood +3.7% above their baseline, and in the week after it they stood in the same place (exploratory, Appendix B). But the cards added later stood only +0.6% above theirs in the nine weeks before, and most of their gain came afterward. Neither run-up can be told from zero. The case that these cards were already rising rests on the years before the list, and not on its eve.

**What they would have done next.** Their gains were also growing. Over 17 weeks the added cards averaged +3.3% at fake dates in 2023 and +10.2% at fake dates in 2024. That matters for how the results are read, because the cards were chosen by people who could see how they had done. If cards are listed partly because they have been rising, their earlier gains overstate what they would have gone on to do. Two readings frame the answer. If, unlisted, they would have fallen back to their average of the year before, the list is worth the full estimates, +4.9% for additions and +10.6% for whole time on the list. If they would have gone on gaining as they did in the latest year of fake dates, it is worth −4.8% and +0.2%. If they would only have held what they had already gained, the answer lies between. For additions, the two ends differ in sign.

**Removals** are less clear. The cards later removed averaged −14.9% at fake dates, more than the −11.5% after their real removal, but that average comes from 2023. Fake dates in 2023 give −22.3%, and those in 2024 give −2.9%. These cards have fallen this far without a list. They were not doing so in the year before it.

The fake windows overlap, so each set of 22 to 26 estimates carries no more information than two or three independent ones. They show that gains and losses of this size happen without a list. They do not measure them precisely.

### 3.4 Against cards that had been rising as fast

To narrow that range, I compared listed cards with donors that had grown as fast in the year before (exploratory). This needs at least 26 baseline weeks, which 15 additions and 51 cards on the list have.

<!-- table:growth -->
| Comparison | Additions | 95% interval | At fake dates | Whole time on the list | 95% interval | At fake dates |
|---|---|---|---|---|---|---|
| All donors | +6.9% | −4.0% to +19.2% | +6.9% | +12.1% | +0.5% to +25.1% | +9.2% |
| Adjusted for earlier growth | +4.6% | −4.7% to +14.8% | +6.8% | +6.8% | −3.5% to +18.0% | +8.2% |
| Donors matched on earlier growth | +1.2% | −10.2% to +13.8% | — | +6.7% | −5.1% to +20.0% | — |
<!-- /table -->

*Table 3. Listed cards against donors with the same earlier growth. "Adjusted" gives every card a term for its earlier growth. "Matched" uses the five donors nearest in growth to each listed card. The models have no moderators, so the first row differs slightly from Table 1. Matching was not run at fake dates.*

Fast risers do not simply keep rising. A card that climbed steadily through its baseline and then held its price would stand above its baseline average by about half of one year's growth. The cards here stood above theirs by between 23% and 43% of a year's growth, which suggests that they had given some of it back. Allowing for this takes away part of the listed cards' gain: over their whole time on the list it falls from +12.1% to +6.8%, or +6.7% with matched donors, and neither is distinguishable from zero.

The adjustment did badly on its own check. At fake dates, where there was no list, it should have removed most of the gain that these cards showed. It removed almost none: +6.9% became +6.8% for additions, and +9.2% became +8.2% for whole time on the list. The cards that would later be listed were beating unlisted cards with the same recent past. Either something was lifting them that past prices do not show, or growth measured this way is too noisy to capture it.

The comparison that matters survives the change of method. With the adjustment or without it, these cards gained about as much on donors before the list as after.

### 3.5 Cards that were removed

This analysis is exploratory. Followed past the next update, the eight removed cards that remain sit between −19% and −29% relative to donors from the tenth week on. Over weeks 8 to 51 the estimate is −23.1% (p = 0.007), or −19.6% measured from the nine weeks before removal (95% interval −35.4% to −0.9%, p = 0.040). This is the strongest sign in the study that the list moves prices, and two checks on it disagree.

- *Against other cards in the same weeks*, the fall is unusual. Random sets of eight donors rarely move that far (p = 0.015, or p = 0.013 from the weeks before).
- *Against the same cards in 2023*, it is not. At 13 fake dates they went on to average −29.4%, and 11 of the 13 fell at least as far as they did after the real removal. Measured from the weeks before, 3 of the 13 did.

A new fall caused by removal fits these numbers. So does a long decline that paused and resumed. Eight cards cannot separate the two.

## 4. Discussion

### 4.1 The list came second

As a group, these cards had been gaining on the market since 2022. In 2025, Wizards wrote down their names.

It is natural to start from the announcement, see prices go up, and call the first the cause of the second. The announcement is the part that makes news. The years before it, when the same cards were pulling away and had no name in common, made none.

Two objections matter most.

*The growth was about to end, and the list kept it going.* This is the strongest case for the list, and I cannot rule it out. Cards picked after a good run often slow down. But then the list would have had to replace the growth that was lost with about as much of its own, and stop there. That is possible. It is also a coincidence, and the other account does not need one.

*The method could not have seen an effect if there was one.* It could have seen a large rise. When six banned cards became legal, the same method recorded a rise of several hundred percent. It would not reliably have seen a rise of a tenth, and a tenth of a card's price is not small to the person holding the card.

So the list may be better understood as a reading of the market than as a force on it. Wizards set out to name the cards that decide games, and it named cards that buyers, as a group, had already been marking up. Why buyers were doing so, these data cannot say. They can say only that the buyers did not wait for the list.

That is an interpretation, and the next cards can count against it. On December 14, 2026, ten more went on the list. Two of them were unbanned the same day and cannot test it. If I am right about the other eight, two things will hold when they are measured as in section 3.4. Before that date, they were already gaining on unlisted cards that had been rising as fast. In the 17 weeks after it, they will gain about as much as they did before. If they had no such gain, or if it changes sharply, I am wrong about them. If it holds, that will not prove me right. A list that only keeps prices climbing would leave the same trace, and eight cards can show only a large change. No price from after that date is used here. I first wrote this prediction down on December 15, 2026, the day after the list changed, and it is not part of the registration.

### 4.2 Removal

Removal is where this account is weakest. Wizards took ten cards off in October 2025 for reasons that had to do with play (Wizards of the Coast 2025b). More decks could then use them, which should have helped their prices, and over the next year they fell by a fifth or more against the market. If removal did that, the label had been worth something after all. If it did not, these were cards in a long decline, of the kind they had already shown in 2023. Eight cards cannot decide it, and I leave it open.

### 4.3 Limits

The failed positive control comes first, because it touches everything else. The method sees an unbanning, which multiplies a price, and it does not see a reprint. An effect the size of a reprint's could pass unnoticed, so the absence of a large effect here is weaker evidence than its interval suggests.

The comparison with fake dates has a weakness that no adjustment here removes. The list was drawn up in 2025 and 2026 by people who knew how these cards had done in 2022 to 2024. If that helped to get them chosen, their gains at fake dates are partly built in, and measuring the list against them makes the list look weaker than it was.

The main prediction risked little. Δ is 25%, and a label would have had to do something dramatic to exceed it. The test at Δ/2 was the harder one, and neither additions nor whole time on the list passed it.

The measure is part of the problem. MTGGoldfish prices are not sales. They run above recorded sales and track them loosely. Slow or stale prices would blur any quick response.

The sample is everything there was to study, and it is small: 18 additions, 9 removals, and few updates. The design could detect an effect of about 0.6 Δ for additions, or up to 0.8 Δ once the overlap between fake dates is allowed for. For removals it needed 1.5 Δ, so the six-week removal estimate says little. The launch is confounded with the brackets. The study covers paper cards at prices published in US dollars.

### 4.4 Who may look

The failed control asks whether a listed price responds when the market does. Complete sales records might have answered that, and they are closed. eBay completed its purchase of TCGplayer on October 31, 2022 (eBay 2022), which put two of the main venues for single cards under one owner. eBay forbids automated access without its permission (eBay 2026), and its research tool offers no export. TCGplayer forbids scraping without permission and no longer grants new access to its data interface (TCGplayer 2023, 2026). I collected the eBay counts in this paper by saving pages by hand.

Open records would not settle every doubt: none could say why Wizards chose the cards it did. But whether these prices follow the market is a question with an answer, and neither I nor a reader can look it up. That is wrong. The players make the price, and the company keeps the record. I did not ask for an exception, because a question about a public market should not need the permission of the company that owns the building. Totals by card and by week would expose no buyer and no seller. eBay should publish them.

## 5. Conclusion

By the best estimate, listed cards gained about a tenth on the market while they carried the name. If the list raised them, that had to happen. It is not enough. They also had to gain more than they would have without the name, and the nearest I could come to seeing that was to look at the years before there was one. They had gained about as much then. I made that comparison after seeing the results, so it is a finding to be tested and not a test that was passed. The list may still have moved them by a modest amount that this method could not see, and the fall of the cards taken off it is unexplained. But whoever says that the list made these cards expensive has to explain why, as a group, they were already on their way.

## Statements

**Data and code.** The registration, code, file hashes, coverage tables and all estimates are at https://github.com/bapbapbapbap/MTG-Game-changer-price-history-analysis. The price data belong to their sources and are not redistributed.

**AI assistance.** Claude (Anthropic) helped design the study, wrote the code and drafted the text under my direction. I collected the data, ran every analysis of price and sales data on my own computer, and am responsible for the content. Four later exploratory calculations use only public card data and the estimates from those runs, and Claude ran them in its own workspace: the history of precon reprints, the averages of fake-date estimates by year, the intervals in Table 2, and the first-year average in section 3.3.

**Competing interests.** I play Commander, own and trade some of the cards studied, and would like one of them, Rhystic Study, to be banned.

**License.** © 2026 Jacob Hadjiyanis. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Magic: The Gathering is a trademark of Wizards of the Coast, which had no part in this study.

## References

- Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B, 57*(1), 289–300.
- Bloom, H. S. (1995). Minimum detectable effects: A simple way to report the statistical power of experimental designs. *Evaluation Review, 19*(5), 547–556.
- Cengiz, D., Dube, A., Lindner, A., & Zipperer, B. (2019). The effect of minimum wages on low-wage jobs. *Quarterly Journal of Economics, 134*(3), 1405–1454.
- eBay Inc. (2022). *Form 10-Q for the quarter ended September 30, 2022.* U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/1065088/000106508822000030/ebay-20220930.htm
- eBay Inc. (2026). *User agreement*, effective February 20, 2026. https://www.ebay.com/help/policies/member-behaviour-policies/user-agreement?id=5414
- Hughes, J. E. (2022). Demand for rarity: Evidence from a collectible good. *Journal of Industrial Economics, 70*(1), 147–167. https://doi.org/10.1111/joie.12262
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

The result for additions holds in all 15 models that test it, the registered one included (Table A1). In the one that adds the launch cards, the estimate is +7.1% and distinguishable from zero (p = 0.042).

The estimate for whole time on the list is the least stable. It differs from zero in six variations, is not clearly below Δ in the two named in section 3.2, and shrinks to +6.3% when printings are unweighted and to +6.9% without the launch cards. A test that treats random donors as if they had been listed gives p = 0.021 in each market segment, so listed cards did do better than chance would pick. Section 3.3 shows that they also did before the list. The same test finds nothing unusual for additions, removals, or cards added and then removed.

By date of listing, the estimate is +13.6% for the 40 launch cards (95% interval +1.1% to +27.3%) and +7.7% for the 17 added in April 2025 (−8.3% to +26.9%). The one card added in February 2026 allows no usable interval. The launch figure includes whatever the bracket system did. By time since listing, the gain grew from +5.5% in the first month to a peak of +20.4% in the fourteenth, then fell to +7.1% by the twenty-second. Fewer cards are left in the later months (58 at the start, 26 at the end), so part of that path may be a change in which cards are counted.

The result for cards added and then removed fails in three variations: two that keep only six of the ten cards, and one that follows removed cards for longer.

If the trend after an addition may depart from its path by half the largest step seen before it, the interval for additions is −10.9% to +17.2%, still below Δ. If it may depart by a full step, the interval is −17.5% to +26.6%, which is not (after Rambachan and Roth 2023). For removals the same two intervals are −31.6% to +42.1% and −49.4% to +92.0%, too wide to say anything.

<!-- table:robustness -->
| Run | Addition | p(< Δ) | Added then removed | Inside ±Δ | On the list | p(= 0) | p(< Δ) |
|---|---|---|---|---|---|---|---|
| As registered | +4.9% | <.001 | −1.3% | yes | +10.6% | 0.050 | 0.008 |
| October baseline cut to weeks after April 22 | +4.9% | <.001 | — | — | — | — | — |
| Post-windows not cut at the next list update | +4.8% | 0.012 | −12.6% | no | — | — | — |
| Every new printing treated as a reprint | +1.0% | <.001 | −2.3% | no | +17.9% | 0.001 | 0.108 |
| Plain printings only, strict definition | +9.3% | 0.006 | +7.4% | no | +15.9% | 0.009 | 0.080 |
| Plain printings only, regular frames kept | +5.5% | 0.001 | +2.5% | yes | +13.9% | 0.009 | 0.026 |
| Unweighted | +4.6% | 0.005 | +3.9% | yes | +6.3% | 0.319 | 0.004 |
| Stacked weights | +4.9% | <.001 | −1.4% | yes | +11.1% | 0.044 | 0.010 |
| One pooled market segment | +7.4% | 0.003 | +3.3% | yes | +13.9% | 0.011 | 0.029 |
| Without the 60-card play control | +4.6% | 0.001 | — | — | +9.8% | 0.078 | 0.006 |
| 60-card play over 8 weeks | +5.0% | <.001 | — | — | +10.7% | 0.045 | 0.009 |
| Last daily price of the week | +5.3% | <.001 | −1.7% | yes | +10.6% | 0.053 | 0.008 |
| Printings with ≥ 80% of weeks | +4.9% | <.001 | −1.3% | yes | +10.5% | 0.051 | 0.006 |
| Without Sway of the Stars | +4.9% | <.001 | — | — | — | — | — |
| H4 without two short listings | — | — | +1.0% | yes | — | — | — |
| Launch cards added | +7.1% | <.001 | — | — | — | — | — |
| H6 without the launch cards | — | — | — | — | +6.9% | 0.401 | 0.035 |
<!-- /table -->

*Table A1. Registered variations of the models. "Inside ±Δ" is the test of H4b. Bootstrap draws differ from Table 1, so p-values can differ in the third decimal. The stacked weights follow Wing et al. (2024).*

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

## Appendix B. Other exploratory results

None of these tests a registered hypothesis. The paper's argument uses only one, the unbanned cards, to show that the method can see a large change.

**Reprints of listed cards.** A label could also move prices through supply, if Wizards stopped putting listed cards in preconstructed Commander decks, whose average it first used to describe a bracket that allows no Game Changers (Wizards of the Coast 2025a). At first sight it did: reprints there fell from nine in the two years before the launch to two in the 22 months after, and neither of the two cards had been listed yet when its deck came out. The history says otherwise. In the four 22-month periods before those nine, the same cards were reprinted in such decks zero, one, two and zero times. The nine were the exception, and the fall is within chance (p = 0.13). Across all products, listed cards were reprinted 52 times in each period. Their reprints in Masters sets stopped (17, then none), but those of unlisted cards also fell by more than four fifths. Listed cards gained in masterpiece series (10 to 17), in Secret Lair and other box sets (14 to 21) and in other supplemental products (none to 9).

**Cheapest printing.** On each card's cheapest printing, the estimate for time on the list is +17.7% (p = 0.018), against +11.4% for all printings in the same model.

**Unbanned cards.** The six cards unbanned straight onto the list rose by +466% (p = 0.009). Legality and the label arrived together, so this says nothing about the label alone. It does show that the method is not blind: when demand for a card changes sharply on a known day, it sees it. Lutri and Biorhythm were unbanned on the same day, and only Biorhythm was listed. Biorhythm rose +163% and Lutri +552%, but one pair cannot say whether the label was the reason.

**Additions after week 17.** Only one added card is left, between −4.2% and +0.3% relative to donors.

**Sales.** eBay sales of added cards changed by +3.9% (p = 0.67), or +2.4% when sales of all Magic cards are used as the control (p = 0.78). No card in that model had approximate counts, so the planned check without them changes nothing. Sales of the launch cards changed by +16.9% in the first week (p = 0.15). Sales of the four cards banned in September 2024, meant as a benchmark, changed by −6.7%, too imprecisely to compare. Across 372 recorded sales of serialized, judge-gift and masterpiece printings, listing went with +21.7% (95% interval −5.3% to +79.1%, p = 0.15), or +4.5% with only listed cards in the model (p = 0.68). Before the two corrections to the product matching, the first figure was +23.8%, and between them +21.0%.

**The launch.** In the single week after the launch that no later update touches, listed cards stood +3.7% above their baseline, relative to donors (p = 0.26), as they had in the nine weeks before.

**Reprinted alongside unlisted cards.** Four listed cards were reprinted in products where unlisted cards had identical odds per pack. Their prices moved no differently after the reveal (−1.0%, p = 0.83). The 60-card play data for one possible comparison card, Lightning Bolt, is incomplete.

**Price quality.** On regular printings, sales recorded by [PriceCharting](https://www.pricecharting.com) averaged 14.1% below the MTGGoldfish price in the same week. Within a printing, a 10% move in the MTGGoldfish price went with a move of about 5% in sales (slope 0.50, 95% interval 0.29 to 0.71).

## Appendix C. What was left out

**Cards.** Seedborn Muse was dropped from the additions and from whole time on the list, because a reprint overlapped its announcement. For the same reason Deflecting Swat was dropped from the removals and from the cards added and then removed. Trinisphere and Trouble in Pairs were dropped from the removals, because ten weeks on the list left too short a baseline. Consecrated Sphinx was removed on December 14, 2026, after the data end.

**Printings.** MTGGoldfish has no price history for some paper printings, and nothing was filled in for them. Below is the number missing for each card, with foil and nonfoil counted separately and collectors' editions that are not tournament legal left out. The repository identifies each printing.

<!-- table:missing -->
*Listed cards and Lutri (136 printings of 43 cards):* Ad Nauseam 1; Ancient Tomb 4; Aura Shards 3; Biorhythm 2; Bolas's Citadel 7; Chrome Mox 4; Consecrated Sphinx 3; Crop Rotation 7; Cyclonic Rift 4; Deflecting Swat 1; Demonic Tutor 4; Drannith Magistrate 2; Enlightened Tutor 1; Farewell 6; Field of the Dead 4; Fierce Guardianship 3; Force of Will 1; Gamble 1; Grand Arbiter Augustin IV 2; Jeska's Will 3; Jin-Gitaxias, Core Augur 2; Kinnan, Bonder Prodigy 2; Lutri, the Spellchaser 2; Mana Vault 4; Narset, Parter of Veils 5; Natural Order 2; Notion Thief 2; Opposition Agent 4; Orcish Bowmasters 1; Panoptic Mirror 3; Rhystic Study 2; Smothering Tithe 2; Sway of the Stars 1; Teferi's Protection 7; Thassa's Oracle 3; The One Ring 3; Trinisphere 5; Underworld Breach 6; Urza, Lord High Artificer 3; Vampiric Tutor 1; Vorinclex, Voice of Hunger 5; Winota, Joiner of Forces 4; Yuriko, the Tiger's Shadow 4.

*Donors (155 printings of 54 cards):* Aminatou, the Fateshifter 2; Animate Dead 9; Approach of the Second Sun 5; Badlands 2; Bayou 2; Boseiju, Who Shelters All 6; Breeding Pool 6; Casal, Lurkwood Pathfinder 2; City of Brass 6; Copy Artifact 2; Damnation 5; Darksteel Monolith 3; Delighted Halfling 2; Elesh Norn, Grand Cenobite 2; Eternity Vessel 3; Gandalf the White 1; Gemstone Caverns 2; God-Eternal Rhonas 1; Greymond, Avacyn's Stalwart 2; Halo Fountain 4; Hermit Druid 2; Hunting Cheetah 2; Juzám Djinn 1; Liliana of the Dark Realms 3; Lotus Petal 10; Lu Bu, Master-at-Arms 2; Overgrown Tomb 5; Plateau 2; Portal to Phyrexia 2; Ragavan, Nimble Pilferer 6; Reki, the History of Kamigawa 1; Sakashima the Impostor 4; Sauron, the Lidless Eye 1; Savannah 2; Scrubland 2; Show and Tell 2; Sigil of Sleep 1; Solitude 4; Strip Mine 8; Sword of Feast and Famine 1; Taiga 2; Tainted Pact 2; Teferi's Puzzle Box 1; Temple of Abandon 1; Terror of the Peaks 5; The Celestial Toymaker 1; The Seedcore 2; Tribute to the World Tree 4; Ulamog, the Infinite Gyre 1; Underground Sea 2; Urborg 1; Vogar, Necropolis Tyrant 2; Wheel of Fortune 2; Wooded Foothills 1.
<!-- /table -->

## Appendix D. Departures from the plan and steps outside it

After Willroth and Atherton (2024). The repository's log gives the full entry for each row, and its commit history gives the times. The plan was frozen on December 6, 2026. The positive control ran on December 13, and the fake dates and then the registered tests ran on December 14.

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
| Results set beside the fake dates | 3.3 | December 14 | Both sets of numbers | The answer was in view. This is the paper's central comparison, and it is a hypothesis, not a test |
| A trend for each card | 3.3 | December 14 | All registered results | Can also absorb part of a gradual effect |
| Removed cards over 52 weeks, and without each card in turn; results without the two donors listed later | 3.5, 3.2, 2.9 | December 15 | Every result, including the fall itself | Planned because the fall was large |
| Fake dates by year; history of precon reprints | 3.3, Appendix B | December 15 | The estimate at every fake date, and the fall in reprints | The averages by year were one step from numbers already seen |
| Comparison with equally fast-growing donors | 3.4 | December 15 | Every result above, but no card's earlier growth | Failed its own check |
| Intervals for the difference from the fake dates | 3.3, Table 2 | December 15 | A rough version, about −9% to +14% | The wider rule was chosen for the main result |
| Average over the first year | 3.3 | December 15 | The number itself | Description only |
| Weeks before the announcements; count of fake dates at or above the results | 3.3 | December 17 | The numbers themselves | Earlier results, moved or counted |
| Prediction for the cards added on December 14 | 4.1 | December 15 | The list change, and no later price | Not registered. A test of it needs a registration of its own, filed before those prices are examined |

*Table D2. Steps outside the plan. All are exploratory. The exploratory analyses that the plan did name are in Appendix B.*
