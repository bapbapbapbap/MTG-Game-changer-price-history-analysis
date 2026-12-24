# Skeleton of the paper (2026-12-24)

Each section makes one claim. The claim is listed with the committed result that carries it (all in `results/phase_e/`).
The paper is written from this outline; `paper/check_numbers.py` ties every number in it to these files.

| Section | Claim | Rests on |
|---|---|---|
| Abstract | A null for effects of Δ or more; one gap that exists and that the cards' own trend can account for; heterogeneity unresolved; the method failed its validation | all below |
| 1 Question | Does being on the list affect a card's paper price? Reasons exist for either sign | — |
| 2 What I tested | Registered hypotheses, data, donors, windows, models, Δ, the four readings of an estimate, validation, departures | `PREREG.md`, `DEVIATIONS.md`, `reference_delta_2026-12-13.md` |
| 3.1 Validation | The positive control failed; every result carries that flag. The method sees changes of several hundred percent, which says nothing about changes near Δ | `positive_control_2026-12-13`, `pc_explore`, `pc_e2`, `e25_events` (unban) |
| 3.2 Registered tests | Additions and added-then-removed: null results (below Δ, not different from 0). Whole time on the list: a difference smaller than Δ (bootstrap p .051, registered permutation p .021). Removals: inconclusive. H1 and H2 not rejected. All pass at 2Δ | `confirmatory_2026-12-14`, `robustness_2026-12-14` (permutation) |
| 3.3 H2 | The registered expectation of variation by card was not supported and not ruled out: several intervals are wide | `confirmatory_2026-12-14` (H2_BH, model_c2) |
| 3.4 How firm | Additions below Δ in all 15 variations (14 registered) but not under the looser trend bound; H6 differs from 0 in 5 registered variations, the added one and the permutation check; H6b fails in 2 | `robustness_2026-12-14` |
| 4 Is the gap the label? | Six rival explanations. Fixed differences and the market are controlled by design; 60-card play, price level and reprint timing do not explain the gap; the cards' own trend does, by itself | `robustness` (pooled, play60), `confirmatory` (moderators), `e25_reprint` (identical odds), `placebo_power`, `e8` |
| 4.3 The cards' own trend | At fake dates the same cards stood +8.5% (whole time) and +6.0% (additions) above baseline; real minus fake +1.9%. Scenarios for additions, whole time and removals; the per-card trend (+3.9%) was not checked at fake dates and its relative (B.2) failed that check | `placebo_power`, `e4`, `e6`, `e7`, `e8` |
| 4.4 Removals | The six-week estimate says little (detectable effect 41% to 76%). Weeks 8–51: −23.1%, unusual against donors, not against the same cards in 2023. The three estimates read together fit a label that holds prices up while listed; not checked at fake dates | `placebo_power`, `e4`, `e5`, `e6` |
| 4.5 The slices | Cheapest printing, outlier printings, cohorts and months point the same way but share cards and the same unchecked trend; more than twenty exploratory estimates | `e25_descriptive`, `e25_pricecharting`, `confirmatory` (by cohort, by month) |
| 5 Where the tests could miss | Effects below 14%–21%; listing price vs sales (and the registered joint reading of volume and price); opposing effects and what H4 means; particular cards; the launch; reprint decisions | `placebo_power`, `e4`, `e25_pricecharting`, `e25_volume`, `confirmatory`, `e6`, `e25_descriptive` |
| 6 What it would take | Sales records, Commander play over time, more list changes, a registered test of the December 14 additions | — |
| 7 Conclusion | As the abstract, without new claims | — |
