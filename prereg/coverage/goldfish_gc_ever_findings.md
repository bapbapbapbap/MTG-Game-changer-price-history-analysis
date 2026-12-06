# Goldfish gc_ever run — coverage findings (2026-12-05)

Source: `prereg/coverage/goldfish_gc_ever_2026-12-05.csv` (commit a69ce91), manifest
`data/manifests/goldfish_gc_ever_2026-12-05.sha256` (1,047 raw files). Read by Claude from the
metadata columns only (card, URL, uuid, label, n_days, first, last, status). No price was viewed.

## Matching
- **66 cards**, not 65: the timeline's union of names is 66. Every one matched a Goldfish page
  (no `no_match`, no `no_uuid`, no HTTP errors).
- **Bug found and fixed:** the URL-prefix rule (`slug` or `slug-…`) admitted other cards whose
  names start with the same words. 5 rows, all with a blank label:
  | Requested | Admitted page | Status |
  |---|---|---|
  | Farewell | Unhinged #56 *Farewell to Arms* | **ok, 5,784 days, in the derived series** |
  | Necropotence | Vanguard *Necropotence Avatar* | empty |
  | Orcish Bowmasters, The One Ring, Winota | Arena "rebalanced" (digital) | empty |
  Every true printing in the run carried a Goldfish label with the exact card name, and every
  unlabeled row was another card. Rule now in `scrapers/goldfish.py` (`same_card`): a printing
  belongs to a card only if its Goldfish label names that card exactly (or its front face).
  Such rows are written to coverage as `other_card`. This matters more for the donor run, where
  short names (e.g. one-word cards) will collide far more often.
- Fix applied by re-running with `--run 2026-12-05`, which reads the cached raw pages, makes no
  network requests, and leaves the manifest unchanged.

## Printings
- 910 rows: 665 `ok`, 245 `empty` (before the fix; 664 / 241 / 5 `other_card` after).
- **Empty rows are mostly digital-only sets**, which the paper-only rule (CLAUDE.md §4) removes
  anyway: magic-online-promo 57, vintage-masters 20, tempest-remastered 8, masters-edition I–IV 16,
  treasure-chest 6, legendary-cube 2, theme-deck-set 2, secret-lair-drop-series-2020-mtgo 4.
- **Paper printings with no Goldfish series** (coverage gap, not a scope rule): secret-lair 18,
  secrets-of-strixhaven-mystical-archive 12, mystery-booster-2 10, LTR 10, multiverse-legends 9,
  the-list 8, plus single printings across ~20 other sets. → OPEN-13.
- No duplicate uuids.

## Time coverage
- 640 of 664 series run to 2026-12-05.
- **Stale series (Goldfish stopped tracking):** 13 end on 2018-01-09 (From the Vault, Zendikar
  Expeditions, Amonkhet Invocations, Kaladesh Inventions); 6 Theros/M20/WAR stamp or prerelease
  printings end in April 2021; The One Ring `<extended>` ends 2023-10-12. All end before the first
  list event (2025-02-11), so none can enter an event window. → OPEN-13.
- Ending mid-2026: 3 Strixhaven Mystical Archive variants (2026-06-01), Alpha Mana Vault
  (2026-08-12), Fallout Farewell surge foil (2026-11-26). The latest list event is 2026-02-09, so
  these cover all events; they matter only for post-window length (OPEN-9).
- **Density** (days with a point ÷ calendar span): minimum 0.476; 18 series below 0.9, 3 below
  0.5 (Commander Masters #591/#592 variants of Deflecting Swat, Demonic Tutor, Smothering Tithe).
- **Event coverage:** all 78 card-events have at least one series that spans the event date. Five
  have exactly one (single-printing Reserved List cards: Lion's Eye Diamond, Serra's Sanctum,
  Tabernacle, Humility, Mishra's Workshop).

## Not yet checked
- Mapping each Goldfish printing to a Scryfall printing (set + collector number), needed for the
  memorabilia filter (OP-a), the foil moderator, and the outlier list (OP-b).
- Preorder points before each set's release date (HANDOFF pilot facts).

## Goldfish → Scryfall map (2026-12-06)
`scrapers/map_scryfall.py`. chud ran it once on the laptop against the pilot's Scryfall bulk
(manifest `pilot_*_2026-12-05`), which exported `scryfall_printings_gc_ever.csv` (627 printings,
metadata only, no price fields). Claude then refined the rules and regenerated the map offline
(`--printings`). Anyone can reproduce the committed outputs with `py scrapers\map_scryfall.py --printings`.

**Every one of the 664 Goldfish series maps to a Scryfall printing.** Of the 910 rows: 748 exact
(set + number + finish), 16 judge gifts, 7 Mystery Booster 1, 92 set-only (old sets with no number
in the Goldfish URL, box toppers, World Championship decks by player initials), 11 number-only
(Goldfish promo groupings such as `prerelease-cards`), 7 duplicate pages filed under another
Goldfish set, 6 by elimination. Unresolved: 10 conflict rows, 5 ambiguous, 3 none. All but two
are empty or MTGO-only pages. The exceptions: Arena League Enlightened Tutor (Goldfish number 9
matches nothing in Scryfall), and a second Secret Lair page for Notion Thief whose printing is
already tracked through another page.

Goldfish/Scryfall differences the rules handle (each stated in the script):
- Goldfish omits features its set implies (Secret Lair is not labeled borderless). Features rank
  candidates; they don't veto a unique set + number + finish match.
- Goldfish omits (F) on foil-only products (From the Vault, Expeditions, Inventions, box toppers).
  A single-finish printing may stand in when no strict finish fits.
- Prerelease and stamped promos share Goldfish's base number (NEO 13); Scryfall files them as 13s/13p.
- The List: Goldfish `1852` = Scryfall `C18-52`.
- **Scryfall has folded Mystery Booster 1 into The List** (`plst`, dated 2019-11-07). Goldfish keeps
  `mystery-booster/…` and `the-list/…` pages for what Scryfall holds as one printing. Both are
  mapped to it and flagged as duplicates. Whether they are physically distinct products is not
  settled here.
- Goldfish has phantom `-foil` pages for sets that had no foils (Tempest, Mirage). They are empty
  and map as duplicates of the nonfoil printing.
- 181 rows share a printing with another row. The panel builder must pick one series per printing
  (exact tier first, then the page with data).

**Coverage, memorabilia excluded (OP-a):** Goldfish tracks 625 of 761 paper printing-finishes
(82%). The minimum per card is Bolas's Citadel at 0.33; the median is 0.85. Untracked: Secret Lair
(50 incl. Countdown), Final Fantasy: Through the Ages 12, Mystery Booster 2 9, Mystical Archive 6,
The Zeta Set 6, Multiverse Legends 6, plus scattered promos (`scryfall_untracked_gc_ever.csv`).
**OPEN-13 check passed:** every card keeps at least one tracked ordinary printing (expansion, core,
masters, commander, eternal, draft innovation, and so on). 21 cards rely on a single ordinary set
type, mostly Reserved List and single-set cards.
