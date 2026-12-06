# Handoff — state of the study (2026-12-05)

Read this first, then `CLAUDE.md` (the rules). The repo is canonical; the claude.ai project doc is an older snapshot.

## Where things stand
- **Phase A (collection + pilot) is underway.** Nothing has been analyzed and no in-study prices have been viewed (pre-existing exposures are listed in `prereg/knowledge-log.md`).
- **Goldfish gc_ever pull done (2026-12-05):** all 66 ever-listed cards (the timeline has 66 names, not 65), 1,047 raw files, manifest committed. Coverage read (metadata only): `prereg/coverage/goldfish_gc_ever_findings.md`. A name-match bug admitted *Farewell to Arms* under Farewell; `scrapers/goldfish.py` now checks the Goldfish label (`same_card`). chud re-runs with `--run 2026-12-05` (cache only, 0 network requests) and pushes the updated coverage. That fix must be in place before any donor run.

## Decided (with where it lives)
| Topic | Decision | File |
|---|---|---|
| Order of work | Prereg before any analysis. Collection may run before the freeze but stays blind; raw data stays local, with SHA-256 manifests committed | `CLAUDE.md` §1–2, `prereg/PREREG.md` |
| Prereg template | van den Akker et al. 2021, secondary-data template (25 items) | `prereg/PREREG.md` |
| RQ / hypothesis | chud: the relationship between Game Changer status and price history. Hypothesis: multivariate; no clear uniform positive effect once market-wide movement is controlled for | `PREREG.md` items 3–4 |
| Model (proposed; chud deferred to Claude) | Stacked panel at printing × week; printing × stack FE; week × stack × RL-segment FE (the market control); event-time leads and lags; Play60 weekly control | `prereg/analysis-plan-draft.md` §3 |
| Moderators | Direction, pre-price (continuous, no tiers), foil, Reserved List (5 roles, including the supply-expectation channel), Play60 pre-mean (Hughes 2022 measure) | `analysis-plan-draft.md` §4 |
| Confirmatory | H1 joint Wald; H2 moderator terms with BH-FDR; H3 TOST equivalence; H4 reversal (cards added and later removed) | `analysis-plan-draft.md` §4 |
| Outlier printings | Separate sale-level model, not in the panel | `analysis-plan-draft.md` §6 |
| Sources | Goldfish (panel) ✓; Scryfall ✓; PriceCharting ✓, but only for tabs under the 30/60-sale cap; eBay manual only; TCGplayer excluded; MTGTop8 robots ✓, ToS pending | `docs/source-terms.md` |
| Publishing | Field practice: publish analysis and figures with attribution; never redistribute raw data | `docs/source-terms.md` |
| Legal-printing filter | Exclude Scryfall `set_type == memorabilia` (CE/IE/WCD/30A) | `prereg/OPEN.md` OP-a |
| Membership timeline | 40 → 61 → 51 → 53; reconciles exactly to Scryfall's current list | `data/membership/` |
| Unban-to-list cards | 6 cards treated separately (legality shock), not as additions | `data/membership/README.md` |

## Pilot facts (`prereg/pilot/findings_*.md`)
- **Goldfish:** `/price_history_component?card_uuid=…&type=paper` with the XHR header gives daily history from each printing's release (Urza's Saga Cradle from 2010). The pre-period is fully covered. Preorder prices before release and chart annotations have to be handled.
- **PriceCharting:** sales tables are capped at the latest 30–60 per condition tab. Liquid printings reach back only months; graded/illiquid tabs reach back to 2021.
- **Frame:** 10 of the 53 current Game Changers are on the RL. 26,111 donor-eligible names before price rules (534 RL).

## Open — in priority order
0. ~~Goldfish → Scryfall printing map~~ done 2026-12-06: all 664 series mapped, 82% of legal paper printings tracked, OPEN-13 check passed (`prereg/coverage/goldfish_gc_ever_findings.md`). Still open: preorder points before release; one series per printing when 181 rows share printings (rule stated in findings). Re-run the map for each donor batch.
1. ~~eBay volume layer: keep or drop?~~ **Kept (2026-12-06).** One hand-saved page per card: open `scrapers/ebay_links.html`, Ctrl+S / Enter / Ctrl+W per tab, then `py scrapers\ebay_parse.py`. Weekly counts decode exactly (Mabel test: 157 weeks, residual ≤ 0.17 px). Still open: OPEN-17 (search rule / title noise) and OP-h (comparison basket; same link page with `--cards`). Pre-launch weeks start leaving eBay's 3-year window on 2027-02-11.
2. **Smallest effect of interest (OP-i):** proposal is to anchor it to the typical Goldfish buy/sell spread on out-of-study cards.
3. **Play60:** check MTGTop8's ToS, then build the decklist scraper (crawl-delay 5).
4. **Donor procedure as algorithms:** floor, d, strata, J ≥ 39, RL minimum (OP-g); preorder handling in the pre-window.
5. **Launch event role (OPEN-2):** H4 needs it for the reversal cards.
6. Outlier printing list (OP-b) from the promo_types vocabulary; window constants (OP-c/e/f).
7. Check the timeline card lists against the WotC article text. WS6 reprint table. WS7 Mota PDF archive.
8. Fill `PREREG.md` items 5–25 from `analysis-plan-draft.md`; chud adds his own prior-knowledge lines to `knowledge-log.md`. Then tag `prereg-v1` and file on OSF (OPEN-14: account/credit).

## Working style that worked
chud runs every script from PowerShell (Python 3.14.2) and pushes. Claude reads the results from the repo. Out-of-study test card for any parser: Mabel, Heir to Cragflame (BLB).
