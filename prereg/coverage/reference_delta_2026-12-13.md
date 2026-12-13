# Δ reference sample (2026-12-13)

PREREG 20. Frame `prereg/coverage/reference_frame_2026-12-13.csv`: 2,503 Goldfish paper non-foil printings of never-listed cards first printed ≥ 2024-02-01, current Goldfish price in [$1.23, $3,162.31] (13f, `step2_support_2026-12-05.json`). Seed = SHA-256 of the frame file: `bfb73c32f740c66e6ae888fa49fb486cb4a504b96a62db5423f192e3aca19440`.

- Sets read: 54 of 342 on Goldfish's index (0 without a card list); Scryfall set codes with eligible printings and no Goldfish match: 55 (CLU, FCLU, FFDN, FJ25, FMSC, FTLA, FTMC, HHO, JTLA, LMAR, MB2, MBC, NAC, NAU, PBIG, PBLB, PCEL, PDFT, PDSK, PECL, PEOE, PF24, PF25, PF26, PFDN, PFIN, PFRA, PH23, PIP, PJSC, PL26, PLST, PMEI, PMH3, PMKM, POTJ, PPRO, PSOS, PSPL, PSPM…)
- Eligible cards (Scryfall): 7,212; name clashes excluded: 52
- Walked 276 printings in seeded order; 200 with a Spread; 76 skipped (no Spread row or HTTP error, `reference_draw_2026-12-13.csv`)
- Spread vs (retail − highest buylist) ÷ retail, within 1.5 points: 181 of 200 (check only; Goldfish's Spread is the measure)

| | log points | ≈ % |
|---|---|---|
| **Δ** (median half-spread) | 0.2263 | 25.4% |
| Δ/2 | 0.1131 | 12.0% |
| 2Δ | 0.4526 | 57.2% |

Half-spread quartiles: 0.1567, 0.2263, 0.3425
