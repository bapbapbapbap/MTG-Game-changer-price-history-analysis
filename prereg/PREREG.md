# Preregistration — Game Changer Price Study

Template: van den Akker et al. (2021), *Preregistration of secondary data analysis*, Meta-Psychology 5,
doi:10.15626/MP.2020.2625 (25 items). Status: **skeleton**. Each item records what `docs/design.md`
already fixes and which `OPEN.md` decisions it waits on. Nothing here is final until it is tagged `prereg-v1`.

## Revised order of work
| Phase | Work | Touches outcomes? |
|---|---|---|
| A — now, in parallel | eBay Product Research archive (sealed); membership timeline; reprint-event table; Mota PDF archive; coverage checks (date ranges only) | Collection only. Exposure while pulling eBay data is logged. |
| B | Write every rule as an algorithm: eligibility, floor, d, stratification, windows, models, α, primary test | No |
| C | Freeze: git tag `prereg-v1` + OSF registration | — |
| D | Goldfish / TCGplayer / PriceCharting scrapes (may start before C if blind) | Collection only |
| E | Run phase-B algorithms mechanically → positive control → main analysis | Yes, after C |

## Study information
1. **Working title** — What does the Commander Game Changers list do to card prices? *(draft)*
2. **Authors** — chud (ORCID: TODO). Other contributors and how they're credited: OPEN-14.
3. **Research questions** — chud (Dec 5 2026): *the relationship between Game Changer status and price history.* Sub-questions follow from the moderators in OPEN-7.
4. **Hypotheses** — chud (draft): the relationship is multivariate (it varies with card characteristics); no clear uniform positive effect is expected once market-wide movement is controlled for. Testable form (joint test, moderators, equivalence bound): OPEN-7.

## Data description
5. **Datasets** — MTGGoldfish daily paper prices per printing; eBay Product Research sales; PriceCharting; TCGplayer sales history; graded auction records; Scryfall card metadata; WotC announcements. *(design §Price data, §Volume)*
6. **Openness** — public web data; eBay requires login; redistribution limited by source terms → raw data kept local, hashes published.
7. **Access** — scraper code in `scrapers/`; manifests in `data/manifests/`.
8. **Access dates** — filled from manifest commit timestamps.
9. **Collection** — sources' own collection (listings vs. realized sales; Goldfish values may be ask-driven). *(design §Price data)*
10. **Codebook** — TODO once scrapers define schemas.

## Variables
11. **Manipulated** — Game Changer status (on/off list), set by WotC on four event dates. *(design §Treatment events)* Launch handling: OPEN-2.
12. **Measured** — series 1–4 *(design §Price data)*; volume; covariates (prior printing count, Reserved List flag, constructed play OPEN-1, EDHREC inclusion OPEN-6). Weekly sampling rule: OPEN-10.

## Knowledge of data
13. **Inclusion/exclusion, N** — Game Changers from membership timeline; donors by rule (design §Donor pool), J ≥ 2/α − 1. Eligibility rule: OPEN-1; floor and d definitions: OPEN-11; strata: OPEN-12.
14. **Missing data** — OPEN-13.
15. **Outliers** — series 1 excludes serialized/oversized/CE/IE by rule; series 4 keeps them. Anything else: OPEN-13.
16. **Weights** — none planned. *(confirm)*
17. **Previous work on these data** — none by the authors.
18. **Prior knowledge** — see `knowledge-log.md`. Must be complete before freeze.

## Analyses
19. **Models** — designs 1–3 *(design §Designs)* + candidate printing-level panel (OPEN-6). Confirmatory vs. exploratory split: OPEN-7.
20. **Effect sizes** — smallest effect of interest: scaled from the in-sample reprint positive control? (OPEN-7)
21. **Power** — synthetic control permutation inference: J ≥ 39 at α = .05 two-sided; attrition r, s. *(design §Donor pool)* α: OPEN-3.
22. **Inference criteria** — permutation p (SC), abnormal-return tests (event study); multiplicity correction across events × series × designs: OPEN-7.
23. **Contingencies** — reprint inside an event window → drop (r); too few donors → top up; source outage → OPEN-13.
24. **Robustness** — design §Robustness + both event-study benchmarks (OPEN-6).
25. **Exploratory** — series 4, volume comparisons, anything not named in 19–22.
