# Deviations from the preregistration

Frozen plan: `prereg/PREREG.md` at tag `prereg-v1` (commit d19d24b1a42b8c00f54f224856320a56b4b59c72),
filed on OSF 2026-12-06: https://osf.io/2mucp.

One entry per deviation: date · what changed · why · whether any outcome had been seen · effect on results.

- **D1 · 2026-12-06 · knowledge log (item 18), one line restored.** chud's prior-expectations line was written before the freeze but was left out of the frozen commit by a git autostash conflict on his laptop. It is added unchanged under "Recovered after the freeze" in `prereg/knowledge-log.md`. Why: item 18 should disclose every prior the authors held. Outcomes seen: none in-study since the freeze; the line itself predates the freeze. Effect on results: none (no analysis rule changes).
- **A1 · 2026-12-06 · Amendment 1 drafted (EDHREC first stage, exploratory) — filed: tag `amend-1` (6702c0c) and OSF update to https://osf.io/2mucp (chud confirmed 2026-12-08).** Adds EDHREC Commander inclusion (Wayback captures; the live-capture part was dropped before filing, AMENDMENT-1 A6) and the exploratory analyses in `prereg/AMENDMENT-1.md`. No prereg-v1 rule changes: confirmatory hypotheses, family, windows, donor frame and seed, models and robustness stand. It revisits OPEN-6's "EDHREC snapshots: no" for a use OPEN-6 did not weigh (first stage, not a covariate). Why: chud found on 2026-12-06, after the freeze, that EDHREC card pages are archived on the Wayback Machine past the first list event. Outcomes seen: none (no price analysis has run; Claude sessions saw EDHREC capture metadata and out-of-study values only; chud's exposure in AMENDMENT-1 A8). Effect on results: none on confirmatory results. To be filed as tag `amend-1` and an OSF update before phase E. 2026-12-07: filing moved ahead of the donor draw; the G rule is evaluated on the drawn donors after the draw, and the extraction step ships in the tagged commit and refuses to run before the tag (AMENDMENT-1 A2).

- **D2 · 2026-12-06 · reveal date, tier 2 (PREREG 13b; codebook `reveal_date`).** Frozen text: "else the earliest
  `previewed_at` in the same set". Applied: the earliest `previewed_at` among Scryfall objects with the same set code
  **and the same `released_at`**. Why: several Scryfall set codes hold many releases over years (The List `plst`
  2019–2026, Secret Lair `sld`, the promo umbrella sets such as `pmei`), and Commander 2015 (`c15`) carries one preview
  dated a year after the set's release. Read literally, one preview date is pinned on printings from other years:
  on the 2026-12-06 bulk this gave 7,356 supply events (40 of them Game Changer events, all `plst`) whose interval
  starts after it ends, which 13b cannot use. For a set code with one release date the two readings are identical.
  Outcomes seen: none (no prices read; found from the metadata run `reveal_dates_2026-12-06_summary.md`).
  Effect: the frozen-text date is kept per printing as `reveal_date_asfrozen` in
  `prereg/coverage/reveal_printings_<tag>.csv`, and the summary counts how many printings differ.
- **D3 · 2026-12-06 · reveal date capped at release.** A reveal date later than the printing's `released_at` is set to
  `released_at`. Why: a printing can't be revealed after it is on sale; 42 printings carry a `previewed_at` after
  release (mostly Secret Lair and promo printings, some by a year, which looks like a data error), and a gap over
  93 days inverts the supply interval. Outcomes seen: none. Effect: listed in the summary; flagged `reveal_capped`.
 
- **Clarification, no change · 2026-12-06 · The List counts as a primary supply event.** 13b's basis sentence says
  "The List-style" printings have no documented supply effect, but the operative rule is the `set_type` list, and
  Scryfall types The List (`plst`) as `masters`, which is on it. The rule is applied as written: `plst` printings
  are primary supply events (they are also in Set, Collector and Play Boosters). The paper notes the mismatch.
- **Clarification, no change · 2026-12-06 · how "the set's Collecting article" (tier 3) is identified.** A set ×
  release-date group gets an article date when a Wizards "Collecting [X]" article names its product, by Scryfall set
  code or by product name (Commander decks are covered in the parent set's article). "What's Inside" articles don't
  count. Only primary groups released from 2023-10-01 with no `previewed_at` were checked; see
  `data/supply/README.md` for the list and the groups left at tier 4.
- **Clarification, no change · 2026-12-07 · `extract` matched to AMENDMENT-1 A2 after the `amend-1` tag.** A2 makes a
  capture missing when its page *names a different card*. The tagged code (6702c0c) also marked a page with no card name
  as missing; it now treats only a different name as missing, as the text says. Found on review before `extract` was
  ever run; no EDHREC value read.
- **Clarifications, no change · 2026-12-07 · how phase D steps 2–3 read 13d, 13f and 13g** (settled by Claude from the
  rule text, written before the scripts first ran on real data; no prices seen; `analysis/floor_strata.py`,
  `analysis/donor_draw.py`):
  1. *Card-stacks that set F, C and the strata* ("entering any confirmatory test"): primary card-stacks that pass every
     13b check; H4 addition card-stacks that pass the pre-window and lead checks, when the card's removal card-stack
     passes the event/lead overlap check and has a full post week (13d); H6 addition card-stacks that pass the
     pre-window and lead checks and have at least one listed week. A removal card-stack that is only in H4 adds no
     pre-price, because H4 never uses that pre-window (13d). A card-stack with no observed pre-window price can't
     have a pre-price and is listed, not counted.
  2. *Pre-window length (13b drop):* weeks in the window, not weeks with a price.
  3. *Identified printings (13a):* the `map_scryfall.py` claim tiers; `ambiguous`, `*_conflict`, `none` and
     `other_card` series are not in the panel.
  4. *d (13g):* computed on the launch stack's week grid (the stack whose lead window sets the 2024-12-10 cutoff),
     weeks −10 and earlier; decline = 1 − v(trough) / v(peak), peak week before trough week, both weeks eligible
     and at most 103 weeks apart (a 104-week span); d = the largest over treated cards in (1).
  5. *Bins (13g):* "quintiles" and "⌊n/2⌋ equal-count bins" are both built the same way: sort the treated pre-prices,
     split into groups as equal in size as possible (larger groups first), edges at the midpoint between
     neighbouring groups.
  6. *Screen price "at draw time" (13g):* the 2026-12-06 Scryfall bulk (the frame's own bulk, hash-checked, one day
     before the draw); legal paper non-foil printings = paper, not digital, not memorabilia, not oversized, finish
     includes non-foil, with a USD price. A frame card with no such price can't pass the screen.
  7. *Random sampling (13g):* within a cell, donors are taken in order of SHA-256(seed + oracle_id): a uniform random
     order fixed by the seed, reproducible on any machine, and top-ups continue down it. Allocation across cells is
     proportional to treated card-stacks per cell, by largest remainder. A cell with fewer eligible donors than its
     share gives what it has; top-ups handle the gap (13g).
- **Clarifications, no change · 2026-12-07 · how `scrapers/mtgtop8.py` reads Play60 (PREREG 12, codebook `play60`)**
  (written before the scraper's first run; play data, no prices): *top-8 decklist* = an MTGTop8 rank whose best place
  is 1–8 (`1`, `2`, `3-4`, `5-8`); blank ranks (league 5-0 lists) and 9+ are not top-8. All MTGTop8 competition
  levels, paper and online, main deck or sideboard. Double-faced cards are searched by front face. Each format's
  denominator is collected only for months with a study-card top-8 deck and the months on either side: in any other
  window every card's share in that format is 0 whatever the denominator, so Play60 is unchanged (exact).
- **Clarification, no change · 2026-12-07 · donor top-ups (13g), `analysis/clean_donors.py`** (written before any donor
  price was scraped): units checked = primary stacks, H6 cohorts (clean in the addition stack) and H4 cohorts (clean
  in both source stacks), each only if it has a treated card-stack. Each cell's share of the 39 is proportional to
  treated card-stacks (the batch-1 weights), rounded up. A cell is deficient when, in a short unit, its clean donors
  (binned by Goldfish pre-price in that unit) fall below its share. A top-up batch draws, per deficient cell, that
  cell's batch-1 allocation from the next donors in the seeded order of the same draw cell, until the cell is
  exhausted. Donors not yet mapped to Goldfish count as not clean.
- **Result, no change · 2026-12-08 · Amendment 1 G rule: no candidate qualifies, so A3–A5 are not run (AMENDMENT-1 A7).** `edhrec_wayback.py coverage --donors prereg/coverage/donor_draw_all_2026-12-08.csv` (all 124 drawn donors, batches 1–2), report `prereg/coverage/edhrec_wayback_summary_2026-12-06_donors.md`. Treated Game Changers qualify from G = 56 (100% at G = 91); the drawn donors do not reach 70% in the October 2025 (62% at G = 91) or February 2026 (60%) primary stacks at any candidate. Five donor names found no EDHREC slug in the index (Juzám Djinn, Risen Riptide, Slashing Tiger, Yellow Scarves General, Zodiac Snake); counting all five as covered would add at most about 4 points, so the result does not depend on them. Capture dates only; no EDHREC value was read. `extract` is not run. The paper reports the amendment, the rule, and this result.
- **Collection fix, no rule change · 2026-12-13 · MTGTop8 search for accented card names (`scrapers/mtgtop8.py`).**
  The `cards` run of 2026-12-07 searched "Juzám Djinn" with the accent; MTGTop8 dropped the filter and returned every
  deck in each format (site counts 13,193–64,682 per format; the pages echo an empty card field). Found from the
  run's own mismatch list (counts only; no prices). It is the only accented study card. Fix: card names are sent as
  plain ASCII ("Juzam Djinn"); the corrected search caches to `cards/Juzam_Djinn/`, and the unfiltered pages stay in
  `cards/Juz_m_Djinn/` as raw (unused). Rerunning `cards` rewrites `card_decks_2026-12-07.csv` from the cache plus six
  new searches. Rerun 2026-12-13: Juzám reads 0 decks in every format (card-deck rows 580,157 → 371,725; mismatches 25 → 23, the two removed being Juzám's). The denominator still needs all 39 months in all six formats from the real study cards alone, so the `decks` run (255,971 decks, 0 mismatches) was not enlarged by the bad rows.
- **Clarifications, no change · 2026-12-13 · how `scrapers/reference_sample.py` reads PREREG 20 (Δ reference sample)**
  (written before the script's first run; no reference-sample value seen). Page structure checked on Goldfish's live
  `/sets` index and set "All Cards" pages (MKM, BLB, MH3, Secret Lair), reading structure only.
  1. *Eligible card:* a Scryfall oracle card (2026-12-06 bulk, the frame's own) whose earliest paper printing is on or
     after 2024-02-01, not in `data/membership/timeline.csv`, not flagged `game_changer`, not a token/emblem/art-series
     layout (the donor-frame exclusions). Goldfish rows match on the front-face name (ASCII, case and punctuation
     ignored); a name shared by two oracle cards matches neither.
  2. *Every Goldfish printing:* read from each set's "All Cards" page, which embeds every printing (uuid, finish,
     current paper price) in one request. Sets read: Goldfish release date on or after 2024-02-01, or a Goldfish code
     equal to a Scryfall set code holding a paper printing of an eligible card (Secret Lair, promo sets). Scryfall codes
     with no Goldfish match are counted in the report.
  3. *Paper non-foil:* finish `regular`. *Current retail price:* the set page's current paper price on the run date;
     printings without one are out of the frame. Band [e^F, e^C] inclusive, F and C from `step2_support_2026-12-05.json`.
  4. *Random draw:* printings in order of SHA-256(seed + card_uuid), seed = SHA-256 of
     `reference_frame_<run>.csv` (as the donor draw, 13g clarification 7). A printing whose Goldfish component has no
     Spread row (no buylist) has no `spread` value and is skipped; the draw continues down the order until 200 have
     one. Skips are listed in `reference_draw_<run>.csv` and counted in the report.
  5. `scrapers/reference_probe.py` is superseded: it asked for `/sets/Murders+at+Karlov+Manor`, which is not
     Goldfish's address for that set, and its 2026-12-08 run saved no pages (empty manifest).
- **Clarifications, no change · 2026-12-13 · phase E machinery and the positive control** (written before any phase E
  script ran on real data; no outcome seen; synthetic-data checks only).
  1. *Estimator (item 22), `analysis/estimate.py`.* CR1 cluster-robust variance (factor G/(G−1)). WCR bootstrap as
     defined: restricted residuals, one Webb draw per card cluster, fixed effects and slopes re-estimated in every
     replication (the week × stack × segment effects cross clusters, so each replication's residuals are re-projected;
     done exactly and checked draw by draw against a brute-force dummy-variable bootstrap, `analysis/tests/`).
     Two-sided p = share of |t*| ≥ |t| (symmetric); one-sided tests compare t* with t on the stated side; joint tests
     (H1) use the bootstrap Wald statistic. Intervals by inverting the bootstrap test with one fixed set of draws: 95% from
     the symmetric test, 90% equal-tailed from the two one-sided tests at 5% (the interval item 22 reads for H3, H4b, H6b).
     Seed for each analysis = first 16 hex digits of SHA-256("prereg-v1:<frozen commit>:<analysis label>"); draws are
     assigned to clusters in sorted order of card name. Fixed in advance, not tunable.
  2. *Data window (`analysis/stacks.py`).* A week is in a window only if every model input exists for it. Goldfish
     ends at the data end (item 8, already a 13b rule); Play60 needs its trailing window inside the MTGTop8 collection,
     whose main run starts with events on 2023-10-01. Pre-window weeks before that are not in the window, and the 13b
     drop rules apply as written. No confirmatory card-stack changes: the earliest pre-window (launch stack, week −61)
     starts 2023-12-12, and its Play60 window starts 2023-11-15.
  3. *Item 14 entry rule* reads "the post-window" as the full 13b post-window. Treated weeks past min(H, H_c) leave
     the model (19b) but don't change which printings enter or their weight (item 16).
  4. *Play60 denominator.* A top-8 deck that a card search found but the deck index lacks is counted in the
     denominator: a deck containing the card is a deck. The count added is printed on every run.
  5. *Positive control (19e), `analysis/positive_control.py`.* Candidate events: the `primary` supply events of the drawn
     donors (phase D step 5 table, group `donor`). One stack per distinct reveal date r; every donor revealed that day
     is treated in it, and its supply intervals with reveal date r are the exempt treatment. The treated card-stack
     must pass every other 13b check and 13f, as a clean donor would. "The windows of 13b" are applied as written,
     including the post-window cut at the day before the next list event's lead window, so a positive-control stack,
     like a confirmatory one, contains no list update. "Inside the data window" is the window of reading 2 (main
     MTGTop8 span only). Controls: the other drawn donors clean at r. The model is (b) without moderators: Lead,
     Post (k < min(6, H_c)) and Play60; treated weeks past that are dropped. No Game Changer is in this step.
- **Collection, no rule change · 2026-12-13 · MTGTop8 early span for the placebo power check (item 21).** Item 21's
  placebo dates start 2023-01-03 (H6: 2022-01-04), and model (b) includes Play60. The phase D collection starts with
  events on 2023-10-01, chosen from the launch stack's needs, so the placebo windows had no Play60 before then.
  `scrapers/mtgtop8.py cards-early` / `decks-early` collect 2020-09-01..2023-09-30 (back to the earliest H6 placebo
  pre-window week minus the 56-day sensitivity window), the same way, as a separate run: own cache tags, raw folder,
  CSVs and manifests. The 2023-09/10 seam is fetched on both sides. Only the placebo power check reads it;
  confirmatory models and the positive control use the main span (reading 2 above). Outcomes seen: none.
- **Exploratory addition E1 · 2026-12-13 · positive-control diagnostics.** Plan committed before any code for it was
  written or run. Outcomes seen: the positive-control result (19e: b_pc = +0.035, 95% [−0.090, +0.161], FAILED); no
  confirmatory outcome. Why: 9 of the 20 treated card-stacks are single-slot The List / Mystery Booster 2 printings
  whose reveal date is the tier-4 fallback (release − 42 days). The failure may falsify an auxiliary assumption: that
  these events are supply shocks, and that they are dated right (Lakens 2024, case 5). Two analyses on the same sample,
  model, bootstrap and seed rule as 19e:
  1. *Split* (label `pc_explore_split`): Lead and Post terms separately for group A (every treatment event of the
     card-stack has reveal tier 1–3 and a set other than `plst`/`mb2`) and group B (all others). Report Post_A and
     Post_B with 95% intervals, and the WCR test of Post_A = Post_B.
  2. *Event path* (label `pc_explore_path`): one treated indicator per week k = −9…5 (reference: pre-window weeks),
     each with its 95% interval.
  Labelled exploratory in the paper and reported whatever they show. They don't change the 19e verdict, and no
  confirmatory rule is changed on their basis.
- **Exploratory addition E2 · 2026-12-13 · positive-control diagnostics, second set.** Plan committed before any code
  for it was written or run. Outcomes seen: the 19e result and E1 (no drop in either event group; treated about +5–6%
  above the pre-window baseline from k = −9 through 0, easing to +2% by k = +5). Why: E1 leaves four live explanations
  for the null: the drop comes after week 5; the pre-window baseline is too low (a pre-reprint run-up); the drop is
  concentrated in the cheapest, most substitutable printing; Goldfish listing prices lag. One analysis per explanation,
  on the 19e sample (cards, stacks, windows, weights, Play60), with the 19e WCR bootstrap and seed rule (label given
  per analysis) unless stated. A new scrape of more reprinted cards was considered and dropped (chud, 2026-12-13): it
  serves only the instrument check, not the study question.
  1. *Late drop* (`pc_e2_late`). (a) Event path, one treated indicator per week k = −9…12, treated post rows kept to
     k < min(13, H_c); each week with its 95% interval and the number of treated card-stacks observed. (b) Release
     windows: Lead plus three post terms for k < min(13, H_c): before the release (week ends before the treatment
     event's `released_at`, the earliest if several), around it (week overlaps [release, release + 30 days]), after it
     (week starts after release + 30); each with its 95% interval.
  2. *Baseline* (`pc_e2_base`). (a) In the 19e model, Post − Lead (the effect measured against the lead weeks) with its
     WCR test and 95% interval. (b) The 19e model plus one linear trend in k per treated card-stack; Post and Lead with
     95% intervals.
  3. *Cheapest printing* (`pc_e2_cheap`). Per card-stack, treated and control, the cheapest entering printing = the
     non-foil printing (foil if the card has none) with the lowest median weekly price over its pre-window weeks; ties
     by URL. The 19e model on cheapest-printing rows only (weight 1 per card-stack), and on the other printings
     (weight 1 / their number); Post and Lead with 95% intervals; plus the event path of 1a on cheapest rows.
  4. *Sales volume* (`pc_e2_volume`). eBay weekly sold counts (card level, saved donor pages) for the 19e cards, as in
     model 19d: calendar Monday weeks, week 0 = the week containing r, lead −9…−1, and pre- and post-windows of the
     card-stack's 19e lengths placed on that grid; the partial first bucket of each page is dropped; cards whose saved
     listings include another game's card leave. Poisson pseudo-maximum likelihood with card × stack and week × stack
     fixed effects, Lead and Post (k < min(6, H_c)). Inference: CR1 by card and a wild score bootstrap p-value (Kline &
     Santos 2012; Webb weights, 9,999 draws). A supply shock predicts more sales, so this asks whether the reprint shows
     up in volume when it doesn't in Goldfish prices.
  All labelled exploratory and reported whatever they show. None changes the 19e verdict, and no confirmatory rule
  changes on their basis.
- **Exploratory addition E3 · 2026-12-13 · lead-referenced Game Changer estimates.** Plan committed before any
  confirmatory code was written and before any Game Changer outcome was computed. Outcomes seen: 19e, E1, E2
  (donor reprints only). Why: in E2 the reprint effect measured against the lead weeks (Post − Lead) was about three
  times more precise than against the pre-window (se 0.019 vs 0.058), because card-level drift over the long pre-window
  adds noise. The confirmatory reference stays the pre-window (19a–b). E3 reports alongside it, in model (b) as frozen:
  Post_add − Lead_add and Post_rem − Lead_rem, each with its WCR test (label `e3_lead_ref`) and 95% interval, and the
  same contrast in the main moderator-free fit used for the positive-control comparison. Exploratory; no confirmatory
  test or rule changes on its basis, and it is reported whatever it shows.
- **Clarifications, no change · 2026-12-13 · how `analysis/confirm.py` and `analysis/placebo_power.py` read 19a–c2, 21
  and 22.** Written before either script ran on real data; no Game Changer outcome computed (synthetic checks only).
  1. *List events* are the dates in `data/membership/timeline.csv`, so a Game Changers change on 2026-12-14, once
     entered, is the "next list event" of 13b (HANDOFF flag). H_dir = the shortest stack horizon among the primary
     stacks holding a treated card-stack of that direction in model (b); the run prints it next to the frozen 17 / 6.
  2. *Model (a):* one indicator per direction × week from −9 to the last observed lag; pre-window weeks are the
     reference; treated rows keep their full post-window; the lead diagnostic is the bootstrap Wald test of the nine
     leads. Event-time interval edges are found to 0.001 × se (numerical precision only).
  3. *Moderators (19b):* a binary moderator is estimable in a direction when each level has ≥ 2 treated cards among
     that direction's Post rows (for foil, a card counts at a level if it has a printing at that level); a continuous
     one when it takes ≥ 2 distinct values across treated card-stacks. Centring is the w-weighted mean over the treated
     Post printing-weeks after the H cut. Play60 pre-window mean = mean of the weekly Play60 over pre-window weeks.
     A treated card-stack without a pre-price (no non-foil printing observed in the pre-window) has no pre-price
     moderator; its Post rows leave model (b), and the run counts them.
  4. *Tests:* H1 = bootstrap Wald on every Post term and interaction in (b). H2 uses each term's two-sided WCR p;
     Benjamini–Hochberg runs over the estimable terms of (b) and (c2) together. H3 and H6b report the one-sided p at
     Δ/2, Δ and 2Δ (p < .05 ⇔ the 90% upper bound lies below the bound). H4b = TOST: both one-sided p < .05.
  5. *H4 (19c):* each cohort uses the addition stack's week grid (the events are whole weeks apart); the calendar week
     cell is week × segment. A printing enters with ≥ 1 observed pre-window week in the addition stack and ≥ 1
     observed post-window week in the removal stack (item 14); weight 1 / entering printings (item 16). Cohorts are
     pooled by stacking with those weights. 19c names fixed effects and the one coefficient only, so Play60 is not in
     (c) (unlike 19a and 19c2, which name it).
  6. *H6 (19c2):* donors' weeks run from week 0 to the cohort's longest treated listed window, cut at the day before
     the donor's next supply interval and at data end; the lead window is left out for every unit. Cohort-specific and
     months-since-listing estimates (month = ⌊7k / 30.4375⌋) come from the same rows without moderators.
  7. *Placebo (21):* one fit per fake date and direction. Treated = the cards whose primary card-stack enters model (b),
     each passing the 13b checks at the fake date; donors clean at the fake date (13b + 13f). The H6 placebo uses the H6
     cards with a 52-week listed window, cut at the card's next supply interval and data end. A fake date with no
     surviving treated card-stack gives no estimate and is counted. SD uses n − 1. The placebo reads the MTGTop8 early
     span (collection entry 2026-12-13); the confirmatory models don't.

- **Exploratory addition E4 · 2026-12-14 · placebo-referenced reading of H6 and H3.** Plan committed before any code
  for it was written or run. Outcomes seen: 19e, E1–E3, the placebo power check (item 21, every per-date estimate) and
  the confirmatory results (H1–H4, H6; `results/phase_e/confirmatory_2026-12-14.*`). Why: the H6 placebo estimates
  are not centred on zero (mean about +0.082; every fake date from 2022-03 on is positive), so the cards later listed
  were already outgrowing the donors before any listing. Item 21 uses only the SD of the placebo estimates, and the
  confirmatory H6 (+0.100) cannot tell a listing effect from that pre-listing drift. Consecutive placebo estimates
  also share most of their weeks (fake dates 4 weeks apart, windows up to 52 weeks), so their SD likely understates
  the spread. E4 reports, from the item 21 estimates already written and the frozen models:
  1. *Placebo-referenced estimates:* for H6, post_add (H3) and post_rem, the confirmatory estimate minus the mean of
     that direction's placebo estimates, and the share of placebo estimates at or above the real one (one-sided
     placebo p; at or below for a negative estimate).
  2. *Dependence of the placebo estimates:* lag-1 autocorrelation ρ of each direction's placebo series, the effective
     count n_eff = n(1 − ρ)/(1 + ρ), and the MDE recomputed with the SD divided by √(1 − 2ρ/(n − 1)) (first-order
     correction for the downward bias of a sample SD under AR(1)). Descriptive.
  3. *Pre-listing trend:* model (c2) as frozen plus one linear time trend per treated card, estimated on its
     pre-listing weeks and extended through its listed weeks (as E2 did for the positive control), with its WCR test
     and 95% interval on Treat × Listed.
  Exploratory; no confirmatory test, verdict or rule changes on its basis, and it is reported whatever it shows.
- **Clarification to E4 · 2026-12-14 · SD correction in E4 part 2.** Added after the plan commit (f90d3eb) and before
  `analysis/e4.py` ran on the laptop. The planned factor √(1 − 2ρ/(n − 1)) is first order in ρ and understates the
  downward bias of a sample SD when ρ is high. E4 also reports the exact AR(1) factor
  √(1 − 2/(n(n − 1)) · Σₖ (n − k) ρᵏ), next to the planned one; the planned one stays in the table. Exposure: while
  writing the function it was checked on the H6 placebo estimates already printed by item 21 (ρ₁ ≈ 0.83,
  n_eff ≈ 2.4, MDE 0.130 → 0.135 planned, 0.156 exact).
- **Clarifications, no change · 2026-12-14 · how `analysis/robustness.py` reads item 24.** Written before the script
  ran on real data. Outcomes seen: everything through E4. Every variant reruns the frozen models it touches with one
  change; H_dir is recomputed by the 19b rule in each; models (b), (c) and (c2) keep their moderators and Play60
  unless the variant removes them; intervals are 90% WCR (what H3, H4b and H6b read).
  1. *October reference cut:* October-stack pre-window weeks whose first day is after 2025-04-22, for treated cards
     and donors, primary models only; the 13b nine-week drop is applied again after the cut.
  2. *Post-windows not cut at the next list event:* the next-list-event cut is removed from 13b in every model that
     uses it; the card's own next status change still cuts.
  3. *Plain printings:* run twice. `plain_literal` as written (no `promo_types`, no `frame_effects`). `plain_regular`
     does not count Scryfall values that mark every regular printing of a card type or IP — `frame_effects`
     legendary, enchantment, companion and `promo_types` universesbeyond — because read literally the rule removes
     every printing of many legendary and Universes Beyond cards (for example Kinnan, Winota, Urza, Yuriko, The One
     Ring), which restricts by card type rather than by printing. Both are reported.
  4. *Wing et al. (2024) weights:* sub-experiment = stack (H4/H6: cohort); treated card-stacks weight 1, donor
     card-stacks (N^D_s/N^D)/(N^C_s/N^C) with N counted in card-stacks, multiplied by the item 16 weights so each
     card's printings still share one card-stack weight.
  5. *Play60 dropped:* it leaves the control set and the moderator family, as in contingency 23.
  6. *Last-point weekly price:* the last daily point of the week; a week is kept only where the median rule keeps it
     (≥ 3 daily points), so only the statistic changes.
  7. *Launch stack added to H1–H3:* its post-window ends 2025-04-21 (13b's next-list cut placed on the April event
     itself); the cards' own status-change cuts still apply.
  8. *Rambachan & Roth (2023):* from model (a), θ = mean of the post weeks 0…H_dir − 1 minus week −1. Largest
     pre-period step D = max |β_k − β_(k−1)| over k = −9…−1, with the pre-window reference as 0 before week −9.
     Bias bound B = M̄ · D · mean(j + 1) over the post weeks j (relative magnitudes, deviations accumulating from week
     −1); identified set θ ± B; robust interval = WCR 95% interval widened by B. A plug-in bound: the estimation error
     in D is ignored, so it is not the conditional interval of the honestDiD package.
  9. *Placebo-permutation inference:* per segment where at least 39 donors give an estimate. Each donor in turn is
     the only treated card, in every stack or cohort where it is clean (real treated cards removed), in the
     moderator-free model — (b): Lead, Post (k < min(H_dir, H_c)), Play60; (c): Treat × PostRemoval; (c2):
     Treat × Listed, Play60. Each real treated card is estimated alone the same way. Statistic: the mean of the real
     cards' single-card estimates; null: 9,999 random same-size subsets of the segment's donor estimates (without
     replacement); two-sided p = share with |mean| ≥ |real mean|. Seed: estimate.seed_for("rob_permutation").
  10. *Reproduction:* the script also reruns the confirmatory models unchanged (`base`) and checks the estimates
      equal confirmatory_<date>.json; bootstrap p-values differ slightly (different draw labels).
- **Clarifications, no change · 2026-12-14 · item 25, eBay group (`analysis/e25_volume.py`).** Written before the
  script ran on real data; no eBay count or volume estimate for any Game Changer has been computed (E2 used donor
  reprints only). Exploratory throughout.
  1. *Volume model (19d):* the addition card-stacks and donors that enter model (b) (stacks apr25 and feb26, 13b and
     13f as there); rows are calendar Monday weeks, week k = the Monday of e's week + 7k, with the windows' pre, lead
     and post week indices carried over; treated weeks past min(H_add, H_c) left out; Lead and Post × Treat; PPML with
     card × stack and week × stack effects, CR1 by card, wild score bootstrap p (as E2). Cards are matched to eBay
     series by the search phrase, front face for double-faced cards, case ignored. Sensitivity: approximate-count cards
     dropped.
  2. *All-MTG market control:* the same rows with the week × stack effects replaced by the log weekly count of the
     all-MTG search; card × stack effects kept.
  3. *Ban benchmark:* the four 2024-09-23 bans as one stack at 2024-09-23, 13b windows (its next list event is the
     launch, so the post-window ends at the launch's lead window), donors clean at that date (13b + 13f); stacked with
     the addition stacks of (1) and the launch stack (1-week horizon), one Lead/Post pair per event type; reported:
     each Post term and post_ban − post_add with its CR1 se. The banned cards are outside the reveal-date table, so
     their supply intervals are unknown and none is applied (limitation).
- **Clarifications, no change · 2026-12-14 · item 25, event group (`analysis/e25_events.py`).** Written before the
  script ran on real data. Outcomes seen: everything through robustness, the eBay group, and model (a)'s addition lags
  past H_add (in confirmatory_2026-12-14.json, written by confirm.py; not looked at term by term before this entry).
  1. *Launch short window:* the launch stack alone, 13b windows (horizon 1 week), model (b) without moderators.
  2. *Paths beyond H_dir:* additions from model (a) as already run (no new fit). Removals: model (a)'s removal windows
     end at H_rem = 6, so the removal path is refitted with post-windows not cut at the next list event (robustness
     reading 2), lags to week 51 at most.
  3. *Unban-to-list cards:* every `unban_to_gc` event dated on a primary stack's event (2025-04-22, 2026-02-09), as
     one treated group against each stack's clean donors; Lead, Post (k < min(H_add = 17, H_c)), Play60. Their
     pre-window prices are banned-card prices: the estimate is legality and label together (item 11).
  4. *Lutri / Biorhythm:* each card alone as the treated card in the February stack, same model as 3; the difference
     of the two Post estimates with an independence-based CR1 se; one pair, descriptive (item 11).
- **Clarifications, no change · 2026-12-14 · item 25, descriptive group (`analysis/e25_descriptive.py`).** Written
  before the script ran. Outcomes seen: everything through the item 25 event group; no cheapest-printing estimate for
  a Game Changer and no reprint count by product type had been computed.
  1. *Cheapest tournament-legal printing (design series 2):* panel printings are tournament-legal already (13a drops
     memorabilia: WCD, CE/IE, 30A, oversized). Per card-stack, the non-foil panel printing (foil only if none) with
     the lowest median weekly log price over the pre-window, fixed for the stack (as E2). Model (b) without
     moderators (Lead, Post, Play60) and (c2) without moderators (Listed, Play60) on those printings only, next to
     the same models on all panel printings. Estimates only.
  2. *Reprints by product type (reprint-venue confound):* paper printings in the 2026-12-06 bulk table
     (`reveal_printings`), memorabilia excluded, one event per card × set; ever-listed Game Changers vs. the donor
     frame, each restricted to cards first printed before 2023-02-11; windows 2023-02-11..2025-02-10 and
     2025-02-11..2026-12-05; events per 100 card-years by product bucket (Secret Lair/box, Commander precon, Masters,
     boosters, promo, masterpiece, other). Descriptive, no test.
- **Clarifications, no change · 2026-12-14 · item 25, Game Changer × reprint interaction (`analysis/e25_reprint_buckets.py`,
  `analysis/e25_reprint.py`, `scrapers/mtgjson_sets.py`).** Written before any of the three ran on real data; no pack-odds
  table, bucket-mate list or estimate existed. Outcomes seen: everything through the item 25 descriptive group (which
  counted Game Changer reprints by product type; no reprint estimate). Exploratory throughout.
  1. *Treated events:* `primary` supply events (`reveal_events_2026-12-06.csv`) of ever-listed Game Changers revealed on
     or after the launch and by the data end while the card is on the list (timeline.csv: last change on or before the
     reveal is add_launch, add or unban_to_gc). Ever-listed cards reprinted while off the list are neither treated nor
     controls (named in the output).
  2. *Pack odds (design 3; "product × booster type × pack-odds buckets"):* MTGJSON v5 booster data (per-sheet card weights;
     Hughes 2022's odds_i). Files: each treated event's set, its parent set, sets whose parent is either, and sets named
     in a saved booster's `sourceSetCodes`; token and memorabilia sets skipped. Expected copies of card c per booster of
     type b, by finish = Σ_configs (weight / total) × Σ_sheets count × (weight of c / sheet total weight), sheets split
     by `foil`; uuids of one Scryfall printing count once per sheet (max weight); summed over c's printings in the files.
  3. *Bucket:* product (event sets + release date) × c's MTGJSON rarities in those sets × the vector of expected copies over
     every (set file, booster type, finish), equal to 12 significant digits. Equal copies in every booster type means the
     unknown print runs cancel within the bucket (design 3). A card in no booster sheet has no odds: a treated event of
     that kind forms no stack, and such cards are not controls. Copies sold through preconstructed decks or other
     non-booster channels are not in MTGJSON booster data and are not counted (limitation).
  4. *Samples:* controls = donor-frame cards (13e frame file; never listed) with a `primary` event in the same bucket.
     Every card is aligned on its own reveal date (design 3); its own reprint's supply interval is exempt from 13b (as
     19e). Treated card-stacks: 13b and a pre-price; controls: 13b + 13f (as donors). Bucket-mates with no Goldfish
     series are collected with the existing scrapers (goldfish.py and map_scryfall.py, tag `reprint_mates`) and added to
     the MTGTop8 card search for Play60 (`study_cards` reads `reprint_mates_*.txt`; `cards` and `decks` rerun on the same
     run ids, saved pages reused). Existing cards' Play60 can change only if a mate's top-8 deck was missing from the deck
     index (Play60 `n_added`); the Data summary line prints it. Cards already scraped are reused, not refetched.
  5. *Model:* one stack per treated event; a bucket's controls repeat across its stacks (Cengiz et al. 2019). Week k counts
     from each card's own reveal; cells k × segment within stack. Model (b) without moderators: printing × stack and
     k × stack × segment effects, Treat × Lead (k −9..−1), Treat × Post (every post-window week), Play60; CR1 by card, WCR
     p and 95% interval (estimate.Fit; seed labels `e25_reprint*`). Post estimates Game Changer status × reprint, not the
     main effect. Also post − lead, and an event path k −9..12 (weeks no treated card reaches left out; CR1 se).
  6. *Sensitivities, fixed now:* (i) post-windows not cut at the next list event (as robustness reading 2); (ii) controls
     limited to prior paper printing count (distinct earlier sets, memorabilia excluded) within [0.5×, 2×] of the stack's
     treated card (design 3: "also match on prior printing count"). A coarser bucket (product × rarity, odds ignored) was
     considered and not run: it would need about 150 more cards collected for no prereg analysis.
  7. *Inference:* few treated clusters make WCR p-values unreliable (MacKinnon & Webb 2017); estimates are reported as
     descriptive with treated and control counts per stack.
- **Clarifications, no change · 2026-12-14 · item 25, PriceCharting pair (`scrapers/pricecharting.py`,
  `analysis/e25_pricecharting.py`).** Written before either ran; no PriceCharting sale for an in-study card had been
  parsed or summarized (the 2026-12-05 pilot logged tab row counts and date ranges only; source cleared in
  `docs/source-terms.md`, 2026-12-05). Outcomes seen: everything through the item 25 descriptive group. Exploratory.
  1. *Collection:* every ever-listed Game Changer (timeline.csv, `unban_not_gc` excluded) and every drawn donor
     (`donor_draw_all_2026-12-08.csv`). Per card: the PriceCharting search for its front-face name; a product is fetched
     only if it maps to a wanted Scryfall printing — for Game Changers every printing in `scryfall_printings_gc_ever`
     (memorabilia excluded), for donors their outlier printings (13c) only. Map rule: product set slug = slug of the
     Scryfall set name and the product's trailing number = the collector number (letters and symbols ignored); judge
     gifts: set slug contains "judge" and the number agrees; finish from the slug ("foil", "etched"). Unmatched or
     ambiguous products are listed, not guessed. Pilot pages saved 2026-12-05 are reused (that pull date is the data
     end). Sale rows: date, price, venue (eBay / TCGplayer), condition tab; rows after 2026-12-05 dropped. A tab with
     fewer than 30 rows holds PriceCharting's full record (pilot rule); 30 or more = capped.
  2. *Measurement check (Game Changers' regular printings):* printings in the 13a panel matched to a PriceCharting
     product; the ungraded (`used`) tab; calendar Monday weeks from the first full week of the tab's record to the data
     end; week value = median log sale price (≥ 1 sale) vs. the Goldfish weekly price (median of ≥ 3 daily points, item
     12). Reported: printing-weeks; mean and median of log PC − log GF; within-printing correlation; slope of log PC on
     log GF with printing effects (CR1 by card); the same by venue. Descriptive.
  3. *Outlier-printing model (13c):* outlier products of Game Changers and donors, under-cap tabs only; sales
     2024-02-11..2026-12-05. y = log sale price; unit = product × tab; Listed = the card is on the list on the sale date
     (timeline.csv; donors 0); unit effects and month × segment effects (one stack); CR1 by card, WCR p and 95% interval
     (estimate.Fit, seed label `e25_pc_outlier`). Also Game Changers only (identification from list timing). Counts of
     sales per group before and after the launch, descriptive. Few clusters: descriptive.
- **Deviation · 2026-12-15 · item 25, PriceCharting product map (`scrapers/pricecharting.py`).** *Outcomes seen:* yes —
  the first run's results (`results/phase_e/e25_pricecharting_2026-12-15_v1.md`, coverage `pricecharting_2026-12-14_v1.*`,
  kept). *Reason:* the coverage file showed three map failures, found from product URLs, not from prices: (a) a bug
  against the stated rule — PriceCharting writes apostrophes as `%27`, so every card or set with an apostrophe failed to
  match (9 Game Changers found no product at all, incl. Gaea's Cradle, Mishra's Workshop, Serra's Sanctum, Lion's Eye
  Diamond, Yawgmoth's Will); (b) many products carry no collector number (older sets, most judge gifts); (c) Scryfall
  set names with a leading "The". *Change:* (a) URLs are percent-decoded before slugging; (b) a product with no number
  maps to the card's only printing in the matching set (judge gifts: its only judge-gift printing), and is ambiguous if
  there are several; (c) a leading "the-" is ignored on both sides. No other set-name aliases are added (no rule gives
  them); those products stay unmatched and listed. Both runs are reported; v1 is the as-run result.
- **Deviation · 2026-12-15 (2) · item 25, PriceCharting judge-gift map (`scrapers/pricecharting.py`).** *Outcomes seen:*
  yes — v2 results (`e25_pricecharting_2026-12-15.md` as committed in 69159e5, kept as `_v2`). *Reason:* PriceCharting
  numbers judge gifts by the original set's collector number (judge foil Gaea's Cradle = 321), Scryfall by the judge
  set's own (jgp #3), so judge gifts with a number never matched — including the design's motivating example
  (`docs/design.md`). Found from product URLs, not prices. *Change:* a judge-gift product whose number matches no
  printing maps to the card's only judge-gift printing; with several, it stays unmatched. v1, v2 and v3 are all reported.
- **Disclosure, no rule change · 2026-12-15 · two donors joined the list after the data end.** Tainted Pact and Gemstone
  Caverns, drawn as donors (batch 1) on 2026-12-07, were added to the Game Changers list on 2026-12-14. The frame rule (13e,
  "never on the list") was applied on the frame date and was met. 13b cuts a donor's window at its own next status change's
  lead window, so the primary stacks are unaffected. 19c2 (H6) cuts a donor's weeks only at its next supply interval and the
  data end, so in H6 both donors stay controls through their own lead window (from 2026-10-12; at most the last 8 weeks of
  data). Run as frozen. Any anticipation in their prices would bias the listed-period estimate toward a smaller effect if
  they rose. Found on 2026-12-15, after all phase E results had been seen; checked in E5 part 3.
- **Exploratory addition E5 · 2026-12-15 · removal path and H6 donor checks.** Plan committed before any code for it was
  written or run. Outcomes seen: every phase E result (19e, E1–E4, 21, H1–H4, H6, 24, 25). Why: (i) the removal path
  without the next-list cut (item 25) sits at −19 to −29% from week 10, the largest negative number in the study, but
  fake removal dates on the same cards average −0.161 at the 6-week horizon (item 21), no placebo exists for the long
  window, and the removal leads fall by 0.172 between weeks −8 and −7, before the announcement; (ii) two donors joined
  the list on 2026-12-14 (disclosure above). All fits: WLS, effects, weights and CR1 as frozen; no moderators.
  1. *Leave one removal card out.* (a) Model (b) without moderators on the primary stacks: Post_rem (k < min(6, H_c)) and
     Lead_rem with all removal cards, then without each in turn. (b) Model (a), same samples: the lead step
     β(−7) − β(−8). (c) Per removal card, the number of entering printings observed in week −8, in week −7, and in both.
     Estimates with CR1 se; no tests.
  2. *Long removal window against placebos.* Late = weeks 8–51. Model: Lead, Early (weeks 0–7), Late, Play60; treated =
     the October removal cards that enter model (b); donors clean in the stack; post-windows not cut at the next list
     event (24). Reported: Late and Late − Lead with WCR p and 95% interval.
     (a) *Fake dates:* the same model and cards at fake dates every 4 weeks from 2023-01-03 to the last date whose 52-week
     window ends before 2024-12-10 (item 21's rule at this horizon), with item 21's data (MTGTop8 early span). Reported:
     every estimate, the number of treated cards with a week in the late window, mean, SD, and the share of placebo
     estimates at or below the real one. The fake windows overlap heavily, so the share is descriptive.
     (b) *Donor permutation:* each nonRL donor clean in the October stack, with a week in the late window, alone as the
     treated card (real treated cards removed); each real removal card alone the same way. Statistic: mean of the real
     cards' single-card estimates; null: 9,999 random same-size donor subsets without replacement; two-sided p = share
     with |mean| ≥ |real mean|; seed estimate.seed_for("e5_permutation"). Done for Late and for Late − Lead.
  3. *H6 and the two newly listed donors.* Model (c2) with its moderators, (a) as frozen (must reproduce the confirmatory
     estimate), (b) Tainted Pact's and Gemstone Caverns' weeks cut at the day before their own lead window (ending
     2026-10-11), (c) both donors dropped. Treat × Listed with WCR p, 90% interval and p(< Δ).
  Exploratory; no confirmatory test, verdict or rule changes on its basis, and it is reported whatever it shows.
- **Note on E5's reproduction check · 2026-12-15.** E5 (run 2026-12-15) prints that its frozen H6 does not reproduce the
  confirmatory estimate: difference 9.4e-7 log points, same rows (174,180) and clusters (168), against a 1e-8 tolerance.
  Cause, checked in `data/derived/mtgtop8/` (counts only): the item 25 reprint step added bucket-mates to the MTGTop8 card
  search on 2026-12-15, after the confirmatory run. Two of their top-8 decks (Cityscape Leveler, Pioneer, 2026-12-05;
  Lightning Bolt, Pauper, 2026-11-16) are missing from the deck index and so join the Play60 denominator (196,057 decks).
  The reprint clarification (point 4, 2026-12-14) named this as the one way existing cards' Play60 could change. No
  confirmatory result is rerun or restated.
- **Collection fix, no rule change · 2026-12-15 · truncated MTGTop8 searches for Lightning Bolt.** *Outcomes seen:* yes, the
  reprint result (`e25_reprint_2026-12-15`, now kept as `_v1`). *Found from* the coverage file's mismatch list (counts, not
  prices): a network error ended the Legacy search after 325 of 5,302 decks and the Pauper search after 13,575 of 15,183.
  Pages are read newest first, so the missing play is the older part. *Reach:* Lightning Bolt is a reprint bucket-mate and a
  control candidate for the two November 2025 stacks of item 25's reprint analysis; it is in no other analysis. *Fix:*
  `python scrapers/mtgtop8.py cards` fetches only the missing pages; `analysis/e25_reprint.py` is then rerun unchanged. Both
  results are reported. Any new top-8 deck can enter the Play60 denominator as in the note above.
- **Exploratory addition E6 · 2026-12-15 · precon reprints over time; placebo estimates by date.** Plan committed before any
  code for it was written or run. Outcomes seen: every result to date, including item 25's reprint counts (ever-listed cards in
  Commander precons: 9 in the two years before the launch, 2 after; donor frame 2,487 and 1,831) and every fake-date estimate
  of item 21. Why: (i) the 9 → 2 fall has no test and no history behind it; (ii) the fake-date comparison uses cards that were
  later listed, so growth that helped get a card listed sits in its placebo estimates. Committed metadata and estimates only;
  no prices.
  1. *History.* Item 25's definitions (card × set events, memorabilia excluded, `set_type` = commander), in consecutive windows
     as long as the post-launch one (663 days), back from the launch while the window starts on or after 2015-01-01. In each
     window, cards first printed before it starts. Reported: events and rates per 100 card-years for ever-listed cards and for
     the donor frame, and the ratio of the two rates.
  2. *Test.* Item 25's two windows. (a) Exact binomial: given the ever-listed cards' 11 events, the chance of 2 or fewer after
     the launch if each falls after with the donor frame's share (two-sided: sum of outcomes no likelier). (b) The same
     question by card, because a card can be reprinted more than once: draw as many donor-frame cards with at least one precon
     event in either window as there are such ever-listed cards, 9,999 times; p = share of draws whose after-share is at or below
     the real one. Seed estimate.seed_for("e6_precon").
  3. *What the post-launch events are:* card, set, release date, and whether the card was on the list at release.
  4. *Fake-date estimates by date* (item 21: additions and H6): mean by calendar year of the fake date, and the OLS slope per
     year. Description only: the windows overlap, so no test.
  Exploratory; reported whatever it shows; no verdict changes.
- **Exploratory addition E7 · 2026-12-15 · listed cards against donors that had been growing as fast.** Plan committed before
  any code for it was written or run. Outcomes seen: every result to date, E6 included; no price growth of any group of cards
  before its event has been computed. Why: at fake dates the later-listed cards outgrow donors, and by more in 2024 than in
  2023 (E6). Subtracting that assumes the growth would have gone on; ignoring it assumes it would have stopped. Donors with the
  same earlier growth show what such cards do without a listing.
  1. *Growth G* of a card-stack: the within-printing OLS slope of log weekly price on week over the baseline (weeks before −9),
     times 52. Card-stacks with fewer than 26 distinct baseline weeks are left out of every E7 fit, treated and donors alike.
  2. *Samples:* (i) additions, primary stacks, post = k < min(17, H_c), with Lead; (ii) H6 as 19c2. No moderators. Play60,
     fixed effects, weights, CR1 and bootstrap as frozen.
  3. *Fits on each sample:* (a) the model as it stands; (b) adding G × Post for treated and donors alike, one coefficient per
     stack (and G × Lead in sample i), so the listing estimate is the gap to donors with the same G; (c) the model of (a) with
     donors matched instead: for each treated card-stack, the 5 donors of its stack and segment nearest in G, each donor's
     weight multiplied by its number of matches divided by 5, unmatched donors left out. Reported: estimate, WCR p, 95% and 90%
     intervals, p(< Δ) and p(< Δ/2); mean G of treated and donors, by stack; the G coefficients with CR1 se.
  4. *Check:* (a) and (b) at item 21's fake dates, with its data and windows (sample i: 22 dates; H6: 26). If G does its job,
     the placebo mean moves toward zero in (b). Reported: means, SDs and means by year; no test.
  How it will be read, fixed now: (b) and (c) are the listing estimate net of earlier growth. If they stay near (a), the growth
  of listed cards is not what donors with the same past go on to do. If they fall toward zero, it is. Neither replaces a
  confirmatory result, and the 19e flag applies. Reported whatever it shows.
- **Exploratory addition E8 · 2026-12-15 · an interval for real minus fake-date estimates.** Plan committed before any code for
  it was written or run. Outcomes seen: every result to date, and a rough version of this interval for H6 (about −9% to +14%),
  worked out in conversation by rule (b) below; that is why (a), the wider rule, is the one reported in the paper's tables. Why:
  the paper turns on real − mean(fake dates) (E4), which was published as a point estimate with no interval.
  1. *Inputs:* committed estimates only (`confirmatory_2026-12-14`, `placebo_power_2026-12-14`, `e4_2026-12-14`); no prices.
     Three windows: additions, removals, H6. d = real − mean of the fake-date estimates, in log points, as in E4.
  2. *Standard error of d* = sqrt(se_real² + se_mean²), se_real = the CR1 se of the real estimate.
     (a) *Reported:* se_mean = the mean of the fake dates' own CR1 se, as if all fake dates were one draw of the same cards
     (perfect correlation). This is the largest se the mean can have given those se's.
     (b) *Comparison:* se_mean = SD of the fake-date estimates × the exact AR(1) correction (E4) / sqrt(max(n_eff, 1)).
  3. *Interval:* d ± t × se at 95% and 90%, t with (fewest treated cards at any fake date − 1) degrees of freedom. Also the
     one-sided p for d < +Δ (additions, H6), from the same t.
  4. *Limits, stated with it:* real and fake estimates are treated as independent. They share cards: a card whose drift lasts
     makes the true interval narrower, one whose drift reverses makes it wider. It is not a bootstrap interval.
  Exploratory; no verdict changes; reported whatever it shows.
- **Note on E8 · 2026-12-15, after it ran.** The plan calls (a) the wider rule. That holds for additions and H6, not for
  removals, where the fake dates differ from each other by more than their own se's allow for: (a) −22.7% to +39.6%, (b) −39.9%
  to +79.5%. The paper's table gives (a) for all three, as planned, and its note gives (b) for removals.
- **Reporting, no rule change · 2026-12-15 · registered lines missing from the paper draft.** A check of the draft against items
  19c2, 24 and 25 found committed results it did not report: H4b at Δ/2, H6 by cohort and by month, permutation results other
  than H6, the Lutri / Biorhythm pair, the addition path past week 17, reprints by product type other than precons, the all-MTG
  volume control and launch volume. All are now in the paper. Nothing was rerun.
- **Exploratory addition E9 · 2026-12-15 · the first year on the list against the 52-week fake windows.** Plan committed before
  any code for it was committed. Outcomes seen: every result to date, and this number itself, worked out in conversation from the
  committed monthly estimates (+9.7% weighted, +9.9% unweighted). Why: the fake windows of H6 last 52 weeks (item 21), a card's
  real time on the list up to 95, and the paper named that mismatch without measuring it.
  1. *Input:* the months-since-listing estimates of `confirmatory_2026-12-14` (19c2; no moderators) and the H6 fake-date mean of
     `placebo_power_2026-12-14`. No prices.
  2. *Statistic:* the mean of months 0–11 in log points, each month weighted by its number of listed cards; beside it the
     unweighted mean, the same weighted mean over all 22 months, and the difference from the fake-date mean.
  3. *Limits, stated with it:* an average of estimates, not a refit. The covariances between months were not saved, so it has no
     interval. A refit of 19c2 cut at 52 weeks would need prices.
  Exploratory; no verdict changes; reported whatever it shows.
- **Reporting, no rule change · 2026-12-15 · second check of the paper draft against the registration.** The entry above called the
  draft complete; it was not. Still missing, and now in the paper: the 11 H2 estimates with intervals (item 22), that H2 was an
  expectation and went unsupported (item 4), H6b failing in `every_printing` and `plain_literal` (item 24; it was only in Table A1),
  the tests at 2Δ (items 20, 24), the removal bounds after Rambachan and Roth (item 24), E3, the E1 and E2 control follow-ups
  (including the +64.2% eBay sales response to reprints), PriceCharting v1 and v2, dropped card-stacks by name (13b, 23), and
  printings without a Goldfish series per card (item 14). Also corrected: the AI statement (E6, E8 and E9 ran in Claude's
  workspace, not on the author's computer), and the December 14 prediction (eight cards can test it; two of the ten were unbanned).
  Nothing was rerun. H2 estimates are shown rescaled (per price doubling, per point of 60-card play); p-values are as run.
- **Wording corrections, no rule change · 2026-12-17 · what the paper's estimates mean.** Outcomes seen: every result to date.
  Nothing was rerun and no number changed. (i) The draft called the main result a "lead" that was the same before and after the
  list. Each estimate is a gain measured from the card's own baseline, real and fake dates alike; a constant lead would give zero.
  The paper now says "gain", and item 2.6 of the paper explains how to read one. (ii) Section 3.3 said the full estimates hold if the
  cards' earlier growth "would have stopped on its own" (the same slip is in E7's "Why" above). They hold if the cards would have
  fallen back to their baseline average. A card that stopped growing and held its price would still stand above that average, as
  section 3.4 already said. (iii) Moved into section 3.3 from committed results: the nine weeks before the launch (+3.7%) and before
  the later additions (+0.6%), and the count of fake dates at or above the real estimates (10 of 26; 14 of 22). The December 14
  prediction is restated in the same terms; its content is the same.
- **Order of work, reporting corrected · 2026-12-17.** The author asked for the order to be checked against the commit history.
  Nothing was rerun. (i) *The central comparison (E4 part 1).* Item 21 registered the fake dates for the minimum detectable effect
  only. Their results were committed 2026-12-14 16:02, the confirmatory results 16:23, the E4 plan 16:48. The plan quotes both H6
  numbers (+0.082 and +0.100), so its answer was one subtraction away when it was written. The paper's section 2.9 listed two analyses
  whose answer was partly known at planning (E8, E9); E4 belonged there and was missing. (ii) *The introduction* told the
  comparison as part of the plan, and the rewrite of 2026-12-17 (80d4589) made that worse. The abstract, introduction, sections 2.8, 2.9,
  3.3 and 4.1 and the conclusion now give the registered answers first and the comparison second, labelled. (iii) *E6, E8 and E9:*
  each plan was committed before its script, by one to two minutes, in the same working step. The plans did not wait on
  anyone's review. (iv) *The December 14 prediction* was first written in the paper on 2026-12-15, after the list change was known, and
  has been reworded since. It is not registered. No price after 2026-12-05 has been used.
- **Exposure, no analysis · 2026-12-17 · "growth stopped" reading.** In conversation Claude worked out, before any plan, a rough value
  for the gain the listed cards would show if they had only held what they had gained in the baseline: about +8.6%, from E7's
  committed mean growth figures, against E7's +12.1% for whole time on the list. It is not in the paper. Any later analysis
  of this must say that its answer was seen first.
- **Reporting standard adopted, no rule change · 2026-12-17.** The paper now carries the two tables recommended by Willroth and Atherton
  (2024, AMPPS): departures from the plan, and steps not in it, each with its timing, what was known, and its meaning for the reader
  (Appendix D). By the same guidance the filed registration is not edited now that results are known; a test of the December 14
  prediction would need a registration of its own. Newly stated in the paper: the knowledge-log line (D1), the February window
  (42 weeks expected, 35 used), the two readings of "plain printings", and the simplified Rambachan and Roth bounds.
- **Paper rewritten, no rule or number changed · 2026-12-24 · structure and claims.** Outcomes seen: every result to date. Nothing
  was rerun. The author found the previous draft's argument incoherent, and a review agreed: it described estimates (window mean minus
  baseline-year mean, relative to donors) with words that claim timing ("gained while listed", "came second"), it gave three
  incompatible causal accounts (selection on strength, selection on price history, the list as "a reading of the market"), and its
  title and discussion rested on the post hoc fake-date comparison (E4). New structure, set by the author: the question (does being on
  the list affect a card's price), what was tested, the registered results, where these tests could have missed an effect, and what it
  would take to find out. Changes: (i) title now "Commander's Game Changers List and Card Prices: A preregistered test"; the PDF is
  renamed to match. (ii) The fake-date comparison moves to Appendix B.1 and is used only in section 4.4, as a limit of the registered
  tests; E7 moves to Appendix B.2. (iii) The coincidence argument, "a reading of the market", the closing challenge and the
  December 14 prediction are cut; section 5 names a registered test of the December 14 additions as the next step. (iv) Newly
  stated from committed results: the H6 90% interval (+1.7% to +20.3%), the robustness run's H6 p (0.0504), the minimum detectable
  effects with the fake dates' overlap allowed for (E4: +20.7% additions, +16.9% whole time on the list, +76.0% removals), the
  looser Rambachan-Roth bound beside "all 15 variations", and the count of H6 variations that differ from zero. (v) New sentence,
  the author's statement of 2026-12-24: the study had no funding and no data were bought. (vi) The expectation lines after H2 and H3
  are dropped; the registration states the hypotheses. `paper/check_numbers.py` updated to the new text: 6 tables, 133 prose
  numbers, 0 problems.
- **Paper claims restated against Δ, no rule changed · 2026-12-24 (later) · after an adversarial review.** Outcomes seen: every
  result to date. Nothing was rerun. The review found that "None of the registered tests showed that the list moves prices" held
  only for the registered hypothesis tests in the primary specification: the registered placebo-permutation check (item 24)
  rejects zero for H6 (p = 0.021 in each segment) and five registered variations do. Changes: (i) results are read in the four
  ways of Lakens, Scheel & Isager (2018) against the registered Δ; the null claim is now "smaller than Δ", with H6 read as a
  difference smaller than Δ, not as no difference; (ii) Δ's provenance (76 printings skipped, newer cards, one day) stated, as
  item 20 required; (iii) 2Δ reported, as items 20 and 24 required; (iv) Table A1 gains the removal estimate; the regular-frames
  run is no longer called registered; (v) section 4.4 applies the latest-fake-date case to removals (−8.9%, arithmetic on
  committed estimates) and says its cases are not exhaustive; (vi) new sections 4.8 (the three estimates read together, not
  checked at fake dates; no analysis added) and 4.9 (effects through reprints lie outside every window); (vii) the author's
  registered expectation is restated; (viii) the eBay reprint count is qualified, the Mota comparison completed, "two years"
  corrected to 22 months. `paper/check_numbers.py`: 6 tables, 139 prose numbers, 0 problems.
- **Paper rebuilt as an argument from a skeleton, no rule changed · 2026-12-24 (latest).** Outcomes seen: every result. Nothing
  was rerun. `paper/SKELETON.md` gives each section's claim and the committed result behind it; the paper is written from it.
  New order: validation (3.1, now tying the unban result to it, scoped) → registered tests read against Δ (3.2, Table 2) → H2
  bounded (3.3) → firmness (3.4) → section 4, rival explanations of the H6 gap (Table 3: fixed differences, market, 60-card
  play, price level, reprint timing, the cards' own trend), with the real-minus-fake comparison brought in from B.1, the per-card
  trend marked as not run at fake dates beside B.2's failed check, removals and the three estimates read together (4.4), and the
  slices read as one non-independent set (4.5) → limits (5), including the registered joint reading of eBay volume and price
  (5.2) and the registered reading of H4 (5.3) → what it would take (6). Abstract cut to 250 words. Six checker entries added for
  numbers newly repeated in prose. `paper/check_numbers.py`: 6 tables, 144 prose numbers, 0 problems.
- **Sanity-check fixes to the rebuilt paper · 2026-12-24.** Wording only; no number changed. Table 3's reprint row now cites the
  every-printing variation (+17.9%), not the identical-odds result, which concerns a different question; 4.5's chance sentence
  removed (the paper has more p < .05 results than chance would give); "does not threaten" → "does not overturn"; "came back"
  → "stood within" (no timing words); Table 3 no longer says the trend explains "all" of the gap; 4.1's price-level claim
  scoped to "not detected"; 4.5 no longer calls registered estimates exploratory. Checker: 145 prose numbers, 0 problems, with
  a guard that the months and cohorts cited in 4.5 stay positive.
- **Paper rebuilt from graded claims, no rule changed · 2026-12-24 (final).** Outcomes seen: every result. Nothing was rerun.
  A cold review found that the paper treated the H6 gap as found ("the registered tests found one difference") although H6a
  was not rejected by the registered bootstrap (item 22), and that section 4 was built to explain that gap. `paper/SKELETON.md`
  now writes out each of 31 claims in the paper's words, graded by what carries it (registered test; registered verdict with
  an unsettled meaning; design fact; exploratory; unanswered). Changes: (i) "different from zero" means the registered
  bootstrap only; the permutation check and the variations are reported as robustness. H6 is a null result under the
  registered rule. (ii) The four readings (Lakens et al. 2018) and Table 2 are dropped: the two registered tests are stated
  directly. (iii) New section 3.3: nothing shows that these prices would register an effect near Δ, so the bounds hold only if
  they would. (iv) Cut: former section 4 (rival explanations, Table 3, trend scenarios, per-card trend, long removal window,
  slices), sections 5.3–5.6 and 6.1, Appendix B.2 and B.3, Figure 2, and the December 14 changes as a subject (they appear only
  where they shape the sample). Their results stay in `results/phase_e/`. (v) Corrected: whole time on the list is estimated
  in 10 registered variations, of which 5 reject zero (a review draft had said 12); the PriceCharting matching correction
  changed the sales comparison (first version 13.2% and slope 0.60, now 14.1% and 0.50), which the paper now states, where it
  had said the correction affected only the outlier printings. (vi) AI statement: only the Table B1 intervals ran in Claude's
  workspace among the analyses still in the paper. Body about 3,600 words (was about 10,400). `paper/check_numbers.py`
  rewritten for the new text, with a phrase guard: 5 tables, 68 prose numbers, 0 problems.
- **Clarity pass on the paper, no rule changed · 2026-12-24 (after the graded rebuild).** Outcomes seen: every result.
  Nothing was rerun and no estimate was added. (i) "Register" kept for preregistration only; for prices the text says
  show or follow, and `check_numbers.py` bans the old phrasings. (ii) The section on what these prices can show is merged
  into 3.1, so the paper settles the instrument before the tests (3.3–3.6 become 3.3–3.5). (iii) Table 1's "Supported" →
  "Below +Δ" / "Within ±Δ". (iv) Section 2 gives the reason for each design choice; the reason sales records were not
  used moves from section 4 into 2.3. (v) Section 2.7 states the likely direction of the bias in Δ: the out-of-study
  sample is probably cheaper than the listed cards and percentage spreads are usually wider on cheaper cards, so Δ may
  overstate their trading cost. Not measured; the Δ/2 tests were already reported. Section 4 adds that spreads on the
  listed cards would settle it. (vi) The failed-control flag is no longer repeated in every section, and Table 1's prose
  no longer restates the table. Body about 3,800 words, as before. `paper/check_numbers.py`: 5 tables, 65 prose numbers,
  0 problems (three entries dropped with the prose that restated Table 1, which the checker still checks).
- **Second clarity pass on the paper, no rule changed · 2026-12-24 (after a read of 9dd4e1b).** Outcomes seen: every
  result. Nothing was rerun and no estimate was added. A read found Table 1 the weakest part: its Result column showed
  the bounds at Δ as passes, while section 3.1 says no check shows these prices would follow an effect near Δ and
  section 2.7 says Δ probably favors passing. (i) Table 1 now gives each bound at Δ and at Δ/2 (both registered, PREREG
  20 and 23): all three hold at Δ and none at Δ/2. Its caption says once what a bound is worth under the failed control.
  The abstract and conclusion say that none was shown smaller than Δ/2. (ii) Former section 3.5 (the registered
  expectations) is folded into 3.2, removing a second statement of the H2 result. (iii) Section 2.9 points to Appendix D
  and names only the correction made after its own results; the two donors listed on December 14 move to section 2.4.
  (iv) Section 4 is now Table 2: what would answer the question, what it would settle, and why it was not available,
  each reason a fact already in the paper or the plan. (v) The conclusion answers the question of section 1 instead of
  repeating the abstract. Abstract 220 words; body about 3,400 words (tables excluded). `paper/check_numbers.py` builds
  the Δ/2 columns from `confirmatory_2026-12-14.json` and asserts that no bound holds at Δ/2: 5 tables, 62 prose
  numbers, 0 problems. `paper/SKELETON.md` updated first (C12b; C28–C31 with reasons; conclusion composition).
- **Prereg conformance pass on the paper, no rule changed · 2026-12-24 (after a check of b9d462a against PREREG.md).**
  Outcomes seen: every result. Nothing was rerun and no estimate was added; every new number is read from a committed
  file in `results/phase_e/`. The check found that the graded rebuild (2026-12-24, final) had cut analyses the plan says
  the paper reports: the volume model, "reported as exploratory" (PREREG 4, former H5), and the item 25 analyses,
  "labelled as such in the paper" (PREREG 25); Table D2's caption said the plan named only two. Changes: (i) new Appendix
  E, Table E1, built by `check_numbers.py`, gives every plan-named exploratory analysis once, with the section where it
  bears on a result. (ii) In place where they bear on a claim: eBay sales after donor reprints, +64.2% (pc_e2, section
  3.1); the Lutri/Biorhythm pair (PREREG 11, 3.1); sales read beside prices for additions, as PREREG 25 says (3.3); the
  removal path past the next update (PREREG 25), with E5's two post hoc checks given both ways (3.3; Table D2 gains a
  row). (iii) H4b's registered reading (PREREG 4) stated, with the Δ/2 result. (iv) The 14%–21% range scoped to additions
  and whole time on the list, with removals at about 41%, in the abstract, 3.2 and the conclusion. (v) Precision moves
  before the registered tests (3.2), as PREREG 21 says. (vi) Section 2.3 names eBay's research tool as the source of the
  exploratory sales counts. Abstract 224 words; body about 3,400 words (tables excluded). `paper/check_numbers.py`: 6
  tables, 71 prose numbers, 0 problems, with asserts on the removal path's card count and the fake-date mean.
  `paper/SKELETON.md` updated first.
  Follow-up the same evening: Table E1's reprint row restores the disclosure that the run is `_v1`, with Lightning Bolt's
  MTGTop8 searches truncated (DEVIATIONS 2026-12-15); the abstract labels the fake-date comparison exploratory.
- **Paper: unreported exploratory steps restored to Appendix D, no rule changed · 2026-12-24 (after the conformance pass).**
  Outcomes seen: every result. Nothing was rerun. A cold sanity check of 4938de6 found five exploratory analyses whose
  entries above promise "reported whatever it shows" in neither the text nor Table D2, although section 2.9 says Appendix D
  lists every step outside the plan: E3, E4 part 3, E6, E7 and E9. They were cut with former section 4 in the graded rebuild
  (above), and D2 was then trimmed to what remained in the text. (i) New Table D3, built by `check_numbers.py` from the
  committed results, gives each step's result, with one paragraph saying why they are not discussed; E7's row states that
  its own fake-date check failed (the growth term moved the H6 placebo mean only from +9.2% to +8.2%). (ii) The abstract's
  removal detection range is now 41% to 76%, matching section 3.2. (iii) AI statement: E6 and E9, now reported, ran in
  Claude's workspace (DEVIATIONS 2026-12-15 correction), beside the Table B1 intervals. `paper/SKELETON.md` updated first.
  Checker: 7 tables, 71 prose numbers, 0 problems.
  Follow-up the same evening, after a second sanity check that swept every exploratory entry: three more promised results
  were missing and are added to Table D3 (now eight rows): E1's split of the positive control by dating (fallback-dated
  and The List / MB2 printings against the rest; difference p = 0.59), the reprint control's weekly path (E1 part 2 and
  E2 part 1a; no week differs from zero), and E5 part 1 (removals leaving out one card at a time, −7.3% to −15.7%). The
  paragraph before the table now says some served the H6 discussion and the others add detail to checks the text reports
  more briefly. New Table A3 gives every month-since-listing estimate for H6 with its interval, as PREREG 19c2 and 22 require
  (the text had given three months without intervals). Checker: 8 tables, 71 prose numbers, 0 problems.
- **Exploratory addition E10 · 2026-12-26 · the pipeline run on the September 2024 Commander bans.** Plan committed before any
  code for it was committed and before any price of the four cards was collected. Outcomes seen: every result to date, including
  the failed positive control (19e). The direction of the ban's effect is public knowledge: the author and Claude both know these
  prices fell after the ban. That is the reason for using it. A check on the pipeline needs an event whose effect is not in doubt,
  and 19e's premise (that a reprint lowers the price of existing printings within six weeks) was never shown. The question E10
  answers is whether the pipeline registers a large demand shock that everyone saw, not what the ban did. Why now: the author
  asked after publication whether the study failed because of its design. A failed 19e cannot tell a blind instrument from a bad
  control; E10 can.
  1. *Event:* Commander Rules Committee announcement of 2024-09-23 (effective the same day), banning Mana Crypt, Jeweled Lotus,
     Dockside Extortionist and Nadu, Winged Wisdom. r = 2024-09-23. Source: Wizards of the Coast's reproduction of the
     announcement, magic.wizards.com/en/news/announcements/commander-banned-and-restricted-announcement-september-23-2024.
  2. *Data:* Goldfish series of the four cards, collected with the existing scraper (`scrapers/goldfish.py --cards
     prereg/coverage/ban_benchmark_2026-12-26.txt --tag ban_benchmark`), mapped with `scrapers/map_scryfall.py --tag
     ban_benchmark` and the saved Scryfall bulk; their supply events from `scrapers/reveal_dates.py` on the same bulk with a
     four-card frame (`prereg/coverage/ban_benchmark_frame_2026-12-26.csv`), outputs tagged `ban_benchmark_2026-12-26` (the
     bulk's SHA-256 is checked against `data/manifests/scryfall_2026-12-06.sha256` by hand, so the script runs with
     `--skip-hash`); Play60 from the MTGTop8 card search with the four names appended (`study_cards` reads
     `ban_benchmark_*.txt`; `cards` and `decks` rerun on the same run ids, saved pages reused). Donors as in 19e. No Game
     Changer price is read.
  3. *Sample and model:* 19e exactly, with the four banned cards as the treated cards of one stack at r and no supply exemption
     (a ban is not a supply event). Windows of 13b (lead −9…−1, pre-window up to 52 weeks cut to the Play60 span, post 0…5),
     post-window cut at the day before the next list event's lead window. Treated card-stacks pass 13b and 13f as 19e's did;
     controls are the drawn donors clean in that stack. Model (b) without moderators, b_ban on Post × Treat, Lead diagnostic,
     Play60; CR1 by card, WCR bootstrap (Webb, 9,999), test-inversion 95% interval (seed label `e10_bans`).
  4. *Rule, fixed now, as 19e's:* the pipeline registers the ban if the upper 95% bound of b_ban is below 0.
  5. *Sensitivities, fixed now:* (i) every post week available to the cut instead of six; (ii) leaving out each entering
     treated card in turn; (iii) if 13b drops a treated card for a supply event, the same model with that card kept and its
     supply intervals exempted as in 19e, labelled as such. Cards dropped and why are reported.
  6. *Reading, fixed now:* if the rule passes, the pipeline can register a demand shock of the ban's size, and 19e's failure
     belongs to the reprint control or to what reprints do, not to the pipeline; this does not show it registers effects near Δ,
     and E10 is the only check on that point, so its size is reported against Δ and against the registered bounds. If it fails,
     the pipeline does not register an effect everyone saw, and the registered results say nothing about whether the list moved
     prices. Either way the 19e verdict and the flag on every registered result stand; E10 replaces nothing.
  Exploratory, post hoc; reported whatever it shows.
