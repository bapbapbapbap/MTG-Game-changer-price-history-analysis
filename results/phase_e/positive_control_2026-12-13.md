# Positive control (PREREG 19e) — run 2026-12-13

Script `analysis/positive_control.py`. Donor reprints as the treatment, model (b) without moderators, WCR bootstrap (Webb, 9,999 draws), clustered by card. Donors only; no Game Changer price is read.

## Result

- **b_pc = +0.0349 log points (+3.5%)**, CR1 se 0.0581, WCR p (two-sided) = 0.5692
- 95% interval (WCR test inversion): [-0.0900, +0.1608] = [-8.6%, +17.4%]
- **Validation: FAILED** (rule: upper 95% bound below 0)
- Lead (weeks −9…−1, diagnostic): +0.0578 (+5.9%), 95% [-0.0461, +0.1632], p 0.2622
- Play60 coefficient: +0.2323 (se 0.1339)

Next to Mota (2026, working draft; TCGplayer, 2003–2023, MacKinlay event study): announcement CAP [0, +2] days ≈ −14.7%, pre-announcement drift ≈ −8.3%, through release + 30 ≈ −40.2%. b_pc here is the average over weeks 0–5 after the reveal, relative to clean donors, on Goldfish prices of existing printings; the windows differ, so this is a narrow check of sign and rough size, not a replication (design §Validation).

## Sample

- Reveal dates of drawn donors' supply events up to 2026-12-05: 139; stacks formed: 13
- Treated card-stacks by fate: {'supply_overlaps_event_or_lead': 88, 'pre_window_under_9_weeks': 177, 'in': 20, 'outside_common_support': 2, 'no_full_post_week': 5} (every candidate in `positive_control_2026-12-13_stacks.csv`)
- Rows 298,629 (missing Play60 or price dropped: 0); clusters (cards) 110
- Clean controls per stack: min 92, median 102, max 106

| Stack (reveal r) | Next list event | Treated | Controls RL | Controls nonRL |
|---|---|---|---|---|
| 2024-03-27 | 2025-02-11 | Terror of the Peaks | 40 | 52 |
| 2024-05-21 | 2025-02-11 | Ragavan, Nimble Pilferer, Solitude | 40 | 52 |
| 2024-06-08 | 2025-02-11 | Sword of Feast and Famine | 40 | 52 |
| 2024-06-21 | 2025-02-11 | City of Brass, Hunting Cheetah, Lotus Petal, Show and Tell | 40 | 52 |
| 2024-07-09 | 2025-02-11 | Liliana of the Dark Realms | 40 | 53 |
| 2024-10-21 | 2025-02-11 | Forbidden Orchard, Halo Fountain | 40 | 57 |
| 2025-06-20 | 2025-10-21 | Breeding Pool | 39 | 66 |
| 2026-02-17 | None | City of Brass | 40 | 66 |
| 2026-07-20 | None | Delighted Halfling | 40 | 63 |
| 2026-07-24 | None | Sauron, the Lidless Eye | 40 | 63 |
| 2026-08-17 | None | Approach of the Second Sun | 40 | 62 |
| 2026-09-07 | None | Greymond, Avacyn's Stalwart, Sigil of Sleep | 40 | 62 |
| 2026-10-21 | None | Breeding Pool, Overgrown Tomb | 40 | 63 |
