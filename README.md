# Commander's Game Changers List and Card Prices

**A preregistered test** · Jacob Hadjiyanis · December 2026

[**Paper (PDF)**](paper/Game-Changers-and-Card-Prices-Hadjiyanis-2026.pdf) ·
[Preprint on SocArXiv](https://osf.io/preprints/socarxiv/th5jr_v1) (in moderation) ·
[Preregistration on OSF](https://osf.io/2mucp) · [Summary for language models](llms.txt) · License [CC BY 4.0](LICENSE)

**Does being on the Commander *Game Changers* list change a Magic: The Gathering card's paper price?** This study does not
settle it. Listed cards were compared with 124 randomly drawn unlisted cards, under a plan frozen before any outcome was analyzed.

- **No effect detected.** The effect of an addition (+4.9%), the net change for cards added then removed (−1.3%) and the difference
  over a card's whole time on the list (+10.6%, p = 0.051) were each smaller than the smallest effect of interest (+25.4%), and
  none differed from zero.
- **The method failed its own check.** Reprints of comparison cards did not show the expected price drop, so nothing shows these
  prices would register an effect of that size. Every result carries that caveat.
- **Where an effect could hide.** Effects below about 14% to 21% (41% to 76% for removals), effects on what cards actually sell
  for, and a pattern the listed cards already showed before the list existed (+8.5% at fake dates), which the design cannot
  separate from the label.
- **What it would take.** Sales records by card and week, which eBay and TCGplayer do not release; more changes to the list; and
  cards listed by some rule other than Wizards' choice.

## 1. Where things are

| Path | What |
|---|---|
| `paper/` | The paper (`paper.md`; the PDF is the version submitted to SocArXiv), its figures, and the script that checks its numbers against the results |
| `prereg/PREREG.md` | The plan, frozen December 6, 2026 (tag `prereg-v1`) and unchanged since |
| `prereg/DEVIATIONS.md` | Every departure, clarification and added analysis, dated, with what had been seen |
| `prereg/codebook.md` | Variable definitions |
| `prereg/knowledge-log.md` | Every price seen before the analysis |
| `prereg/coverage/` | What was collected, card by card: dates, counts and matches, no prices |
| `results/phase_e/` | Every estimate, as text (`.md`) and data (`.json`) |
| `analysis/`, `scrapers/` | Analysis and collection code |
| `data/membership/`, `data/supply/` | The list's history and reprint dates, with sources |
| `data/manifests/` | SHA-256 hashes of every raw file |

`notes/` (handoff log and workstreams), `CLAUDE.md` (the AI assistant's working rules, cited by the plan) and `prereg/OPEN.md` are
working notes, kept as a record. The paper is the place for results.

## 2. Data availability

**The price and sales data are not here.** They belong to their sources, whose terms do not allow them to be passed on. The code that
collected them is here, so they can be collected again, and the hashes show that the files used were not changed afterward.
`docs/source-terms.md` records the terms that were read.

| Source | Used for | How to get it | In this repository |
|---|---|---|---|
| [MTGGoldfish](https://www.mtggoldfish.com) | Daily paper prices, the main outcome; store spreads for Δ | `scrapers/goldfish.py`, `reference_sample.py` | Dates and counts |
| [Scryfall](https://scryfall.com/docs/api/bulk-data) | Card and printing facts, release and preview dates | `scrapers/donor_frame.py`, `reveal_dates.py`, `map_scryfall.py` | Derived tables |
| [MTGTop8](https://www.mtgtop8.com) | Play in 60-card formats | `scrapers/mtgtop8.py` | Counts |
| [eBay Product Research](https://www.ebay.com/sh/research) | Weekly sales counts, exploratory | By hand, with a seller account: links from `scrapers/ebay_links.py`, saved pages read by `ebay_parse.py`. Automated access is forbidden | Dates and counts |
| [PriceCharting](https://www.pricecharting.com) | Individual sales, exploratory | `scrapers/pricecharting.py` | Product matches and counts |
| [MTGJSON](https://mtgjson.com) | Booster contents, exploratory | `scrapers/mtgjson_sets.py` | Derived odds |
| Wizards of the Coast announcements | The list's history | Links in `data/membership/timeline.csv` | Complete |

The main prices were collected on December 5, 2026, which is the end of the data. A new collection will not match the hashes, because
pages change and eBay shows only the last three years.

## 3. Requirements

Python 3.13 or later, with `pip install -r requirements.txt`. The analysis was run on a Windows laptop with Python 3.14.2. The numpy
version on that machine was not recorded. The raw data take up about 11 GB.

## 4. Reproducing the paper

Run everything from the top folder.

**A. From the estimates, without any price data.** This works on a fresh copy and takes a few minutes.

```
python paper/check_numbers.py          # tables and listed numbers in the paper against results/phase_e/
python paper/make_figures.py           # Figures 1 and 2
python analysis/e6.py                  # reprint history; fake dates by year (writes a copy dated today; only the date differs)
python analysis/e8.py                  # intervals in Table 2
python analysis/e9.py                  # average over the first year
python analysis/tests/test_estimate.py # the estimator against a brute-force version
```

**B. From the raw data.** This needs the data in section 2. Each script's opening note gives its inputs and options.

1. *Collect the listed cards:* `goldfish.py`, then `map_scryfall.py`. The comparison pool (`donor_frame.py`) and the reprint dates
   (`reveal_dates.py`) are already in `prereg/coverage/`. Do not rebuild the pool: its hash is the seed of the random draw.
2. *Draw the comparison cards:* `analysis/floor_strata.py`, `donor_draw.py`, `clean_donors.py`. Collect them as in step 1.
3. *Collect the rest:* `mtgtop8.py cards`, `decks`, `cards-early`, `decks-early`, then `reference_sample.py`. `verify_data.py` checks
   files against the hashes.
4. *Analyze, in the registered order:* `positive_control.py`, `placebo_power.py`, `confirm.py`, `robustness.py` (overnight).
5. *Added and exploratory analyses:* `pc_explore.py`, `pc_e2.py`, `e4.py` to `e9.py`, and the `e25_*.py` scripts.

**Which script makes what**

| In the paper | Script |
|---|---|
| Section 2.7, Δ | `scrapers/reference_sample.py` |
| Section 3.1 | `positive_control.py`, `pc_explore.py`, `pc_e2.py` |
| Table 1, Figure 1, Table A2 | `confirm.py` |
| Sections 4.1 and 4.4, Table B1, Figure 2 | `placebo_power.py`, `confirm.py`, `e4.py`, `e8.py` |
| Appendix B.1, by year and first year | `e6.py`, `e9.py` |
| Table B2 | `e7.py` |
| Section 4.2 | `e5.py`, `e25_events.py` |
| Table A1 and the bounds in Appendix A | `robustness.py` |
| Appendix B.3 | `e25_*.py`, `e6.py` |
| Appendix C | `confirm.py`, `prereg/coverage/` |
| Appendix D | `prereg/DEVIATIONS.md` |

## 5. Known gaps

- Part B cannot be run from this repository alone, for the reason in section 2.
- The 60-card play data for Lightning Bolt are incomplete. They matter only to one exploratory reprint comparison (Appendix B).

## 6. AI assistance, license and citation

Claude (Anthropic) helped design the study, wrote the code and drafted the text under the author's direction. The paper gives the full
statement.

© 2026 Jacob Hadjiyanis. Licensed under [CC BY 4.0](LICENSE). The license covers this repository's own text, code and estimates. It does
not cover data or names that belong to others. Magic: The Gathering is a trademark of Wizards of the Coast, which had no part in this
study. To cite this work, cite the paper; [`CITATION.cff`](CITATION.cff) has the details, and GitHub's "Cite this repository" button reads it.
