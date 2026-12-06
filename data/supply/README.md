# Supply-event inputs (WS6, tier 3 of the reveal date)

`collecting_articles.csv` gives the "Collecting [Set]" article date for each **primary** Scryfall set × release-date
group (PREREG 13b set types) released on or after 2023-10-01 that has no `previewed_at` in the 2026-12-06 bulk.
Collected 2026-12-06 by Claude from magic.wizards.com, metadata only (dates and URLs, no prices).

Matching rule: a group gets an article when a Wizards article titled "Collecting [X]" names that group's product,
either by printing its Scryfall set code or by naming the product (for example "Foundations Commander Decks" in
Collecting Reality Fracture). The date is the article's publication date as shown on the page.

Groups checked with no such article (they fall to tier 4, release − 42):
- `mb2` 2024-08-02 and `mbc` 2026-10-19: Wizards published "What's Inside Mystery Booster 2 / Commander Edition",
  not a "Collecting" article.
- `fdn` 2026-04-24: Collecting Secrets of Strixhaven doesn't mention Foundations.
- `plst` (The List), every release date: The List has no "Collecting" article of its own.

Only primary groups were checked. The 234 non-primary groups (promo, Secret Lair) that matter only for the
every-printing sensitivity stay at tier 4.
