# Amendment 1 — EDHREC Commander play (exploratory, specified before outcomes)

**Status: DRAFT, not filed.** Fields marked ⟨probe⟩ or ⟨coverage⟩ are filled from
`scrapers/edhrec_wayback.py` output (metadata only, plus one out-of-study card) before filing.
Filing = commit on `main`, git tag `amend-1`, and an OSF update linked to https://osf.io/2mucp.
Target: filed by **2026-12-13**, before the 2026-12-14 Commander update (A6).

Frozen plan: `prereg/PREREG.md` at tag `prereg-v1` (commit d19d24b1a42b8c00f54f224856320a56b4b59c72).

## A0. What this amendment changes, and what it doesn't
- **Adds** one data source (EDHREC card statistics: archived through the Wayback Machine, and live
  captures from 2026-12-12 on) and the exploratory analyses A3–A6 that use it.
- **Changes nothing in prereg-v1:** hypotheses H1–H6, the inference family and α, windows (13b), the
  donor frame, its draw seed and the common-support rules (13e–g), models 19(a)–(e), weights,
  robustness (24) and contingencies (23) are untouched. EDHREC values enter no confirmatory model,
  no donor selection, and no moderator.
- Everything here is **exploratory** and is labelled so in the paper, in a section separate from
  item 25 ("specified before outcomes, after the freeze").

## A1. Why, and why after the freeze
The pre-freeze design listed archived EDHREC snapshots as a candidate matching covariate, and the
frozen OPEN-6 declined it: "extra scrape with no analysis needing it". That decision is kept: EDHREC
is still not a covariate. This amendment gives EDHREC an analysis OPEN-6 did not weigh: a **first
stage**. The study's sign question (design §Known confounds: restriction lowers demand vs. a "this
card is strong" signal raises it) is a question about Commander play, and nothing in prereg-v1
measures Commander play. Play60 is 60-card play by construction, chosen because the label cannot move
it (PREREG 12). Whether listing changes how often a card is put in Commander decks is the most direct
test of the demand channel, and EDHREC is the only source of Commander deck counts. chud found on
2026-12-06, after the freeze, that EDHREC card pages are archived on the Wayback Machine back past the
first list event, which makes a pre/post series feasible.

## A2. Measure
- **Source.** EDHREC card pages count Commander decklists that include the card ("decks") and decks
  that could include it ("potential decks": color identity and the date the card was first previewed;
  EDHREC FAQ). Stats are pooled over decks from the past two years (EDHREC's default window). Field
  locations: ⟨probe: JSON path of decks and potential decks in archived HTML and JSON captures⟩.
- **Inclusion** I_cd = decks ÷ potential decks for card *c* in the capture on day *d*. A day with
  both an HTML and a JSON capture uses the JSON one; several captures in one day use the last.
- **Weekly series** on each stack's week grid (PREREG 12): I_ct = the inclusion of the latest
  HTTP-200 capture on or before the week's last day, if that capture is at most **G** days old;
  otherwise the week is missing. No interpolation.
- **G rule [rule].** G = the smallest value in {14, 28, 56, 91} days at which at least 70% of the
  treated Game Changer card-events **and** at least 70% of donor-frame card-events in the primary
  stacks (April 2025, October 2025, February 2026) have at least one covered week in the nominal
  pre-window and one in the nominal post-window. Computed from capture dates only by
  `edhrec_wayback.py coverage`. Result: ⟨coverage: G = …⟩. If no candidate qualifies, A3–A5 are not
  run (A7). Sensitivity: the next larger candidate.
- **The two-year window.** A capture's inclusion pools about two years of decks, so a change in what
  people build after an event moves it slowly: about 1/104 of the window turns over each week. Effects
  on I are therefore attenuated and lagged versions of the change in deckbuilding, and are read as
  lower bounds on that change. No flow is backed out of the stock (deck counts also lose decks that
  age out, which captures cannot separate).
- **Missingness tracks popularity.** Wayback captures popular pages more often. The coverage report
  gives the rates by group; the paper reports them, and the sensitivity in A3 restricts to
  card-stacks with at least 80% of weeks covered.

## A3. First-stage models (exploratory)
Units, stacks and windows are exactly those of the confirmatory analysis: the treated card-stacks of
13d and the clean donors of 13b/13f, with the same lead, pre- and post-windows and supply cuts. A
card-stack enters if it has at least one covered week in its pre-window and one in its post-window.
Card-level outcome (EDHREC has no printings).

**(a) Short window, analog of 19(b) without moderators.**
log I_ct = α_c,e + λ_t,e,g + Lead and Post indicators by direction + ε, with card × stack and week ×
stack × segment fixed effects, Post pooled over k = 0…min(H_dir, H_c) − 1 (17 weeks additions, 6
removals). **(b) Listed period, analog of 19(c2).** Same units and fixed effects as 19(c2), card-level;
the coefficient on Treat × Listed.

Inference as PREREG 22 (card clusters, wild cluster restricted bootstrap, Webb weights, 9,999 reps).
Every coefficient is reported with its 95% interval; no hypothesis test is claimed. A card-stack with
a zero-deck week leaves the log specification and stays in the percentage-point one.
Sensitivities: inclusion in percentage points; G at the next candidate; JSON captures only; card-stacks
with ≥ 80% of weeks covered.

## A4. Reading the first stage with the price results (descriptive)
Declared now so the reading is not chosen after the fact. "Down/up" = 95% interval of the A3 Post (or
Listed) coefficient wholly below/above 0; "flat" otherwise. Applied per direction, next to the
matching price estimate from 19(b) / 19(c2).

| Inclusion | Price | Reading |
|---|---|---|
| down | down | the label cut Commander demand and the price followed (demand channel) |
| down | flat or up | play fell but price did not: demand from outside Commander play (other formats, collectors) or a signal effect offsets it |
| flat or up | up | "strength signal": the label raised interest without cutting play |
| flat | flat | no detectable channel; given A2's attenuation, a small play effect is not ruled out |
| up | down | not expected; reported as such |

## A5. Pre-treatment balance (descriptive)
For each primary stack: mean pre-window log inclusion of treated card-stacks vs. clean donors, and
the standardized difference. Not used to select or weight anything.

## A6. Prospective captures around the 2026-12-14 Commander update (exploratory)
A separate event, outside prereg-v1's calendar (data end 2026-12-05, PREREG 8). It does not change
how 13b treats the update.
- **Card list:** the 66 ever-listed Game Changers; a **reference sample** of 200 donor-frame cards,
  drawn by `scrapers/edhrec_capture.py` with seed = SHA-256("AMENDMENT-1 A6 EDHREC reference sample|"
  + SHA-256 of `prereg/coverage/donor_frame_2026-12-06.csv`), committed as
  `prereg/coverage/edhrec_reference_sample.csv` (194 non-RL, 6 RL); and every card whose Game
  Changer status changes on 2026-12-14, added on the day.
- **Schedule:** a baseline capture on 2026-12-12 or 12-13; an event-day capture on 2026-12-14 as soon
  as possible after the announcement; then weekly on Mondays through 2027-03-15 (13 weeks). A missed
  capture is missing; no backfill. Live captures are each card's server-rendered page at
  edhrec.com/cards/<slug> (`scrapers/edhrec_capture.py`; robots.txt allows `/cards/`), raw files sealed
  with a manifest as in CLAUDE.md §2. json.edhrec.com refused the study's client (HTTP 403 on
  robots.txt, 2026-12-06) and is not requested live.
- **Baseline for cards added on the day:** their first 2026-12-14 capture (EDHREC's two-year pool
  makes a same-day capture almost entirely pre-announcement decks); the latest Wayback capture before
  the event is reported alongside.
- **Analysis:** for each card whose status changed, the change in log inclusion from baseline to each
  week w = 1…13, and its percentile among the same change for the 200 reference cards; reported per
  card and as the median across changed cards. Unchanged listed Game Changers are reported as a second
  comparison. No test is claimed.
- If the update changes no Game Changer status, the captures are kept and reported as coverage, and no
  event analysis is run.

## A7. Contingencies
- Archived pages carry no deck statistics (client-side rendering, no JSON capture) or the G rule finds
  no qualifying value: A3–A5 are not run; the paper reports the coverage and why.
- edhrec.com refuses the study's client, its robots.txt disallows `/cards/`, or its terms forbid
  collection: no live capture; A6 dropped. The study never disguises its client to get past a refusal. Wayback captures are then read only through the Wayback Machine's own interfaces.
- Wayback rate limits (HTTP 429): the scripts stop and resume from cache; a series that can't be
  completed is missing under A2.

## A8. Knowledge at filing
- Claude sessions: capture metadata only (dates, counts, statuses), and EDHREC values for Mabel, Heir to
  Cragflame (out of study). No EDHREC value for any in-study card.
- chud: ⟨chud: any EDHREC inclusion numbers you remember for in-study cards, from play or from checking
  the Wayback captures on 2026-12-06 — also added to `prereg/knowledge-log.md`⟩.

## Sources
- EDHREC, "Frequently Asked Questions" (potential decks): https://edhrec.com/faq
- EDHREC, "EDHREC Hits 10 Million Unique Decks from Past Two Years" (two-year window):
  https://edhrec.com/articles/edhrec-hits-10-million-unique-decks-from-past-two-years
- Internet Archive, Wayback CDX Server API: https://archive.org/help/wayback_api.php
