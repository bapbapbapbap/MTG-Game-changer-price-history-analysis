# Game Changers membership timeline (WS1)

`timeline.csv`: one row per status change. Changes are `add_launch`, `add`, `remove`, `unban_to_gc`, or `unban_not_gc`.

**Check:** replaying the events gives list sizes of 40 (Feb 11 2025) → 61 (Apr 22 2025) → 51 (Oct 21 2025) → 53 (Feb 9 2026). The final 53 match Scryfall `is:gamechanger` on 2026-12-05 exactly, with nothing missing and nothing extra (pilot v1). The post-October count of 51 matches contemporaneous reports.

**Sources:** WotC announcements (URLs in the CSV). The card lists were cross-read from mtg.wiki "Game Changers/Timeline" (Feb list), ICv2 / Goonhammer / EDHREC (April: 18 added, Trouble in Pairs + Trinisphere removed), WotC's April B&R post (5 unbans), Draftsim / CoolStuffInc / mtgrocks (October: 10 removed), and WotC's Feb 2026 B&R post plus Draftsim (Biorhythm unbanned onto the list, Farewell added, Lutri unbanned *without* listing). **Text check (2026-12-15):** all 92 rows of `timeline.csv`, the 2026-12-14 update included, match the card lists in WotC's own articles (Claude, read through a web-fetch tool from the URLs in the CSV; names, counts and dates).

## Design implications (feed OPEN items)
- **`unban_to_gc` is not a listing treatment.** Those 6 cards went from illegal to legal-with-label, so the legality shock dominates. Exclude them from the addition effect, or report them as their own category.
- **Lutri (unbanned, not listed) vs. Biorhythm (unbanned, listed), same day:** a natural one-pair contrast. It's descriptive only (n = 1).
- **Reversal set (H4):**
  - 7 cards added at launch and removed Oct 21 2025: Expropriate, Jin-Gitaxias, Vorinclex, Urza, Yuriko, Kinnan, Winota.
  - 2 cards added Apr 22 and removed Oct 21: Food Chain, Deflecting Swat.
  - Sway of the Stars was unbanned onto the list, so it's excluded.
  - **Correction (2026-12-06):** Trouble in Pairs and Trinisphere were also added at launch and removed (Apr 22 2025), so they are reversal candidates too. Whether each card enters H4 is decided by the window rules in `prereg/PREREG.md` 13b/13d.
- **Primary organic events:** Apr 22 2025 (18 adds, 2 removes), Oct 21 2025 (10 removes), Feb 9 2026 (1 add).
- **Ever-listed cards to scrape:** 65 (+ Lutri as a descriptive comparison).

## Commander legality changes since 2023-01-01 (`commander_legality_changes.csv`)
Feeds the donor-frame rule "no Commander legality change since 2023-01-01" (PREREG 13e). One row per card per change, from the WotC announcement (URL in the CSV): 2024-09-23 (4 bans), 2025-04-22 (5 unbans, all onto the Game Changers list), 2026-02-09 (Biorhythm; Lutri unbanned but still banned as a companion). The Commander RC's 2023 quarterly updates (January, May, June, August) and its February 2024 update made no card changes. No Commander change in the WotC B&R posts through 2026-11-30. **A Commander update is scheduled for 2026-12-14:** add any changes from it here (and any Game Changers change to `timeline.csv`) before the donor frame is built.

Only Lutri is removed from the frame by this file alone: the four 2024 bans are not Commander-legal, and the other six cards were ever on the list. `scrapers/donor_frame.py` cross-checks each row's latest status against Scryfall.
