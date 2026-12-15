# Confirmatory tests — run 2026-12-14

PREREG 19a–c2 and 22 (prereg-v1). Script `analysis/confirm.py`. Clustered by card; WCR bootstrap, Webb, 9,999 draws; 95% intervals from the two-sided test, 90% equal-tailed from the one-sided tests.

> **Flag (19e):** the positive control failed validation. These results come from a pipeline that did not recover a reprint effect (`positive_control_*.md`; exploratory diagnostics E1, E2).

Δ = 0.2263 log points (+25.4%). List events read: 2025-02-11, 2025-04-22, 2025-10-21, 2026-02-09, 2026-12-14. Stack horizons {'apr25': 17, 'oct25': 6, 'feb26': 35}; H_add = 17, H_rem = 6.

## H1 — does status matter at all (model b)

Joint Wald on 9 Post terms and interactions: 89.325, WCR p = **0.0671**.

## Model (b) terms

| Term | b | % | CR1 se | WCR p | 95% | 90% | Treated clusters |
|---|---|---|---|---|---|---|---|
| lead_add | +0.0064 | +0.6% | 0.0361 | 0.8636 | [-0.0682, +0.0817] | [-0.0579, +0.0686] | 18 |
| post_add | +0.0483 | +4.9% | 0.0442 | 0.3199 | [-0.0459, +0.1458] | [-0.0305, +0.1299] | 18 |
| post_add_x_preprice | +0.0436 | +4.5% | 0.0288 | 0.2935 | [-0.0568, +0.1156] | [-0.0349, +0.1048] | 18 |
| post_add_x_foil | -0.0549 | -5.3% | 0.0345 | 0.1464 | [-0.1340, +0.0222] | [-0.1193, +0.0078] | 18 |
| post_add_x_rl | -0.1822 | -16.7% | 0.1108 | 0.2199 | [-0.4352, +0.1214] | [-0.3808, +0.0737] | 18 |
| post_add_x_p60pre | -0.3475 | -29.4% | 0.0526 | 0.0952 | [-0.6609, +0.1107] | [-0.5376, -0.0036] | 18 |
| lead_rem | -0.0532 | -5.2% | 0.0465 | 0.2919 | [-0.1580, +0.0553] | [-0.1386, +0.0322] | 9 |
| post_rem | -0.1225 | -11.5% | 0.0672 | 0.1373 | [-0.2997, +0.0396] | [-0.2591, +0.0129] | 9 |
| post_rem_x_preprice | +0.1474 | +15.9% | 0.0769 | 0.1716 | [-0.1178, +0.3800] | [-0.0338, +0.3458] | 9 |
| post_rem_x_foil | -0.0486 | -4.7% | 0.0612 | 0.4616 | [-0.1913, +0.1072] | [-0.1594, +0.0704] | 9 |
| post_rem_x_p60pre | +8.8802 | +718701.5% | 9.4870 | 0.3903 | [-18.9094, +53.1035] | [-9.0561, +44.0045] | 9 |

Moderators: add: preprice — centred at treated mean 3.0649, foil — centred at treated mean 0.3692, rl — centred at treated mean 0.1784, p60pre — centred at treated mean 0.0910; rem: preprice — centred at treated mean 2.4185, foil — centred at treated mean 0.4795, rl — not estimable: treated cards per level {0.0: 9, 1.0: 0} (19b rule: >= 2 each), p60pre — centred at treated mean 0.0030

## H3 — no clear positive addition effect (Post_add < +Δ, one-sided)

p at Δ/2 = 0.0940; at Δ = **0.0007**; at 2Δ = 0.0000. Supported at a level when p < .05 (90% upper bound below it).

## H4 — reversal (model c)

Cohorts: h4:apr25>oct25, h4:launch>apr25, h4:launch>oct25.

Net (Treat × PostRemoval) = -0.0127 (-1.3%), CR1 se 0.0805; **H4a** WCR p = 0.8821; 95% [-0.1979, +0.1815]; 90% [-0.1587, +0.1379].

**H4b** (TOST): half_delta: p_upper 0.0775, p_lower 0.1166, equivalent = False; delta: p_upper 0.0136, p_lower 0.0150, equivalent = True; two_delta: p_upper 0.0002, p_lower 0.0012, equivalent = True

## H6 — the whole listing (model c2)

| Term | b | % | CR1 se | WCR p | 95% | 90% | Treated clusters |
|---|---|---|---|---|---|---|---|
| treat_x_listed | +0.1004 | +10.6% | 0.0495 | 0.0513 | [-0.0008, +0.2004] | [+0.0166, +0.1847] | 58 |
| listed_x_preprice | -0.0437 | -4.3% | 0.0374 | 0.3043 | [-0.1437, +0.0426] | [-0.1254, +0.0283] | 58 |
| listed_x_foil | +0.0069 | +0.7% | 0.0273 | 0.7982 | [-0.0486, +0.0608] | [-0.0389, +0.0525] | 58 |
| listed_x_rl | +0.2738 | +31.5% | 0.1533 | 0.1033 | [-0.0566, +0.6449] | [-0.0029, +0.5824] | 58 |
| listed_x_p60pre | -0.1465 | -13.6% | 0.0808 | 0.1680 | [-0.3904, +0.1273] | [-0.3451, +0.0589] | 58 |

**H6a**: p = 0.0513. **H6b** (< +Δ): p at Δ/2 = 0.4015; Δ = 0.0074; 2Δ = 0.0000.

Moderators: preprice — centred at treated mean 3.7134, foil — centred at treated mean 0.3744, rl — centred at treated mean 0.2361, p60pre — centred at treated mean 0.1574

By cohort (estimates): listed_apr25 +0.0746 [-0.0869, +0.2379]; listed_feb26 -0.0723 [-13.8794, +13.7757]; listed_launch +0.1272 [+0.0110, +0.2415]

By months since listing (estimates): month 0: +0.054 [-0.0092, +0.1167]; month 1: +0.095 [+0.0229, +0.1670]; month 2: +0.095 [+0.0164, +0.1746]; month 3: +0.085 [-0.0024, +0.1736]; month 4: +0.069 [-0.0308, +0.1687]; month 5: +0.085 [-0.0284, +0.1963]; month 6: +0.096 [-0.0178, +0.2105]; month 7: +0.098 [-0.0156, +0.2116]; month 8: +0.091 [-0.0262, +0.2114]; month 9: +0.105 [-0.0112, +0.2235]; month 10: +0.129 [-0.0050, +0.2635]; month 11: +0.130 [-0.0123, +0.2738]; month 12: +0.155 [+0.0097, +0.3019]; month 13: +0.185 [+0.0374, +0.3349]; month 14: +0.165 [+0.0165, +0.3142]; month 15: +0.169 [+0.0227, +0.3162]; month 16: +0.153 [+0.0070, +0.2994]; month 17: +0.132 [-0.0148, +0.2782]; month 18: +0.124 [-0.0263, +0.2762]; month 19: +0.112 [-0.0439, +0.2677]; month 20: +0.073 [-0.1006, +0.2452]; month 21: +0.069 [-0.0968, +0.2342]

## H2 — heterogeneity (Benjamini–Hochberg, q = .05, across models b and c2)

| Term | WCR p | BH-adjusted | Rejected |
|---|---|---|---|
| post_add_x_preprice | 0.2935 | 0.4185 | False |
| post_add_x_foil | 0.1464 | 0.3776 | False |
| post_add_x_rl | 0.2199 | 0.4032 | False |
| post_add_x_p60pre | 0.0952 | 0.3776 | False |
| post_rem_x_preprice | 0.1716 | 0.3776 | False |
| post_rem_x_foil | 0.4616 | 0.5078 | False |
| post_rem_x_p60pre | 0.3903 | 0.4771 | False |
| listed_x_preprice | 0.3043 | 0.4185 | False |
| listed_x_foil | 0.7982 | 0.7982 | False |
| listed_x_rl | 0.1033 | 0.3776 | False |
| listed_x_p60pre | 0.1680 | 0.3776 | False |

## E3 (exploratory) — Post − Lead in model (b)

- add: +0.0418 (+4.3%), se 0.0324, WCR p 0.2102, 95% [-0.0241, +0.1073]
- rem: -0.0693 (-6.7%), se 0.0465, WCR p 0.2155, 95% [-0.1862, +0.0421]

## Model (a) — event time (estimates; leads are a diagnostic, not a gate)

Joint leads, add: Wald 18.697 on 9, WCR p 0.1073
Joint leads, rem: Wald 18.948 on 9, WCR p 0.3297

| Term | b | % | 95% |
|---|---|---|---|
| add_k-9 | -0.0043 | -0.4% | [-0.0598, +0.0500] |
| add_k-8 | +0.0039 | +0.4% | [-0.0580, +0.0655] |
| add_k-7 | -0.0081 | -0.8% | [-0.0869, +0.0696] |
| add_k-6 | -0.0044 | -0.4% | [-0.0900, +0.0786] |
| add_k-5 | +0.0127 | +1.3% | [-0.0648, +0.0908] |
| add_k-4 | +0.0013 | +0.1% | [-0.0756, +0.0772] |
| add_k-3 | +0.0121 | +1.2% | [-0.0775, +0.1019] |
| add_k-2 | +0.0231 | +2.3% | [-0.0610, +0.1072] |
| add_k-1 | +0.0263 | +2.7% | [-0.0610, +0.1138] |
| add_k+0 | +0.0385 | +3.9% | [-0.0472, +0.1232] |
| add_k+1 | +0.0404 | +4.1% | [-0.0466, +0.1272] |
| add_k+2 | +0.0542 | +5.6% | [-0.0349, +0.1430] |
| add_k+3 | +0.0651 | +6.7% | [-0.0289, +0.1576] |
| add_k+4 | +0.0558 | +5.7% | [-0.0432, +0.1544] |
| add_k+5 | +0.0693 | +7.2% | [-0.0296, +0.1680] |
| add_k+6 | +0.0651 | +6.7% | [-0.0342, +0.1638] |
| add_k+7 | +0.0529 | +5.4% | [-0.0517, +0.1573] |
| add_k+8 | +0.0514 | +5.3% | [-0.0514, +0.1538] |
| add_k+9 | +0.0389 | +4.0% | [-0.0647, +0.1433] |
| add_k+10 | +0.0343 | +3.5% | [-0.0828, +0.1526] |
| add_k+11 | +0.0401 | +4.1% | [-0.0741, +0.1533] |
| add_k+12 | +0.0274 | +2.8% | [-0.0897, +0.1444] |
| add_k+13 | +0.0276 | +2.8% | [-0.0914, +0.1457] |
| add_k+14 | +0.0428 | +4.4% | [-0.0793, +0.1655] |
| add_k+15 | +0.0605 | +6.2% | [-0.0654, +0.1872] |
| add_k+16 | +0.0635 | +6.6% | [-0.0647, +0.1944] |
| add_k+17 | -0.0346 | -3.4% | [-13.2365, +13.2143] |
| add_k+18 | -0.0338 | -3.3% | [-12.8180, +13.1044] |
| add_k+19 | -0.0330 | -3.2% | [-12.5009, +12.8280] |
| add_k+20 | -0.0316 | -3.1% | [-12.4636, +12.7085] |
| add_k+21 | -0.0335 | -3.3% | [-12.2600, +12.1929] |
| add_k+22 | -0.0333 | -3.3% | [-12.7007, +13.2516] |
| add_k+23 | -0.0221 | -2.2% | [-12.8548, +13.0806] |
| add_k+24 | -0.0084 | -0.8% | [-12.6218, +13.2399] |
| add_k+25 | -0.0011 | -0.1% | [-12.9459, +13.5741] |
| add_k+26 | -0.0098 | -1.0% | [-13.2323, +13.7111] |
| add_k+27 | -0.0079 | -0.8% | [-12.7108, +13.2738] |
| add_k+28 | -0.0015 | -0.2% | [-12.6663, +13.1630] |
| add_k+29 | -0.0195 | -1.9% | [-12.9198, +13.3459] |
| add_k+30 | -0.0258 | -2.6% | [-13.7638, +14.5242] |
| add_k+31 | -0.0322 | -3.2% | [-14.4529, +15.4085] |
| add_k+32 | -0.0330 | -3.2% | [-14.2571, +15.0933] |
| add_k+33 | -0.0424 | -4.2% | [-14.1519, +14.7027] |
| add_k+34 | +0.0027 | +0.3% | [-18.9524, +21.3202] |
| rem_k-9 | +0.0854 | +8.9% | [-0.1195, +0.4201] |
| rem_k-8 | +0.0967 | +10.2% | [-0.1272, +0.4608] |
| rem_k-7 | -0.0753 | -7.3% | [-0.1641, +0.0138] |
| rem_k-6 | -0.0778 | -7.5% | [-0.1717, +0.0163] |
| rem_k-5 | -0.0869 | -8.3% | [-0.1807, +0.0072] |
| rem_k-4 | -0.0962 | -9.2% | [-0.1980, +0.0085] |
| rem_k-3 | -0.1051 | -10.0% | [-0.2058, -0.0014] |
| rem_k-2 | -0.1141 | -10.8% | [-0.2147, -0.0103] |
| rem_k-1 | -0.1104 | -10.5% | [-0.2279, +0.0117] |
| rem_k+0 | -0.1217 | -11.5% | [-0.2716, +0.0230] |
| rem_k+1 | -0.1093 | -10.4% | [-0.2786, +0.0635] |
| rem_k+2 | -0.1132 | -10.7% | [-0.2861, +0.0670] |
| rem_k+3 | -0.1204 | -11.3% | [-0.2933, +0.0609] |
| rem_k+4 | -0.1265 | -11.9% | [-0.3057, +0.0519] |
| rem_k+5 | -0.1464 | -13.6% | [-0.3168, +0.0172] |

## Sample

| Unit | Card | Change | Fate | Pre weeks | Post/listed weeks |
|---|---|---|---|---|---|
| apr25 | Aura Shards | add | in | 52 | 17 |
| apr25 | Consecrated Sphinx | add | in | 52 | 17 |
| apr25 | Crop Rotation | add | in | 52 | 17 |
| apr25 | Deflecting Swat | add | in | 52 | 17 |
| apr25 | Field of the Dead | add | in | 52 | 17 |
| apr25 | Food Chain | add | in | 52 | 17 |
| apr25 | Gamble | add | in | 52 | 7 |
| apr25 | Humility | add | in | 52 | 17 |
| apr25 | Intuition | add | in | 52 | 17 |
| apr25 | Mishra's Workshop | add | in | 52 | 17 |
| apr25 | Narset, Parter of Veils | add | in | 24 | 17 |
| apr25 | Natural Order | add | in | 24 | 17 |
| apr25 | Necropotence | add | in | 52 | 17 |
| apr25 | Notion Thief | add | in | 52 | 17 |
| apr25 | Orcish Bowmasters | add | in | 52 | 17 |
| apr25 | Seedborn Muse | add | supply_overlaps_event_or_lead | 0 | 17 |
| apr25 | Teferi's Protection | add | in | 52 | 17 |
| apr25 | Trinisphere | remove | pre_window_under_9_weeks | 1 | 17 |
| apr25 | Trouble in Pairs | remove | pre_window_under_9_weeks | 1 | 17 |
| apr25 | Worldly Tutor | add | in | 52 | 7 |
| apr25 | (donors) |  | {'outside_common_support': 13, 'clean': 104, 'supply_overlaps_event_or_lead': 4, 'pre_window_under_9_weeks': 2, 'no_pre_price': 1} |  |  |
| oct25 | Deflecting Swat | remove | supply_overlaps_event_or_lead | 17 | 6 |
| oct25 | Expropriate | remove | in | 27 | 6 |
| oct25 | Food Chain | remove | in | 17 | 6 |
| oct25 | Jin-Gitaxias, Core Augur | remove | in | 27 | 6 |
| oct25 | Kinnan, Bonder Prodigy | remove | in | 27 | 6 |
| oct25 | Sway of the Stars | remove | in | 17 | 6 |
| oct25 | Urza, Lord High Artificer | remove | in | 27 | 6 |
| oct25 | Vorinclex, Voice of Hunger | remove | in | 27 | 6 |
| oct25 | Winota, Joiner of Forces | remove | in | 27 | 6 |
| oct25 | Yuriko, the Tiger's Shadow | remove | in | 27 | 6 |
| oct25 | (donors) |  | {'outside_common_support': 13, 'clean': 107, 'supply_overlaps_event_or_lead': 3, 'no_pre_price': 1} |  |  |
| feb26 | Farewell | add | in | 21 | 35 |
| feb26 | (donors) |  | {'outside_common_support': 13, 'clean': 106, 'supply_overlaps_event_or_lead': 4, 'no_pre_price': 1} |  |  |
| h4:launch>apr25 | Trinisphere | add>remove | in | 52 | 17 |
| h4:launch>apr25 | Trouble in Pairs | add>remove | in | 39 | 17 |
| h4:launch>apr25 | (donors) |  | {'addition_supply_overlaps_event_or_lead': 6, 'clean': 104, 'removal_supply_overlaps_event_or_lead': 1, 'addition_outside_common_support': 12, 'addition_no_pre_price': 1} |  |  |
| h4:launch>oct25 | Expropriate | add>remove | in | 52 | 6 |
| h4:launch>oct25 | Jin-Gitaxias, Core Augur | add>remove | in | 52 | 6 |
| h4:launch>oct25 | Kinnan, Bonder Prodigy | add>remove | in | 52 | 6 |
| h4:launch>oct25 | Urza, Lord High Artificer | add>remove | in | 14 | 6 |
| h4:launch>oct25 | Vorinclex, Voice of Hunger | add>remove | in | 52 | 6 |
| h4:launch>oct25 | Winota, Joiner of Forces | add>remove | in | 52 | 6 |
| h4:launch>oct25 | Yuriko, the Tiger's Shadow | add>remove | in | 52 | 6 |
| h4:launch>oct25 | (donors) |  | {'addition_supply_overlaps_event_or_lead': 6, 'clean': 102, 'removal_supply_overlaps_event_or_lead': 3, 'addition_outside_common_support': 12, 'addition_no_pre_price': 1} |  |  |
| h4:apr25>oct25 | Deflecting Swat | add>remove | removal_supply_overlaps_event_or_lead | 52 | 6 |
| h4:apr25>oct25 | Food Chain | add>remove | in | 52 | 6 |
| h4:apr25>oct25 | (donors) |  | {'addition_outside_common_support': 13, 'clean': 102, 'addition_supply_overlaps_event_or_lead': 4, 'addition_pre_window_under_9_weeks': 2, 'addition_no_pre_price': 1, 'removal_supply_overlaps_event_or_lead': 2} |  |  |
| h4:apr25>dec26 | Consecrated Sphinx | add>remove | removal_after_data_end | 0 | 0 |
| h6:launch | Ad Nauseam | add | in | 52 | 94 |
| h6:launch | Ancient Tomb | add | in | 52 | 94 |
| h6:launch | Bolas's Citadel | add | in | 14 | 94 |
| h6:launch | Chrome Mox | add | in | 52 | 94 |
| h6:launch | Cyclonic Rift | add | in | 43 | 94 |
| h6:launch | Demonic Tutor | add | in | 52 | 94 |
| h6:launch | Drannith Magistrate | add | in | 52 | 29 |
| h6:launch | Enlightened Tutor | add | in | 52 | 17 |
| h6:launch | Expropriate | add | in | 52 | 27 |
| h6:launch | Fierce Guardianship | add | in | 52 | 17 |
| h6:launch | Force of Will | add | in | 52 | 94 |
| h6:launch | Gaea's Cradle | add | in | 52 | 94 |
| h6:launch | Glacial Chasm | add | in | 52 | 94 |
| h6:launch | Grand Arbiter Augustin IV | add | in | 52 | 94 |
| h6:launch | Grim Monolith | add | in | 52 | 94 |
| h6:launch | Imperial Seal | add | in | 52 | 94 |
| h6:launch | Jeska's Will | add | in | 39 | 94 |
| h6:launch | Jin-Gitaxias, Core Augur | add | in | 52 | 27 |
| h6:launch | Kinnan, Bonder Prodigy | add | in | 52 | 27 |
| h6:launch | Lion's Eye Diamond | add | in | 52 | 94 |
| h6:launch | Mana Vault | add | in | 52 | 94 |
| h6:launch | Mox Diamond | add | in | 52 | 94 |
| h6:launch | Mystical Tutor | add | in | 52 | 17 |
| h6:launch | Opposition Agent | add | in | 52 | 94 |
| h6:launch | Rhystic Study | add | in | 52 | 94 |
| h6:launch | Serra's Sanctum | add | in | 52 | 94 |
| h6:launch | Smothering Tithe | add | in | 52 | 94 |
| h6:launch | Survival of the Fittest | add | in | 52 | 94 |
| h6:launch | Tergrid, God of Fright // Tergrid's Lantern | add | in | 52 | 94 |
| h6:launch | Thassa's Oracle | add | in | 14 | 94 |
| h6:launch | The One Ring | add | in | 52 | 65 |
| h6:launch | The Tabernacle at Pendrell Vale | add | in | 52 | 94 |
| h6:launch | Trinisphere | add | in | 52 | 1 |
| h6:launch | Trouble in Pairs | add | in | 39 | 1 |
| h6:launch | Underworld Breach | add | in | 14 | 94 |
| h6:launch | Urza, Lord High Artificer | add | in | 14 | 27 |
| h6:launch | Vampiric Tutor | add | in | 52 | 94 |
| h6:launch | Vorinclex, Voice of Hunger | add | in | 52 | 27 |
| h6:launch | Winota, Joiner of Forces | add | in | 52 | 27 |
| h6:launch | Yuriko, the Tiger's Shadow | add | in | 52 | 27 |
| h6:launch | (donors) |  | {'supply_overlaps_event_or_lead': 6, 'clean': 105, 'outside_common_support': 12, 'no_pre_price': 1} |  |  |
| h6:apr25 | Aura Shards | add | in | 52 | 84 |
| h6:apr25 | Consecrated Sphinx | add | in | 52 | 76 |
| h6:apr25 | Crop Rotation | add | in | 52 | 84 |
| h6:apr25 | Deflecting Swat | add | in | 52 | 17 |
| h6:apr25 | Field of the Dead | add | in | 52 | 84 |
| h6:apr25 | Food Chain | add | in | 52 | 17 |
| h6:apr25 | Gamble | add | in | 52 | 7 |
| h6:apr25 | Humility | add | in | 52 | 84 |
| h6:apr25 | Intuition | add | in | 52 | 84 |
| h6:apr25 | Mishra's Workshop | add | in | 52 | 84 |
| h6:apr25 | Narset, Parter of Veils | add | in | 24 | 84 |
| h6:apr25 | Natural Order | add | in | 24 | 84 |
| h6:apr25 | Necropotence | add | in | 52 | 84 |
| h6:apr25 | Notion Thief | add | in | 52 | 84 |
| h6:apr25 | Orcish Bowmasters | add | in | 52 | 55 |
| h6:apr25 | Seedborn Muse | add | supply_overlaps_event_or_lead | 0 | 0 |
| h6:apr25 | Teferi's Protection | add | in | 52 | 18 |
| h6:apr25 | Worldly Tutor | add | in | 52 | 7 |
| h6:apr25 | (donors) |  | {'outside_common_support': 13, 'clean': 104, 'supply_overlaps_event_or_lead': 4, 'pre_window_under_9_weeks': 2, 'no_pre_price': 1} |  |  |
| h6:feb26 | Farewell | add | in | 21 | 42 |
| h6:feb26 | (donors) |  | {'outside_common_support': 13, 'clean': 106, 'supply_overlaps_event_or_lead': 4, 'no_pre_price': 1} |  |  |
