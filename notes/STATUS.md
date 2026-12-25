# Workstreams

**Closed 2026-12-24:** every workstream is done or merged; the paper is submitted (SocArXiv th5jr_v1). Open a new row only for
work after review.

Claim a workstream before starting it, and update its row when you stop.

| ID | Workstream | Branch | Owner | State |
|---|---|---|---|---|
| WS0 | eBay Product Research archive (time-sensitive) | `ws/ebay-archive` | chud + Claude (ebay session) | done: Game Changers (66 + 5 extra, 2026-12-06) and donor batches (DEVIATIONS); closed |
| WS-P | Preregistration draft | `main` (PREREG.md, OPEN.md, codebook.md) | Claude (prereg session) | frozen: tag `prereg-v1` (d19d24b), OSF https://osf.io/2mucp, 2026-12-06 |
| WS1 | Membership timeline from WotC announcements (no prices) | `main` | Claude (setup session) | done; reconciles to Scryfall 53; WotC-text check done 2026-12-15 (all 92 rows match) |
| WS6 | Reprint-event table from "Collecting [Set]" articles + Scryfall release dates for ALL paper printings, tracked or not (OPEN-13 item 2; no prices) | `ws/reveal-dates` | Claude (phase-D session) | folded into WS-D5: release dates from the bulk; article dates only where tier 3 is reached (data/supply/collecting_articles.csv) |
| WS7 | Archive Mota PDF (Wayback + local + SHA-256) | `ws/mota-reference` | Claude (phase-D session) + chud runs it | done 2026-12-07: Wayback 20261208000734, hash in `data/manifests/mota_2026-12-07.sha256` |
| WS-F | Pilot v1 (scrapers/pilot.py): Scryfall fields, Goldfish + PriceCharting page structure, MTGTop8 robots | `main` | Claude (setup session) + chud runs it | script ready |
| WS-S | Goldfish scraper (scrapers/goldfish.py), blind; 66 ever-listed GCs first | `main` | Claude (coverage session) + chud runs it | gc_ever pulled 2026-12-05; `same_card` fix applied; findings in `prereg/coverage/goldfish_gc_ever_findings.md` |
| WS-M | Goldfish → Scryfall printing map (scrapers/map_scryfall.py), metadata only, reads the pilot's local Scryfall bulk | `main` | Claude (coverage session) + chud runs it | done for gc_ever (2026-12-06); rerun per donor batch |
| WS-D1 | Donor frame (PREREG 13e): Scryfall bulk → frame, category match lists, legality-change table | `ws/donor-frame` | Claude (phase-D session) + chud runs it | done 2026-12-06: 25,560 cards, seed a08f8edd…; merged |
| WS-D5 | Reveal-date table + supply intervals (PREREG 13b, phase D step 5): `scrapers/reveal_dates.py` on the 2026-12-06 Scryfall bulk, no download | `ws/reveal-dates` | Claude (phase-D session) + chud runs it | first run 2026-12-06 (e370e38) exposed multi-release set codes; done 2026-12-06 (31620b2): 86,926 printings, 0 inverted intervals, 749 on WS6 article dates ; D2/D3 logged; merged to main |
| WS-E | EDHREC first stage (Amendment 1, draft): Wayback coverage; touches no frozen rule, no EDHREC values used in any confirmatory step | `ws/edhrec*` | Claude (EDHREC session) | 2026-12-07: `coverage --donors` and `extract` (tag-gated) written; amendment set to file before the donor draw; A8 filled (none); **filed**: tag `amend-1` (6702c0c), OSF update made (chud confirmed 2026-12-08). `coverage --donors` run 2026-12-08: **G = none** → A3–A5 not run (DEVIATIONS 2026-12-08). Closed. |
| WS-D2 | Phase D steps 2–3: floor/ceiling/d/strata (13f–g) and donor draw (13g); `analysis/` | `ws/donors-batch1` | Claude (phase-D session 2026-12-08) + chud runs it | **draw done 2026-12-08**: 124 donors (batch 1: 94; batch 2 top-up: 30 nonRL), every unit ≥ 39 clean per segment (`clean_donors_2026-12-08.md`); combined list `donor_draw_all_2026-12-08.csv`. eBay batch 2 saved (30). MTGTop8 done 2026-12-13: `cards` rerun with Juzám fixed (371,725 rows), `decks` 255,971 decks, 0 mismatches. Step 7 done 2026-12-13: Δ = 0.2263 (200 printings, 76 skipped; `reference_delta_2026-12-13.md`). **Phase D data collection complete; merged to main 2026-12-13.** Next: phase E |
| WS-E1 | Phase E: positive control (19e) → placebo power (21) → H1–H4, H6 → robustness (24) → exploratory (25) | `ws/phase-e` → merged to `main` 2026-12-15 | Claude (phase-E sessions) + chud runs it | **Done 2026-12-15.** Every preregistered and item 25 run has a committed result in `results/phase_e/` (19e flag on all); summary at the top of HANDOFF.md. Next: the paper. |
| WS-W | Paper: record fixes, E5 (removal path and H6 donor checks), draft in `paper/` | `ws/paper` | Claude (paper session, 2026-12-15) + chud runs | E5–E9 done; paper complete, awaiting signature; reprint rerun (Lightning Bolt pages) optional |
| WS-W2 | Paper rewrite: question / tests / results / where they could miss / what it would take | `ws/paper-v2` | Claude (paper session, 2026-12-24) | merged to `main` as PR #25 (3c41ab9), 2026-12-24 |
| WS-X | Submission and repository cleanup | `ws/cleanup` | Claude (cleanup session, 2026-12-24) + chud | SocArXiv th5jr_v1 submitted 2026-12-24; notes moved to `notes/`; llms.txt added; merged branches to delete in the browser |
