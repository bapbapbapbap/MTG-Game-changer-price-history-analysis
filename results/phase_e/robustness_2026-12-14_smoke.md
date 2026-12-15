# Robustness (PREREG 24) — run 2026-12-14_smoke

Δ = 0.2263. All results carry the 19e flag (positive control failed validation). Readings: DEVIATIONS, clarifications 2026-12-14 (robustness). Intervals: 90% equal-tailed WCR (what H3, H4b and H6b read).

## Variants

| Variant | H_add / H_rem | H1 p | post_add (H3): b | WCR p | 90% | p(< Δ) | post_rem: b | H4 net: b | p | TOST Δ | H6 listed: b | p | p(< Δ) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 17 / 6 | 0.0648 | +0.0483 (+4.9%) | 0.3142 | [-0.0300, +0.1279] | 0.0005 | -0.1225 | -0.0127 | 0.8860 | True | +0.1004 (+10.6%) | 0.0504 | 0.0080 |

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
| add | RL | 0 | 2 | — | — | — | not run: needs >= 1 donor estimates and >= 1 treated card in the segment |
| add | nonRL | 3 | 1 | — | — | — | not run: needs >= 1 donor estimates and >= 1 treated card in the segment |
| rem | RL | 0 | 2 | — | — | — | not run: needs >= 1 donor estimates and >= 1 treated card in the segment |
| rem | nonRL | 3 | 1 | — | — | — | not run: needs >= 1 donor estimates and >= 1 treated card in the segment |
| h4 | RL | 0 | 2 | — | — | — | not run: needs >= 1 donor estimates and >= 1 treated card in the segment |
| h4 | nonRL | 3 | 1 | — | — | — | not run: needs >= 1 donor estimates and >= 1 treated card in the segment |
| h6 | RL | 0 | 2 | — | — | — | not run: needs >= 1 donor estimates and >= 1 treated card in the segment |
| h6 | nonRL | 3 | 1 | — | — | — | not run: needs >= 1 donor estimates and >= 1 treated card in the segment |
