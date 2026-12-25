# Commander's Game Changers List and Card Prices

**A preregistered test**

Jacob Hadjiyanis

December 2026 · ORCID [0009-0003-3482-9888](https://orcid.org/0009-0003-3482-9888)

## Abstract

In February 2025, Wizards of the Coast began naming Magic: The Gathering cards Game Changers, a label the lower Commander brackets exclude or limit. In a study registered before any outcome was analyzed, I asked whether being listed changes a card's paper price. Listed cards were compared with randomly drawn unlisted cards, each against its own baseline, and the results were tested against a smallest effect of interest, Δ, of +25.4%: half the gap between what stores charge and what they pay. The method failed its registered check: reprints of comparison cards did not show the expected drop over six weeks (+3.5%, 95% interval −8.6% to +17.4%), so nothing shows that these prices would follow an effect near Δ. With that caveat, the effect of an addition (+4.9%), the net change for cards added then removed (−1.3%) and the difference over a card's whole time on the list (+10.6%, p = 0.051) were each smaller than Δ but not shown to be smaller than Δ/2 (about 12%), and none differed from zero. Effects below about 14% to 21%, or 41% to 76% for removals, could not be told from zero. The largest estimate could not be attributed to the label: the same cards stood 8.5% above their baseline at fake dates before the list existed (exploratory). Variation between kinds of card was neither shown nor ruled out.

## 1. Question

On February 11, 2025, Wizards of the Coast published a list of Magic: The Gathering cards it calls Game Changers. The list belongs to its Commander bracket system, in which players agree on how strong their decks should be: of the five brackets, the lowest two allow no Game Changers, the third allows up to three, and the top two allow any number (Wizards of the Coast 2025). No card's text changed.

This paper asks whether being on the list changes a card's paper price. An effect could go either way. A card that fewer decks may play is needed by fewer players, and a card that its maker names among the strongest in the format may be wanted by more. Labels have moved prices in this market before: Hughes (2022) finds that cards designated rare sell for more than cards that do the same thing without the designation.

Section 2 gives the design and the reason for each part of it, section 3 the results, and section 4 what would answer the question better.

## 2. What I tested

### 2.1 The list and its changes

I rebuilt the list's membership from Wizards' announcements. Four updates fall inside the data.

| Date | Added | Removed | Unbanned onto the list |
|---|---|---|---|
| February 11, 2025 (launch) | 40 | 0 | 0 |
| April 22, 2025 | 18 | 2 | 5 |
| October 21, 2025 | 0 | 10 | 0 |
| February 9, 2026 | 1 | 0 | 1 |

A fifth update, on December 14, 2026, came after the data end and is not studied here. The list launched together with the brackets, so any estimate that includes the launch cards includes whatever the bracket system did. The six cards unbanned straight onto the list became legal and became Game Changers on the same day, so their prices cannot separate the two, and they are left out of every test of additions. When one of them, Sway of the Stars, came off the list in October 2025, only the label changed, so its removal counts as a removal.

### 2.2 Registration

Card prices are public, and I had seen some of them before the study began. So the hypotheses, sample, models and decision rules were frozen on December 6, 2026 (repository tag `prereg-v1`) and filed with the Open Science Framework (https://osf.io/2mucp) before any outcome was analyzed, with a log of the prices that I or the AI assistant had already seen. The plan follows the template of van den Akker et al. (2021) for secondary data. The first registered test ran on December 13.

- **H1.** Status has some effect in the weeks after an announcement.
- **H2.** The effect varies with card characteristics.
- **H3.** The average effect of an addition is below +Δ.
- **H4.** For cards added and later removed, the net change is zero (H4a) or within ±Δ (H4b).
- **H6.** Over a card's whole time on the list, the average effect is zero (H6a) or below +Δ (H6b).

H5, on sales volume, was made exploratory before the plan was frozen. Before the freeze I expected the effect to vary with card characteristics, and expected no clear positive effect once the rest of the market was controlled for. H2, H3 and H6b test those expectations.

### 2.3 Data

**Prices.** Sales records by card and week would be the best measure, but the main venues for single cards do not release them: eBay forbids automated access without permission and its research tool offers no export (eBay 2026), and TCGplayer forbids scraping and no longer grants new access to its data interface (TCGplayer 2023, 2026). MTGGoldfish publishes a free daily price for every printing and finish, back to its release, so it was the one source covering every card over the whole period. On December 5, 2026, I collected the full history of all 65 cards that had ever been listed, plus Lutri, the Spellchaser, which was unbanned in February 2026 without being listed. That day is the end of the data for every series. A weekly price is the median of at least three daily prices, which damps one-day errors. Serialized cards, judge gifts and masterpiece-series printings were set aside, because their listed prices are often stale, and printings that are not tournament legal were excluded.

**Play outside Commander.** Some listed cards are also played in 60-card formats, where the list has no force, and demand from those formats could move their prices on its own. I measured it as the share of top-8 decks on MTGTop8 containing the card over the trailing four weeks, summed over six formats ("60-card play").

**Other sources.** Scryfall supplied legality, Reserved List status, and reveal and release dates. PriceCharting supplied individual recorded sales. eBay's research tool, saved by hand one page per card, supplied weekly counts of sales with all of a card's printings counted together; they enter only exploratory analyses.

### 2.4 Comparison cards

Listed cards were compared with "donors," cards that had not been on the list. Drawing them at random, rather than picking look-alike cards, kept my judgement out of the comparison. The pool was every Commander-legal card first printed before February 2024 whose legality had not changed since 2023, excluding extra-turn cards, nonland tutors and mass land denial, which the bracket rules restricted separately on the same days. That left 25,560 cards.

From these, 124 donors were drawn within strata of price and Reserved List status, so that donors came from the same parts of the market as listed cards. Every comparison had at least 39 usable donors in each of two market segments, Reserved List and not. A donor was usable only if its price before the event lay inside the range of the listed cards, $1.23 to $3,162.31. The registered screen meant to do this before the draw had almost no effect, because one implausible Imperial Seal price set its threshold at 99.9%; I ran it as written. Two donors, Tainted Pact and Gemstone Caverns, were themselves added to the list on December 14, 2026, after the data end; dropping them moves the estimate for whole time on the list by less than 0.2 percentage points.

### 2.5 Windows

Each update has its own calendar. News of an update can circulate before it is published, so the nine weeks before it are a lead window, where anticipation would show, and up to 52 weeks before that are the baseline. The window after an update closes before the next update's lead window opens, so that each contains exactly one update: 17 weeks for April 2025, 6 for October 2025 and 35 for February 2026.

Reprints also move prices. Any week from 63 days before a reprint's reveal to 30 days after its release was removed, for listed cards and donors alike. Cards whose event fell inside such a period, or that had fewer than nine baseline weeks left, were dropped from that update (Appendix C). This left 18 additions and 9 removals, 10 cards that were both added and removed, and 58 cards for the analysis of whole time on the list.

### 2.6 Models

The short-window model is a stacked difference-in-differences regression of the log weekly price. Each update forms its own stack, so a card treated at one update never serves as a control for another (Cengiz et al. 2019):

log P = printing × update effects + week × update × segment effects + Lead + Post + Post × moderators + 60-card play

Printing effects compare each printing only with itself. Week effects remove whatever donors in the same segment did that week, which is how the rest of the market is controlled for. Additions and removals have separate terms. The moderators are price before the event, foil, Reserved List status and earlier 60-card play. Every card carries the same total weight, however many printings it has.

H4 compares the weeks before a card's addition with the weeks after its removal. H6 compares the weeks before an addition with the card's time on the list, up to its first reprint, its removal or the end of the data.

Few cards are treated, and standard errors clustered on few cards are too small. So p-values and intervals come from a wild cluster restricted bootstrap by card, with Webb weights and 9,999 draws (MacKinnon and Webb 2017; Roodman et al. 2019). Tests use α = .05, and H2 is corrected across its terms (Benjamini and Hochberg 1995). Effects are reported as percentages.

**What an estimate measures.** Each estimate is the average log price of listed cards over a window, minus their average over their baseline, minus the same difference for donors over the same weeks. Anything about a card that does not change, such as how strong it is or how much more it costs than other cards, drops out. An estimate measures the label only if listed cards would otherwise have kept the relation to donors that they had over their baseline. An estimate does not say when, within the two windows, a difference arose.

### 2.7 Smallest effect of interest

A quoted price is only pinned down to within the gap between what stores charge and what they pay, so a smaller move cannot be told from noise in the quote. Δ is half that gap, the usual one-way cost of trading (Roll 1984), taken as the median over 200 printings. So that setting the threshold touched no study prices, they came from outside both the listed cards and the donor pool: cards never listed and first printed after February 2024. They were drawn in an order fixed in advance from 2,503 eligible printings; 76 that came up in the draw had no spread on MTGGoldfish and were passed over, and all spreads were read on one day, December 13, 2026. This gave Δ = 0.2263 log points, or +25.4% upward and −20.3% downward.

These newer printings are probably cheaper, on the whole, than the long-standing cards on the list, and percentage spreads are usually wider on cheaper cards. If both hold, Δ overstates the trading cost of the cards studied, and a bound at Δ is easier to meet than it should be. For that reason, and because an effect below Δ may still be a moderate one, the tests are also reported at Δ/2, about 12%, and at 2Δ, +57.2%.

H3 and H6b ask whether the upper limit of the 90% interval lies below +Δ; H4b asks whether the whole 90% interval lies within ±Δ. Each is reported beside the two-sided test against zero.

### 2.8 Validation

Two checks were registered in advance.

**Positive control.** If the method could not find the drop that a reprint should cause, a null result for the list would say little. A reprint adds supply and should lower the price of existing printings, so the same model was run first on reprints of donor cards. If it did not find a clear drop, every later result was to be reported as coming from a method that had failed validation.

**Fake dates.** The listed cards were run through the same models at fake announcement dates, every four weeks, using only data from before the list existed. The spread of those estimates gives the smallest effect the design could reliably detect (Bloom 1995). That was their only registered use.

### 2.9 Departures from the plan

Appendix D lists every departure from the plan and every step that was not in it, with what was known at the time, in the form recommended by Willroth and Atherton (2024). The one correction made after its own results were seen, to the matching of PriceCharting sales, is given in both versions in section 3.1. Analyses added after earlier results were known are labeled exploratory where they appear. The exploratory analyses that the plan named are in Appendix E, or in the section where they bear on a result.

## 3. Results

### 3.1 Whether these prices can show an effect

The positive control failed. Over the six weeks after the reveal of 20 reprints of 18 donor cards, the existing printings stood +3.5% relative to other donors (95% interval −8.6% to +17.4%), and the rule required an interval entirely below zero. As registered, every result below carries that flag.

The interval excludes drops larger than 8.6%. An earlier study of reprints, on other data and over other windows, reports a drop of about 15% within days of the announcement (Mota 2026). Exploratory follow-ups did not settle why. Measured from the nine weeks before the reveal, the estimate is −2.3% (95% interval −6.2% to +1.7%); on each card's cheapest printing it is −0.6%; over the weeks more than 30 days after release it is −4.0% (95% interval −16.0% to +7.8%). None differs from zero. Sales did respond: eBay sales of the same cards stood +64.2% above their baseline in the six weeks after the reveal, relative to other donors (p < .001; exploratory). The reprints changed something in this market that the listed prices did not clearly show.

The prices did follow a much larger change: the six cards unbanned straight onto the list stood +466% above their baseline (exploratory). Legality and the label arrived together, so this says nothing about the label. On one day in February 2026, Biorhythm was unbanned onto the list and Lutri was unbanned without being listed; Biorhythm stood +163% above its baseline and Lutri +552%, one pair with no usable interval.

MTGGoldfish prices are listed prices, not sales. On regular printings of listed cards, recorded sales on PriceCharting averaged 14.1% below the MTGGoldfish price in the same week, and within a printing a 10% move in the MTGGoldfish price went with a move of about 5% in sales (slope 0.50, 95% interval 0.29 to 0.71; exploratory). The matching of PriceCharting products to printings was corrected after these results were seen; the first version gave 13.2% and 0.60.

So no check in the study shows that these prices would follow an effect near Δ. The bounds in section 3.3 mean what they say only if they would.

### 3.2 How precise the estimates are

From the spread of the estimates at fake dates, the design could reliably detect an addition effect of +14.6% and an effect over whole time on the list of +13.9%, about 0.6 Δ. For removals it could detect only an effect of +41.1%, or 1.5 Δ.

The fake dates overlap: their 22 to 26 estimates carry about as much information as 1.3 independent draws for additions, 2.4 for whole time on the list and 0.7 for removals (exploratory). Allowing for that raises the detectable effects to +20.7%, +16.9% and, for removals, +76.0%. For additions and whole time on the list, effects below about 14% to 21% could not be told from zero, and the six-week removal estimate in section 3.3 says little.

### 3.3 The registered tests

<!-- table:main -->
| Question | Test | Estimate | 95% interval | p | Result | p at Δ/2 | Result at Δ/2 |
|---|---|---|---|---|---|---|---|
| Any effect in the short window? | H1, joint test of 9 terms | | | 0.067 | Not rejected | | |
| Does the effect vary by card? | H2, 11 moderator terms | | | 0.378 (smallest adjusted) | None rejected | | |
| Addition, weeks 0–16 | H3, below +Δ | +4.9% | −4.5% to +15.7% | <.001 | Holds at +Δ | 0.094 | Not shown at +Δ/2 |
| Removal, weeks 0–5 | Estimate only | −11.5% | −25.9% to +4.0% | 0.137 | | | |
| Added then removed, net | H4a, equals 0 | −1.3% | −18.0% to +19.9% | 0.882 | Not rejected | | |
| | H4b, inside ±Δ | | −14.7% to +14.8% (90%) | 0.015 | Holds at ±Δ | 0.117 | Not shown at ±Δ/2 |
| Whole time on the list | H6a, equals 0 | +10.6% | −0.1% to +22.2% | 0.051 | Not rejected | | |
| | H6b, below +Δ | | | 0.007 | Holds at +Δ | 0.402 | Not shown at +Δ/2 |
<!-- /table -->

*Table 1. Registered tests. Every result rests on the failed check in section 3.1: a bound that holds at a threshold means the effect is smaller than that threshold only if these prices would show an effect of that size. The bounds at Δ/2 were registered alongside those at Δ (section 2.7). Estimates are relative to donors and to each card's own baseline. P-values for bounds are one-sided; for H4b the larger of the two one-sided p-values. The models use 98,922 weekly prices for the short window, 62,544 for H4 and 174,180 for H6.*

Each of the three bounds held at Δ, and none of the three estimates differed from zero. None of the three holds at Δ/2, about 12%, the lower threshold that section 2.7 reports because Δ probably overstates the trading cost of these cards. For additions over weeks 0 to 16, the upper limit of the 90% interval is +13.9%; for the 10 cards added and later removed, the 90% interval runs from −14.7% to +14.8%. By the registered reading, a net change within ±Δ supports a full reversal, which a restriction account predicts, over a lasting residue, which a signal of strength predicts; a reversal within ±Δ/2 was not shown. All three bounds also hold at 2Δ, +57.2% (p ≤ .002).

Neither the joint test of the short-window effects (H1, p = 0.067) nor any of the 11 moderator terms (H2) was rejected, the latter after correction (smallest adjusted p = 0.378). Several moderator intervals are wide: over whole time on the list, the effect for Reserved List cards is +31.5% relative to other cards (95% interval −5.5% to +90.6%; Table A2). Variation between kinds of card was neither shown nor ruled out, although I had expected it before the freeze (section 2.2). My other expectation, no clear positive effect once the rest of the market was controlled for, is consistent with the bound on additions, within the limits of section 3.1. The plan also read sales beside prices, since both rising together would point to a shift in demand: eBay sales of added cards stood +3.9% relative to donors (p = 0.67; exploratory), or +2.4% with sales of all Magic cards as the control (p = 0.78), so neither moved clearly.

**Removals.** No threshold was registered for removals. Over weeks 0 to 5, removed cards stood −11.5% from their baseline relative to donors (95% interval −25.9% to +4.0%), but the weekly estimates already stood between −7.3% and −10.8% from seven weeks before the announcement (Figure 1), and section 3.2 shows that the design could detect only a large removal effect. Followed past the next update (an exploratory path the plan named), the eight removed cards with later prices stood between −17.4% and −29.3% from their baseline relative to donors in each week from 8 to 51. Two checks planned after that path was seen (exploratory) leave it unexplained. It is unusual against randomly drawn donors (permutation p = 0.015). At 13 fake dates in 2023, six or seven of the same cards stood −29.4% on average over the same weeks, against −23.1% for the real removals; measured instead from the nine weeks before each date, the real decline, −19.6%, is reached at 3 of the 13. Neither check is a test of the label.

![Weekly price of added and removed cards relative to donors](figures/fig1_event_paths.png)

*Figure 1. Weekly effects around announcements, with 95% intervals. The nine weeks before are not jointly different from zero for additions (p = 0.11) or removals (p = 0.33). Source: MTGGoldfish; author's estimates.*

**Variations.** The bound on additions holds in every registered variation (Table A1). Under the looser of the two registered bounds on a departing trend, approximated after Rambachan and Roth (2023), a 95% interval around the change from the week before the announcement runs from −17.5% to +26.6%, which reaches above Δ. The bound on cards added and then removed fails in 3 variations, and the bound on whole time on the list in 2.

### 3.4 The least stable result

The estimate for whole time on the list, +10.6%, is the least stable. The registered test does not reject zero (p = 0.051). The registered permutation check, which treats each donor in turn as if it had been listed, does (p = 0.021 in each market segment), and so do 5 of the 10 registered variations that estimate it; the other 5 do not (Table A1).

At 26 fake dates before the list existed, over 52-week windows, the same cards stood on average +8.5% above their baseline relative to donors (Appendix B; exploratory). That average has no test of its own, and the comparison with the real estimate was chosen after both numbers were known. The real estimate exceeds it by +1.9% (95% interval −12.1% to +18.2%). Whether listed cards would have kept their baseline relation to donors without the list is untested, so even if the +10.6% held, the design could not attribute it to the label.

## 4. What would answer the question

Each limit in section 3 names something that would settle it. None was available to this study, for the reasons in the last column.

| What would help | What it would settle | Why it was not used here |
|---|---|---|
| Sales records by card and week | Whether listed prices follow sales, and an outcome measured in sales (section 3.1) | eBay forbids automated access without permission and its research tool has no export; TCGplayer forbids scraping and grants no new access to its data interface (section 2.3). PriceCharting records individual sales for only some printings and months, so it served as a check on MTGGoldfish, not as the outcome |
| A price measure that shows a known shock near Δ | Whether a bound at Δ means anything (section 3.1) | The one registered shock, reprints of donor cards, showed no clear drop in these prices |
| Spreads measured on the listed cards | Δ for the cards studied (section 2.7) | Δ was set on cards outside the study, so that setting it touched no study prices |
| More list changes | Narrower intervals (section 3.2) | Four updates fall inside the data. The update of December 14, 2026 came after the data end; its changes could be tested under a plan registered before their later prices are seen |
| Cards listed by a rule other than Wizards' choice | Whether a difference comes from the label or from the cards' own pattern (section 3.4) | None exist: Wizards chose every listed card |

*Table 2. What would answer the question, and why it was not used here.*

## 5. Conclusion

Does being on the list change a card's paper price? This study does not settle it. The three registered estimates were each smaller than Δ (+25.4%) and none differed from zero, but the method failed its check against reprints, so nothing shows that these prices would follow an effect of that size, and none of the three bounds held at Δ/2. For additions and whole time on the list, effects below about 14% to 21% could not be told from zero, and the largest estimate, +10.6%, could not be attributed to the label.

## Statements

**Data and code.** The registration, code, file hashes, coverage tables and all estimates are at https://github.com/bapbapbapbap/MTG-Game-changer-price-history-analysis. The price data belong to their sources and are not redistributed.

**AI assistance.** Claude (Anthropic) helped design the study, wrote the code and drafted the text under my direction. I collected the data, ran every analysis of price and sales data on my own computer, and am responsible for the content. Three later exploratory calculations use only committed estimates or card metadata, and Claude ran them in its own workspace: the intervals in Table B1, and the reprint counts, fake-date estimates by year and first-year comparison in Table D3.

**Funding.** The study had no funding, and no data were bought.

**Competing interests.** I play Commander, own and trade some of the cards studied, and would like one of them, Rhystic Study, to be banned.

**License.** © 2026 Jacob Hadjiyanis. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Magic: The Gathering is a trademark of Wizards of the Coast, which had no part in this study.

## References

- Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B, 57*(1), 289–300.
- Bloom, H. S. (1995). Minimum detectable effects: A simple way to report the statistical power of experimental designs. *Evaluation Review, 19*(5), 547–556.
- Cengiz, D., Dube, A., Lindner, A., & Zipperer, B. (2019). The effect of minimum wages on low-wage jobs. *Quarterly Journal of Economics, 134*(3), 1405–1454.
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
- Wizards of the Coast. (2025, February 11). *Introducing Commander Brackets beta.* https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta

## Appendix A. Variations of the registered models

The bound on additions holds in every variation of the model that tests it (Table A1). In the one that adds the launch cards, the estimate is +7.1% and differs from zero (p = 0.042).

The estimate for whole time on the list differs from zero in five registered variations and in the added one, is not shown to be below Δ in two (every new printing treated as a reprint, +17.9%, p = 0.108; plain printings under the strict definition, +15.9%, p = 0.080), and is +6.3% when printings are unweighted and +6.9% without the launch cards. The registered permutation check gives p = 0.021 in each market segment for this estimate, and finds nothing unusual for additions, removals, or cards added and then removed.

By date of listing, the estimate is +13.6% for the 40 launch cards (95% interval +1.1% to +27.3%) and +7.7% for the 17 added in April 2025 (−8.3% to +26.9%). The one card added in February 2026 allows no usable interval. The launch figure includes whatever the bracket system did. By month since listing, the estimate goes from +5.5% in the first month to a peak of +20.4% in the fourteenth and +7.1% in the twenty-second. Fewer cards are left in the later months (58 at the start, 26 at the end), so part of that path may be a change in which cards are counted. Table A3 gives every month.

The bound on cards added and then removed fails in three variations: two that keep only six of the ten cards, and one that follows removed cards for longer.

The registered bounds on a departing trend (Rambachan and Roth 2023) are approximated here, and are 95% intervals around the change from the week before the announcement, not around the estimates of Table 1. If the trend after an addition may depart from its path by half the largest step seen before it, the interval for additions is −10.9% to +17.2%. If it may depart by a full step, the interval is −17.5% to +26.6%. For removals the same two intervals are −31.6% to +42.1% and −49.4% to +92.0%.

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

<!-- table:months -->
| Month | Estimate | 95% interval | Cards | Month | Estimate | 95% interval | Cards |
|---|---|---|---|---|---|---|---|
| 1 | +5.5% | −0.9% to +12.4% | 58 | 12 | +13.9% | −1.2% to +31.5% | 39 |
| 2 | +10.0% | +2.3% to +18.2% | 56 | 13 | +16.7% | +1.0% to +35.2% | 39 |
| 3 | +10.0% | +1.7% to +19.1% | 54 | 14 | +20.4% | +3.8% to +39.8% | 38 |
| 4 | +8.9% | −0.2% to +19.0% | 54 | 15 | +18.0% | +1.7% to +36.9% | 38 |
| 5 | +7.1% | −3.0% to +18.4% | 48 | 16 | +18.4% | +2.3% to +37.2% | 37 |
| 6 | +8.9% | −2.8% to +21.7% | 48 | 17 | +16.5% | +0.7% to +34.9% | 37 |
| 7 | +10.0% | −1.8% to +23.4% | 41 | 18 | +14.1% | −1.5% to +32.1% | 37 |
| 8 | +10.3% | −1.6% to +23.6% | 40 | 19 | +13.2% | −2.6% to +31.8% | 36 |
| 9 | +9.6% | −2.6% to +23.5% | 40 | 20 | +11.8% | −4.3% to +30.7% | 36 |
| 10 | +11.1% | −1.1% to +25.0% | 40 | 21 | +7.6% | −9.6% to +27.8% | 26 |
| 11 | +13.7% | −0.5% to +30.2% | 39 | 22 | +7.1% | −9.2% to +26.4% | 26 |
<!-- /table -->

*Table A3. Whole time on the list, by month since listing, relative to donors and to each card's own baseline. Intervals come from the same bootstrap as Table 1 and are not corrected across the 22 months. Cards are those with prices in that month.*

## Appendix B. The same cards at fake dates (exploratory)

The fake dates were registered only to measure precision (section 2.8). After the registered results were in, I set the estimates beside them. Section 3.4 uses the result for whole time on the list.

<!-- table:placebo -->
| Window | Estimate | Fake dates | Mean at fake dates | Estimate − mean | 95% interval | Share of fake dates as extreme | MDE ÷ Δ |
|---|---|---|---|---|---|---|---|
| Addition, weeks 0–16 | +4.9% | 22 | +6.0% | −1.0% | −17.0% to +18.1% | 0.64 | 0.60 |
| Removal, weeks 0–5 | −11.5% | 22 | −14.9% | +3.9% | −22.7% to +39.6% | 0.55 | 1.52 |
| Whole time on the list | +10.6% | 26 | +8.5% | +1.9% | −12.1% to +18.2% | 0.38 | 0.58 |
<!-- /table -->

*Table B1. Estimates next to the same cards at fake dates before the list existed. "As extreme" means at least as large in the direction of the estimate. The last column is the smallest effect the design could reliably detect, as a multiple of Δ. Not every card has usable prices at every fake date: 38 to 52 of the 58 do for whole time on the list, 11 to 16 of the 18 for additions, and 6 to 9 of the 9 for removals. The interval for the difference treats the real and fake estimates as independent, although they share cards, and treats all the fake dates as a single draw. For removals, allowing instead for how much the fake dates differ from each other gives a wider one, −39.9% to +79.5%.*

## Appendix C. What was left out

**Cards.** Seedborn Muse was dropped from the additions and from whole time on the list, because a reprint overlapped its announcement. For the same reason Deflecting Swat was dropped from the removals and from the cards added and then removed. Trinisphere and Trouble in Pairs were dropped from the removals, because ten weeks on the list left too short a baseline. Consecrated Sphinx was removed on December 14, 2026, after the data end.

**Printings.** MTGGoldfish has no price history for some paper printings, and nothing was filled in for them. Below is the number missing for each card, with foil and nonfoil counted separately and collectors' editions that are not tournament legal left out. The repository identifies each printing.

<!-- table:missing -->
*Listed cards and Lutri (136 printings of 43 cards):* Ad Nauseam 1; Ancient Tomb 4; Aura Shards 3; Biorhythm 2; Bolas's Citadel 7; Chrome Mox 4; Consecrated Sphinx 3; Crop Rotation 7; Cyclonic Rift 4; Deflecting Swat 1; Demonic Tutor 4; Drannith Magistrate 2; Enlightened Tutor 1; Farewell 6; Field of the Dead 4; Fierce Guardianship 3; Force of Will 1; Gamble 1; Grand Arbiter Augustin IV 2; Jeska's Will 3; Jin-Gitaxias, Core Augur 2; Kinnan, Bonder Prodigy 2; Lutri, the Spellchaser 2; Mana Vault 4; Narset, Parter of Veils 5; Natural Order 2; Notion Thief 2; Opposition Agent 4; Orcish Bowmasters 1; Panoptic Mirror 3; Rhystic Study 2; Smothering Tithe 2; Sway of the Stars 1; Teferi's Protection 7; Thassa's Oracle 3; The One Ring 3; Trinisphere 5; Underworld Breach 6; Urza, Lord High Artificer 3; Vampiric Tutor 1; Vorinclex, Voice of Hunger 5; Winota, Joiner of Forces 4; Yuriko, the Tiger's Shadow 4.

*Donors (155 printings of 54 cards):* Aminatou, the Fateshifter 2; Animate Dead 9; Approach of the Second Sun 5; Badlands 2; Bayou 2; Boseiju, Who Shelters All 6; Breeding Pool 6; Casal, Lurkwood Pathfinder 2; City of Brass 6; Copy Artifact 2; Damnation 5; Darksteel Monolith 3; Delighted Halfling 2; Elesh Norn, Grand Cenobite 2; Eternity Vessel 3; Gandalf the White 1; Gemstone Caverns 2; God-Eternal Rhonas 1; Greymond, Avacyn's Stalwart 2; Halo Fountain 4; Hermit Druid 2; Hunting Cheetah 2; Juzám Djinn 1; Liliana of the Dark Realms 3; Lotus Petal 10; Lu Bu, Master-at-Arms 2; Overgrown Tomb 5; Plateau 2; Portal to Phyrexia 2; Ragavan, Nimble Pilferer 6; Reki, the History of Kamigawa 1; Sakashima the Impostor 4; Sauron, the Lidless Eye 1; Savannah 2; Scrubland 2; Show and Tell 2; Sigil of Sleep 1; Solitude 4; Strip Mine 8; Sword of Feast and Famine 1; Taiga 2; Tainted Pact 2; Teferi's Puzzle Box 1; Temple of Abandon 1; Terror of the Peaks 5; The Celestial Toymaker 1; The Seedcore 2; Tribute to the World Tree 4; Ulamog, the Infinite Gyre 1; Underground Sea 2; Urborg 1; Vogar, Necropolis Tyrant 2; Wheel of Fortune 2; Wooded Foothills 1.
<!-- /table -->

## Appendix D. Departures from the plan and steps outside it

After Willroth and Atherton (2024). The repository's log gives the full entry for each row, and its commit history gives the times. The plan was frozen on December 6, 2026. The positive control ran on December 13, and the fake dates and then the registered tests ran on December 14. On December 24, 2026 the text was rebuilt from a list of claims, each graded by the test that carries it, and then edited for clarity; no rule was changed and no estimate was added.

| Planned | Done instead | Why | When | What it means for the reader |
|---|---|---|---|---|
| Reveal date of a reprint: the earliest preview date in the same set | The earliest among printings with the same set *and* release date | Some set codes span years of releases | December 6, before any price was looked at | Without it, some reprint periods end before they begin |
| No limit on a late preview date | A preview date after release is set to the release date | 42 printings carry such a date, probably an error | December 6, before any price was looked at | As above |
| February 2026 window expected to last 42 weeks | 35 weeks | The plan ends each window before the next update, and one came on December 14 | December 14, before the registered tests | A rule applied, not changed. One card is affected |
| Knowledge log complete at filing | One line of my prior expectations restored | Lost in a file conflict | December 6, after filing | No rule changed |
| Amendment 1: Commander deck counts | Not run | Archived coverage fell short of the amendment's own threshold | Filed and decided by December 8, before any analysis | No result was dropped, because none existed |
| Variation with plain printings only | Run as written and again with regular frames kept | As written, it removes every printing of many legendary cards | December 14, after the registered tests | Both are in Table A1. The version as written is the less favorable |
| Bounds of Rambachan and Roth (2023) | A simpler bound that ignores the error in the largest earlier step | Not their full interval | December 14, after the registered tests | The bounds in Appendix A are approximate, and could be too narrow or too wide |
| Matching of PriceCharting products to printings | Corrected | Apostrophes, missing numbers and judge gifts failed to match | December 15, after its own results | Section 3.1 gives both versions |

*Table D1. Departures from the plan.*

| Step not in the plan | Where | When it was planned | What was already known | What it means for the reader |
|---|---|---|---|---|
| Follow-ups to the positive control | 3.1 | December 13 | The control had failed. No result for listed cards | They cannot rescue the control |
| Results set beside the fake dates | 3.4, B | December 14 | Both sets of numbers | The answer was in view. Reported as a limit of the registered tests, not as a test |
| Detectable effects allowing for the overlap of fake dates | 3.3 | December 14 | All registered results | Raises the detectable effects; changes no test |
| Removed cards weeks 8 to 51, against donors and at fake dates | 3.3 | December 15 | Every result, and the weekly path | Neither check is a test of the label |
| Results without the two donors listed later | 2.4 | December 15 | Every result | Moves the estimate by less than 0.2 points |
| Intervals for the difference from the fake dates | Table B1 | December 15 | A rough version, about −9% to +14% | The wider rule was chosen for the main result |

*Table D2. Steps outside the plan. All are exploratory. The exploratory analyses that the plan named are in Appendix E.*

Eight more steps outside the plan were run and are not discussed in the text (Table D3). They were cut when the text was rebuilt on December 24 around what the registered tests carry. Some served a discussion of the estimate for whole time on the list, written while an earlier draft treated it as a difference the registered tests had found; the registered test does not reject zero (section 3.4). The others add detail to checks the text reports more briefly. None changes a result.

<!-- table:cut -->
| Step not in the plan | Planned | Result |
|---|---|---|
| Reprint control split: reprints dated by a fallback rule or printed in The List or Mystery Booster 2, against the rest | December 13 | The rest +0.6% (95% interval −11.1% to +15.7%), those +7.2% (−15.9% to +35.3%); difference p = 0.59 |
| Weekly path of the reprint control | December 13 | +5.8% at week −9, −5.9% at week +11; no week from −9 to +12 differs from zero, and later weeks hold fewer cards |
| Estimates measured from the nine weeks before each update | December 13 | Additions +4.3% (95% interval −2.4% to +11.3%), removals −6.7% (−17.0% to +4.3%) |
| Whole time on the list with a linear price trend for each listed card | December 14 | +3.9% (95% interval −4.7% to +13.1%), against +10.6% without the trends |
| Reprints in Commander decks over time, and fake-date estimates by year | December 15 | Listed cards: 9 such reprints in the 22 months before the launch, 2 in the 22 after (p = 0.13). Fake-date estimates were higher in the later year: additions +3.3% in 2023, +10.2% in 2024; whole time on the list +6.8% in 2022, +10.3% in 2023 |
| Donors whose prices had been growing as fast before the event | December 15 | Additions +4.6% adjusted for earlier growth and +1.2% matched on it, against +6.9% without; whole time on the list +6.8% and +6.7%, against +12.1% for the same 51 cards. At fake dates the adjustment moved the average only from +9.2% to +8.2%, so it did not remove what it was meant to |
| Removal estimate leaving out one card at a time | December 15 | From −7.3% (without Sway of the Stars) to −15.7% (without Food Chain), against −11.6% with all nine in the same model |
| First year on the list against the fake dates | December 15 | +9.7%, against +8.5% at the fake dates; no interval |
<!-- /table -->

*Table D3. Steps outside the plan not discussed in the text. All are exploratory, each was planned in the repository before its code ran, and all carry the flag of section 3.1. Percentages are relative to donors and to each card's own baseline.*

## Appendix E. Exploratory analyses named in the plan

The plan listed these analyses in advance as exploratory (item 25 and the former H5). None tests a hypothesis, and every one carries the flag of section 3.1. Each is reported here once; where one bears on a result, the section named gives it in context.

<!-- table:register -->
| Analysis named in the plan | Result | In the text |
|---|---|---|
| The launch, one-week window | +3.7% (p = 0.26); the nine weeks before also stood +3.7% | — |
| Weekly paths past the registered windows | Additions: one card is left after week 16, between −4.2% and +0.3%. Removals: section 3.3 | 3.3 |
| Cards unbanned onto the list; Lutri and Biorhythm | +466% (p = 0.009); Biorhythm +163%, Lutri +552% | 3.1 |
| eBay sales at additions (formerly H5), and with sales of all Magic cards as the control | +3.9% (p = 0.67); +2.4% (p = 0.78). No card had approximate counts, so the planned check without them changes nothing | 3.3 |
| eBay sales of the four cards banned in September 2024, as a benchmark | −6.7% (p = 0.72), too imprecise to compare with additions | — |
| Serialized, judge-gift and masterpiece printings, from PriceCharting sales | Listing +21.7% (95% interval −5.3% to +79.1%, p = 0.15; 372 sales); with only listed cards, +4.5% (p = 0.68) | — |
| Each card's cheapest tournament-legal printing | Whole time on the list +17.7% (95% interval +2.9% to +34.6%, p = 0.018), against +11.4% for all printings in the same model without moderators; additions +4.4%; removals −26.5% (p = 0.10) | — |
| Listed cards reprinted where unlisted cards had the same pack odds | 4 listed cards; after the reveal relative to the nine weeks before, −1.0% (p = 0.83). The 60-card play data for one possible comparison card, Lightning Bolt, is incomplete, and the rerun that would fill it has not been done | — |
| Reprints by product type, two years before the launch and the 22 months after | Listed cards 41.9 reprints per 100 card-years before, 46.2 after (donor pool 17.7, 9.2). Commander decks 7.3 to 1.8; Masters sets 13.7 to 0.0 (donor pool 7.2 to 1.3) | — |
| MTGGoldfish prices against PriceCharting sales | Section 3.1 | 3.1 |
<!-- /table -->

*Table E1. Exploratory analyses named in the plan. Percentages are relative to donors and to each card's own baseline; eBay counts are of all a card's printings together. p-values come from the same bootstrap as the registered tests, or for eBay counts from a wild score bootstrap.*
