# Open decisions

**How items get settled (chud, 2026-12-06):** Claude resolves each item by a stated rule, a cited
convention, or the lean plus a declared sensitivity analysis, and records which. chud signs off on
the whole set once, before the freeze. Items go to chud individually only when they need his own
accounts, money, or player knowledge that no convention covers.

**State (2026-12-06):** every analysis decision is settled and written into `prereg/PREREG.md`. What
remains before the freeze is chud's: the sign-off, the knowledge log, and the OSF account (bottom).

## Settled — for chud's single sign-off
| Item | Decision | Basis | Where |
|---|---|---|---|
| OPEN-1 Commander-demand rule for donors | No exclusion on constructed play; Play60 as control and moderator | lean + sensitivity (drop Play60) | PREREG 13e, 19 |
| OPEN-2 Launch event | Main cohort of H6 (whole listing) and H4's addition side; out of H1–H3 only because its short-window horizon is 1 week. The bracket bundling is read as the label's context, not removed | rule + sensitivity (launch added to H1–H3; H6 without launch) | PREREG 11, 24 |
| OPEN-3 α | .05 two-sided; H3 one-sided .05 | convention | PREREG 22 |
| OPEN-4 Filtered mean | Dropped | rule (each series adds a test; the panel uses printings, not a card mean) | — |
| OPEN-6 Candidate changes | Demand-side framing: yes. Foil × printing panel: yes (the model). Both benchmarks: yes, as RL / non-RL segment effects. Positive control: yes. Pack-odds buckets: yes, in the exploratory design-3 model. EDHREC snapshots: no (extra scrape with no analysis needing it) | rule | PREREG 19, 25 |
| OPEN-7 Inference structure | H1 joint, H2 moderators with BH, H3 non-superiority vs. Δ, H4a residue (≠ 0) + H4b full reversal (TOST ±Δ), volume model exploratory (H5 demoted by chud, 2026-12-06), H6a/H6b listed-period effect (= 0; < +Δ), moderators of H6 in the H2 family; all moderators non-directional | rule (no convention fixes the signs) + conventions | PREREG 4, 22 |
| OPEN-8 Windows | 9-week lead window (MacKinlay 60-day gap), 52-week pre-window | convention | PREREG 13b |
| OPEN-9 Post-period length | Ends before the next list event's lead window (one list update per stack): 17 / 6 / 42 weeks | rule + sensitivity (not cut) | PREREG 13b |
| OPEN-10 Weekly sampling | Event-aligned 7-day weeks, median of ≥ 3 daily points | lean + sensitivity (last point) | PREREG 12 |
| OPEN-11 d | Largest 104-week drawdown among treated cards before 2024-12-10, outside supply intervals | rule (pre-treatment data only) | PREREG 13g |
| OPEN-12 Strata | Segment × quintiles of treated pre-price | convention (Cochran 1968) | PREREG 13g |
| OPEN-13 Missing data | As proposed 2026-12-05: untracked printings absent, no imputation; ≥ 1 week pre and post | rule + sensitivity (≥ 80% weeks) | PREREG 14 |
| OPEN-17 eBay search rule | Kept as pulled; cards with any other-game title leave the volume model; average sold price not parsed | rule | PREREG 9, 19d |
| OP-b Outlier printings | serialized, judge gift, masterpiece | rule + sensitivity (plain printings only) | PREREG 13c |
| OP-c Weekly price | = OPEN-10 | | |
| OP-d Play60 smoothing | Trailing 4 weeks | lean + sensitivity (8 weeks) | PREREG 12 |
| OP-e Reprint censoring | Supply interval [reveal − 63 d, release + 30 d]; booster / precon products | lean + sensitivity (every printing) | PREREG 13b |
| OP-f Max post length | = OPEN-9 | | |
| OP-g RL donor minimum | J ≥ 39 per segment | rule | PREREG 13g |
| OP-h eBay comparison set | Donors' own pages; all-MTG series exploratory | settled 2026-12-06 | PREREG 19d, 25 |
| OP-i Smallest effect of interest | Median half bid–ask spread on an out-of-study reference sample | convention (Roll 1984) + Δ/2, 2Δ | PREREG 20 |
| Weights (new) | 1 / printings per card-stack | lean + sensitivity (unweighted; Wing et al. 2024) | PREREG 16 |
| Spillover / substitutes (new) | Bracket-restricted categories (extra turns, non-land tutors, mass land denial) leave the donor frame | rule (same announcements treated them) | PREREG 13e |
| Inference method (new) | Wild cluster restricted bootstrap, Webb weights | convention (few treated clusters) | PREREG 22 |
| Credit (OPEN-14, part) | Claude disclosed in methods/acknowledgments, not an author | convention (COPE 2023) | PREREG 2 |

Changes from the working draft worth reading at sign-off:
- **H6 added (2026-12-06, chud):** "price history" tested over each card's whole time on the list
  (median 84 weeks; 58 listed spells by the release-date check), not only the weeks after an
  announcement. The launch cohort enters here as confirmatory data.
- **H3 is one-sided** (non-superiority), because "no clear positive effect" only bounds the effect from
  above. A two-sided equivalence test would also require ruling out a large negative effect.
- **Removals get 6 post weeks.** The 2026-02-09 update cuts the October stack short under the
  one-update-per-stack rule. The sensitivity run lets it run to the data end.
- **Secret Lair and similar printings don't censor windows** in the primary run (no documented supply
  effect); they do in the sensitivity run. The design-stage check behind this used release dates only.
- **H4 is split in two.** A non-significant net change can't show a full reversal, so H4b tests
  equivalence within ±Δ, and H4a tests for a lasting residue.
- **The reversal set has two more candidates** than the membership README listed: Trouble in Pairs and
  Trinisphere were added at launch and removed in April.

## Resolved earlier
- **OPEN-5:** TCGplayer excluded (its ToS forbid scraping and combining its data).
- **OPEN-15:** Python 3.14.2, git 2.52 on Windows.
- **OPEN-16:** eBay manual only; one hand-saved page per card (`docs/ebay-volume-method.md`).
- **OP-a:** legal-printing filter = exclude Scryfall `set_type == "memorabilia"`.

## Still open — chud's, before the freeze
1. **Sign-off** on the table above and on `PREREG.md` as a whole.
2. **Knowledge log:** add cards whose price moves around list events you remember
   (`prereg/knowledge-log.md`, the "standing" line).
3. **OSF:** make an account (free; an ORCID is optional and also free). Default: the registration is
   public at filing, no embargo. Say so at sign-off if you want an embargo instead.
