# The List Came Second

**What Commander's Game Changers list did, and did not do, to card prices**

Jacob Hadjiyanis

December 2026 · ORCID [0009-0003-3482-9888](https://orcid.org/0009-0003-3482-9888)

## Abstract

On February 11, 2025, Wizards of the Coast published a list of Magic: The Gathering cards it calls Game Changers. No card was altered. Over their time on the list, these cards ran 10.6% ahead of comparable unlisted cards (95% interval −0.1% to +22.2%), which looks like the price of a label. But the same cards had run 8.5% ahead at dates set before the list existed, and they had done it even against cards that were rising as fast. Under a plan registered before any outcome was analyzed, cards added to the list rose 4.9% over 17 weeks (−4.5% to +15.7%), well short of the 25% margin set in advance, and cards added and later removed ended 1.3% below where they began. Removed cards fell 23% over the following year, and I cannot say whether the list caused it. One registered control failed: the method did not detect the price drop that reprints should cause, so a modest effect of the list, in either direction, could have escaped it. What the evidence does show is an order of events. The lead came first. The list came second.

## 1. Introduction

The words on a Magic card do not change. On February 11, 2025, the company that prints them changed what forty of them were called.

They are now Game Changers: cards that Wizards of the Coast says warp games of Commander, the format in which players agree among themselves how strong their decks should be. The name has consequences. Of the five brackets Wizards offers for reaching that agreement, the lowest two allow no Game Changers, the third allows up to three, and the top two allow any number (Wizards of the Coast 2025a). Any table may ignore all of it. The cardboard is the same cardboard.

Suppose you own one. You watch its price climb in the months after the announcement, and you know why it climbed: they put it on the list. This paper is about whether you know that.

There are good reasons to think the list should matter, and they point in opposite directions. A card that fewer decks may play should lose buyers. A card that its own maker has named among the strongest in the format should gain them. Names do move prices in this market. Hughes (2022) shows that cards designated as rare sell for more than cards that do the same thing without the designation. But rarity is a claim about supply, and supply is something a buyer can run out of. "Game Changer" is only a claim about the card. If a claim alone can move a price, this is where to look for it.

It is also where it is easiest to be fooled. Nobody draws up a list of the strongest cards in a format by lot. They pick cards that players already fear, and players tend to want the cards they fear. If those cards were already climbing, then a chart that starts on the day of the announcement will show a rise, and the rise will be real, and the list will have had nothing to do with it.

So I asked the question in a form that could embarrass the answer. I filed my predictions and my methods before analyzing a single outcome. I compared listed cards with unlisted ones drawn at random. Then I moved the announcement to dates when there was no list to announce, and ran everything again. The cards did nearly as well without it.

I found no earlier study that tests the list's effect on prices against a comparison group.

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
- **H2.** The effect varies with card characteristics.
- **H3.** The average effect of an addition is below +Δ. This was my expectation.
- **H4.** For cards added and later removed, the net change is zero (H4a) or within ±Δ (H4b).
- **H6.** Over a card's whole time on the list, the average effect is zero (H6a) or below +Δ (H6b).

H5, on sales volume, was made exploratory before the plan was frozen.

### 2.3 Data

**Prices.** MTGGoldfish publishes a daily paper price for each printing and finish of a card. On December 5, 2026, I collected the full history of all 65 cards that had ever been listed, plus Lutri, the Spellchaser. That day is the end of the data for every series. A weekly price is the median of at least three daily prices. Serialized cards, judge gifts and masterpiece-series printings were set aside for a separate analysis, because their listed prices are often stale, and printings that are not tournament legal were excluded.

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

### 2.7 Smallest effect of interest

A quoted price is only pinned down to within the gap between what stores charge and what they pay. Δ is half that gap, the usual one-way cost of trading (Roll 1984), taken as the median over 200 randomly drawn printings outside the study. This gave Δ = 0.2263 log points, or +25.4% upward and −20.3% downward. That is a wide margin. An effect "below Δ" may still be a moderate one, so the tests are also reported at Δ/2, about 12%.

### 2.8 Validation

Two checks were registered in advance.

**Positive control.** A reprint adds supply and should lower the price of existing printings. The same model was run first on reprints of donor cards. If it did not find a clear drop, every later result was to be reported as coming from a method that had failed validation.

**Fake dates.** The listed cards were run through the same models at fake announcement dates, every four weeks, using only data from before the list existed. The spread of those estimates gives the smallest effect the design could reliably detect (Bloom 1995).

### 2.9 Departures from the plan

Two rules for dating reprints were corrected before any price had been seen, because some set codes in the source data span several releases and produced reprint periods that ended before they began. A planned analysis of Commander deck counts was not run, because archived coverage of the donors fell short of its own threshold. The matching of PriceCharting products to printings was corrected twice after results had been seen; it affects only the sales comparisons in section 3.6.

Two donors, Tainted Pact and Gemstone Caverns, were themselves added to the list on December 14, 2026. Dropping them moves the H6 estimate by less than 0.2 percentage points.

Several analyses were added after earlier results were known. Each was planned in writing before it was run, and each is labeled exploratory where it appears.

## 3. Results

### 3.1 The positive control failed

Reprints of donor cards did not lower the price of existing printings within six weeks. The estimate was +3.5% (95% interval −8.6% to +17.4%, 20 reprints of 18 cards), and the rule required an interval entirely below zero. **Every result below therefore comes from a method that failed its own validation.** Either reprints do not move these prices within six weeks, or the method cannot see it when they do.

Exploratory follow-ups did not settle which. Measured from the nine weeks before the reveal, the estimate is −2.3% (95% interval −6.2% to +1.7%). An unpublished study of 2,847 earlier reprints reports a drop of about 15% within days of the announcement (Mota 2026). Nothing of that size appears here.

### 3.2 Registered tests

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

**Additions.** Cards added to the list rose +4.9% relative to donors over 17 weeks (95% interval −4.5% to +15.7%). That is below Δ, as I expected. It is not clearly below Δ/2 (p = 0.094), and the 90% interval reaches +13.9%.

**Removals.** Removed cards were −11.5% relative to donors over six weeks (95% interval −25.9% to +4.0%). Most of that gap was there before the announcement (Figure 1). The sharp step in the lead window, from +10.2% to −7.3%, is the work of one card, Winota, Joiner of Forces. Without another, Sway of the Stars, the estimate for the six weeks after removal is also −7.3%.

**Added, then removed.** The 10 cards that went on the list and came off again ended −1.3% from where they began. The 90% interval, −14.7% to +14.8%, lies within ±Δ.

**Whole time on the list.** Listed cards averaged +10.6% relative to donors (95% interval −0.1% to +22.2%, p = 0.051). That is below Δ but not below Δ/2 (p = 0.40).

**Any effect, and variation.** The joint test of all effects does not reject (p = 0.067), and no card characteristic predicts the size of the effect after correction.

![Weekly price of added and removed cards relative to donors](figures/fig1_event_paths.png)

*Figure 1. Weekly effects around announcements, with 95% intervals. The nine weeks before are not jointly different from zero for additions (p = 0.11) or removals (p = 0.33). Source: MTGGoldfish; author's estimates.*

### 3.3 The same cards before there was a list

<!-- table:placebo -->
| Window | Estimate | Fake dates | Mean at fake dates | Estimate − mean | Share of fake dates as extreme | MDE ÷ Δ |
|---|---|---|---|---|---|---|
| Addition, weeks 0–16 | +4.9% | 22 | +6.0% | −1.0% | 0.64 | 0.60 |
| Removal, weeks 0–5 | −11.5% | 22 | −14.9% | +3.9% | 0.55 | 1.52 |
| Whole time on the list | +10.6% | 26 | +8.5% | +1.9% | 0.38 | 0.58 |
<!-- /table -->

*Table 2. Estimates next to the same cards at fake dates before the list existed. "As extreme" means at least as large in the direction of the estimate. MDE is the smallest effect the design could reliably detect. The fake dates were registered; this comparison is exploratory.*

![Estimates next to the same cards at fake dates](figures/fig2_placebo.png)

*Figure 2. Each estimate next to those the same cards give at fake dates. Dashed lines mark ±Δ. Source: MTGGoldfish; author's estimates.*

This is the test the paper turns on. If the list lifted these cards, they should do better with it than without it.

The cards that would later be listed were already outgrowing donors. Over 52-week windows at fake dates they averaged +8.5%, close to the +10.6% of their actual time on the list. Over 17 weeks they averaged +6.0%, slightly more than the real additions. Net of their own history, the estimates for additions and for whole time on the list become −1.0% and +1.9%. Letting each card keep its own earlier trend lowers the second from +10.6% to +3.9% (p = 0.39).

Their lead was also growing. Over 17 weeks the added cards averaged +3.3% at fake dates in 2023 and +10.2% at fake dates in 2024. That matters for how the results are read, because the cards were chosen knowing how they had done. If cards are listed partly because they have been rising, their earlier growth overstates what they would have gone on to do. Two readings mark the ends. If the growth would have stopped on its own, the list is worth the full estimates, +4.9% for additions and +10.6% for whole time on the list. If it would have continued at its latest pace, the list is worth −4.8% and +0.2%. For additions, the two ends differ in sign.

Removals are less clear. The cards later removed averaged −14.9% at fake dates, more than the −11.5% after their real removal, but that average comes from 2023. Fake dates in 2023 give −22.3%, and those in 2024 give −2.9%. These cards have fallen this far without a list. They were not doing so in the year before it.

The fake windows overlap, so each set of 22 to 26 estimates carries no more information than two or three independent ones. They show that drift of this size happens without a list. They do not measure it precisely.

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

Fast risers do not simply keep rising. A donor that had held all its gains would stand above its baseline average by about half of one year's growth. Donors kept between 23% and 43%. Allowing for this takes away part of the listed cards' lead: over their whole time on the list it falls from +12.1% to +6.8%, or +6.7% with matched donors, and neither is distinguishable from zero.

The adjustment did badly on its own check. At fake dates, where there was no list, it should have removed most of the lead that these cards had. It removed almost none: +6.9% became +6.8% for additions, and +9.2% became +8.2% for whole time on the list. The cards that would later be listed were beating unlisted cards with the same recent past. Either something was lifting them that past prices do not show, or growth measured this way is too noisy to capture it.

The comparison that matters survives the change of method. With the adjustment or without it, these cards led donors by about as much before the list as after.

### 3.5 Robustness

The result for additions holds in all 15 models that test it, the registered one included (appendix, Table A1). In the one that adds the launch cards, the estimate is +7.1% and distinguishable from zero (p = 0.042).

The estimate for whole time on the list is the least stable. It differs from zero in six variations, and shrinks to +6.3% when printings are unweighted and to +6.9% without the launch cards. A test that treats random donors as if they had been listed gives p = 0.021 in each market segment, so listed cards did do better than chance would pick. Section 3.3 shows that they also did before the list.

The result for cards added and then removed fails in three variations: two that keep only six of the ten cards, and one that follows removed cards for longer.

If the trend after an addition may depart from its path by half the largest step seen before it, the interval for additions is −10.9% to +17.2%, still below Δ. If it may depart by a full step, the interval is −17.5% to +26.6%, which is not (after Rambachan and Roth 2023).

### 3.6 Other exploratory results

**Removed cards over a year.** Followed past the next update, the eight removed cards that remain sit between −19% and −29% relative to donors from the tenth week on. Over weeks 8 to 51 the estimate is −23.1% (p = 0.007), or −19.6% measured from the nine weeks before removal (95% interval −35.4% to −0.9%, p = 0.040). This is the strongest sign in the study that the list moves prices, and two checks on it disagree.

- *Against other cards in the same weeks*, the fall is unusual. Random sets of eight donors rarely move that far (p = 0.015, or p = 0.013 from the weeks before).
- *Against the same cards in 2023*, it is not. At 13 fake dates they went on to average −29.4%, and 11 of the 13 fell at least as far as they did after the real removal. Measured from the weeks before, 3 of the 13 did.

A new fall caused by removal fits these numbers. So does a long decline that paused and resumed. Eight cards cannot separate the two.

**Reprints of listed cards.** A label could also move prices through supply, if Wizards stopped putting listed cards in preconstructed Commander decks, whose average it first used to describe a bracket that allows no Game Changers (Wizards of the Coast 2025a). At first sight it did: reprints there fell from nine in the two years before the launch to two in the 22 months after, and neither of the two cards had been listed yet when its deck came out. The history says otherwise. In the four 22-month periods before those nine, the same cards were reprinted in such decks zero, one, two and zero times. The nine were the exception, and the fall is within chance (p = 0.13).

**Cheapest printing.** On each card's cheapest printing, the estimate for time on the list is +17.7% (p = 0.018), against +11.4% for all printings in the same model.

**Unbanned cards.** The six cards unbanned straight onto the list rose by +466% (p = 0.009). Legality and the label arrived together, so this says nothing about the label alone. It does show that the method is not blind: when demand for a card changes sharply on a known day, it sees it.

**Sales.** eBay sales of added cards changed by +3.9% (p = 0.67). Sales of the four cards banned in September 2024, meant as a benchmark, changed by −6.7%, too imprecisely to compare. Across 372 recorded sales of serialized, judge-gift and masterpiece printings, listing went with +21.7% (95% interval −5.3% to +79.1%, p = 0.15), or +4.5% with only listed cards in the model (p = 0.68).

**The launch.** In the single week after the launch that no later update touches, listed cards stood at +3.7% (p = 0.26), the same distance above donors as in the weeks before.

**Reprinted alongside unlisted cards.** Four listed cards were reprinted in products where unlisted cards had identical odds per pack. Their prices moved no differently after the reveal (−1.0%, p = 0.83). The 60-card play data for one possible comparison card, Lightning Bolt, is incomplete.

**Price quality.** On regular printings, sales recorded by [PriceCharting](https://www.pricecharting.com) averaged 14.1% below the MTGGoldfish price in the same week. Within a printing, a 10% move in the MTGGoldfish price went with a move of about 5% in sales (slope 0.50, 95% interval 0.29 to 0.71).

## 4. Discussion

### 4.1 The list came second

These cards had been pulling ahead of the market since at least 2022. In 2025, Wizards wrote down their names.

That is the simplest account of what section 3 found, and it reverses the usual one. The usual one starts from the announcement, sees the price go up, and calls the first the cause of the second. It is a natural mistake, because the announcement is the part that makes news. The years before it, when the same cards were pulling away and nobody had a name for them, made none.

Three objections deserve an answer.

*These were simply cards on a run, and runs continue.* Partly. Allowing for earlier growth takes away almost half of the lead that listed cards held while listed. But it takes away almost nothing from the lead they held before. Set beside unlisted cards that were rising just as fast, the cards that would be named still did better. Something set them apart that the price chart alone did not show, and the people who wrote the list seem to have been looking at the same thing.

*The growth was about to end, and the list kept it going.* This is the strongest case for the list, and I cannot rule it out. Cards picked after a good run often slow down, so an end to the growth would have been no surprise. But then the list would have had to make up what was lost and stop there, leaving the cards with about the lead they already had. That is possible. It asks more of the list than the other account does.

*The method could not have seen an effect if there was one.* It could have seen a large one. When six banned cards became legal, the same method recorded a rise of several hundred percent. It would not reliably have seen a small one, and a tenth of a card's price is not small to the person holding the card. What I can say is that being named did not send prices up by a quarter, and that the rise people can see on a chart is one these cards were already making.

What is a list like this, then, if it is not a cause? It may be a reading. Wizards set out to name the cards that decide games, and it named cards that the market had been marking up for years. Two judgments, one made by a panel and one made by thousands of buyers, landed on the same cards, and the buyers got there first.

That account can be wrong, and it makes a prediction that could show it. On December 14, 2026, ten more cards went on the list. Two of them served as comparison cards in this study, but the ten are not examined as a group here, and no price from after that date is used. If the list reads the market, those ten were already beating unlisted cards that had been rising as fast, and they will go on at about the same pace. If the list moves the market, they will break from that pace after December 14. Anyone can check.

### 4.2 The cards that were let go

If the list has a grip on prices, the place to look is where it let go.

Wizards removed ten cards in October 2025 for reasons that had to do with play. Some cost too much to cast to belong on a list about early turns. Some matter mainly as commanders, which a table can decline to face (Wizards of the Coast 2025b). Removal opened more decks to these cards, and a card that more decks can play should be worth more. Over the next year they fell by a fifth or more against the market.

If removal did that, then the label had been worth something after all, as a mark of strength that buyers paid for and stopped paying for when it was taken away. If it did not, these were cards whose moment was passing, and the list let them go for the same reason that buyers did. The second fits the rest of this paper better. Eight cards are not enough to choose, and I have not pretended that they are.

### 4.3 Limits

The failed positive control comes first, because it touches everything else. The method sees an unbanning, which multiplies a price, and it does not see a reprint. An effect the size of a reprint's could pass unnoticed, so the absence of a large effect here is weaker evidence than its interval suggests.

The comparison with fake dates has a weakness that no adjustment here removes. The list was drawn up in 2025 and 2026 by people who knew how these cards had done in 2022 to 2024. If that helped to get them chosen, their lead at fake dates is partly built in, and measuring the list against it makes the list look weaker than it was.

The main prediction risked little. Δ is 25%, and a label would have had to do something dramatic to exceed it. The test at Δ/2 was the harder one, and neither additions nor whole time on the list passed it.

The measure is part of the problem. MTGGoldfish prices are not sales. They run above recorded sales and track them loosely. Slow or stale prices would blur any quick response.

The sample is everything there was to study, and it is small: 18 additions, 9 removals, and few updates. The design could detect an effect of about 0.6 Δ for additions, or up to 0.8 Δ once the overlap between fake dates is allowed for. For removals it needed 1.5 Δ, so the six-week removal estimate says little. The launch is confounded with the brackets. The study covers paper cards at prices published in US dollars.

### 4.4 Who may look

This study measured prices and not sales, because the sales are closed.

eBay completed its purchase of TCGplayer on October 31, 2022 (eBay 2022), which put two of the main venues for single cards under one owner. eBay's user agreement forbids any automated access without its permission (eBay 2026). Its research tool shows three years of sales and offers no export. TCGplayer's terms forbid scraping without permission, and the company no longer grants new access to its data interface (TCGplayer 2023, 2026). I collected the eBay counts in this paper by saving pages by hand, one card at a time. TCGplayer's own sales history is missing.

That has a cost, and this paper shows what it is. The control that failed is the one that asks whether a listed price responds when the market does. Sales might have answered it. Because the sales are closed, the most important doubt about these findings is one that I cannot resolve, and neither can a reader.

It is also wrong. The players make this market. They list the cards, they buy them, and every price in it is something one of them agreed to. The players make the price, and the company keeps the record. That record is the best evidence there is of whether a price is fair, whether a spike is real, or what a decision in a boardroom did to the value of something on your shelf. I did not ask for an exception. A question about a public market should not need the permission of the company that owns the building. Totals by card and by week would expose no buyer and no seller. eBay should publish them.

## 5. Conclusion

It is easy to believe that a company can raise the price of a thing by naming it. Here was a rare chance to see it happen: the same cards, a new name, a known date. The cards did run ahead of the market, by about as much as they had been running ahead of it before anyone gave them a name.

A modest effect could be hiding in that, in either direction, and the control that failed is a reason to keep looking. But whoever says that the list made these cards expensive has to explain why they were already on their way.

## Statements

**Data and code.** The registration, code, file hashes, coverage tables and all estimates are at https://github.com/bapbapbapbap/MTG-Game-changer-price-history-analysis. The price data belong to their sources and are not redistributed.

**AI assistance.** Claude (Anthropic) helped design the study, wrote the code and drafted the text under my direction. I collected the data, ran the analyses on my own computer, and am responsible for the content.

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
- Wing, C., Freedman, S. M., & Hollingsworth, A. (2024). *Stacked difference-in-differences* (NBER Working Paper 32054).
- Wizards of the Coast. (2025a, February 11). *Introducing Commander Brackets beta.* https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta
- Wizards of the Coast. (2025b, October 21). *Commander Brackets beta update.* https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-october-21-2025

## Appendix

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
