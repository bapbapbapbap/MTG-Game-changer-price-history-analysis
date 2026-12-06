# Open decisions

Everything here has to be settled before the prereg is frozen. Each item lists the options, a
lean where one exists, and the grounds for it. chud decides.

**How items get settled (chud, 2026-12-06):** Claude resolves each item by a stated rule, a cited
convention, or the lean plus a declared sensitivity analysis, and records which. chud signs off on
the whole set once, before the freeze. Items go to chud individually only when they need his own
accounts, money, or player knowledge that no convention covers.

**OPEN-1 — Donors "priced mainly by Commander demand."** Several Game Changers (Gaea's Cradle,
Force of Will) are also played in Legacy/Vintage. If donors exclude cards with constructed play,
the counterfactual no longer matches the treated cards. *Lean:* don't exclude on this. Measure
pre-Feb-2025 constructed play (e.g. MTGTop8 decklist share) and match or stratify on it.

**OPEN-2 — Feb 11 2025 launch.** It is in the main analysis, or it is reported separately. The
launch bundled the list with brackets, and nothing separates the two shocks. *Lean:* report it
separately. The primary analysis uses the later updates.

**OPEN-3 — α.** *Lean:* .05 two-sided, the convention. The J ≥ 39 sizing already assumes it.

**OPEN-4 — Filtered mean.** Keep it as an extra series or drop it. *Lean:* drop it. Each extra
series adds another test.

**OPEN-5 — RESOLVED: TCGplayer excluded** (its ToS forbid scraping and combining its data). Original text: TCGplayer history depth. A metadata-only feasibility check: earliest date only, no
values. It decides whether TCGplayer can be a pre/post source.

**OPEN-6 — Candidate changes in design.md.** Adopt or reject each one: demand-side framing;
odds-keyed buckets; printing-level foil × non-foil panel; EDHREC Wayback covariate; both
event-study benchmarks; positive control. *Lean:* adopt all of them except EDHREC, which is an
extra scrape that has to earn its place.

**OPEN-7 — Inference structure (revised; full proposal in `analysis-plan-draft.md` §3–4, chud deferred the model choice to Claude, pending formal sign-off).** A prereg can hold many tests. What it has to fix in
advance is every test and how multiplicity is handled. chud hypothesizes that the effect is
multivariate (heterogeneous), so the natural structure is one joint model with prespecified
moderators instead of dozens of separate tests:
- **Confirmatory:** a joint (omnibus) test that Game Changer status matters at all, plus the
  prespecified moderator terms, with FDR (Benjamini–Hochberg) across that named family.
- **"No clear positive effect":** a null result can't confirm this. It needs an equivalence test
  (TOST) against a smallest effect of interest set in advance.
- **Estimation:** every estimate is reported with its interval, whether or not it passes a
  threshold.
- **Needs from chud:** which moderators, and a predicted direction for each (or "non-directional").

**OPEN-8 — Event-study windows.** Estimation length, gap, pre-event window, and event window.
*Lean:* the MacKinlay convention from design.md (a 60-day gap and [−30, −1] pre-window), fixed
now.

**OPEN-9 — Synthetic control post-period length.** It must end before any later list event.

**OPEN-10 — Weekly sampling.** Which weekday, and whether to take the last observation or the
weekly median.

**OPEN-11 — "Drawdown not caused by a reprint" (for d).** Needs an algorithm: a reprint
announced within X days of the drawdown window excludes it.

**OPEN-12 — Strata for the donor sample.** The number of price bins and how they are cut (e.g.
quantiles of the Game Changers' pre-period median).

**OPEN-13 — Missing data / gaps / delisted printings.** Interpolate, drop, or set a minimum
coverage threshold. *Facts from the gc_ever run (`prereg/coverage/goldfish_gc_ever_findings.md`):*
(a) ~80 paper printings have no Goldfish series at all (Secret Lair, Mystical Archive, MB2, LTR,
MUL, The List…); (b) 20 series stop before the first event (Goldfish stopped tracking FTV/EXP/
Invocations/Inventions on 2018-01-09); (c) density ranges from 0.476 to 1, with 3 series below 0.5.
The rule has to say whether a printing needs data across the whole window or a minimum share of
days in it, and whether a card's untracked paper printings are simply absent from its panel.
*Proposed (Claude, 2026-12-05; chud deferred; pending sign-off):*
1. **Outcome scope.** The panel's outcome is the price of paper printings that have a Goldfish
   series. Printings without one are absent from the panel. The same rule applies to treated
   cards and donors. The paper states the scope and lists the excluded printings per card. No
   imputation, and no other source is mixed into the panel (a sale-level series and Goldfish's
   market price move differently in time; printing FE absorb levels, not dynamics).
2. **Collector product enters as supply events, not as missing outcomes.** A collector printing
   threatens identification only if its release (or announcement) lands near a list event and
   moves the tracked printings. That needs its date, not its price. Scryfall gives a release date
   for every paper printing, tracked or not, so the reprint-event table (WS6) is built from all
   Scryfall paper printings, including Secret Lair, The List, and MB2.
3. **Collector-driven price change as a channel.** If Game Changer status itself draws collector
   buying, the resulting price change is part of the effect, not a confound. Goldfish does track
   many collector-leaning treatments (borderless, extended, showcase, etched, Japanese), so the
   panel still sees collector-leaning printings. Untracked printings go to the sale-level model
   (§6) only if they are already on the OP-b outlier list and PriceCharting has sales for them.
4. **Check before freeze:** after the Goldfish → Scryfall map, report per card the share of its
   paper printings that are tracked. If any card loses its most-played printing, revisit.
   *Result (2026-12-06):* 625/761 legal paper printing-finishes tracked (82%; per card 0.33–1.00,
   median 0.85). Every card keeps a tracked ordinary printing. Details in
   `prereg/coverage/goldfish_gc_ever_findings.md`.

**OPEN-14 — Credit and venue.** OSF account and embargo; how Claude's contribution is credited.

**OPEN-15 — RESOLVED:** Python 3.14.2, git 2.52 on Windows. Original text: Laptop. Python version on the laptop (`py --version` in PowerShell).

**OP-a — RESOLVED by pilot (2026-12-05).** Scryfall `set_type == "memorabilia"` marks every CE, IE, WCD (wc97–wc04) and 30A printing and none of the ordinary contrast printings (lea, usg). The legal-printing filter is: exclude `set_type == "memorabilia"`. Border color alone fails, because CE and IE are black-bordered.

**OPEN-16 — RESOLVED: manual only.** eBay's User Agreement and Terapeak terms ban automated access, including LLM-driven browsers. chud saves pages by hand and a local parser reads them. Original text: eBay pull method. Manual paging or automated. eBay's terms restrict automated
extraction, and the risk falls on chud's account.
 *Method (2026-12-06):* one hand-saved page per card. `scrapers/ebay_links.py` builds a page of fixed search links; chud saves each as Chrome "Webpage, Single File"; `scrapers/ebay_parse.py` turns the saved "Total sold" chart back into weekly sale counts (method in `docs/ebay-volume-method.md`). Grouped OR-searches were tested and rejected: they cannot drop single cards (reprints) and shrink the volume model to ~5 units.

**OPEN-17 — eBay search rule and title noise.** *Default used for the 2026-12-06 pull (Claude; chud to
confirm):* one search per card, the exact card name in quotes (front face for double-faced cards),
category CCG Individual Cards (183454), Sold tab, last 3 years, no other filters. Known risk: short or
generic names also match longer names or other games (Goldfish already showed *Farewell to Arms* and
*Necropotence Avatar*; *Intuition*, *Gamble*, *Humility* are similar). `prereg/coverage/ebay_<run>.csv`
flags other-game and proxy/custom titles among the 50 saved top listings, without values. Options:
(a) accept the noise as part of the lower-bound count; (b) re-pull flagged cards with exclusions
(`-"Farewell to Arms"`), each exclusion listed here before freeze; (c) drop flagged cards from the volume
model only. Also open: whether the weekly average sold price in the same files (all printings mixed)
serves any prereg analysis, or stays unparsed.

**OP-h — SETTLED by Claude (2026-12-06), for chud's single sign-off.** Comparison set for the eBay
volume model, in two layers. (1) *Market series:* one search, `MTG OR "Magic the Gathering"` in CCG
Individual Cards, same 3-year range as the Game Changer pull; enters the volume model as the
market control, the volume analog of the Reserved List index. (2) *Card-level controls:* the eBay
pull for the price-study donors, drawn by the donor algorithms (OPEN-1, OPEN-11, OPEN-12, OP-g)
with the seed committed before the draw, saved with `ebay_links.py --cards` before 2027-02-11. The
volume and price models then share one counterfactual. Grouped OR-searches by cohort are not
pulled: cohort series are sums of the per-card series in code (they differ only by lot listings
naming several cards, counted once vs. per card). *Also pulled (exploratory, ban benchmark):* the
Sept 2024 Commander bans, Mana Crypt, Jeweled Lotus, Dockside Extortionist, Nadu, Winged Wisdom, to
compare a hard ban with Game Changer status ("soft ban", knowledge log 2026-12-06).

