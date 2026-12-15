# Item 25, PriceCharting pair (exploratory) — run 2026-12-15

Exploratory (PREREG 25; DEVIATIONS clarifications 2026-12-14). Source: PriceCharting (https://www.pricecharting.com), realized sales; MTGGoldfish. No prices.

## 1. Measurement check: Goldfish weekly vs. PriceCharting ungraded sales (Game Changers' panel printings)

| Venue | Printing-weeks | Printings | Mean log PC−GF | Median | Median abs | Within-printing r | Slope (CR1 95%) |
|---|---|---|---|---|---|---|---|
| all | 8419 | 322 | -0.152 (-14.1%) | -0.113 | 0.160 | 0.344 | 0.501 [0.293, 0.709] |
| ebay | 5824 | 321 | -0.166 (-15.3%) | -0.146 | 0.212 | 0.370 | 0.548 [0.424, 0.673] |
| tcgplayer | 3758 | 287 | -0.118 (-11.1%) | -0.083 | 0.110 | 0.142 | 0.237 [-0.133, 0.606] |

## 2. Outlier printings (13c): sale-level model, under-cap tabs

Units (product × tab): 129; cards: {'gc': 21, 'donor': 13}; sales by group and period: {'donor_after': 73, 'donor_before': 19, 'gc_after': 189, 'gc_before': 76}

| Sample | b listed | % | p (WCR) | 95% | sales (listed) | G |
|---|---|---|---|---|---|---|
| all | +0.1905 | +21.0% | 0.1861 | [-0.0779, +0.6042] | 357 (158) | 34 |
| gc_only | +0.0445 | +4.5% | 0.6732 | [-0.1972, +0.6188] | 265 (158) | 21 |
