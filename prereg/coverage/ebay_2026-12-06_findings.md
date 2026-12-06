# eBay pull 2026-12-06 — coverage findings (no values)

Source: `prereg/coverage/ebay_2026-12-06.csv`, manifest `data/manifests/ebay_2026-12-06.sha256`.
71 hand-saved pages (Chrome single-file; 67 saved with a .txt extension, same content as .mhtml, plus 4 re-saves as .mhtml).
Read by Claude from coverage columns only. No count or price was viewed.

- **66 of 66 cards parsed** (after 4 re-saves), all with 157 weekly buckets (2023-12-07 to the week of 2026-11-30);
  columns line up with their dates within 1.5 days.
- **61 exact, 5 approximate** (y-axis too tall for 1 px per sale): Braids, Cabal Minion; Force of
  Will; Gifts Ungiven; Lutri, the Spellchaser; Mana Vault.
- **4 re-saved:** Cyclonic Rift (first save was a Chrome load-error page), Humility, Tergrid,
  Thassa's Oracle (first saves were made before the page finished rendering). The failed first saves
  stay in the raw folder and the manifest; the parser uses the newest save per card.
- 2 extra files ignored: one search with no keywords, one load-error page.
- **Title noise among the 50 saved top listings (feeds OPEN-17):** other-game titles in Force of
  Will (10), Gamble (5), Survival of the Fittest (4), Intuition (1). Proxy/custom/altered/art-card
  titles in most cards, up to 11–12 of 50 (Yuriko, Tabernacle, Rhystic Study). Those sales are
  inside the weekly counts, so the counts are not a clean lower bound on genuine-card sales.
