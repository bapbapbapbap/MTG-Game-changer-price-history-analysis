# Preregistration — Game Changer Price Study

Template: van den Akker et al. (2021), *Preregistration of secondary data analysis*, Meta-Psychology 5,
doi:10.15626/MP.2020.2625 (25 items). **Status: full draft (2026-12-06), awaiting chud's single
sign-off.** Nothing here is final until it is tagged `prereg-v1` and filed on OSF.

This document supersedes `prereg/analysis-plan-draft.md` and the Designs / Donor pool / Robustness
sections of `docs/design.md`. Every rule below is written so that it can be run mechanically after the
freeze. Variable definitions are in `prereg/codebook.md`. Each choice records its basis:
**[rule]** follows from a stated rule, **[conv]** is a cited convention, **[lean+S]** is a lean fixed in
advance together with a declared sensitivity analysis.

## Order of work
| Phase | Work | Touches outcomes? |
|---|---|---|
| A — done | Goldfish pull of the 66 ever-listed cards; Goldfish → Scryfall map; eBay pages for the 66 cards + 5 extra searches; membership timeline | Collection only |
| B — this document | Every rule written as an algorithm | No |
| C | Freeze: git tag `prereg-v1` + OSF registration | — |
| D | Build the donor frame (Scryfall), compute floor / d / strata from Game Changer pre-windows, draw donors, scrape donors (Goldfish + eBay before 2027-02-11), MTGTop8 play data, reveal-date table, reference sample for Δ | Pre-treatment prices only, mechanically |
| E | Positive control → placebo power check → confirmatory tests → robustness → exploratory | Yes |

Phase D computes statistics from Game Changer *pre-treatment* prices (floor, d, strata). That is allowed
only because the rules are frozen first and the scripts apply them without anyone choosing anything.

## Study information
1. **Working title** — What does the Commander Game Changers list do to card prices?

2. **Authors** — chud (ORCID optional; none yet). AI assistance: Claude (Anthropic) helped design the
   study, wrote the code, and drafted this document under chud's direction. Following COPE's position
   on authorship and AI tools (2023), an AI system is not listed as an author; its role is disclosed in
   the methods and acknowledgments. **[conv]**

3. **Research question** — chud (Dec 5 2026): *the relationship between Game Changer status and price
   history.* Operationally: when a card is added to or removed from the Commander Game Changers list,
   how does the paper price of its existing printings change, relative to comparable cards over the same
   weeks, and how does that change vary with card and printing characteristics?

4. **Hypotheses** — chud (Dec 5 2026): the relationship is multivariate (it varies with card
   characteristics); no clear uniform positive effect is expected once market-wide movement is
   controlled for. Testable form:
   - **H1 (status matters at all):** the post-event treatment terms of the moderator model (§19, item b)
     are jointly zero. Rejection supports *some* effect of status.
   - **H2 (heterogeneity):** each prespecified moderator term is zero. Rejection supports chud's
     "multivariate" claim. All moderator tests are non-directional: no convention or prior result fixes
     their signs, and the sign of the main effect is itself unknown (design §Known confounds). **[rule]**
   - **H3 (no clear positive addition effect):** the average addition effect is below the smallest
     effect of interest +Δ (one-sided non-superiority test; Lakens 2017). Rejection of
     "β_add ≥ +Δ" supports chud's "no clear positive effect". **[conv]**
   - **H4 (reversal):** for cards that were added and later removed, compare the price after removal,
     relative to donors, with the price before addition (net = addition effect + removal effect). A
     restriction story predicts a full reversal (net ≈ 0); a "WotC says this card is strong" signal
     predicts a lasting residue. **H4a:** net = 0, two-sided; rejection shows a residue. **H4b:** the net
     lies inside ±Δ (TOST equivalence); rejection of both one-sided nulls supports a full reversal. A
     non-rejection of H4a alone is not read as a reversal.
   - **H6 (price history over the whole listing):** the same questions over each card's entire time on
     the list instead of the weeks after an announcement. A card's average price across all its listed
     weeks is compared with its pre-listing baseline, relative to donors. **H6a:** the listed-period
     effect = 0, two-sided. **H6b:** the listed-period effect is below +Δ (one-sided non-superiority, the
     long-run form of H3). Its moderator terms join the H2 family. The launch cohort is the main source
     of data here.
   - **H5 — demoted to exploratory (chud, 2026-12-06).** eBay sales volume isn't part of the price
     question. The volume model (19d) still runs and is reported as exploratory; if it proves useful,
     that is a finding for later work, not a preregistered test. The label H5 is kept so the numbering of
     H6 doesn't change.

## Data description
5. **Datasets**
   | Source | What | Role | Status |
   |---|---|---|---|
   | MTGGoldfish | Daily paper price per printing and finish | Main outcome (§19) | Game Changers pulled 2026-12-05; donors in phase D |
   | Scryfall | Card and printing metadata (legality, Reserved List, set type, release and preview dates, promo types, prices for the donor screen) | Frame, filters, supply events | Bulk data; donor frame in phase D |
   | eBay Product Research | Weekly sold counts per card search (3-year window) | Exploratory volume model (19d) | Game Changers saved 2026-12-06; donors in phase D, before 2027-02-11 |
   | MTGTop8 | Top-8 decklists, 60-card formats | Play60 control and moderator | Phase D |
   | PriceCharting | Individual dated sales, under-cap tabs only | Exploratory outlier-printing model (item 25) | Phase D, optional |
   | WotC announcements | List membership and dates | Treatment | `data/membership/timeline.csv` |

   TCGplayer is excluded (its terms forbid scraping and combining its data; OPEN-5). Graded-auction
   records are dropped from scope: no analysis below needs them.

6. **Openness** — Public web data. eBay Product Research needs a seller login. Source terms forbid
   redistribution (`docs/source-terms.md`), so raw data stay on chud's laptop, SHA-256 manifests are
   committed, and the replication package ships code plus manifests.

7. **Access** — Scrapers and parsers in `scrapers/`; manifests in `data/manifests/`; coverage files
   (no values) in `prereg/coverage/`.

8. **Access dates** — The commit timestamp of each manifest. Data end for every series:
   **2026-12-05**, the Game Changer Goldfish pull date. Donor series pulled later are truncated to it so
   all units share one calendar. **[rule]**

9. **Collection procedures** — Goldfish: `scrapers/goldfish.py`, paper endpoint only, polite throttle,
   label must name the card (`same_card`). eBay: one hand-saved page per card, search rule in OPEN-17
   (exact name in quotes, category CCG Individual Cards 183454, Sold, last 3 years), decoded by
   `scrapers/ebay_parse.py` (`docs/ebay-volume-method.md`). MTGTop8: robots.txt crawl-delay 5 s, honest
   User-Agent, cached. Goldfish values are listing-based and can lag or follow asks on thin printings
   (design §Price data); item 25 includes a descriptive check against realized sales.

10. **Codebook** — `prereg/codebook.md`.

## Variables
11. **Treatment** — Game Changer status, set by WotC on four dates (`data/membership/timeline.csv`):
    | Event | Changes | Role |
    |---|---|---|
    | 2025-02-11 launch | 40 added (with the bracket system) | Main cohort of H6; addition side of H4. Not in H1–H3: the April update's lead window opens 7 days later, so its short-window horizon is 1 week **[rule]** |
    | 2025-04-22 | 18 added, 2 removed, 5 unbanned onto the list | Primary |
    | 2025-10-21 | 10 removed | Primary |
    | 2026-02-09 | 1 added, 1 unbanned onto the list, 1 unbanned without listing | Primary |

    - **The launch and the bracket system.** The list launched with the brackets, and nothing in price
      data can separate the two. The label has no meaning outside the bracket system (it is a bracket
      deckbuilding rule), so the launch effect is read as *the label's effect under the bracket system*,
      not as a confound to remove. Donors exclude the categories the brackets restricted on their own
      (13e), so the launch comparison is listed vs. unlisted cards within one bracket regime. **[rule]**
    - **Unbanned onto the list** (6 cards): the change is legality, not the label. Excluded as additions
      in all confirmatory tests; reported descriptively. The only unlisted comparison card, Lutri, is a
      single card, and no design can separate label from legality with one comparison. Their later *removal* from the list is a pure
      label change and counts as a removal (Sway of the Stars, 2025-10-21); sensitivity drops it. **[rule]**
    - **Lutri** (unbanned, not listed) vs. **Biorhythm** (unbanned, listed), same day: a one-pair
      descriptive contrast.

12. **Measured variables** (full definitions in the codebook)
    - **Outcome:** log weekly paper price of printing *p* of card *c* in stack week *t*.
    - **Weekly price:** each stack has its own week grid aligned to its event day *e*: week *k* covers
      days [e + 7k, e + 7k + 6], so the announcement day opens week 0 (three events fall on a Tuesday,
      2026-02-09 on a Monday; each stack keeps its own grid). The weekly price is the median of
      the printing's daily Goldfish paper prices in that week, with at least 3 daily points; otherwise
      the week is missing. Daily points dated before the printing's Scryfall `released_at` (preorder
      prices) are dropped. **[lean+S]** Sensitivity: last daily point of the week. Median over last
      point because Goldfish series have one-day spikes on thin printings.
    - **Weekly card price** v_ct: the median of `price_week` (USD) across the card's panel non-foil
      printings observed that week (foil printings if it has no non-foil one).
    - **Pre-price:** for a card in a stack, the median of log v_ct over its pre-window weeks.
    - **Reserved List:** Scryfall `reserved`.
    - **Foil:** the printing's finish (foil or etched = 1).
    - **Play60_ct:** constructed play in 60-card formats (Standard, Pioneer, Modern, Legacy, Vintage,
      Pauper) from MTGTop8: for each format, the share of top-8 decklists from events dated in the
      trailing 4 weeks that contain at least one copy of card *c* (main or side), summed over formats.
      **[lean+S]** Sensitivity: trailing 8 weeks. This is the decklist-share variant of Hughes's (2022)
      expected-copies measure, chosen because MTGTop8's card search reports which decks contain a card;
      copy counts would need every deck downloaded. Game Changer status is a Commander-only label and
      cannot change 60-card play, so Play60 is not a post-treatment variable.
    - **eBay weekly sold count:** card-level, all printings mixed, from the saved "Total sold" chart.
      The weekly average sold price in the same files is not parsed: no analysis here uses it.

## Knowledge of data and sample
13. **Inclusion, exclusion, N**

    **13a. Panel printings.** Paper printings of the card with a Goldfish series, excluding Scryfall
    `set_type == memorabilia` (CE, IE, WCD, 30A; OP-a) and outlier printings (13c). Where several
    Goldfish pages map to one Scryfall printing, keep one: exact map tier first, then more observed
    days, then the URL in alphabetical order. **[rule]**

    **13b. Windows** (per card *c* and stack *e*). These rules apply to **every card in a stack, treated
    or donor**. A week belongs to a window only if all 7 of its days lie inside the window and none
    touches a supply interval of that card.
    - **Lead window:** weeks −9 to −1 (the 63 days before *e*), the MacKinlay (1997) 60-day gap.
      Anticipation and leakage show up here. **[conv]**
    - **Pre-window:** up to 52 weeks (−61 to −10). It starts at the latest of: week −61, the first full
      week on or after the card's own previous status change, and the first full week after the end of
      the card's latest supply interval that ends before week −9. **[rule]** Other list events that fall
      inside a card's pre-window are common shocks absorbed by the week × stack × segment effects.
      Sensitivity (October stack only, the one stack where at least 9 weeks remain): reference period cut
      to the weeks after the April 2025 event.
    - **Post-window:** weeks 0 to H_c − 1, ending at the earliest of: the day before the next list event's
      lead window (so each stack's window contains exactly one list update), the day before the card's own
      next status change's lead window, the day before its next supply interval, and the data end. **[rule]**
      Sensitivity: post-windows not cut at the next list event.
    - **Supply events:** every new paper printing of the card in a booster or preconstructed-deck product,
      Scryfall `set_type` ∈ {core, expansion, masters, draft_innovation, eternal, commander, starter,
      duel_deck, planechase, archenemy}. Its **supply interval** runs from 63 days before its reveal to 30
      days after its release (Mota 2026 measures the reprint response through release + 30). Reveal date:
      the printing's Scryfall `preview.previewed_at`; else the earliest `previewed_at` in the same set;
      else the set's "Collecting [Set]" article date (WS6); else `released_at` − 42 days. Printings on
      one release date are one event. The basis for this set list: the reprint effects documented so far
      (Mota 2026; Hughes's Q = odds × packs) are for booster and precon products; Secret Lair, promo, The
      List-style and premium collection printings have no documented supply effect. **[lean+S]**
      Sensitivity: every paper non-memorabilia printing counts as a supply event.
    - **A card-stack is dropped** if a supply interval overlaps its event day or its lead window, if its
      pre-window is shorter than the lead window (9 weeks), or if its post-window has no full week.
      Dropped card-stacks are counted (r) and listed. **[rule]** A donor-stack that survives these checks
      and the common-support check (13f) is a **clean donor** for that stack. The exemption: in the
      positive control (19e), the stack's own supply event is the treatment and doesn't trigger a drop.

    *Design-stage check (metadata only, reveal approximated as release − 42 days, 2026-12-06):* under
    these rules about 17 of 18 April additions, 9 of 10 October removals and the February 2026 addition
    survive; the two April removals (Trouble in Pairs, Trinisphere) drop because they were listed for only
    10 weeks. Counting every paper printing as a supply event instead would drop 5 of the 10 October
    removals, mostly to mid-2025 Secret Lair releases. This check used release dates only, no prices.

    **Resulting stack horizons** (from the timeline, whole weeks only): April stack 17 weeks (to
    2025-08-18), October stack 6 weeks (to 2025-12-01; the 6 days to 2025-12-07 are not a full week),
    February 2026 stack 42 weeks (to 2026-11-29), launch stack 1 week (to 2025-02-17).

    **13c. Outlier printings.** Scryfall `promo_types` contains `serialized` or `judgegift`, or `set_type
    == masterpiece`: printings scarce by design, where Goldfish values are known to be stale or ask-driven
    (design §Price data, judge Cradle). They leave the panel and go to item 25. **[rule]** Sensitivity:
    panel restricted to plain printings (no `promo_types`, no `frame_effects`).

    **13d. Treated sample.** Primary card-stacks: April 2025 additions and removals, October 2025
    removals, February 2026 addition, after 11 and 13b. **H4 sample:** cards with a regular addition
    (launch or April) and a later removal. The addition card-stack must pass the pre-window and
    lead-window checks of 13b; the removal card-stack must pass the event/lead-window overlap check and
    have at least one full post week. The removal stack's own pre-window check does not apply, because
    H4 never uses that pre-window. By the timeline, Trouble in Pairs and Trinisphere (launch → April) are
    therefore in the primary H4 sample; a sensitivity run drops them. H4's addition side for launch cards
    is the launch shock bundled with the brackets; that is a stated limitation of H4, which asks whether
    the price returns to its pre-launch baseline relative to donors.

    **H6 sample (listed spells).** Every regular addition (launch, April 2025, February 2026). The
    baseline is the addition card-stack's pre-window, and that card-stack must pass the pre-window and
    lead-window checks of 13b. The **listed window** runs from the addition date to the earliest of: the
    day before the card's removal lead window, the day before its first supply interval after the
    addition, and the data end. It is not cut at other list events. Whole weeks only, at least one.

    **13e. Donor frame.** Scryfall card names (one row per oracle card) that are:
    - Commander-legal on the frame date and with no Commander legality change since 2023-01-01 (this
      removes Lutri and the September 2024 bans);
    - never on the Game Changers list;
    - first printed in paper before 2024-02-01 (so donors have pre-windows for the first primary event;
      the same date defines out-of-study cards in `CLAUDE.md`);
    - not in a bracket-restricted category: extra-turn cards, non-land tutors, mass land denial, defined
      by oracle-text patterns in the codebook. WotC's brackets gave these categories their own guidance
      on 2025-02-11 and changed it on 2025-10-21 (tutor guidance removed), the same days as list events,
      so they are treated by the same announcements. **[rule]** Two-card combo pieces can't be identified
      from card text alone; this is a stated limitation. The pattern match lists (names only) are
      written to `prereg/coverage/` and checked against the category definitions before the draw. Any
      correction is limited to a card that plainly does or doesn't fit the definition, is logged with its
      reason, and is made with no price visible.
    - Constructed play is **not** a reason for exclusion. Cards like Gaea's Cradle and Force of Will are
      on the list and played in Legacy, so excluding played donors would break the comparison. Play60
      enters as a control and a moderator instead (OPEN-1). **[lean+S]** Sensitivity: drop Play60.

    **13f. Common support.** Floor F = the lowest pre-price (log) among treated card-stacks entering any
    confirmatory test (H4's addition card-stacks included); ceiling C = the highest. A donor is kept for a
    stack only if its pre-price in that stack lies in [F, C]. In dollars the band is [e^F, e^C]. **[rule]**

    **13g. Donor screen and draw** (before scraping, so the 26,111-name frame isn't scraped in full).
    - *Screen:* Scryfall card price at draw time (median `prices.usd` over the card's legal paper
      non-foil printings) ≥ e^F × (1 − d), where d = the largest peak-to-trough decline of v_ct (dollars)
      within any 104-week span among treated cards, using only weeks before 2024-12-10 (before the
      launch's lead window) that touch no supply interval. d bounds how far a donor's price may have
      fallen between its pre-window and the draw, using pre-treatment data only. **[rule]** Scryfall's
      `usd` field is a TCGplayer-derived reference price that Scryfall republishes. It is used here only
      as a sampling screen: it never enters a model and is never published. TCGplayer stays excluded as
      a data source (OPEN-5).
    - *Strata:* market segment (Reserved List / not) × bins of treated pre-price within the segment, one
      pre-price per treated card-stack that enters any confirmatory test. Bins = quintiles: five
      subclasses remove about 90% of the bias from a continuous covariate (Cochran 1968). **[conv]**
      If a segment has fewer than 10 such card-stacks, it gets ⌊n/2⌋ equal-count bins (at least 1), so
      every bin holds at least 2 treated card-stacks. **[rule]** Draw cells use the Scryfall price; final
      cells use the Goldfish pre-price after scraping.
    - *Draw:* random sample within cells, proportional to the treated card count per cell. The seed is
      the SHA-256 of the frame file, committed before the draw. First batch: 50 donors per segment.
    - *Target:* at least 39 clean donors per segment in every primary stack and every H4 / H6 cohort, i.e. J ≥ 2/α − 1 for a
      two-sided placebo-permutation test at α = .05 (design §Donor pool), applied per segment because each
      segment's market trend comes only from its own donors. **[rule]** Top-up batches are drawn in
      deficient cells until the target is met or the cell is exhausted.

14. **Missing data** (OPEN-13, adopted)
    - Printings with no Goldfish series are absent from the panel; the paper lists them per card. No
      imputation, no interpolation, and no other source is mixed into the panel.
    - A printing enters a stack if it has at least one observed week in the pre-window and one in the
      post-window. **[rule]** Sensitivity: at least 80% of its weeks observed.
    - Collector printings with no series still count as supply events through their dates (13b).

15. **Outliers** — Outlier *printings* are handled by 13c. Price observations are not trimmed or
    winsorized: the weekly median already discards one-day spikes.

16. **Weights** — Each printing is weighted by 1 / (number of panel printings of its card in that stack),
    so every card-stack carries equal total weight and cards with many printings don't dominate. **[lean+S]**
    Sensitivity: unweighted, and stacked-DiD weights following Wing, Freedman & Hollingsworth (2024).

17. **Previous work on these data** — None by the authors. Claude sessions have read coverage metadata
    only (date ranges, counts, statuses, schemas), never prices or sale counts.

18. **Prior knowledge** — `prereg/knowledge-log.md`. chud adds his own specifics before the freeze.

## Analyses
19. **Models**

    **(a) Event-time model.** One stack per event; each holds that event's treated card-stacks and the
    donors kept for it.

    log P_pte = α_p,e + λ_t,e,g + Σ_k β_k · Treat_c,e · 1[t = k] + γ · Play60_ct + ε_pte

    - α_p,e: printing × stack fixed effects (each printing compared only with itself).
    - λ_t,e,g: week × stack × market-segment fixed effects, g ∈ {Reserved List, not}. This is the market
      control, estimated from donors in each segment. It replaces design.md's Reserved List index and the
      equal-weighted index (OPEN-6). Sensitivity: one pooled segment.
    - β_k: leads (k = −9…−1) and lags (k = 0…H − 1), additions and removals separately; reference =
      pre-window weeks. Reported as estimates with intervals. A joint test of the leads is reported as a
      diagnostic, not a gate (Roth 2022).

    **(b) Moderator model (confirmatory).** Same fixed effects and Play60, with event time pooled:
    a Lead_c,e,t indicator (k = −9…−1) and a Post_c,e,t indicator (k = 0…min(H_dir, H_c) − 1), each
    separately for additions and removals. H_dir is the shortest stack horizon among that direction's
    primary stacks: **17 weeks for additions, 6 for removals** (13b); H_c is the card's own post-window.
    Treated weeks beyond min(H_dir, H_c) are left out of this model. In every sensitivity run, H_dir is
    recomputed by the same rule from that run's windows (e.g. adding the launch stack with its post-window
    extended to 2025-04-21 gives H_add = 10). Post terms are interacted with the moderators:

    | Moderator | Level | Centering |
    |---|---|---|
    | Pre-price (log) | card-stack | treated mean |
    | Foil | printing | treated mean |
    | Reserved List | card | treated mean |
    | Play60 pre-window mean | card-stack | treated mean |

    Treated means are taken over treated printing-weeks in that direction's Post window, weighted by w
    (item 16). Centering there makes β_add,post and β_rem,post the card-weighted average effects. A binary moderator is
    estimated in a direction only if each of its levels has at least 2 treated cards there; with one card
    the term would be that card's own effect, not a moderator. Otherwise it leaves the family and is
    reported as not estimable. **[rule]** No Reserved List card was removed, so that term is expected to
    be absent for removals.

    **(c) H4 long-difference model.** Each H4 cohort (launch → October, launch → April, April → October)
    is its own stack. Its weeks are the addition stack's pre-window and the removal stack's post-window,
    in calendar weeks; the weeks in between are not used. Units: the cohort's treated cards plus the
    donors that are clean in **both** source stacks. Fixed effects: printing × cohort (one per printing,
    spanning both periods) and calendar week × cohort × segment. The coefficient on Treat ×
    PostRemoval is the net change (addition effect + removal effect), pooled across cohorts with
    card-equal weights. H4a tests it against 0; H4b tests it against ±Δ.

    **(c2) H6 listed-period model.** Each addition cohort (launch, April 2025, February 2026) is its own
    stack in calendar weeks: the addition stack's pre-window plus each treated card's listed window. The
    addition's lead window is left out. Units: the cohort's treated cards plus the donors that are clean
    in the addition stack; a donor's weeks after the start of its own next supply interval are dropped.
    Fixed effects: printing × cohort and calendar week × cohort × segment; Play60_ct as in (a). The
    coefficient on Treat × Listed, with the moderators of (b) interacted and centered the same way, is
    the card-weighted average listed-period effect, pooled across cohorts. Cohort-specific effects and
    the effect by months since listing are reported as estimates. Limitation: later list events and
    bracket updates fall inside listed windows. Their common part is absorbed by the week effects; a
    differential effect on listed cards is not, and is part of what H6 measures.

    **(d) Volume model (exploratory, formerly H5).** Weekly eBay sold counts per card, Poisson pseudo-maximum likelihood (Santos
    Silva & Tenreyro 2006) with card × stack and week × stack fixed effects, Post × Treat for additions,
    same cards and donors as (b). eBay counts come in Monday–Sunday calendar weeks, so this model uses that grid:
    week 0 is the calendar week containing *e*, and the lead, pre and post windows keep their lengths in
    those weeks. Cards whose 50 saved top listings include any other-game title leave the volume model,
    treated and donor alike (OPEN-17 option c: Force of Will, Gamble, Survival of the Fittest, Intuition
    among Game Changers). Proxy, custom and altered listings stay in: their level is absorbed by the card
    effects. Counts flagged approximate (`ebay_exact` = 0; error about 0.2% of a week's count) stay in;
    sensitivity drops those cards.

    **(e) Positive control.** Stacks at each donor supply-event reveal date *r* inside the data window,
    with the windows of 13b around *r* (lead −9…−1, pre-window up to 52 weeks, post 0…5, i.e. the
    6-week removal horizon, so the pipeline is validated at the shortest confirmatory horizon). Treated =
    the reprinted donor; controls = donors that are clean in that stack. The model is (b) without
    moderators; the coefficient is β_pc on Post × Treat. It must recover a negative effect (upper 95%
    bound below 0). If it doesn't, the main results are still reported, flagged as coming from a
    pipeline that failed validation. β_pc is reported next to Mota's (2026) draft estimate as a narrow
    independent check (design §Validation).

20. **Smallest effect of interest (Δ, for H3)** — Δ = the median half bid–ask spread, in log points,
    −log(1 − s/2), where s is Goldfish's reported retail-to-buylist spread for the printing. Δ is measured
    on a **reference sample of out-of-study printings**: 200 Goldfish paper non-foil printings drawn at
    random (seed = SHA-256 of the reference frame file) from never-listed cards first printed on or after
    2024-02-01, with current Goldfish retail price inside [e^F, e^C] (13f). A quoted price is only pinned down to
    within the bid–ask band, and half the spread is the standard one-way transaction cost (Roll 1984), so
    an effect smaller than Δ can't be told apart from a move inside the band. **[conv]** Δ is computed in
    phase D, before any outcome model is run. H3 is also reported at Δ/2 and 2Δ, and every estimate comes
    with its interval so readers can apply their own bound. Spreads are measured at one date (phase D) on
    newer cards; that's a stated limitation.

21. **Power** — No formal power analysis is possible before the data are in. After Δ and the donors are
    in, and before any confirmatory test, the minimum detectable effect is estimated from **placebo
    events in pre-treatment data**. Fake event dates fall every 4 weeks (Tuesdays) from 2023-01-03 to the
    last date whose 17-week post-window ends before 2024-12-10. At each fake date, the real treated cards
    of each direction and the clean donors are run through model (b) without moderators, with
    H_add = 17 and H_rem = 6. MDE = 2.8 × the standard deviation of the placebo estimates (80% power,
    α = .05 two-sided; Bloom 1995). **[conv]** For H6 the same procedure uses a 52-week placebo listed
    window, with fake dates every 4 weeks from 2022-01-04 to the last date whose window ends before
    2024-12-10. It is reported before the main results. Donor numbers
    follow 13g.

22. **Inference criteria**
    - α = .05 two-sided for H1, H2, H4a and H6a; H3 and H6b one-sided at .05, i.e. the upper limit of
      the 90% interval below +Δ; H4b by TOST at .05, i.e. the 90% interval inside ±Δ (OPEN-3). **[conv]**
    - Standard errors are clustered by card. Because the treated clusters are few (about 18 additions, 9
      removals, 10 in H4, about 58 in H6, by the design-stage check), p-values and intervals come from the wild cluster restricted bootstrap with
      Webb six-point weights and 9,999 replications (MacKinnon & Webb 2017; Roodman et al. 2019). **[conv]**
    - **H1:** bootstrap Wald test that all Post terms and their moderator interactions in (b) are zero.
    - **H2:** each estimable moderator term in (b) (at most 4 × 2 directions) and in (c2) (at most 4);
      Benjamini–Hochberg at q = .05 across that family of up to 12 (Benjamini & Hochberg 1995).
    - **H3:** β_add,post < +Δ.
    - **H4a:** Treat × PostRemoval = 0 in (c). **H4b:** the same coefficient inside ±Δ.
    - **H6a:** Treat × Listed = 0 in (c2). **H6b:** Treat × Listed < +Δ.
    - H1, H3, H4 and H6 ask different questions (short window, long run, reversal) and are not corrected against each other. Every estimate is
      reported with its interval whether or not it crosses a threshold.

23. **Contingencies**
    - Fewer than 39 clean donors in a segment after the frame is exhausted: proceed with what exists,
      report J, and drop the placebo-permutation robustness check for that segment.
    - MTGTop8 collection infeasible, or its terms turn out to forbid it: Play60 leaves the model and the
      moderator family; the declared "drop Play60" sensitivity becomes the primary specification.
    - A source outage or a changed endpoint during phase D: resume from cache; if a series can't be
      re-collected, it is missing under item 14.
    - A treated card-stack dropped by 13b: counted and listed, not replaced.
    - Donor eBay pages not saved by 2027-02-11: the exploratory volume model runs with the donors that have pages, and the shortfall
      is reported.
    - A moderator with no variation: item 19(b) rule.

24. **Robustness** (all declared above, collected here)
    - October stack's reference period cut to the weeks after 2025-04-22 (the only stack where the cut
      leaves ≥ 9 weeks); post-windows not cut at the next list event (H_dir recomputed).
    - Every paper printing as a supply event.
    - Plain printings only; unweighted panel; Wing et al. (2024) stacked weights.
    - One pooled market segment.
    - Play60 dropped; Play60 over 8 weeks.
    - Last-point weekly price; ≥ 80% weeks observed.
    - Sway of the Stars' removal dropped; H4 without Trouble in Pairs and Trinisphere (short listings).
    - Launch stack added to H1–H3, with its post-window extended to the day before the April event.
    - H3, H4b and H6b at Δ/2 and 2Δ.
    - H6 by cohort; H6 without the launch cohort; H6 with every paper printing as a supply event.
    - Rambachan & Roth (2023) relative-magnitude bounds on the pooled post effects, M̄ ∈ {0.5, 1}.
    - Placebo-permutation inference (each donor in turn as a fake treated card) where J ≥ 39.

25. **Exploratory** (labelled as such in the paper)
    - Launch short-window stack (1-week horizon); event-time paths beyond H_dir.
    - Unban-to-list cards; the Lutri / Biorhythm pair.
    - Ban benchmark: September 2024 Commander bans (Mana Crypt, Jeweled Lotus, Dockside Extortionist,
      Nadu) vs. Game Changer status ("soft ban"), eBay volume only.
    - Outlier printings (13c): sale-level model from PriceCharting under-cap tabs where they exist.
    - Cheapest tournament-legal printing per card (design series 2), descriptive.
    - Game Changer × reprint interaction (design 3), with product × booster type × pack-odds buckets.
    - Game Changer reprints by product type before and after 2025-02-11 (reprint-venue confound),
      descriptive.
    - Measurement check: Goldfish weekly prices vs. PriceCharting realized sales on regular printings over
      the months PriceCharting covers.
    - Volume model (19d, formerly H5): eBay weekly sold counts at addition, read jointly with the price
      results (price and volume up together point to a demand shift); approximate-count cards dropped as
      a check.
    - The eBay all-MTG market series as an alternative volume control.

## References
Benjamini & Hochberg (1995), JRSS B 57(1). · Bloom (1995), Minimum detectable effects, Evaluation
Review 19(5). · Cengiz, Dube, Lindner & Zipperer (2019), QJE 134(3). ·
Cochran (1968), Biometrics 24(2). · COPE (2023), Authorship and AI tools, position statement. · Hughes
(2022), J. Industrial Economics 70(1). · Lakens (2017), Social Psychological and Personality Science 8(4). ·
MacKinlay (1997), J. Economic Literature 35(1). · MacKinnon & Webb (2017), J. Applied Econometrics 32(2). ·
Mota (2026), working draft (design.md Sources). · Rambachan & Roth (2023), Review of Economic Studies 90(5). ·
Roll (1984), J. Finance 39(4). · Roodman, MacKinnon, Nielsen & Webb (2019), Stata Journal 19(1). · Roth
(2022), AER: Insights 4(3). · Santos Silva & Tenreyro (2006), REStat 88(4). · van den Akker et al. (2021),
Meta-Psychology 5. · Wing, Freedman & Hollingsworth (2024), Stacked difference-in-differences, NBER WP 32054.
