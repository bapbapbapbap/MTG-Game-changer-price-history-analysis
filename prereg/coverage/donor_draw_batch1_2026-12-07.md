# Donor draw, batch 1 (2026-12-07)

PREREG 13g. Frame `donor_frame_2026-12-06.csv` (sha256 = seed `a08f8edd20534dd458171365fe5cd9eb92aa01384c950ad058cd5dc3f998dbf0`); Scryfall bulk 2026-12-06 (sha256 `6fc6ba6283eca6f48c7493cd11dca31a394698c0b2264516dc41557e11058c7c`);
step 2 `step2_support_2026-12-05.json`. Screen: median Scryfall `prices.usd` over legal paper non-foil printings ≥ $0.00
(e^F × (1 − d)). Order within a cell: SHA-256(seed + oracle_id). Scryfall prices are used for the screen
and the cell only and are not published (13g).

| Segment | Screen pass | Below screen | No price |
|---|---|---|---|
| RL | 525 | 0 | 0 |
| nonRL | 24,965 | 0 | 70 |

| Segment | Cell | Treated card-stacks | Allocated | Eligible in cell | Drawn |
|---|---|---|---|---|---|
| RL | 0 | 2 | 10 | 475 | 10 |
| RL | 1 | 2 | 10 | 17 | 10 |
| RL | 2 | 2 | 10 | 13 | 10 |
| RL | 3 | 2 | 10 | 16 | 10 |
| RL | 4 | 2 | 10 | 4 | 4 |
| nonRL | 0 | 12 | 10 | 24005 | 10 |
| nonRL | 1 | 12 | 10 | 514 | 10 |
| nonRL | 2 | 11 | 10 | 209 | 10 |
| nonRL | 3 | 11 | 10 | 137 | 10 |
| nonRL | 4 | 11 | 10 | 100 | 10 |

Cells short of their allocation: [('RL', 4, 6)].

Next: Goldfish scrape of the drawn names, Scryfall map, eBay links (HANDOFF); then the clean-donor
count per segment, stack and cohort decides top-ups (target J ≥ 39).
