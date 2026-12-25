# Skeleton of the paper (rebuilt 2026-12-24)

Every claim the paper makes is written out below in the words the paper uses, with the grade of what carries it.
The paper is composed from these sentences; it adds connecting text and nothing that claims more. Numbers tie to
`results/phase_e/` through `paper/check_numbers.py`.

## Clarity pass (2026-12-24, after the graded rebuild)

No claim was strengthened and no number changed. The text now follows this skeleton with these changes:

- **Order.** Former 3.3 (what these prices can register, C16–C19) is merged into 3.1 after C7–C9, so the paper settles
  whether the prices can show an effect before giving the tests. Former 3.4–3.6 are now 3.3–3.5.
- **Wording.** "Register" means preregister only. For prices the text says show or follow (C16, C17, C19). The checker
  bans the old phrasings. Table 1's "Supported" is now "Below +Δ" or "Within ±Δ", which says what held.
- **C5b (D, new).** The Δ sample was out of study so that setting the threshold touched no study prices. These newer
  printings are probably cheaper on the whole than the listed cards, and percentage spreads are usually wider on cheaper
  cards. If both hold, Δ overstates the trading cost of the cards studied, so the Δ/2 tests are reported beside it.
  Stated as a likely direction, not measured.
- **Reasons in section 2.** Each design choice carries its reason in one clause: preregistration (prices were public and
  partly seen), MTGGoldfish (sales are not released; moved here from C28), the weekly median, random donors, strata,
  the lead window, stacking, card weights, the bootstrap, the out-of-study Δ sample, the positive control.
- **C10–C12** are given by Table 1. The prose gives only what the table does not show: the 90% limits and the Δ/2 tests.
- **The failed-control flag** is stated once in 3.1, in the caption of Table 1, in the abstract and in the conclusion,
  where it had been repeated in most sections.
- **C29b (D, new).** Spreads measured on the listed cards themselves would set Δ for the cards studied.

## Second clarity pass (2026-12-24, after a read of 9dd4e1b)

No claim was strengthened, no number changed, no rule changed. The weakest link was Table 1: its Result column read
"Below +Δ" and "Within ±Δ" as passes while C16 says the bounds mean nothing unless the prices would show an effect near
Δ, and C5b says Δ probably favors passing.

- **Table 1** now gives each bound at Δ and at Δ/2 (registered, PREREG 20 and 23), with "Holds at" / "Not shown at". Its
  caption states once what any bound is worth under C7 and C16. The Δ/2 p-values leave the prose (C10–C12) and are
  checked in the table; the prose keeps the 90% limits and adds **C12b**.
- **C12b (R, new sentence, existing tests).** None of the three bounds holds at Δ/2. Also in the abstract and conclusion.
- **C26–C27** (former 3.5) are folded into 3.2 after C13; the duplicate statement of H2 is gone. Sections are now 3.1–3.4.
- **Section 2.9** points to Appendix D and names only the correction made after its own results (C18). The two donors
  listed on December 14 move to section 2.4 (C4), where the donors are described.
- **Section 4** is Table 2: for each of C28–C31 (and C29b), what it would settle and why it was not available, each
  reason a design fact stated elsewhere in the paper or the plan.
- **Conclusion** answers the question of C2 in four sentences: C7, C10–C12, C12b, C16, C22, C25. It no longer repeats the
  abstract.

## Prereg conformance pass (2026-12-24, after a check of b9d462a against PREREG.md)

No registered number or rule changed. The check found that the graded rebuild had cut what the plan says the paper
reports: the former H5 volume model ("reported as exploratory", PREREG 4) and the item 25 analyses ("labelled as such in
the paper"), with Table D2's caption saying the plan named only two. It also found the MDE range stated without its scope,
H4's registered reading missing, and precision given after the tests although PREREG 21 says before. Each item now goes
where it bears on a claim, and the rest once, in Appendix E.

- **Order.** Precision (C20–C22) is now 3.2, before the registered tests (now 3.3), as PREREG 21 says.
- **C9b (X, new).** eBay sales of the reprinted donor cards stood +64.2% after the reveal (p < .001), so the reprints
  changed something the listed prices did not clearly show. Serves C16.
- **C17b (X, new).** Biorhythm (unbanned onto the list) +163%, Lutri (unbanned, not listed) +552%, one pair, no usable
  interval (PREREG 11, 25).
- **C11b (R?, new).** The registered reading of H4b (PREREG 4): within ±Δ supports a full reversal (restriction) over a
  lasting residue (signal of strength); a reversal within ±Δ/2 was not shown.
- **C27b (X, new).** Sales read beside prices, as PREREG 25 says: eBay sales of added cards +3.9% (p = 0.67), +2.4% with
  the all-Magic control (p = 0.78); neither moved clearly.
- **C14b (X, new).** Removal path past the next update (PREREG 25, paths beyond H_dir): weeks 8–51 between −17.4% and
  −29.3%. E5's two post hoc checks are given beside it, both ways: unusual against donors (permutation p = 0.015); the
  same cards at 2023 fake dates −29.4% against −23.1% real, and from the lead weeks the real −19.6% is reached at 3 of 13.
  Neither is a test of the label.
- **C22 (scoped).** 14%–21% is for additions and whole time on the list; removals about 41% (abstract and conclusion).
- **Appendix E (new).** Table E1, built by the checker: every plan-named exploratory analysis once, with the section where
  it bears on a claim. Table D2's caption points to it; D2 gains the E5 removal checks.
- **Section 2.3.** eBay's research tool named as the source of the exploratory sales counts.

## Grades

| Grade | Meaning | How it is said |
|---|---|---|
| **R** | A registered test answers it | Stated flatly |
| **R?** | A registered test gave a verdict whose meaning the study cannot settle | The verdict flatly, then what is unsettled |
| **D** | A fact of the design or the data | Stated flatly |
| **X** | Exploratory | Stated as an estimate and labeled exploratory |
| **U** | No test in the study answers it | Said to be unanswered, and no other claim leans on it |

## Rules

1. "Different from zero" means the registered bootstrap test (PREREG 22). The permutation check and the variations
   (PREREG 24) are robustness checks.
2. Judgments against Δ use the registered interval: 90% for H3, H6b and H4b.
3. An untested estimate is stated as an estimate.
4. Words about timing match the weekly estimates.
5. No sentence frames the result as a contribution, a lesson or a payoff.

## Claims

### Abstract (≤ 220 words)

Composed from C1–C17 below, in order: question, method, P1, P2, P3, P4, P5, P6.

### 1 Question

- **C1 (D).** On February 11, 2025, Wizards of the Coast published a list of Game Changers, cards that the lower
  Commander brackets exclude or limit. No card's text changed.
- **C2 (D).** The question is whether being on the list changes a card's paper price. An effect could go either way:
  fewer decks may play a listed card, and its maker has named it among the strongest. Labels have moved prices in
  this market before (Hughes 2022).

### 2 What I tested

- **C3 (D).** The hypotheses, sample, models and decision rules were registered on December 6, 2026 (OSF, tag
  `prereg-v1`), before any outcome was analyzed. The first registered test ran on December 13.
- **C4 (D).** Listed cards were compared with 124 unlisted "donor" cards drawn at random within strata of price and
  Reserved List status, each card against its own baseline of up to 52 weeks, with week effects estimated from donors.
- **C5 (D).** Δ, the smallest effect of interest, is half the gap between what stores charge and what they pay,
  measured on 200 newer printings outside the study: 0.2263 log points, +25.4% up and −20.3% down.
- **C6 (D).** Two checks were registered: a positive control on reprints of donor cards, which had to show a drop, and
  fake announcement dates before the list existed, used only to measure the smallest effect the design could detect.

### 3.1 The positive control (P1)

- **C7 (R?).** The positive control failed. Over the six weeks after the reveal of 20 reprints of 18 donor cards, the
  existing printings stood +3.5% relative to other donors (95% interval −8.6% to +17.4%); the rule required an interval
  entirely below zero. Every result below comes from a method that failed its registered validation.
- **C8 (D).** The interval excludes drops larger than 8.6%. An earlier study of reprints, on other data and other
  windows, reports a drop of about 15% within days of the announcement (Mota 2026).
- **C9 (X).** Exploratory follow-ups did not settle why: measured from the nine weeks before the reveal −2.3%; on each
  card's cheapest printing −0.6%; more than 30 days after release −4.0%; none different from zero.

### 3.2 The registered tests (P2)

- **C10 (R).** Additions, weeks 0–16: +4.9% (95% interval −4.5% to +15.7%). The 90% upper limit, +13.9%, is below Δ
  (p < .001); it is not clearly below Δ/2 (p = 0.094). Not different from zero.
- **C11 (R).** Cards added and later removed (10): the weeks after removal stood −1.3% from the weeks before addition
  (95% interval −18.0% to +19.9%). The 90% interval, −14.7% to +14.8%, lies within ±Δ (p = 0.015), not within ±Δ/2
  (p = 0.117). Not different from zero.
- **C12 (R).** Whole time on the list (58 cards): +10.6% (95% interval −0.1% to +22.2%, p = 0.051). Below Δ
  (p = 0.007), not below Δ/2 (p = 0.40). Not different from zero by the registered test.
- **C12b (R).** None of the three bounds holds at Δ/2 (Table 1).
- **C13 (R).** The joint test of the short-window effects was not rejected (p = 0.067), and none of the 11 moderator
  terms was rejected after correction. All three bounds hold at 2Δ (p ≤ .002).
- **C14 (R?).** Removals, weeks 0–5: −11.5% (95% interval −25.9% to +4.0%). No threshold was registered for removals.
  The weekly estimates already stood between −7% and −11% from seven weeks before the announcement (Figure 1).
- **C15 (R).** Variations: the addition bound holds in every registered variation; under the looser registered bound
  on a departing trend (Rambachan and Roth 2023, approximated), a 95% interval around the change from the week before
  the announcement reaches +26.6%, above Δ. The bound on cards added and removed fails in 3 variations, and the bound
  on whole time on the list in 2 (Table A1).

### 3.3 What these prices can register (P3)

- **C16 (U).** Nothing in the study shows that these prices would register an effect of the label near Δ. The one
  registered check of whether they respond to a known shock, the positive control, found no response.
- **C17 (X).** They did register the six cards unbanned straight onto the list, which stood +466% above their baseline.
  That shows a response to a change of several hundred percent, not to one near Δ.
- **C18 (X).** On regular printings, recorded sales on PriceCharting averaged 14.1% below the MTGGoldfish price in the
  same week, and within a printing a 10% move in the MTGGoldfish price went with a move of about 5% in sales (slope
  0.50, 95% interval 0.29 to 0.71). The matching of PriceCharting products to printings was corrected after these
  results were seen; the first version gave 13.2% and 0.60.
- **C19.** So the bounds in 3.2 hold only if these prices would register the label better than they registered
  reprints.

### 3.4 Precision (P4)

- **C20 (R).** From the spread of the estimates at fake dates, the design could reliably detect an addition effect of
  +14.6% and an effect over whole time on the list of +13.9%, about 0.6 Δ. For removals, +41.1%, or 1.5 Δ.
- **C21 (X).** The fake dates overlap: their 22 to 26 estimates carry about as much information as 1.3 independent
  draws for additions, 2.4 for whole time on the list and 0.7 for removals. Allowing for that raises the detectable
  effects to +20.7%, +16.9% and, for removals, +76.0%.
- **C22.** Effects below about 14% to 21% could not be told from zero, and the six-week removal estimate says little.

### 3.5 The largest estimate (P5)

- **C23 (R).** Whole time on the list is the least stable result. The registered test does not reject zero
  (p = 0.051). The registered permutation check, which treats each donor in turn as listed, does (p = 0.021 in each
  market segment), and so do 5 of the 10 registered variations that estimate it; the other 5 do not (Table A1).
- **C24 (X).** At 26 fake dates before the list existed, over 52-week windows, the same cards stood on average +8.5%
  above their baseline relative to donors. That average has no test of its own, and the comparison with the real
  estimate was chosen after both numbers were known. The real estimate exceeds it by +1.9% (95% interval −12.1% to
  +18.2%).
- **C25 (U).** Whether listed cards would have kept their baseline relation to donors without the list is untested.
  So even if the +10.6% held, the design could not attribute it to the label.

### 3.2, continued: the registered expectations (P6)

- **C26 (R).** I expected the effect to vary with card characteristics. None of the 11 moderator terms differed from
  zero after correction (smallest adjusted p = 0.378), and several intervals are wide: over whole time on the list,
  Reserved List cards +31.5% relative to others (95% interval −5.5% to +90.6%). Variation was neither shown nor ruled
  out.
- **C27 (R?).** I expected no clear positive effect once the market was controlled for. The addition bound (C10)
  supports that, under C7 and C16.

### 4 What would answer the question

Given as Table 2: what would help, what it would settle, why it was not used here.

- **C28 (D).** Sales records by card and week would show whether listed prices follow sales (C16). eBay and TCGplayer
  do not release them (section 2.3). PriceCharting records individual sales for only some printings and months
  (PREREG 13c, 25), so it served as a check (C18), not the outcome.
- **C29 (D).** A price measure checked against a known shock near Δ would make a bound at Δ meaningful (C7, C16). The
  one registered shock showed no clear drop (C7).
- **C29b (D).** Spreads on the listed cards would set Δ for the cards studied (C5b). Δ was set out of study so that
  setting it touched no study prices.
- **C30 (D).** More list changes would narrow the intervals (C20). Four updates fall inside the data; the December 14,
  2026 update came after the data end and could be tested under a plan registered before its later prices are seen.
- **C31 (D).** Cards listed by a rule other than Wizards' choice would separate the label from the cards' own pattern
  (C25). None exist: Wizards chose every listed card.

### 5 Conclusion

Answers C2's question: not settled. C10–C12, C7 with C16, C12b, C22, C25 in four sentences, with no new claim.

## Appendices

| | Holds | Serves |
|---|---|---|
| A | Table A1 (variations), Rambachan–Roth intervals (95%, around the change from week −1), Table A2 (moderators), cohorts, Table A3 (every month since listing, with intervals: PREREG 19c2, 22) | C15, C23, C26 |
| B | Table B1 (fake dates), its caption, and that the fake dates were registered only for C20 | C21, C24 |
| C | Dropped cards and missing printings | C4 |
| D | Departures (D1), steps outside the plan used in the text (D2), and steps outside the plan run but not discussed (D3, results only, with why they were cut) | C3 |
| E | Table E1: every exploratory analysis the plan named, once, with the section where it bears on a claim | PREREG 4 (H5), 25 |

## Cut

The December 14, 2026 list changes as a subject (they fall after the data end; they appear only where they shape the sample). Former §4 (rival explanations, Table 3, trend scenarios, per-card trend, slices; the long removal window returns only as C14b), §5.3–5.6, §6.1,
Table 2 and the four readings, Appendix B.2 and B.3, Figure 2. Their results stay in `results/phase_e/`.

## Checker

Number checks follow the new text. Since the second clarity pass the checker also asserts that no bound holds at Δ/2
(C12b) and builds Table 1's Δ/2 columns from `confirmatory_2026-12-14.json`. A phrase guard fails on "found one difference", "did stand higher", "gap survives",
"baseline year" and "four ways".
