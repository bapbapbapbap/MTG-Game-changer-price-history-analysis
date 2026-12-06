# Handoff — state of the study (2026-12-06)

Read this first, then `CLAUDE.md` (the rules). The repo is canonical; the claude.ai project doc is an older snapshot.

## Where things stand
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
3. Draw donors (seed = SHA-256 of frame file, committed first); Goldfish scrape; top up to J ≥ 39 per segment.
4. **Donor eBay pages before 2027-02-11** (pre-launch weeks start leaving eBay's 3-year window then).
5. Reveal-date table (WS6) from Scryfall `preview.previewed_at`, fallbacks in codebook.
   **Done 2026-12-06 (commit 31620b2, branch `ws/reveal-dates`).** `scrapers/reveal_dates.py` on the 2026-12-06 bulk
   (hash-checked). Outputs in `prereg/coverage/`: `reveal_printings_2026-12-06.csv` (86,926 paper printings),
   `reveal_events_2026-12-06.csv` (supply events + intervals, `primary` and `every_printing` definitions; step 2 reads
   this), `reveal_sets_2026-12-06.csv`, `reveal_dates_2026-12-06_summary.md`. Tier-3 article dates for 7 groups in
   `data/supply/collecting_articles.csv`. Deviations **D2** (tier 2 per set × release date) and **D3** (reveal capped
   at release), plus two clarifications (The List counts as primary; how the Collecting article is matched), are in
   `prereg/DEVIATIONS.md`, **awaiting chud's sign-off**; merge the PR after it.
6. MTGTop8 play data (Play60). Terms checked: no ToS found; crawl-delay 5.
7. Reference sample for Δ (item 20), out-of-study cards only.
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
- **Do step 5 before step 2.** Floor, d and strata (13f–g) need the Game Changer supply intervals, which need
  reveal dates. Scryfall's `preview.previewed_at` is in the 2026-12-06 bulk on chud's laptop
  (`data/raw/scryfall/2026-12-06/scryfall_default_cards.json`), so step 5 needs no new download.
- **`data/membership/timeline.csv` line endings:** main stores it with CRLF though `.gitattributes` says LF, so
  git shows it as modified in a fresh clone. Never `git commit -a`; stage files by name.
- Bulk-index lookup: Scryfall's `/bulk-data` entry may lack the download key; `donor_frame.py` and
  `pilot.py` both fall back to the entry's own `uri`.

## Hold (2026-12-06): EDHREC addendum
chud is drafting an addendum (another chat) that adds EDHREC data. Before step 2 (floor/d/strata) or the donor draw,
check whether it changes the frame, matching or strata. It is a post-freeze change: log it in `prereg/DEVIATIONS.md`
(or as an OSF amendment), say whether any in-study prices were seen (EDHREC card pages show prices), and write the rule
before pulling EDHREC data for in-study cards. The reveal-date table does not depend on it.

## Working style that worked
chud runs every script from PowerShell (Python 3.14.2) and pushes. Claude reads results from the repo.
Every run block starts with `cd C:\Users\Jacobi\Documents\MTG-Game-changer-price-history-analysis`.
Out-of-study test card for any parser: Mabel, Heir to Cragflame (BLB).
