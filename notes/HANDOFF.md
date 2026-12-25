# Handoff — state of the study (2026-12-24)

Read this first, then `CLAUDE.md` (the rules). The repo is canonical; the claude.ai project doc is an older snapshot.


## 2026-12-24 (closed): merged, submitted, repository cleaned
- `ws/paper-v2` merged to `main` as PR #25 (3c41ab9). Submitted to SocArXiv the same evening as preprint th5jr_v1
  (https://osf.io/preprints/socarxiv/th5jr_v1), pending moderation; the submitted PDF is the one in `paper/` at 3c41ab9.
- Cleanup (`ws/cleanup`): working notes moved to `notes/`; README opens with the answer and links; `llms.txt` added (gist with
  every registered number, for language models); README and `CITATION.cff` point to the preprint; `CLAUDE.md` stays at the top
  because PREREG.md cites it; merged branches
  `ws/paper`, `ws/paper-v2`, `ws/phase-e` can be deleted in the browser (every commit is in `main`; the cloud proxy refused). `paper/` untouched, so the PDF still matches the
  submission. README section 4A rerun on a fresh copy: checker 0 problems, tests pass, figures byte-identical.
- Still to do, the author's: once moderation accepts, add the preprint DOI to https://osf.io/2mucp (Resources, Papers) and to
  README and `CITATION.cff`. Optional: tag a release and archive it on Zenodo.

## 2026-12-24 (unreported steps restored), branch `ws/paper-v2`
- Table D3 (checker-built) reports E3, E4 part 3, E6, E7 and E9, which their DEVIATIONS entries promised to report and the
  graded rebuild had dropped; one paragraph says why they are not discussed. Abstract: removals 41% to 76%. AI statement
  names E6 and E9. DEVIATIONS 2026-12-24 (unreported exploratory steps). Checker: 7 tables, 71 prose numbers, 0 problems.
  PDF rebuilt.
- Second sweep, same evening: Table D3 now eight rows (E1 split, reprint weekly path, E5 leave-one-out added);
  new Table A3, every monthly H6 estimate with its interval (PREREG 19c2, 22). Checker: 8 tables, 0 problems. PDF rebuilt.
- Next, the author's: merge.

## 2026-12-24 (prereg conformance pass), branch `ws/paper-v2`
- Checked against PREREG.md: the graded rebuild had dropped the exploratory analyses the plan says the paper reports (former
  H5, item 25). They are back, legibly: in place where they bear on a claim (eBay sales after donor reprints and Lutri/Biorhythm
  in 3.1; sales beside prices and the removal path past week 5 in 3.3), and once each in Appendix E (Table E1, built by the
  checker). H4b's registered reading stated; 14%–21% scoped (removals about 41%); precision now 3.2, before the tests (PREREG 21).
  DEVIATIONS 2026-12-24 (prereg conformance pass). Checker: 6 tables, 71 prose numbers, 0 problems. PDF rebuilt.
- Next, the author's: read it and merge.

## 2026-12-24 (second clarity pass), branch `ws/paper-v2`
- Table 1 gives each bound at Δ and at Δ/2: all three hold at Δ, none at Δ/2. Former 3.5 folded into 3.2; 2.9 cut to a
  pointer (two later-listed donors moved to 2.4); section 4 is Table 2 (what would help, what it settles, why it was
  not available); the conclusion answers the question instead of repeating the abstract. DEVIATIONS 2026-12-24 (second
  clarity pass). Checker: 62 prose numbers, 0 problems, with an assert that no bound holds at Δ/2.
- **PDF build** (headless Chrome, reproduces the earlier layout): from `paper/`, `pandoc paper.md -f
  markdown-yaml_metadata_block-smart-implicit_figures -t html5 -s --columns=100000 --metadata pagetitle="..." --css
  paper.css --embed-resources -o _b.html`, then `google-chrome --headless --no-pdf-header-footer --print-to-pdf=<pdf>
  _b.html`. Without `--columns=100000` pandoc fixes narrow column widths on wide tables.
- Next, the author's: read it and merge.

## 2026-12-24 (clarity pass): one version, branch `ws/paper-v2`
- Results now open with whether the prices can show an effect (control, unban, PriceCharting), then the tests. "Register"
  means preregister only, and the checker enforces it. Section 2 gives each design choice's reason. Section 2.7 states that
  Δ, from cheaper out-of-study cards, probably overstates the listed cards' trading cost. Table 1 says "Below +Δ" and
  "Within ±Δ". DEVIATIONS 2026-12-24 (clarity pass). PDF rebuilt. Checker: 0 problems.
- Next, the author's: read it and merge. Optional, on the laptop: read MTGGoldfish spreads for the listed cards on one day
  (exploratory) to measure the Δ direction instead of stating it.

## 2026-12-24 (final): paper rebuilt from graded claims, branch `ws/paper-v2`
- `paper/SKELETON.md` holds every claim in the paper's words with its grade. Edit a claim there first, then the text, then
  `check_numbers.py`. The checker fails on banned phrases ("found one difference", "gap survives", "baseline year", ...).
- The paper says six things: the positive control failed; the three registered estimates are below Δ and none differs from
  zero; nothing shows these prices would register an effect near Δ; effects below about 14%–21% are out of reach; the H6
  estimate is the least stable and could not be attributed to the label; H2 neither shown nor ruled out. DEVIATIONS 2026-12-24 (final).
- Next, the author's: read it and merge.

## 2026-12-24: paper rewritten, branch `ws/paper-v2`
- **New structure, set by the author:** question → what was tested → registered results → where the tests could have missed an
  effect (section 4) → what it would take (section 5). Title: *Commander's Game Changers List and Card Prices: A preregistered test*
  (PDF `paper/Game-Changers-and-Card-Prices-Hadjiyanis-2026.pdf`, built with headless Chrome from `paper.md` + `paper.css`).
- The fake-date comparison (E4, E8, E9) and E7 are in Appendix B and serve only section 4.4, as a limit. No thesis rests on them.
  Never describe an estimate with timing words (gained, rose, climbed, came second): each is a window mean minus a baseline-year
  mean, relative to donors.
- No number or rule changed (DEVIATIONS 2026-12-24). `python paper/check_numbers.py`: 0 problems.
- **Later the same day, after an adversarial review:** results are read against Δ (Lakens et al. 2018). The null is "smaller than
  Δ", never "no effect": H6's registered permutation check rejects zero. New sections 4.8 and 4.9. DEVIATIONS 2026-12-24 (later).
- **Rebuilt from `paper/SKELETON.md`:** section 4 is now the rival explanations of the H6 gap (Table 3); only the cards' own
  trend is left standing. Edit the skeleton first if a claim changes, then the text, then `check_numbers.py`.
- Next, the author's: read it, merge, then register a test of the December 14 additions before anyone looks at their later prices.

## 2026-12-15 (later): the paper, branch `ws/paper`
- **Paper:** `paper/paper.md` (complete, for the author's signature; PDF beside it). `python paper/check_numbers.py`
  checks its tables and prose numbers against `results/phase_e/`; `--write` rebuilds the tables. `paper/make_figures.py` draws
  the figures from committed estimates.
- **E5** (exploratory; `e5_2026-12-15`): removal, weeks 8–51: −23.1% (p 0.007); from the lead weeks −19.6% (p 0.040). Unusual
  against random donors (permutation p 0.015 / 0.013), not against the same cards at 2023 fake dates (mean −29.4%; 11 of 13 at
  or below the real one; 3 of 13 from the lead weeks). Unresolved, 8 cards. The jump 8 → 7 weeks before the October update is
  Winota alone. H6 is unchanged by the two donors listed on 2026-12-14 (+10.4 to +10.6%).
- **E6** (exploratory; `e6_2026-12-15`): the precon reprint fall (9 → 2) is within chance (p 0.13; four earlier windows 0, 1, 2, 0).
  Fake-date additions grow from +3.3% (2023) to +10.2% (2024), so subtracting earlier growth or not sets the sign.
- **E7** (exploratory; `e7_2026-12-15`): against donors with the same earlier growth, whole time on the list +12.1% → +6.8%
  (matched +6.7%), additions +6.9% → +4.6% (+1.2%); none of the adjusted estimates differs from zero. The built-in check failed:
  at fake dates the adjustment barely moves the lead (+9.2% → +8.2%; +6.9% → +6.8%). In the paper, section 3.4.
- **E8** (exploratory; `e8_2026-12-15`, from committed estimates): real minus fake dates now has an interval: whole time on the list
  +1.9% (95% −12.1% to +18.2%), additions −1.0% (−17.0% to +18.1%), removals +3.9% (−22.7% to +39.6%). A net gain of Δ is
  rejected for the first two (p 0.004, 0.007). Treats real and fake estimates as independent; a paired interval would need prices.
- **Necessary-and-sufficient pass** (2026-12-15): claims cut to what the results support, the December 14 prediction restated as
  one that can count against the paper but not prove it, every registered line reported (DEVIATIONS).
- **E9** (exploratory; `e9_2026-12-15`, from committed estimates): first 12 months on the list +9.7% against +8.5% at the 52-week fake
  windows. An average of monthly estimates, no interval.
- **Second pass** (2026-12-15): the first one missed registered lines. Added: all H2 estimates (Table A2), H6b's two failures in the
  text, removals in the abstract and conclusion, E1–E3, Appendix C (dropped cards, missing printings), corrected AI statement.
  Full list in DEVIATIONS.
- **Third pass** (2026-12-17): the argument rewritten. Every estimate is a gain from the card's own baseline, not a "lead" (never use
  "lead" for the result; it is only the nine-week lead window). Section 1 states the necessary and sufficient conditions, section 2.6
  how to read an estimate; section 3.3's "growth would have stopped" reading corrected. No number changed. DEVIATIONS 2026-12-17.
- **Order corrected** (2026-12-17): the real-minus-fake comparison (E4) is post hoc; both numbers were known when it was planned. Tell the
  registered answers first and never present the comparison as part of the plan. A rough "growth stopped" value (+8.6%) has been
  seen and is logged. The December 14 prediction is not registered. DEVIATIONS 2026-12-17.
- **Repository packaged for readers** (2026-12-17): README after the Social Science Data Editors' template, LICENSE (CC BY 4.0, the author's
  standing rule), CITATION.cff, requirements.txt. README section 4A was run on a fresh clone. Left for the author: merge, the repository's
  description on GitHub, a release archived on Zenodo. The numpy version on the laptop is not recorded.
- **Optional, on the laptop** (the paper discloses the gap and stands without it): finish the truncated Lightning Bolt searches, rerun `e25_reprint.py` (DEVIATIONS 2026-12-15; the
  first result is kept as `_v1`).

## 2026-12-15: phase E complete — every run done, `ws/phase-e` merged to `main`
Every preregistered analysis (items 19e, 21, H1–H6, 24) and every item 25 exploratory line has a committed result in
`results/phase_e/`. All carry the 19e flag (positive control failed). Readings and deviations: `prereg/DEVIATIONS.md`
(each plan committed before its run; post-result changes marked "outcomes seen"). Δ = 0.2263 log points.

**Preregistered** (`placebo_power_2026-12-14`, `confirmatory_2026-12-14`, `robustness_2026-12-14`):
- Placebo power (21): MDE/Δ add 0.60, rem 1.52, H6 0.58; H6 placebo mean +0.082 (pre-listing drift).
- H1 not rejected (p 0.067). H3 supported (post_add +4.9%, 90% upper 0.130 < Δ). H4a not rejected, H4b equivalence at Δ
  (full reversal). H6a +10.6% (p 0.051); H6b supported. H2 0/11.
- Robustness (24) (corrected 2026-12-15 against `robustness_2026-12-14.json`): H3 holds in all 15 runs that test it (base
  included). H4 near zero; TOST at Δ fails in 3 of 11 runs (`every_printing` and `plain_literal`, 6 cards each;
  `no_next_list_cut`, −12.6%). H6a rejects in 6 variants (+11–18%), vanishes unweighted (+6.3%) and without the launch
  cohort (+6.9%); H6b fails in `every_printing` (p 0.108) and `plain_literal` (p 0.080). Placebo permutation: H6 p 0.021
  in each segment (bootstrap p 0.051); additions, removals and H4 not significant. R&R: H3 survives M̄ = 0.5, not M̄ = 1.
- E4: real − placebo add −1.0%, rem +3.9%, H6 +1.9%; H6 with per-card trends +3.9% (p 0.39).

**Item 25, exploratory** (all descriptive; few clusters where noted):
- eBay (`e25_volume_2026-12-14`): volume 19d post_add +3.9% (p 0.67); with the all-MTG market control +2.4%; ban
  benchmark post_ban −6.7% vs post_add +3.9% (difference −10.8%, se 19.2%); launch +16.9% (p 0.15).
- Events (`e25_events_2026-12-14`): launch short window +3.7% (p 0.26); addition path past H flat (−4…0%), but
  from week 17 it is one card (Farewell); removal path without the next-list cut falls to about −20% by week 10 and
  −19 to −29% after (8 cards; pointwise p between 0.004 and 0.07, above 0.05 in weeks 23, 25, 29 and 31), while fake removal
  dates on the same cards average −0.161 (item 21; 2023 dates about −0.25, 2024 dates −0.029, so this doesn't settle it; E5 tests it); unban-to-list +466%
  (p 0.009, 6 cards); Lutri vs Biorhythm one pair, uninformative.
- Descriptive (`e25_descriptive_2026-12-14`): cheapest printing (c2) listed +17.7% (p 0.018) vs all printings +11.4%;
  Game Changer reprints shifted from Masters (13.7 → 0 per 100 card-years) to Masterpiece / Secret Lair / Eternal after
  the launch, while donor-frame reprint rates halved.
- GC × reprint (`e25_reprint_2026-12-15`; MTGJSON pack-odds buckets, `reprint_buckets_2026-12-14`): 4 treated cards
  (Bowmasters, One Ring, Drannith, Teferi's Protection), 55 controls; post +7.1% (p 0.41), post − lead −1.0%; the 7
  August Avatar cards drop under 13b; no next-list cut (7 cards) post +0.8%. Pre-reveal drift; no interaction seen.
- PriceCharting (`e25_pricecharting_2026-12-15`; v1 and v2 kept): map fixed twice after results (apostrophes /
  number-less products / leading "The"; then judge gifts by original number) — both logged "outcomes seen". v2:
  Goldfish ≈ 14% above realized sales, within-printing r 0.34, slope 0.50 [0.29, 0.71]; outlier model Listed +21.0%
  (p 0.19), Game Changers only +4.5% (p 0.67). v3 (final; judge Cradle now matched; measurement unchanged): outlier
  model 22 Game Changers + 13 donors, 372 sales; Listed +21.7% (p 0.15, 95% [−5.3%, +79.1%]), Game Changers only +4.5%
  (p 0.68).

**Data added in phase E** (raw on the laptop, manifests committed): MTGJSON set files (`mtgjson_2026-12-14`), Goldfish
bucket-mates (`goldfish_reprint_mates_2026-12-14`; loaded via `stacks.Data(extra_tags=("reprint_mates",))`), MTGTop8
card searches for the mates (same run ids), PriceCharting (`pricecharting_2026-12-14`; never commit its data).
`docs/source-terms.md` covers every source used (MTGJSON row added 2026-12-15).

**Next:** the paper. Nothing goes to OSF until it is written (chud, 2026-12-13). Report every exploratory result as
labelled, with its DEVIATIONS entry.

## 2026-12-13 (later): phase E started — branch `ws/phase-e`
- `analysis/estimate.py`: weighted FE regression (printing × stack, week × stack × segment), CR1 by card, WCR bootstrap
  (Webb, 9,999), test-inversion intervals. Exact; checked against brute force (`python analysis/tests/test_estimate.py`).
- `analysis/stacks.py` (shared rows/windows/weights/Play60), `analysis/play60.py`.
- **Step 1, positive control:** `python analysis/positive_control.py` (donors only). Writes `results/phase_e/positive_control_<date>.*`.
  **Ran 2026-12-13: FAILED** — b_pc = +0.0349 (+3.5%), 95% [−0.090, +0.161], WCR p 0.57; lead +0.058 (p 0.26). 20 treated
  card-stacks in 13 stacks, 110 clusters. Under 19e the study proceeds; every main result is flagged as coming from a
  pipeline that failed validation. Metadata check (no bug found): 9 of the 20 events are The List / Mystery Booster 2
  single-slot printings whose reveal date is the tier-4 fallback (release − 42 days); the synthetic run through the same
  code recovers a planted −15%. Any split or rerun from here is exploratory (chosen after seeing this) and logged first.
- **Exploratory E1** (plan in DEVIATIONS, committed 14:47 before code): `python analysis/pc_explore.py` — split by event
  type (A: reveal tier 1–3, not The List/MB2; B: rest) and week-by-week path k = −9…5. Exploratory; 19e verdict stands.
  **Ran 2026-12-13:** no drop in either group (A +0.006, 95% [−0.117, +0.146]; B +0.070; A − B p 0.59). Path: treated
  ≈ +5–6% above the pre-window baseline from k = −9 through 0 (pre-reprint run-up relative to donors), easing to +2% by
  k = +5; no week significant. Possible E2 (not planned yet): the same path past k = 5 (Mota's effect is through
  release + 30, about weeks 8–10).
- **Exploratory E2** (plan in DEVIATIONS, committed 15:00 before code): `python analysis/pc_e2.py` (~3 min on synthetic
  data): late drop (path to k = 12, release windows), baseline (Post − Lead; per-card trends), cheapest printing vs
  the rest, eBay sales volume (PPML as 19d, wild score bootstrap). A scrape of more reprinted cards was dropped
  (chud): it serves only the instrument check. `estimate.py` gained `combo()` (intervals for a contrast) and
  `PoissonFit` (PPML, exact vs dummy Newton in tests); both reused later (19d volume model).
  **Ran 2026-12-13** (19e reproduced exactly): path eases from about +6% (lead) to about −4…−6% by weeks 7–11, none
  significant; release windows +5% / −1% / −4%. Post − Lead = −2.3%, 95% [−6.4%, +1.7%] (much tighter than vs the
  pre-window). Per-card trends don't remove the lead run-up (+6.1%, p 0.07). Cheapest printing ≈ the rest in weeks 0–5;
  its path drifts to about −11% by week 12 (n.s.). eBay sold counts +64% in weeks 0–5 (score-bootstrap p 0.0006), but the
  searches are by card name, so they include the new printing's own sales: the volume confirms the events' timing, not a
  price response. Reading: the reprint barely moves existing-printing Goldfish prices within 6 weeks; any decline is
  slower and small.
- **chud, 2026-12-13:** nothing goes to OSF or a paper until every phase E run is done; the record until then is this
  repo (public on GitHub, so pushed results are already visible) and the laptop. He wants the data tested thoroughly:
  every added analysis follows the E1 pattern (plan committed first, labelled exploratory, reported whatever it shows).
- **Step 2, placebo power check: needs the MTGTop8 early span first** (fake dates back to 2023-01-03 / 2022-01-04 need
  Play60 from 2020-09): `python scrapers/mtgtop8.py cards-early`, then `decks-early` (overnight-scale; resumable).
  Placebo script not written yet.
- **E3** (exploratory, plan committed 15:11 before any confirmatory code): Post − Lead per direction in model (b); runs
  inside `confirm.py`.
- **Step 2, placebo power:** `python analysis/placebo_power.py` (written; needs `cards-early` + `decks-early` first).
  Report before the main results.
- **Step 3, confirmatory:** `python analysis/confirm.py` (written; ~8 min on synthetic data). **Run only after the
  2026-12-14 Commander update is entered in `data/membership/timeline.csv`** (if it changes the list). Run order:
  placebo, then confirm. Readings: DEVIATIONS clarifications 2026-12-13 (confirm/placebo).
- Then robustness (item 24), exploratory (item 25): not written yet.
- Needs numpy on the laptop: `python -m pip install numpy`.

## 2026-12-13: data collection is complete (phase D done); next is phase E
Everything is on `main`. Raw data lives only on chud's laptop under `data/raw/` (gitignored); each pull's SHA-256
manifest is committed in `data/manifests/`. Check the laptop copy any time with `python scrapers/verify_data.py`.

| Source | Raw folder(s) (laptop) | Manifest | Coverage report |
|---|---|---|---|
| Goldfish, 66 ever-listed Game Changers | `goldfish/gc_ever_2026-12-05` | `goldfish_gc_ever_2026-12-05` | `goldfish_gc_ever_findings.md` |
| Goldfish, donors (124 drawn) | `goldfish/donors_batch1_2026-12-07`, `donors_batch2_2026-12-08` | `goldfish_donors_batch*` | `clean_donors_2026-12-08.md` |
| Goldfish, Δ reference sample | `goldfish/reference_2026-12-13` | `goldfish_reference_2026-12-13` | `reference_delta_2026-12-13.md` (Δ = 0.2263) |
| eBay Product Research saves | `ebay/2026-12-06` (GCs + 5 extra), `2026-12-07` (donors b1), `2026-12-08` (donors b2) | `ebay_*` | `ebay_*.csv` |
| MTGTop8 (Play60) | `mtgtop8/cards_2026-12-07`, `decks_2026-12-10` | `mtgtop8_*` | `mtgtop8_cards_2026-12-07.md`, `mtgtop8_decks_2026-12-10.md` |
| Scryfall bulk | `scryfall/2026-12-06` | `scryfall_2026-12-06` | donor frame, reveal dates |
| Wayback EDHREC index (Amendment 1) | `wayback/2026-12-06` | `wayback_2026-12-06` | `edhrec_wayback_summary_*` (G: none) |
| Mota PDF | `mota/2026-12-07` | `mota_2026-12-07` | design §Sources |

Derived CSVs (`data/derived/`, gitignored) are rebuilt from raw by the scrapers. Phase E order (HANDOFF step 8):
positive control → placebo power check → H1–H4, H6 → robustness → exploratory.

---

## Earlier state notes (2026-12-06 → 12-08)
- **Phase A (collection) is done** for the Game Changer side, and nothing has been analyzed. No
  in-study prices or sale counts have been viewed (pre-existing exposures: `prereg/knowledge-log.md`).
  - Goldfish: all 66 ever-listed cards, 1,047 raw files (2026-12-05); `same_card` fix applied.
  - Goldfish → Scryfall map: all 664 series mapped, 82% of legal paper printings tracked (2026-12-06).
  - eBay: 66 card pages + 5 extra searches (all-MTG market series, 4 Sept-2024 bans), all parsed ok (2026-12-06).
- **Phase B (prereg) is drafted in full (2026-12-06):** `prereg/PREREG.md` (25 items), `prereg/codebook.md`,
  and `prereg/OPEN.md` with every decision settled and its basis (rule, convention, or lean + sensitivity).
  `prereg/analysis-plan-draft.md` is superseded.

## Freeze
- **`prereg-v1` tagged by chud 2026-12-06** on commit `d19d24b1a42b8c00f54f224856320a56b4b59c72` (tag object `c1e4fdae…`).
- **Filed on OSF 2026-12-06: https://osf.io/2mucp** (Secondary Data Preregistration form; CC-BY 4.0). Blind lifted. chud's ORCID: 0009-0003-3482-9888.
- Deviations from the frozen plan go in `prereg/DEVIATIONS.md` (none yet).

## Before the freeze (chud) — done
1. Sign off on `prereg/OPEN.md` (table) and `prereg/PREREG.md`.
2. Add your own lines to `prereg/knowledge-log.md`.
3. OSF account. Default: public at filing, no embargo.
Then: tag `prereg-v1`, file on OSF with the tag's commit hash.

## After the freeze (phase D, in order)
1. Donor frame from Scryfall bulk (13e), category-pattern match lists to `prereg/coverage/`.
   **Done 2026-12-06.** Frame `prereg/coverage/donor_frame_2026-12-06.csv`: 25,560 cards (RL 525,
   nonRL 25,035), from the 2026-12-06 Scryfall bulk (manifest committed). 59 category corrections with reasons
   (`donor_category_corrections.csv`, method in `donor_category_review_2026-12-06.md`).
   **Draw seed = SHA-256 of the frame file: `a08f8edd20534dd458171365fe5cd9eb92aa01384c950ad058cd5dc3f998dbf0`.**
   Never rebuild this file: a new frame means a new seed and a logged deviation.
2. Floor, ceiling, d, strata from Game Changer pre-windows (13f–g) — script, no human choice.
   **Script ready 2026-12-07:** `analysis/floor_strata.py` (shared rules in `analysis/panel.py`). Outputs
   `prereg/coverage/step2_support_<run>.json/.md`. How it reads the rules: DEVIATIONS, clarifications 2026-12-07.
   **Ran 2026-12-07 (run 2026-12-05):** 67 card-stacks; F $1.23 (Notion Thief), C $3,162.31 (The Tabernacle);
   d = 0.999 → screen $0.00. d is the rule's maximum and is set by Imperial Seal: its Feb 2022 Portal Three Kingdoms
   week looks like a bad high value (at the trough the two printings sit at a believable ~13:1 ratio, the peak
   implies an impossible level). It is run as written, not corrected: the next-largest declines (Yuriko 0.959,
   Narset 0.925: Commander Masters reprint, printings entering/leaving v) give a screen of about $0.05, so the screen
   is close to void either way and 13f common support does the real filtering after the scrape. Paper: report d,
   the Imperial Seal value, and that the 13g screen was weak by design (max over 59 cards and 104-week spans).
   Aggregate check found no source-wide fault (`analysis/diagnose_glitch.py`). Exposure logged.
3. Draw donors (seed = SHA-256 of frame file, committed first); Goldfish scrape; top up to J ≥ 39 per segment.
   **Script ready 2026-12-07:** `analysis/donor_draw.py` (batch 1, 50 per segment) →
   `prereg/coverage/donor_draw_batch1_<date>.csv/.txt/.md`. Top-up: `analysis/clean_donors.py` (count; `--draw` writes the next batch). Loop: scrape batch → map → count →
   top-up → scrape … until every unit has 39 per segment or the deficient cells are exhausted.
4. **Donor eBay pages before 2027-02-11** (pre-launch weeks start leaving eBay's 3-year window then).
5. Reveal-date table (WS6) from Scryfall `preview.previewed_at`, fallbacks in codebook.
   **Done 2026-12-06 (commit 31620b2, branch `ws/reveal-dates`).** `scrapers/reveal_dates.py` on the 2026-12-06 bulk
   (hash-checked). Outputs in `prereg/coverage/`: `reveal_printings_2026-12-06.csv` (86,926 paper printings),
   `reveal_events_2026-12-06.csv` (supply events + intervals, `primary` and `every_printing` definitions; step 2 reads
   this), `reveal_sets_2026-12-06.csv`, `reveal_dates_2026-12-06_summary.md`. Tier-3 article dates for 7 groups in
   `data/supply/collecting_articles.csv`. Deviations **D2** (tier 2 per set × release date) and **D3** (reveal capped
   at release), plus two clarifications (The List counts as primary; how the Collecting article is matched), are in
   `prereg/DEVIATIONS.md` (fixes made under the rule, no outcomes seen; chud: these are Claude's to settle).
6. MTGTop8 play data (Play60). Terms checked: no ToS found; crawl-delay 5.
   **Scraper ready 2026-12-07:** probe run (form = POST /search, 25 rows/page, rank + date per row);
   `scrapers/mtgtop8.py cards` (numerator, run first) then `decks` (denominator, only the format-months a study card
   needs). Play60 itself is computed in phase E from `data/derived/mtgtop8/`. Readings: DEVIATIONS 2026-12-07.
7. Reference sample for Δ (probe ready 2026-12-07: `scrapers/reference_probe.py`, run after the donor Goldfish scrape) (item 20), out-of-study cards only.
8. Then phase E: positive control → placebo power check → H1–H4, H6 → robustness → exploratory.

## Flag: the 2026-12-14 Commander update
Add any changes to `data/membership/` once it's out (13b needs them). If it changes the Game Changers list,
it is a "next list event" for the February 2026 stack: 13b ends a post-window the day before the next list
event's lead window (2026-10-12), giving 35 weeks instead of the 42 computed in PREREG 13b from the timeline
at freeze. That is the rule as written, not a deviation; the paper reports the changed horizon. Gap no rule
covers: a Dec 14 *ban* of a framed donor (a ban is not a Game Changers status change) would need a
DEVIATIONS entry.
Steps 5–7 (reveal dates, MTGTop8, reference sample) don't depend on the frame and can go first.

## Pilot facts (`prereg/pilot/findings_*.md`)
- **Goldfish:** `/price_history_component?card_uuid=…&type=paper` with the XHR header gives daily history
  from each printing's release. Preorder points before release are dropped by rule.
- **PriceCharting:** sales tables capped at the latest 30–60 per condition tab; only under-cap tabs are usable.
- **Frame:** 10 of the 53 current Game Changers are on the Reserved List; 26,111 donor-eligible names before
  price rules and category exclusions (534 RL).

## Notes for the next session (2026-12-06)
- **Next: step 2 (floor, d, strata, 13f–g).** Step 5 is done; take supply intervals from
  `prereg/coverage/reveal_events_2026-12-06.csv` (`definition` = `primary` for the main run, `every_printing` for the
  13b sensitivity). Don't recompute reveal dates elsewhere.
- **`data/membership/timeline.csv` line endings:** main stores it with CRLF though `.gitattributes` says LF, so
  git shows it as modified in a fresh clone. Never `git commit -a`; stage files by name.
- Bulk-index lookup: Scryfall's `/bulk-data` entry may lack the download key; `donor_frame.py` and
  `pilot.py` both fall back to the entry's own `uri`.

## EDHREC (Amendment 1, WS-E)
`prereg/AMENDMENT-1.md` adds an exploratory first stage only; EDHREC values enter no confirmatory step, so step 2
and the donor draw don't wait on it. To be filed as `amend-1` + OSF update before phase E (target: before the draw).

## Working style that worked
chud runs every script from PowerShell (Python 3.14.2) and pushes. Claude reads results from the repo.
Every run block starts with `cd C:\Users\Jacobi\Documents\MTG-Game-changer-price-history-analysis`.
Out-of-study test card for any parser: Mabel, Heir to Cragflame (BLB).

## WS-E — EDHREC first stage (Amendment 1), handoff 2026-12-07
Exploratory add-on, parallel to phase D. Changes no prereg-v1 rule; EDHREC values enter no
confirmatory step. Draft: `prereg/AMENDMENT-1.md` (not filed). Deviation entry pending in
`prereg/DEVIATIONS.md`.

**Done (capture metadata + out-of-study cards only):**
- Probe: archived edhrec.com card pages carry `__NEXT_DATA__` → `props.pageProps.data.container.json_dict.card`
  `num_decks` / `potential_decks`. json.edhrec.com refuses the study's client (403); live pages carry no
  stats → live captures (A6) dropped.
- Format cutoff S = 2026-10-17 (EDHREC switched page format between 10-17 and 11-16).
- Full Wayback index pulled (`data/raw/wayback/2026-12-06/`, manifest `data/manifests/wayback_2026-12-06.sha256`);
  coverage report `prereg/coverage/edhrec_wayback_summary_2026-12-06.md` + per-card CSV.
- Result: Game Changers well covered; donor frame thin → G rule now evaluated on the **drawn donors**.

**Next, in order (revised 2026-12-07, branch `ws/edhrec-11`):** file first, then evaluate.
The code for steps 2–3 is written and in the amendment's commit, so nothing waits on the draw to file.
1. ~~chud fills A8~~ done 2026-12-07: none recalled (AMENDMENT-1 A8, knowledge log).
2. ~~File: merge, tag `amend-1`, OSF update linked to https://osf.io/2mucp.~~ done (chud confirmed 2026-12-08).
3. After phase D step 3 (donor draw), metadata only (draw CSV needs a `card` column; segment comes from the frame;
   path relative to the repo is fine). Writes `prereg/coverage/edhrec_wayback_*_donors.*`; this run decides G:
   ```powershell
   cd C:\Users\Jacobi\Documents\MTG-Game-changer-price-history-analysis
   python scrapers/edhrec_wayback.py coverage --pull 2026-12-06 --until 20261017 --donors <draw csv>
   ```
4. If G qualifies (overnight run; refuses without the `amend-1` tag; one capture per covered week; output stays in
   `data/derived/edhrec/`; prints counts only; commit the pages manifest it names):
   ```powershell
   cd C:\Users\Jacobi\Documents\MTG-Game-changer-price-history-analysis
   git fetch --tags
   python scrapers/edhrec_wayback.py extract --pull 2026-12-06 --until 20261017 --g <G> --donors <draw csv>
   ```
   If no G qualifies: A3–A5 are not run; say so in DEVIATIONS and the paper.
5. A3–A5 run in phase E next to the price models.

**Laptop notes:** chud's working copy is on `ws/reveal-dates`, kept fast-forwarded to `origin/main`
(`git fetch` then `git merge --ff-only origin/main`). Files can look CRLF-"modified" from the Linux
device shell; his Windows git sees them clean — don't have him reset them. Wayback returns 503 often;
`edhrec_wayback.py` waits and retries.

