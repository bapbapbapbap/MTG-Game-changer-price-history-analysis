# Item 25, PriceCharting pair (exploratory) — run 2026-12-15

Exploratory (PREREG 25; DEVIATIONS clarifications 2026-12-14). Source: PriceCharting (https://www.pricecharting.com), realized sales; MTGGoldfish. No prices.

## 1. Measurement check: Goldfish weekly vs. PriceCharting ungraded sales (Game Changers' panel printings)

| Venue | Printing-weeks | Printings | Mean log PC−GF | Median | Median abs | Within-printing r | Slope (CR1 95%) |
|---|---|---|---|---|---|---|---|
| all | 6486 | 250 | -0.141 (-13.2%) | -0.110 | 0.156 | 0.394 | 0.601 [0.518, 0.684] |
| ebay | 4608 | 249 | -0.154 (-14.3%) | -0.137 | 0.198 | 0.384 | 0.599 [0.510, 0.687] |
| tcgplayer | 2787 | 218 | -0.109 (-10.3%) | -0.085 | 0.112 | 0.238 | 0.425 [0.233, 0.616] |

## 2. Outlier printings (13c): sale-level model, under-cap tabs

Units (product × tab): 105; cards: {'gc': 19, 'donor': 8}; sales by group and period: {'donor_after': 55, 'donor_before': 16, 'gc_after': 179, 'gc_before': 61}

| Sample | b listed | % | p (WCR) | 95% | sales (listed) | G |
|---|---|---|---|---|---|---|
| all | +0.2136 | +23.8% | 0.2540 | [-0.1265, +0.7408] | 311 (148) | 27 |
| gc_only | +0.0665 | +6.9% | 0.6583 | [-0.2301, +0.7698] | 240 (148) | 19 |
