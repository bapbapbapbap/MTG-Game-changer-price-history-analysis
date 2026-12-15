# What does the Commander Game Changers list do to card prices?

Jacob Hadjiyanis · ORCID [0009-0003-3482-9888](https://orcid.org/0009-0003-3482-9888)

*Working draft, 2026-12-15: methods and results. The introduction, discussion and abstract are not written yet. Preregistration: https://osf.io/2mucp. Code, manifests and results: https://github.com/bapbapbapbap/MTG-Game-changer-price-history-analysis.*

## Methods

### The list and its changes

Wizards of the Coast introduced the Game Changers list on February 11, 2025, together with the Commander bracket system. The list names cards that the lower brackets forbid or limit. It binds only tables that choose to use brackets, and it changes nothing printed on a card. A change in status is therefore a change in a label.

I rebuilt membership from Wizards' announcements. Four updates fall inside the data:

| Date | Added | Removed | Unbanned onto the list |
|---|---|---|---|
| February 11, 2025 (launch) | 40 | 0 | 0 |
| April 22, 2025 | 18 | 2 | 5 |
| October 21, 2025 | 0 | 10 | 0 |
| February 9, 2026 | 1 | 0 | 1 |

A fifth update, on December 14, 2026, came after the last day of data. It matters only because the registered windows stop nine weeks before the next update.

The launch cannot separate the list from the brackets that arrived with it, so launch effects are read as the effect of the label under the bracket system. The six cards unbanned straight onto the list changed legality and label on the same day. They are left out of every confirmatory test of additions.

### Registration

The plan was frozen and filed on OSF on December 6, 2026, before any outcome was analyzed. It follows the template of van den Akker et al. (2021) for secondary data. The game's prices are public and I play the game, so the registration includes a log of every in-study price or claim about prices that I or the AI assistant had seen beforehand.

The hypotheses, with Δ as the smallest effect of interest defined below:

- **H1.** Status has some effect in the weeks after an announcement (joint test).
- **H2.** The effect varies with card characteristics (one test per moderator).
- **H3.** The average effect of an addition is below +Δ. This was my expectation: no clear positive effect once the market is controlled for.
- **H4.** For cards added and later removed, the net change is zero (H4a) or within ±Δ (H4b).
- **H6.** Over a card's whole time on the list, the average effect is zero (H6a) or below +Δ (H6b).

H5, on sales volume, was demoted to exploratory before the freeze. The label is kept so that the numbering matches the registration.

### Data

**Prices.** MTGGoldfish publishes a daily paper price for each printing and finish of a card. I collected the full history of all 65 cards that had ever been listed, plus Lutri, the Spellchaser, on December 5, 2026, which is the last day of data for every series. Prices of digital cards were discarded. The weekly price is the median of the daily prices in a seven-day week that starts on the announcement's weekday, with at least three daily prices required. Prices dated before a printing's release were dropped.

**Printings.** Each Goldfish series was matched to a Scryfall printing. Memorabilia printings that are not tournament legal were excluded. Serialized cards, judge gifts and masterpiece-series printings were moved to an exploratory analysis, because their listed prices are often stale.

**Constructed play.** Some listed cards are also played in 60-card formats, where the list has no force. Play60 measures that demand: the share of top-8 decks on MTGTop8 that contain the card in the trailing four weeks, summed over six formats.

**Other sources.** Scryfall supplied legality, Reserved List status, and reveal and release dates. eBay Product Research, saved by hand one card at a time, supplied weekly sales counts. PriceCharting supplied individual sales, and MTGJSON supplied booster contents. The last three feed exploratory analyses only.

### Comparison cards

Listed cards were compared with donors: cards that had never been on the list. The frame was every Commander-legal card first printed before February 2024 with no change in Commander legality since 2023. I excluded extra-turn cards, nonland tutors and mass land denial, because the bracket rules restricted those groups separately and on the same days. That left 25,560 cards.

Donors were drawn at random within strata of price and Reserved List status, using the hash of the frame file as the seed. A first batch of 94 and a top-up of 30 gave 124 donors. The target was at least 39 clean donors in each market segment for every comparison, and it was met. A donor counted only if its price before the event lay inside the range of the listed cards, $1.23 to $3,162.31.

The registered price screen for the draw did almost nothing. It depended on the largest past price decline among listed cards, and a single implausible price for Imperial Seal set that at 99.9%. I ran the rule as written. The price range above did the filtering instead.

### Windows

Each update forms a stack with its own calendar. Weeks −9 to −1 are the lead window, where anticipation would show. The baseline is up to 52 weeks before that. The window after the event ends before the next update's lead window, so each contains exactly one update: 17 weeks for April 2025, 6 for October 2025, and 35 for February 2026.

Reprints move prices, so any week from 63 days before a reprint's reveal to 30 days after its release was removed, for listed cards and donors alike. A card left a stack if a reprint overlapped the event or its lead window, or if fewer than nine baseline weeks remained. Seedborn Muse was lost this way from the April additions, Deflecting Swat from the October removals, and both April removals for lack of a baseline.

That left 18 additions and 9 removals for the short window, 10 cards that were added and then removed, and 58 spells on the list for H6.

### Models

The short-window model is a stacked difference-in-differences regression (Cengiz et al. 2019) of the log weekly price:

log P = printing × stack effects + week × stack × segment effects + Lead + Post + Post × moderators + Play60

Printing effects compare each printing only with itself. Week effects remove whatever the donors in the same segment (Reserved List or not) did that week, which is the control for the market. Additions and removals have separate terms. The moderators are price before the event, foil, Reserved List status and prior 60-card play, each centered, so that the Post terms are average effects. Weights give every card the same total weight however many printings it has.

H4 compares the weeks before a card's addition with the weeks after its removal. H6 compares the weeks before an addition with the card's entire listed spell, which ends at its first reprint, its removal or the end of the data.

Standard errors are clustered by card. Because few cards are treated, p-values and intervals come from a wild cluster restricted bootstrap with Webb weights and 9,999 draws (MacKinnon and Webb 2017; Roodman et al. 2019). Tests use α = .05. H2 is corrected across its family by the Benjamini–Hochberg procedure. Effects are reported as percentages, 100 × (exp(b) − 1).

### Smallest effect of interest

A quoted price is only pinned down to within the gap between what a store charges and what it pays. Δ is half that gap, the standard one-way cost of trading (Roll 1984), measured as the median over 200 randomly drawn printings of cards outside the study. The result was Δ = 0.2263 log points, or +25.4% upward and −20.3% downward. This is a wide margin. A result "below Δ" rules out large effects, not moderate ones, so H3 and H6b are also reported at Δ/2.

### Checks registered in advance

**Positive control.** A reprint adds supply and should lower the price of existing printings. The same model was run on donor reprints first. If it did not find a clear drop, every later result was to be reported as coming from a pipeline that had failed validation.

**Placebo dates.** The same listed cards were run through the same models at fake announcement dates, every four weeks, in data that ends before the launch. The spread of these estimates gives the minimum detectable effect (2.8 standard deviations; Bloom 1995).

### Departures from the plan

Every departure, reading of an ambiguous rule and added analysis is logged with its date and with what had been seen at the time (`prereg/DEVIATIONS.md`). Three changed how a registered rule ran:

- Reveal dates are matched within a set and release date, not within a set alone, because some Scryfall set codes span years of releases. Read literally, the rule produced reprint windows that ended before they began. No price had been seen.
- A reveal date after the release date is set to the release date. No price had been seen.
- The matching of PriceCharting products to printings was corrected twice after results had been seen. It affects one exploratory analysis, and all three versions are kept.

An amendment filed on OSF before the analysis added Commander deck counts from archived EDHREC pages. Its own coverage rule failed for the donors, so that analysis was not run and no deck count was read.

Two donors, Tainted Pact and Gemstone Caverns, were added to the list on December 14, 2026. The registered H6 rule does not remove a donor's weeks for that reason, so both serve as controls through the weeks just before their own addition. Cutting those weeks, or dropping both cards, moves the H6 estimate by less than 0.2 percentage points (E5).

Five sets of analyses, E1 to E5, were added after earlier results were known. Each plan was committed before its code, and each is labeled exploratory.

## Results

### The positive control failed

Donor reprints did not lower the price of existing printings within six weeks. The estimate was +3.5% (95% interval −8.6% to +17.4%), from 20 reprints of 18 cards, where the rule required an interval entirely below zero. **Every result below therefore comes from a pipeline that failed its own validation.** Either reprints do not move Goldfish prices within six weeks, or this design cannot see it when they do. Exploratory follow-ups (E1, E2) do not settle which. Measured against the nine weeks before the reveal, when prices were already high, the reprint estimate is −2.3% (95% interval −6.2% to +1.7%), and the weekly path reaches −5.9% by week 11 without any week being distinguishable from zero.

### Confirmatory tests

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

*Table 1. Registered tests. Estimates are relative to donors and to each card's own baseline; p-values for "below Δ" are one-sided. The fits use 98,922 printing-weeks for the short window, 62,544 for H4 and 174,180 for H6.*

**Additions.** Cards added to the list cost 4.9% more over the next 17 weeks than donors would predict (+4.9%, 95% interval −4.5% to +15.7%). The estimate is below Δ, so H3 is supported. The upper end of the 90% interval is +13.9%, so the data cannot exclude an increase of Δ/2 (p = 0.094).

**Removals.** Cards removed from the list cost less in the next six weeks (−11.5%, 95% interval −25.9% to +4.0%), but most of that gap was there before the announcement (Figure 1). The estimate moves from +10.2% eight weeks before to −7.3% seven weeks before. That jump is one card: without Winota, Joiner of Forces, the change between those two weeks is −1.3% instead of −15.8% (E5). Without another card, Sway of the Stars, the six-week removal estimate is also −7.3%.

**Reversal.** For the 10 cards added and later removed, the net change is −1.3%, and the 90% interval, −14.7% to +14.8%, lies inside ±Δ. That supports a return to the starting price to within Δ, measured in the first six weeks after the October removals and the first 17 after the April ones.

**Whole time on the list.** Listed cards averaged 10.6% above what donors predict (+10.6%, 95% interval −0.1% to +22.2%, p = 0.051). The effect is below Δ (H6b), but not below Δ/2 (p = 0.40).

**Any effect, and variation.** The joint test H1 does not reject (p = 0.067). None of the 11 estimable moderator terms survives correction, so H2 finds no support. Reserved List status could not be estimated for removals, because no removed card is on the Reserved List.

![Weekly price of added and removed cards relative to donors](figures/fig1_event_paths.png)

*Figure 1. Weekly effects around announcements, with 95% intervals. The nine leads are not jointly different from zero for additions (p = 0.11) or removals (p = 0.33). Source: MTGGoldfish; author's estimates.*

### The same cards moved as much at fake dates

<!-- table:placebo -->
| Window | Estimate | Fake dates | Mean at fake dates | Estimate − mean | Share of fake dates as extreme | MDE ÷ Δ |
|---|---|---|---|---|---|---|
| Addition, weeks 0–16 | +4.9% | 22 | +6.0% | −1.0% | 0.64 | 0.60 |
| Removal, weeks 0–5 | −11.5% | 22 | −14.9% | +3.9% | 0.55 | 1.52 |
| Whole time on the list | +10.6% | 26 | +8.5% | +1.9% | 0.38 | 0.58 |
<!-- /table -->

*Table 2. Registered estimates next to the same cards at fake dates before the launch. "As extreme" means at least as large in the direction of the estimate. The comparison is exploratory (E4); the fake dates and MDE are registered.*

![Estimates next to the same cards at fake dates](figures/fig2_placebo.png)

*Figure 2. Each registered estimate next to the estimates the same cards give at fake dates. The dashed lines mark ±Δ. Source: MTGGoldfish; author's estimates.*

The cards that would later be listed were already outgrowing donors before there was a list. Over 52-week windows at fake dates they average +8.5%, close to the +10.6% seen during actual listing. At the 17-week horizon the fake dates average +6.0%, slightly more than the real additions. For removals the average misleads, as the next paragraph explains.

The cards that were later removed average −14.9% across all fake dates, more than the −11.5% after their actual removal. That comes from 2023: the 13 fake dates in 2023 average −22.3%, while the nine in 2024 average −2.9%, and none of those is as low as −11.5%. I looked at this split only after seeing the results. The fake dates show that these cards can fall this far without a list. They do not show that the cards were still falling in the year before it.

Set against the average of their own fake dates, the three estimates become −1.0%, +3.9% and +1.9%. Giving each card its own pre-listing trend in H6 lowers that estimate to +3.9% (p = 0.39).

The fake windows overlap heavily, so the 22 to 26 estimates in each row carry no more information than two or three independent ones. They show that drift of this size happens without a list. They do not measure it precisely.

The design could have detected an effect of 0.6 Δ for additions and for H6, or up to 0.8 Δ once the overlap is allowed for. For removals it could not: the smallest detectable effect was 1.5 Δ, or +41.1%. The removal estimate is uninformative on its own.

### Robustness

<!-- table:robustness -->
| Run | Addition | p(< Δ) | Added then removed | Inside ±Δ | On the list | p(= 0) | p(< Δ) |
|---|---|---|---|---|---|---|---|
| As registered | +4.9% | <.001 | −1.3% | yes | +10.6% | 0.050 | 0.008 |
| October baseline cut to weeks after April 22 | +4.9% | <.001 | — | — | — | — | — |
| Post-windows not cut at the next list update | +4.8% | 0.012 | −12.6% | no | — | — | — |
| Every printing counts as a supply event | +1.0% | <.001 | −2.3% | no | +17.9% | 0.001 | 0.108 |
| Plain printings only, literal | +9.3% | 0.006 | +7.4% | no | +15.9% | 0.009 | 0.080 |
| Plain printings only, regular frames kept | +5.5% | 0.001 | +2.5% | yes | +13.9% | 0.009 | 0.026 |
| Unweighted | +4.6% | 0.005 | +3.9% | yes | +6.3% | 0.319 | 0.004 |
| Wing et al. stacked weights | +4.9% | <.001 | −1.4% | yes | +11.1% | 0.044 | 0.010 |
| One pooled market segment | +7.4% | 0.003 | +3.3% | yes | +13.9% | 0.011 | 0.029 |
| Without Play60 | +4.6% | 0.001 | — | — | +9.8% | 0.078 | 0.006 |
| Play60 over 8 weeks | +5.0% | <.001 | — | — | +10.7% | 0.045 | 0.009 |
| Last daily price of the week | +5.3% | <.001 | −1.7% | yes | +10.6% | 0.053 | 0.008 |
| Printings with ≥ 80% of weeks | +4.9% | <.001 | −1.3% | yes | +10.5% | 0.051 | 0.006 |
| Without Sway of the Stars | +4.9% | <.001 | — | — | — | — | — |
| H4 without two short listings | — | — | +1.0% | yes | — | — | — |
| Launch stack added | +7.1% | <.001 | — | — | — | — | — |
| H6 without the launch cohort | — | — | — | — | +6.9% | 0.401 | 0.035 |
<!-- /table -->

*Table 3. Registered robustness runs. "Inside ±Δ" is the H4b test. Bootstrap draws differ from Table 1, so p-values can differ in the third decimal.*

H3 holds in all 15 runs that test it. In one of them, which adds the launch cards, the addition estimate is itself distinguishable from zero (+7.1%, p = 0.042).

H6a is the least stable result. It rejects zero in six variants, with estimates from +10.7% to +17.9%, and disappears when printings are unweighted (+6.3%) or the launch cohort is dropped (+6.9%). H6b fails in two variants. H4b fails in three: two that keep only six of the ten cards, and the one that follows removed cards past the next update.

Treating each donor in turn as if it had been listed gives a smaller p-value for H6 than the bootstrap does: p = 0.021 for Reserved List cards and p = 0.021 for the rest. That test asks whether listed cards did better than random donors. They did, and Table 2 shows that they also did before the list existed.

Allowing the trend after an addition to depart from its path by up to half the largest step seen before it gives an interval of −10.9% to +17.2%, still below Δ. Allowing a full step gives −17.5% to +26.6%, which is not (after Rambachan and Roth 2023).

### Exploratory results

None of these tests a registered hypothesis.

**Removed cards over a longer window.** Followed past the next update, removed cards sit between −19% and −29% relative to donors from week 10 to week 51, with 8 cards. Averaged over weeks 8 to 51 the estimate is −23.1% (p = 0.007). Measured from the nine weeks before the announcement instead, it is −19.6% (95% interval −35.4% to −0.9%, p = 0.040). This is the strongest sign in the study that the list moves prices, so E5 tested it in two ways. They disagree.

- *Against other cards in the same weeks*, the fall is unusual. Random sets of eight donors rarely move that far (p = 0.015, or p = 0.013 measured from the weeks before).
- *Against the same cards in earlier years*, it is not. At 13 fake dates in 2023 these cards went on to average −29.4%, and 11 of the 13 fell at least as far as they did after the real removal. Measured from the weeks before, 3 of the 13 did.

The falls at fake dates shrink through 2023, and from the last two dates the cards no longer drop below their own preceding weeks. A new fall after removal fits that pattern, and so does a long decline that paused and resumed. With 8 cards, and a window chosen after the first results were seen, I cannot separate the two.

**Added cards over a longer window.** After week 16 the path rests on a single card, Farewell, and says nothing general.

**The launch week.** Only one week after the launch is clear of the next update's lead window. The 40 launch cards were +3.7% above donors in it (p = 0.26), and equally far above in the nine weeks before.

**Cheapest printing.** On each card's cheapest printing alone, the listed-period estimate is +17.7% (p = 0.018), against +11.4% for all printings in the same model.

**Cards unbanned onto the list.** Their prices rose by +466% (p = 0.009, 6 cards). They became legal and became Game Changers on the same day, so the two effects cannot be separated. One same-day pair, Biorhythm (unbanned and listed) and Lutri (unbanned only), is too little to separate them either.

**Sales volume.** Weekly eBay sales of added cards changed by +3.9% (p = 0.67). The four cards banned in September 2024 changed by −6.7%, with a standard error too large for a comparison.

**Serialized cards, judge gifts and masterpieces.** On 372 recorded sales of these printings, listing went with +21.7% (p = 0.15, 95% interval −5.3% to +79.1%). With the listed cards as their own only comparison, it was +4.5% (p = 0.68).

**Reprints of listed cards.** Four listed cards were reprinted in products where unlisted cards had identical odds per pack. Their prices moved no differently after the reveal (−1.0% from lead to post, p = 0.83).

**Where listed cards are reprinted.** After the launch, reprints of ever-listed cards in Masters sets went from 17 in two years to none in the 22 months that followed, while those in masterpiece series went from 10 to 17 and in Secret Lair from 14 to 21. Reprints of other cards in Masters sets also fell sharply.

**Goldfish against realized sales.** On regular printings of listed cards, sales recorded by [PriceCharting](https://www.pricecharting.com) averaged 14.1% below the Goldfish price in the same week. Within a printing, a 10% move in Goldfish went with a move of about 5% in sales (slope 0.50, 95% interval 0.29 to 0.71). Goldfish is a usable but noisy measure of what cards sell for, which is one possible reason the positive control failed.

## Statements

**Data.** The sources' terms do not allow their price data to be redistributed. The repository holds the code, SHA-256 hashes of every raw file, coverage tables and all estimates, so that a reader can collect the data again and check it.

**AI assistance.** Claude (Anthropic) helped design the study, wrote the code and drafted this text under my direction. I collected the data, ran every analysis on my own computer and am responsible for the content.

**Competing interests.** I play Commander, own and trade some of the cards studied, including Rhystic Study, and would like Rhystic Study to be banned.

## References

- Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate. *Journal of the Royal Statistical Society B, 57*(1), 289–300.
- Bloom, H. S. (1995). Minimum detectable effects. *Evaluation Review, 19*(5), 547–556.
- Cengiz, D., Dube, A., Lindner, A., & Zipperer, B. (2019). The effect of minimum wages on low-wage jobs. *Quarterly Journal of Economics, 134*(3), 1405–1454.
- MacKinnon, J. G., & Webb, M. D. (2017). Wild bootstrap inference for wildly different cluster sizes. *Journal of Applied Econometrics, 32*(2), 233–254.
- Rambachan, A., & Roth, J. (2023). A more credible approach to parallel trends. *Review of Economic Studies, 90*(5), 2555–2591.
- Roll, R. (1984). A simple implicit measure of the effective bid-ask spread in an efficient market. *Journal of Finance, 39*(4), 1127–1139.
- Roodman, D., Nielsen, M. Ø., MacKinnon, J. G., & Webb, M. D. (2019). Fast and wild: Bootstrap inference in Stata using boottest. *Stata Journal, 19*(1), 4–60.
- van den Akker, O. R., et al. (2021). Preregistration of secondary data analysis: A template and tutorial. *Meta-Psychology, 5*. https://doi.org/10.15626/MP.2020.2625
- Wing, C., Freedman, S. M., & Hollingsworth, A. (2024). *Stacked difference-in-differences* (NBER Working Paper 32054).
