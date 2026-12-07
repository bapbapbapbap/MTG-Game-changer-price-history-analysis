# Amendment 1 — EDHREC Commander play (exploratory, specified before outcomes)

**Status: ready to file (2026-12-07).** Every field is filled; G itself is a rule evaluated after
the donor draw (A2).
Filing = commit on `main`, git tag `amend-1`, and an OSF update linked to https://osf.io/2mucp.
Target: filed before phase E (first look at prices) and before anyone reads an EDHREC value for an
in-study card. **Filed before the donor draw (phase D step 3):** the G rule below is fixed here and
evaluated on the drawn donors after the draw, from capture dates only. The extraction code
(`scrapers/edhrec_wayback.py extract`) is part of the tagged commit and refuses to run until the tag
`amend-1` exists.

Frozen plan: `prereg/PREREG.md` at tag `prereg-v1` (commit d19d24b1a42b8c00f54f224856320a56b4b59c72).

## A0. What this amendment changes, and what it doesn't
- **Adds** one data source (EDHREC card statistics, archived through the Wayback Machine) and the
  exploratory analyses A3–A5 that use it.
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
  location (probe, 2026-12-06, out-of-study cards Mabel, Heir to Cragflame and Pawpatch Formation,
  archived captures from 2024-10 to 2026-08): the page's `__NEXT_DATA__` JSON at
  `props.pageProps.data.container.json_dict.card`, fields `num_decks` and `potential_decks`. (EDHREC's
  own `inclusion` field there is the deck count, not a rate.) **Only edhrec.com card-page (HTML)
  captures are measured [rule].** The Wayback index also holds 410 HTTP-200 captures of
  `json.edhrec.com` card files (366 cards; about 0.2% of card captures, index pull 2026-12-06). Their
  layout was never checked on an out-of-study card, so they are not used, and coverage (G rule)
  counts HTML captures only. A capture whose page names a different card (a redirect) is missing.
- **Format cutoff [rule].** EDHREC later moved its pages to a streamed format whose HTML carries no
  deck statistics (live page, 2026-12-06). S = the date of the last archived capture that carries the
  card's own stats among the out-of-study check cards (`edhrec_wayback.py format`). Captures after S
  are not counted in coverage or measurement. A capture before S that lacks the stats is missing.
  Result (2026-12-06, six out-of-study cards, 12 captures from 2026-03 on): **S = 2026-10-17**. All
  captures up to 2026-10-17 carry the stats; the first without them is 2026-11-16 (streamed format).
  The switch falls inside the February 2026 stack's post-window (42 weeks to 2026-11-29); its weeks
  after S are missing by this rule, not imputed.
- **Inclusion** I_cd = num_decks ÷ potential_decks for card *c* in the capture on day *d*; several
  captures in one day use the last.
- **Weekly series** on each stack's week grid (PREREG 12): I_ct = the inclusion of the latest
  HTTP-200 capture on or before the week's last day, if that capture is at most **G** days old;
  otherwise the week is missing. No interpolation.
- **What is extracted [rule].** Every week k = −61 (the 13b pre-window start, day −427) through the
  last week ending on or before S, on the grid of every stack where the card is a unit: treated Game
  Changers at their own treated events (PREREG 11; `unban_to_gc` excluded), drawn donors at all four
  stacks. This is a superset of every window A3 uses; the card-specific supply cuts and windows of
  13b/13d/13f are applied in the analysis, not at extraction. Only the captures that some week uses
  are opened. Output stays on chud's laptop (`data/derived/edhrec/`, gitignored); the opened pages
  get a manifest (`data/manifests/wayback_<pull>_pages.sha256`).
- **G rule [rule].** Counting only captures up to S, G = the smallest value in {14, 28, 56, 91} days
  at which at least 70% of the treated Game Changer card-events **and** at least 70% of the **drawn
  donors'** card-events in the primary stacks (April 2025, October 2025, February 2026) have at least
  one covered week in the nominal pre-window and one in the nominal post-window. Computed from capture
  dates only (`edhrec_wayback.py coverage`), after the donor draw (PREREG 13g) and before any EDHREC
  value for an in-study card is read. If no candidate qualifies, A3–A5 are not run (A7). Sensitivity:
  the next larger candidate.
  *History (2026-12-07, before filing):* the draft computed this on the whole donor frame (25,560
  cards). Coverage report `prereg/coverage/edhrec_wayback_summary_2026-12-06.md`: Game Changers
  qualify at G = 28 or more (100% at G = 91), the frame at no candidate (37–51% at G = 91; median 3–4
  capture-days per card; 15% never captured). The analysis uses only the drawn donors, which sit above
  the price floor and are likely captured more often than the average frame card, so the rule now
  checks the units the analysis uses. Changed on capture metadata only. That report also counted the
  `json.edhrec.com` captures; the rule's own run (`coverage --until 20261017 --donors <draw csv>`)
  counts HTML only, as A2 now says (2026-12-07, metadata only).
- **The two-year window.** A capture's inclusion pools about two years of decks, so a change in what
  people build after an event moves it slowly: about 1/104 of the window turns over each week. Effects
  on I are therefore attenuated and lagged versions of the change in deckbuilding, and are read as
  lower bounds on that change. No flow is backed out of the stock (deck counts also lose decks that
  age out, which captures cannot separate).
- **Potential decks grow for new cards.** They count only decks built after the card was first
  previewed, so they rise for a recent card; donors (first printed before 2024-02-01) are past that.
  Card fixed effects absorb level differences.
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
Sensitivities: inclusion in percentage points; G at the next candidate; card-stacks with ≥ 80% of
weeks covered.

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

## A6. Prospective captures around the 2026-12-14 Commander update — not run
Drafted, then dropped before filing. EDHREC's live card pages no longer carry deck statistics in their
HTML (probe, 2026-12-06: no `potential_decks` in the page); the browser loads them from
json.edhrec.com, which refuses the study's client (HTTP 403 on robots.txt). The study does not
disguise its client, so no live capture is possible. Wayback captures made after S carry no stats
either (A2). The reference sample drawn for A6 (`prereg/coverage/edhrec_reference_sample.csv`) is
kept as a record and used for nothing.

## A7. Contingencies
- Archived pages carry no deck statistics (client-side rendering, no JSON capture) or the G rule finds
  no qualifying value: A3–A5 are not run; the paper reports the coverage and why.
- EDHREC's terms, once checked, forbid this use of archived pages: A3–A5 are not run and the paper
  says why. The study never disguises its client to get past a refusal.
- Wayback rate limits (HTTP 429): the scripts stop and resume from cache; a series that can't be
  completed is missing under A2.

## A8. Knowledge at filing
- Claude sessions: capture metadata only (dates, counts, statuses), and EDHREC values for two
  out-of-study cards (Mabel, Heir to Cragflame; Pawpatch Formation). No EDHREC value for any in-study card.
- chud (stated 2026-12-07): no EDHREC inclusion numbers or deck counts recalled for any in-study card.
  He uses EDHREC as a deckbuilding aid, mainly its "similar cards" view, and does not build decks from
  its templates or note its numbers. The 2026-12-06 Wayback work involved capture metadata only.

## Sources
- EDHREC, "Frequently Asked Questions" (potential decks): https://edhrec.com/faq
- EDHREC, "EDHREC Hits 10 Million Unique Decks from Past Two Years" (two-year window):
  https://edhrec.com/articles/edhrec-hits-10-million-unique-decks-from-past-two-years
- Internet Archive, Wayback CDX Server API: https://archive.org/help/wayback_api.php
