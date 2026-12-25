# The List Came Second

## Citation

Hadjiyanis, J. (2026). Commander's Game Changers List and Card Prices: A Preregistered Test. SocArXiv. https://doi.org/10.31235/osf.io/th5jr_v1

Preregistration: https://osf.io/2mucp

**Card prices before and after Commander's Game Changers list**

Jacob Hadjiyanis, December 2026 · [Read the paper (PDF)](paper/The-List-Came-Second-Hadjiyanis-2026.pdf) · [Preregistration](https://osf.io/2mucp)

This repository holds the plan, code and estimates behind the paper. The paper asks what being put on, or taken off, the
Commander *Game Changers* list does to the paper price of a Magic: The Gathering card.

- **Registered tests.** They did not show that the list moved prices, and they put the average rise below about 25%. The registered
  positive control failed, so every result comes from a method that did not pass its own validation.
- **Exploratory comparison, made after those results.** The listed cards had gained about as much on unlisted cards before the list
  existed as they did while they were on it.

## 1. Where things are

| Path | What |
|---|---|
| `paper/` | The paper (`paper.md`, PDF), its figures, and the script that checks its numbers against the results |
| `prereg/PREREG.md` | The plan, frozen December 6, 2026 (tag `prereg-v1`) and unchanged since |
| `prereg/DEVIATIONS.md` | Every departure, clarification and added analysis, dated, with what had been seen |
| `prereg/codebook.md` | Variable definitions |
| `prereg/knowledge-log.md` | Every price seen before the analysis |
| `prereg/coverage/` | What was collected, card by card: dates, counts and matches, no prices |
| `results/phase_e/` | Every estimate, as text (`.md`) and data (`.json`) |
| `analysis/`, `scrapers/` | Analysis and collection code |
| `data/membership/`, `data/supply/` | The list's history and reprint dates, with sources |
| `data/manifests/` | SHA-256 hashes of every raw file |

`CLAUDE.md`, `HANDOFF.md`, `STATUS.md` and `prereg/OPEN.md` are working notes, kept as a record. The paper is the place for results.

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
python analysis/e6.py                  # reprint history; fake dates by year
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
| Table 2, Figure 2 | `placebo_power.py`, `confirm.py`, `e4.py`, `e8.py` |
| Section 3.3, by year and first year | `e6.py`, `e9.py` |
| Table 3 | `e7.py` |
| Section 3.5 | `e5.py`, `e25_events.py` |
| Table A1 and the bounds in Appendix A | `robustness.py` |
| Appendix B | `e25_*.py`, `e6.py` |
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
study. To cite this work, see [`CITATION.cff`](CITATION.cff).
