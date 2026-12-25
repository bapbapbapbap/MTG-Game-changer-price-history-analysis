# Rules for every Claude instance working in this repo

> For readers: these are the working rules the AI assistant followed during the study. The preregistration cites this file
> (blinding rules, §1), so it stays here under its original name. Results are in the paper, not here.

Several Claude sessions work on this study in parallel with chud, the owner. These rules keep the
study defensible. If a task seems to need breaking one, stop and ask chud.

## What this is
A study of how Commander Game Changers list status (added or removed) changes paper MTG card
prices. The design is in `docs/design.md`. The preregistration is in `prereg/PREREG.md`, which
follows van den Akker et al. (2021), *Preregistration of secondary data analysis: a template and
tutorial*, Meta-Psychology 5, doi:10.15626/MP.2020.2625.

## 1. Blind until frozen
> **Frozen and filed 2026-12-06:** tag `prereg-v1` (commit `d19d24b1a42b8c00f54f224856320a56b4b59c72`),
> OSF registration https://osf.io/2mucp. The blind below is lifted for running the frozen rules.
> Any change to an analysis rule from here on is a **deviation**: log it in `prereg/DEVIATIONS.md`
> with date, reason, and whether outcomes had been seen, and report it in the paper.

Until `prereg/PREREG.md` is git-tagged `prereg-v1` and filed on OSF:
- **Collecting is allowed. Looking at outcomes is not.** Do not compute, plot, summarize, sort by,
  or print any price or sale value for any card that could be in either sample (Game Changers or
  potential donors).
- **Coverage metadata is allowed:** date ranges, row counts, missingness, schemas, and HTTP status.
  Report it without values.
- **Test scrapers on out-of-study cards only.** Use a card that no rule can place in either sample,
  e.g. a non-Game Changer released after Feb 2024 (donors must predate about Feb 2024).
- **Log any exposure that does happen.** If you or chud see a price for an in-study card, add it
  to `prereg/knowledge-log.md` the same day: who saw what, where, and when. It feeds prereg item 18.

## 2. Raw data is sealed and stays out of git
- Raw pulls go to `data/raw/<source>/<YYYY-MM-DD>/` on chud's laptop. That folder is gitignored
  because source terms may forbid redistribution.
- At pull time, write `data/manifests/<source>_<YYYY-MM-DD>.sha256` with one line per file
  (`<sha256>  <relative path>`) and commit it. The commit timestamp plus the hash prove the data
  existed before the prereg and was never changed afterward.
- Never edit raw files. Cleaning produces new files under `data/derived/`.

## 3. Don't decide choices on chud's behalf
Any choice that is neither fixed by `docs/design.md` nor written in the prereg goes into
`prereg/OPEN.md` as a question with options and rationale. Don't make it quietly in code. A
choice is defensible only if it comes from a stated rule, is cited to a convention, or is fixed
in advance with a declared sensitivity analysis.

## 4. Scope
- **Paper prices only.** Discard MTGO tix at scrape time.
- **Every data source must serve an analysis named in the prereg.** Anything else is labeled
  exploratory.

## 5. Runs on chud's laptop
- chud runs everything from PowerShell on his Windows laptop, and the laptop copy of this repo is
  the canonical copy. Claude's cloud workspace cannot reach MTGGoldfish, eBay, or TCGplayer.
- chud does not write code. Every run step must be a copy-paste PowerShell block, and every
  script must print what it did.
- Every PowerShell block starts with
  `cd C:\Users\Jacobi\Documents\MTG-Game-changer-price-history-analysis`, so it works from any
  window. chud does not keep track of the working folder.
- Scraping must be polite: identify the client, throttle requests, cache responses, and resume
  after interruption.

## 6. Coordination
- Study state: `notes/HANDOFF.md` (top entry). The paper is submitted (SocArXiv th5jr_v1); `paper/` at 3c41ab9 is the
  submitted version, so change it only for a revision, on a branch.
- `main` holds the design, the prereg, the manifests, and merged work. Do each workstream on a
  `ws/<name>` branch and merge it by PR.
- Before you start, claim your workstream in `notes/STATUS.md`. Update it when you stop.
- `docs/design.md` is canonical. The claude.ai project doc is an older snapshot.
