# Analysis plan — working draft (superseded)

> **Superseded 2026-12-06 by `prereg/PREREG.md`,** which settles every OP item below and changes some
> of them (one-sided H3, six removal post weeks, booster/precon supply events, card-equal weights).
> Kept as the record of how the model was reached.

Written Dec 5 2026 to collect the model discussion in one place. Parts move into `PREREG.md` once
chud signs off on them. Items marked **[OP-x]** are operational definitions still open (list at the end).

## 0. Estimand
The change in log paper price of *existing* printings of a card when its Game Changer status changes,
relative to what the market did to comparable cards over the same weeks, by event and by card/printing
characteristics. Price stands in for demand. Supply confounds are handled by design (§3, §5), not
assumed away.

## 1. Units
- **Unit:** printing *p* of card *c* in week *t*.
- **Panel printings:** tournament-legal paper printings that existed before the pre-window opened [OP-a].
  Non-legal printings (CE, IE, WCD, 30th Anniversary Edition, oversized) are excluded. Outlier
  printings (serialized, judge gifts, etc. [OP-b]) go to the sales-level model in §6.
- **Weekly price:** derived from Goldfish daily paper prices [OP-c].
- **Treated cards at event *e*:** cards whose status changed at *e*, taken from the membership timeline (WS1).
- **Events:** Apr 22 2025 and Oct 21 2025 (primary); Feb 9 2026 (primary if any status changed);
  Feb 11 2025 launch (role: OPEN-2; it is needed for the reversal contrast in §4).

## 2. Windows — one rule, many uses
For card *c* at event *e*:
- **Gap / lead window:** the ~60 days (9 weeks) before *e*, the MacKinlay (1997) convention. Leakage
  and anticipation show up here, so this window is where the leads are measured.
- **Pre-window:** the 52 weeks ending at the start of the gap, truncated at *c*'s previous status
  change or the start of the data.
- **Post-window:** from *e* to the earliest of: *c*'s next status change, *c*'s next reprint
  announcement minus the gap [OP-e], the maximum post length [OP-f], or the end of the data.

The pre-window sets: the pre-price moderator (median log weekly price), donor stratification, the
floor, d, and the reference period for the event-time dummies. Reprints **censor** the window; they
no longer drop the card. The card keeps its clean weeks, so attrition r falls.

## 3. Main model — stacked panel
One stack per event. Each stack holds that event's treated cards plus donors, over the windows above.

log P_pte = α_p,e + λ_t,e,g + Σ_k β_k · Treat_c,e · 1[t − e = k] + γ · Play60_ct + ε_pte

- **α_p,e:** printing × stack fixed effects. Each printing is compared only with itself, so new
  printings can't create composition effects.
- **λ_t,e,g:** week × stack × **market segment** fixed effects, with g ∈ {Reserved List, not
  Reserved List}. This is the market control, estimated from donors within each segment. The RL
  segment's donors replace the separate RL index. Using segments means a sideways RL market and
  a moving non-RL market can't contaminate each other.
- **β_k:** event-time path. Leads (k < 0) inside the gap measure anticipation and test parallel
  trends. Lags measure the effect over time. Additions and removals get separate paths.
- **Play60_ct:** weekly expected copies per deck in 60-card formats (Legacy, Vintage, Modern,
  Pioneer; MTGTop8), smoothed [OP-d]. This controls for Legacy demand shocks. A declared
  sensitivity run drops it.
- **Standard errors:** clustered by card.
- **Moderator / confirmatory spec:** the same model with event time pooled into a single post
  indicator, interacted with the moderators in §4.

## 4. Moderators and the confirmatory family
| Moderator | Level | Why it's there |
|---|---|---|
| Direction (added / removed) | event | Separate effects; signs may differ |
| Pre-price (log, centered) | card | Replaces tiers; no cutoffs |
| Foil | printing | Printing attribute in the panel |
| **Reserved List** | card | See below |
| Play60, pre-window mean | card | Hughes (2022) playability measure |

**Reserved List: five roles, not one.**
1. **Market segment:** RL cards get their own market trend (λ above). They are benchmarked against RL donors, not the whole market.
2. **Moderator, i.e. the supply-expectation channel.** A non-RL card's price carries the risk of a future reprint. If Game Changer status changes how likely WotC is to reprint a card, non-RL prices move for two reasons: demand plus expected supply. RL cards can't be reprinted, so their response is demand only. The Game Changer × RL interaction therefore estimates the supply-expectation channel. That makes RL the lever that separates demand from supply in a price-only design.
3. **Stratification:** the donor sample matches the treated cards' RL share, with a minimum count of RL donors so the RL segment's market trend is estimable [OP-g].
4. **Attrition:** RL cards can't be censored by reprints, so r is computed among non-RL cards only.
5. **Printing filter:** non-legal RL printings (CE/IE, WCD, 30th Anniversary Edition) increase the collectible supply but not the legal supply. They are excluded from the panel, so "fixed supply" means fixed *legal* supply.

**Confirmatory tests**
- **H1:** joint Wald test that every treatment term is 0 (does status matter at all).
- **H2:** moderator interactions, with Benjamini–Hochberg correction across that family.
- **H3:** an equivalence test (TOST) that the average addition effect is not a clear positive. The bound comes from the smallest effect of interest [OP-i].
- **H4, the reversal contrast:** use the cards added Feb 11 2025 and removed Oct 21 2025. Test addition effect + removal effect = 0.
  - Demand driven by the restriction should reverse.
  - An information signal ("WotC thinks this card is strong") shouldn't fully reverse.
  - This needs the launch event in the analysis, at least for this contrast (OPEN-2).

## 5. Reprint sub-model (positive control + design 3)
Stacks around each reprint *reveal*, with the same windows, censoring and fixed effects, plus
product × booster type × pack-odds bucket fixed effects. Within a bucket the unknown print run
cancels (Hughes 2022: Q = odds × packs).
- **Donor reprints vs. non-reprinted donors:** the positive control. It must recover a clear negative
  effect, and it supplies the reference scale for the smallest effect of interest and for power.
- **Game Changer × reprint:** design 3, the status × supply-shock interaction.

## 6. Outlier sales model
- **Sale-level:** log realized price (eBay / PriceCharting / graded auctions) = printing fixed effect
  + post × treatment terms + market control.
- **Volume:** weekly sale counts, Poisson, with card and week fixed effects.
- **Demand vs. supply sign test:** price and volume rising together means demand moved. Price up
  with volume down means supply moved.
- **Market control:** needs comparison sales too [OP-h], which matters for the eBay pull now.

## 7. Measurement check (after freeze)
Goldfish weekly price vs. realized eBay/TCGplayer sales on regular printings: how well the outcome
proxy tracks transactions, reported before the main results.

## 8. What this replaces from design.md
- Designs 1+2 become §3.
- Series 1–3 become §3 (foil as a column, series 2 descriptive), and series 4 becomes §6.
- The Reserved List index becomes the RL market segment.
- The RL-only robustness subsample becomes the RL moderator.
- The anticipation set becomes the leads.
- Drop-on-reprint becomes censor-at-reprint.
- The positive control and design 3 become one sub-model, §5.
- The B&R exclusion window becomes Play60 as a weekly control.

## Operational definitions still open
- **OP-a:** legal-printing filter, as Scryfall fields (set_type, border, card back, oversized). The fields need checking against CE/IE/WCD/30A.
- **OP-b:** outlier printing list (promo types: serialized, judge gift, …).
- **OP-c:** weekly price from daily data (weekday vs. weekly median).
- **OP-d:** Play60 smoothing: trailing 4 weeks, with a sensitivity run at 8.
- **OP-e:** censor offset before a reprint reveal. Lean: the same 9-week gap.
- **OP-f:** maximum post-window length.
- **OP-g:** minimum RL donor count.
- **OP-h:** comparison set for the eBay / volume model. **Time-sensitive.**
- **OP-i:** smallest effect of interest: the source of the number and its scale.
