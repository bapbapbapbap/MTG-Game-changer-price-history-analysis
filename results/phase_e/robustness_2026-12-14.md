# Robustness (PREREG 24) — run 2026-12-14

Δ = 0.2263. All results carry the 19e flag (positive control failed validation). Readings: DEVIATIONS, clarifications 2026-12-14 (robustness). Intervals: 90% equal-tailed WCR (what H3, H4b and H6b read).

## Variants

| Variant | H_add / H_rem | H1 p | post_add (H3): b | WCR p | 90% | p(< Δ) | post_rem: b | H4 net: b | p | TOST Δ | H6 listed: b | p | p(< Δ) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 17 / 6 | 0.0648 | +0.0483 (+4.9%) | 0.3142 | [-0.0300, +0.1279] | 0.0005 | -0.1225 | -0.0127 | 0.8860 | True | +0.1004 (+10.6%) | 0.0504 | 0.0080 |
| oct_ref_cut | 17 / 6 | 0.0558 | +0.0476 (+4.9%) | 0.3343 | [-0.0314, +0.1301] | 0.0007 | -0.1370 | — | — | — | — | — | — |
| no_next_list_cut | 42 / 58 | 0.1580 | +0.0473 (+4.8%) | 0.5155 | [-0.0637, +0.1706] | 0.0122 | -0.2470 | -0.1348 | 0.2488 | False | — | — | — |
| every_printing | 17 / 6 | 0.1248 | +0.0102 (+1.0%) | 0.7955 | [-0.0534, +0.0774] | 0.0000 | -0.0545 | -0.0236 | 0.8234 | False | +0.1646 (+17.9%) | 0.0014 | 0.1078 |
| plain_literal | 17 / 6 | 0.3588 | +0.0887 (+9.3%) | 0.0834 | [+0.0054, +0.1770] | 0.0063 | +0.0138 | +0.0717 | 0.5678 | False | +0.1475 (+15.9%) | 0.0093 | 0.0799 |
| plain_regular | 17 / 6 | 0.2421 | +0.0537 (+5.5%) | 0.2903 | [-0.0303, +0.1392] | 0.0010 | -0.0793 | +0.0245 | 0.7814 | True | +0.1300 (+13.9%) | 0.0091 | 0.0262 |
| unweighted | 17 / 6 | 0.0791 | +0.0454 (+4.6%) | 0.4315 | [-0.0452, +0.1533] | 0.0050 | -0.0750 | +0.0382 | 0.6094 | True | +0.0608 (+6.3%) | 0.3187 | 0.0035 |
| wing | 17 / 6 | 0.0765 | +0.0475 (+4.9%) | 0.3378 | [-0.0343, +0.1311] | 0.0008 | -0.1232 | -0.0145 | 0.8668 | True | +0.1052 (+11.1%) | 0.0438 | 0.0098 |
| pooled_segment | 17 / 6 | 0.0744 | +0.0715 (+7.4%) | 0.1371 | [-0.0072, +0.1527] | 0.0027 | -0.1266 | +0.0324 | 0.6871 | True | +0.1302 (+13.9%) | 0.0106 | 0.0285 |
| play60_dropped | 17 / 6 | 0.1712 | +0.0448 (+4.6%) | 0.4035 | [-0.0406, +0.1355] | 0.0010 | -0.1244 | — | — | — | +0.0938 (+9.8%) | 0.0775 | 0.0055 |
| play60_8wk | 17 / 6 | 0.0859 | +0.0491 (+5.0%) | 0.3095 | [-0.0300, +0.1309] | 0.0004 | -0.1224 | — | — | — | +0.1018 (+10.7%) | 0.0448 | 0.0090 |
| last_point | 17 / 6 | 0.0634 | +0.0513 (+5.3%) | 0.2916 | [-0.0286, +0.1352] | 0.0006 | -0.1289 | -0.0167 | 0.8482 | True | +0.1006 (+10.6%) | 0.0526 | 0.0084 |
| min80 | 17 / 6 | 0.0610 | +0.0480 (+4.9%) | 0.3193 | [-0.0324, +0.1295] | 0.0007 | -0.1254 | -0.0130 | 0.8808 | True | +0.1002 (+10.5%) | 0.0514 | 0.0059 |
| drop_sway | 17 / 6 | 0.1190 | +0.0483 (+4.9%) | 0.3237 | [-0.0328, +0.1294] | 0.0002 | -0.0759 | — | — | — | — | — | — |
| h4_no_short | — | — | — | — | — | — | — | +0.0096 | 0.9353 | True | — | — | — |
| launch_added | 10 / 6 | 0.1122 | +0.0689 (+7.1%) | 0.0423 | [+0.0127, +0.1247] | 0.0000 | -0.1233 | — | — | — | — | — | — |
| h6_no_launch | — | — | — | — | — | — | — | — | — | — | +0.0667 (+6.9%) | 0.4013 | 0.0350 |

Reproduction check (`base` vs `confirmatory_2026-12-14.json`): identical estimates

## Δ/2 and 2Δ (from the confirmatory run)

| Test | Δ/2 | Δ | 2Δ |
|---|---|---|---|
| H3 p(post_add < bound) | 0.0940 | 0.0007 | 0.0000 |
| H4b equivalent | False | True | True |
| H6b p(listed < bound) | 0.4015 | 0.0074 | 0.0000 |

H6 by cohort: see confirmatory report (estimates).

## Rambachan & Roth (2023) relative magnitudes, pooled post effect relative to week −1

Plug-in bound: B = M̄ × (largest pre-period step) × mean(j + 1) over post weeks j; robust interval = WCR 95% interval widened by B (DEVIATIONS reading).

| Direction | H | θ (post − week −1) | 95% | max pre step | M̄ | bound | identified set | robust 95% |
|---|---|---|---|---|---|---|---|---|
| add | 17 | +0.0224 | [-0.0381, +0.0820] | 0.0171 | 0.5 | 0.0770 | [-0.0546, +0.0994] | [-0.1151, +0.1590] |
| add | 17 | +0.0224 | [-0.0381, +0.0820] | 0.0171 | 1.0 | 0.1539 | [-0.1315, +0.1763] | [-0.1920, +0.2359] |
| rem | 6 | -0.0125 | [-0.0785, +0.0506] | 0.1719 | 0.5 | 0.3009 | [-0.3134, +0.2884] | [-0.3794, +0.3515] |
| rem | 6 | -0.0125 | [-0.0785, +0.0506] | 0.1719 | 1.0 | 0.6018 | [-0.6143, +0.5893] | [-0.6803, +0.6524] |

## Placebo-permutation inference (each donor in turn as a fake treated card)

Per segment with J ≥ 39: mean of the real cards' single-card estimates against 9,999 same-size random subsets of the donors' single-card estimates; two-sided on |mean|.

| Test | Segment | Treated | J | Real mean | Donor mean | Donor SD | Permutation p |
|---|---|---|---|---|---|---|---|
| add | RL | 3 | 40 | +0.0317 | -0.0031 | 0.3346 | 0.8795 |
| add | nonRL | 15 | 70 | +0.0519 | -0.0099 | 0.2498 | 0.3757 |
| rem | RL | 0 | 40 | — | — | — | not run: needs >= 39 donor estimates and >= 1 treated card in the segment |
| rem | nonRL | 9 | 67 | -0.1234 | -0.0017 | 0.3046 | 0.1896 |
| h4 | RL | 0 | 39 | — | — | — | not run: needs >= 39 donor estimates and >= 1 treated card in the segment |
| h4 | nonRL | 10 | 65 | -0.0033 | -0.0063 | 0.3492 | 0.9764 |
| h6 | RL | 10 | 40 | +0.2105 | -0.0042 | 0.3500 | 0.0213 |
| h6 | nonRL | 48 | 70 | +0.0656 | -0.0092 | 0.3339 | 0.0209 |
