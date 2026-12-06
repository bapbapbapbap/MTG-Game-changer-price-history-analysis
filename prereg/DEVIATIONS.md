# Deviations from the preregistration

Frozen plan: `prereg/PREREG.md` at tag `prereg-v1` (commit d19d24b1a42b8c00f54f224856320a56b4b59c72),
filed on OSF 2026-12-06: https://osf.io/2mucp.

One entry per deviation: date · what changed · why · whether any outcome had been seen · effect on results.

- **D1 · 2026-12-06 · knowledge log (item 18), one line restored.** chud's prior-expectations line was written before the freeze but was left out of the frozen commit by a git autostash conflict on his laptop. It is added unchanged under "Recovered after the freeze" in `prereg/knowledge-log.md`. Why: item 18 should disclose every prior the authors held. Outcomes seen: none in-study since the freeze; the line itself predates the freeze. Effect on results: none (no analysis rule changes).

- **D2 · 2026-12-06 · reveal date, tier 2 (PREREG 13b; codebook `reveal_date`).** Frozen text: "else the earliest
  `previewed_at` in the same set". Applied: the earliest `previewed_at` among Scryfall objects with the same set code
  **and the same `released_at`**. Why: several Scryfall set codes hold many releases over years (The List `plst`
  2019–2026, Secret Lair `sld`, the promo umbrella sets such as `pmei`), and Commander 2015 (`c15`) carries one preview
  dated a year after the set's release. Read literally, one preview date is pinned on printings from other years:
  on the 2026-12-06 bulk this gave 7,356 supply events (40 of them Game Changer events, all `plst`) whose interval
  starts after it ends, which 13b cannot use. For a set code with one release date the two readings are identical.
  Outcomes seen: none (no prices read; found from the metadata run `reveal_dates_2026-12-06_summary.md`).
  Effect: the frozen-text date is kept per printing as `reveal_date_asfrozen` in
  `prereg/coverage/reveal_printings_<tag>.csv`, and the summary counts how many printings differ. Pending chud's sign-off.
- **D3 · 2026-12-06 · reveal date capped at release.** A reveal date later than the printing's `released_at` is set to
  `released_at`. Why: a printing can't be revealed after it is on sale; 42 printings carry a `previewed_at` after
  release (mostly Secret Lair and promo printings, some by a year, which looks like a data error), and a gap over
  93 days inverts the supply interval. Outcomes seen: none. Effect: listed in the summary; flagged `reveal_capped`.
  Pending chud's sign-off.
- **Clarification, no change · 2026-12-06 · The List counts as a primary supply event.** 13b's basis sentence says
  "The List-style" printings have no documented supply effect, but the operative rule is the `set_type` list, and
  Scryfall types The List (`plst`) as `masters`, which is on it. The rule is applied as written: `plst` printings
  are primary supply events (they are also in Set, Collector and Play Boosters). The paper notes the mismatch.
- **Clarification, no change · 2026-12-06 · how "the set's Collecting article" (tier 3) is identified.** A set ×
  release-date group gets an article date when a Wizards "Collecting [X]" article names its product, by Scryfall set
  code or by product name (Commander decks are covered in the parent set's article). "What's Inside" articles don't
  count. Only primary groups released from 2023-10-01 with no `previewed_at` were checked; see
  `data/supply/README.md` for the list and the groups left at tier 4.
