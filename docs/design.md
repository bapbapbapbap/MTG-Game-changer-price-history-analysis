# Game Changer Price Study — Design (draft, Dec 5 2026)

> Canonical copy. Imported from the claude.ai "mtg" project doc on Dec 5 2026. Edit here, not there.

**Question:** What does being added to or removed from the Commander Game Changers list do to a card's price?

## Treatment events
- **Feb 11, 2025:** list launched together with the bracket system. Two shocks at once; hardest to read. Report separately or with a caveat.
- **Apr 22, 2025:** list update.
- **Oct 21, 2025:** 10 cards removed. Cleanest event and the best test of which way the effect runs.
- **Feb 9, 2026:** list update (53 cards; unchanged through at least Jul 2026).
- Membership over time is rebuilt by hand from the WotC announcements. Scryfall `is:gamechanger` only shows the current list.

## Price data
- **Source:** MTGGoldfish daily prices per printing, **paper (tabletop) only; MTGO tix are discarded at scrape time.** Only source with full history (Scryfall: current prices only; MTGJSON: about 90 days rolling).
- Weekly sampling, with about 52 weeks before treatment.
- **Series (each computed separately):**
  1. **Playable non-foil median** across printings, excluding serialized/oversized/CE/IE. Main causal measure.
  2. **Cheapest tournament-legal printing** (cost of entry). The legality filter is required: Goldfish lists a gold-bordered World Championship Decks 1999 Cradle at about $157 vs. about $838 for Urza's Saga. The same problem hits every Reserved List Game Changer with a WCD/CE printing.
  3. **Foil**, as its own series.
  4. **All printings including outliers** (judge promos, serialized, etc.), descriptive / collector view.
- For causal work, track prices of existing printings. A new printing entering the median is a composition effect, not a price change.
- **Series 3–4 use realized sale prices, not Goldfish listings.** On high-end printings, listings and sales have split apart. Example, judge foil Cradle (Dec 2026): Goldfish $2,990; dealer asks $6,500–9,500; graded eBay sales 2023–24 $1,825–3,299. Goldfish values can be stale or ask-driven.

## Volume / realized-sales layer
- Goldfish has no volume. Sale counts and realized prices come from:
  - **eBay Product Research (ex-Terapeak):** individual sales over the last 3 years, including accepted Best Offer prices; free in Seller Hub; needs the author's eBay login. **The window slides, so pull and archive the pre-Feb-2025 data soon.** Results come from keyword search: clean graded vs. raw, printing, proxies. Coverage is incomplete, so treat counts as a lower bound (consistent enough for before/after comparisons).
  - **PriceCharting:** logs individual eBay sales for years; added TCGplayer sales Dec 2025. Covers judge promos (e.g. "Magic Judge Gift" Cradle page).
  - **TCGplayer:** product-page sales history (a scraper exists); how far back it goes is unverified. The main venue for raw singles in series 1–2.
  - **PSA/CGC/BGS auction records** for graded copies.
- Uses: (a) realized-price outcome for series 3–4; (b) weighting or flagging stale Goldfish prices; (c) a descriptive before/after volume comparison. Volume on playable outliers like the judge Cradle looks better than single digits per year (4 graded eBay sales alone in Nov 2023–Mar 2024), but still check power before running a rate comparison.

## Designs
1. **Event study:** abnormal returns in short windows around each announcement. Market factor = a Reserved List index, which MTGStocks treats as the benchmark for Magic's secondary market. Leave Reserved List Game Changers (e.g. Gaea's Cradle) out of the index.
2. **Synthetic control / DiD:** donors matched on price paths before treatment, not on power. The list isn't a power ranking (e.g. Constant Mists vs. Glacial Chasm).
3. **Stacked DiD for reprints** (Cengiz et al. 2019): reprinted Game Changer vs. non-Game Changers in the same product × booster type × rarity × treatment bucket. WotC's per-slot odds are set per bucket, so copies added are equal by construction and the unknown print run cancels. Also match on prior printing count. Align on each card's own reveal date. This estimates Game Changer status × supply shock (an interaction), not the main effect.

## Donor pool
- **Not EDHREC top:** its 2-year window is mostly after treatment (selection on outcome / spillover), and the top cards are cheap staples.
- **Eligibility by rule:** Commander-legal, not a Game Changer, released before about Feb 2024, priced mainly by Commander demand (*still needs a mechanical definition*).
- **Floor** = lowest Game Changer price before treatment (common support). **Pre-scrape cutoff** = floor × (1 − d), where d = worst drawdown among Game Changers not caused by a reprint.
- **Random sample** stratified to match the Game Changers' price distribution before treatment.
- **Size:** J ≥ 2/α − 1 = 39 clean donors for a two-sided test at α = 0.05. N ≈ J / ((1−r)(1−s)) ≈ 80, with r = reprint attrition and s = substitute attrition (initial guesses 0.4 and 0.15). Scrape 50, measure r and s, then top up.
- Abadie et al. (2010) bias bound grows with J and shrinks with T₀: aim near the floor on donors, and use a long pre-period.

## Robustness
- Reserved List-only subsample (no supply shocks possible).
- Drop known Game Changer substitutes (spillover / SUTVA).
- Anticipation set built from outside "next Game Changer" speculation.
- Pre-register all rules before looking at prices.

## Known confounds
Cards selected onto the list because of demand · launch bundled with brackets · spillover onto substitutes · reprint venue may depend on Game Changer status (tabulate Game Changer reprints by product type before/after Feb 2025) · sign of the effect unknown (restriction lowers demand vs. a "this card is strong" signal raises it).

## Prior work / novelty check (Dec 5, 2026)
Web search found no academic paper and no systematic analysis of Game Changer prices before/after listing or delisting. Closest neighbors:
- **Mota (2026), "Reprint Supply Shocks and Secondary Market Price Discovery in MTG"** — working draft (tables still being reconciled). MacKinlay event study, 2,847 reprint events 2003–2023, TCGplayer daily prices, benchmark = equal-weighted index of non-reprinted cards in the same format. Estimation window 120 trading days ending 60 days before announcement. Announcement CAP [0,+2] ≈ −14.7%; ≈ −8.3% pre-announcement drift (leakage); −40.2% through release+30, no recovery tested. Cross-section: log supply increase −5.44, log pre-event price −3.27, mythic −2.64, Masters product −3.18; Modern/Legacy legality insignificant. Bans only as a robustness exclusion; Game Changers not mentioned.
  - **Does not solve the supply-size problem.** Supply factor is "estimated from print run data and booster structure," but no print-run source is cited, Sec. 6.1 says WotC doesn't disclose print runs (self-contradiction), and "slot-adjusted number of new packs" is never defined. Everything built on the supply factor (elasticities, Table 3 supply coefficient) is unverifiable.
  - **Reliability flags:** no affiliation, email, version, DOI, or repository ID; cites no prior MTG price papers (not even Hughes 2022, JIE); claims daily TCGplayer Market Price data back to 2003, which needs checking against when TCGplayer's Market Price series actually begins. Use for design ideas (windows, benchmark construction), not as a numeric anchor.
  - **Citing:** no durable identifier. Archive the PDF (Wayback "Save Page Now"), keep a local copy + SHA-256, cite as working paper with URL, access date, and archive URL.
- **Hughes (2022), "Demand for Rarity: Evidence from a Collectible Good," Journal of Industrial Economics 70(1)** — WotC's rarity label moves price beyond actual scarcity (survives Ixalan / Ultimate Masters falsification tests). Q_i = odds_i × packs_s, packs unobserved → absorbed by set FE. Cross-section (2019, ~3,600 cards): common→rare ≈ +2.6 log pts, →mythic +4.2–4.5; foil ≈ +0.84. Rarity-shift design (~600 reprints, card-name FE, lower bound): rare +0.445, mythic +0.726. Odds–price slope steepest below odds 0.02. Playability control = tournament popularity (expected copies per deck by format). Does not split collector vs. player demand; does not study bans/legality; short panel, mostly cross-card identification.
- **Weber (2021), IUBH discussion paper "Exploring markets: Magic the Gathering"** — descriptive; frames WotC as a regulator whose bans move prices. No estimation.
- Journalism only (anecdotal, no counterfactual): MTGStocks (McGuinness, Feb 17 2025) asks whether listed cards will erode in price but shows no data; TCGplayer price-trend posts (Mar 2025) say listed cards rose after the Feb 11 launch; StarCityGames ban-finance pieces (Oko, Field of the Dead rising after bans) — anecdotal support for the "strength signal" sign.
- Gap: no one has a counterfactual for Game Changer status, and nothing uses the Oct 21 2025 removals.
- **State of the supply problem:** no one in the literature measures print runs. The only defensible approach found is to cancel them — Hughes via set FE, this study via product × slot buckets. Cross-product supply comparisons (precon vs. Masters vs. Secret Lair) remain unidentified.

## Candidate changes from prior work (not yet adopted)
**Framing**
- Position as the demand-side counterpart to Hughes: a WotC label (Game Changer) that changes price while the card text is unchanged, vs. Hughes's supply-side rarity label.

**Design 3 (reprints)**
- Cite Hughes's Q = odds × packs with set FE as precedent for "unknown print run cancels within bucket."
- Key buckets on pack odds, not just rarity tier: the rarity label carries its own premium (rare→mythic ≈ +0.73 log pts with card FE), and supply sensitivity is nonlinear at odds < 0.02.
- Keep product type in the bucket (Mota's product/rarity coefficients point the same way, but treat as provisional).
- ~~Robustness: continuous supply dose (Mota's slot-adjusted new-packs ratio)~~ — dropped: the measure is undefined and unsourced.

**New design: printing-level panel, player vs. collector channel**
- Card × printing FE; interact Game Changer status with collectibility of the printing (foil, special treatment, odds).
- Foil/non-foil spread around each announcement ≈ triple difference with power held fixed. If the effect runs through playability, non-foil should move more than foil. Directly informs the sign question. Hughes doesn't split collector vs. player demand, so this is new.

**Covariates**
- Pre-treatment Commander inclusion rate from archived EDHREC snapshots (pre-Feb 2025) as a matching covariate only — Commander analog of Hughes's tournament-popularity control. Not used for donor selection.

**Event study (design 1)** — method cited to MacKinlay (1997), not Mota
- Pre-event window ~[−30, −1] (leakage; Game Changer updates had public speculation ahead of them).
- Estimation window ends 60 days before announcement to avoid contamination (standard event-study practice).
- Report both benchmarks: Reserved List index and an equal-weighted index of non-reprinted Commander cards. Fragile if the effect appears under only one.

**Validation / power / narrow replication**
- Positive control: run the full pipeline on donor-card reprints first; it should recover a clear negative announcement effect. Don't target Mota's −15% as ground truth — measure the reprint effect in this dataset and use that.
- Report the in-sample reprint announcement effect next to Mota's draft estimate (agree / disagree), with caveats: newer sample, Commander-weighted, Goldfish prices. This is a narrow independent check of his headline result, not a full replication (full replication is infeasible: supply measure undefined, no print-run source, no code).
- Scale the power calculation off the in-sample reprint effect; a list effect a fraction of that needs the full J.

**Attrition**
- Reprint drops are large and persistent, so any reprint inside a Game Changer event window will swamp a list effect. Dropping them (r) is right; measure r early, 0.4 may be optimistic.

**Donors**
- Higher-priced cards plausibly fall more in % terms (Mota, provisional). Supports matching on price level (floor + stratification).

## Attribution plan (adopted Dec 5, 2026)
- **No replication required before building.** Findings from this pipeline stand as this study's own.
- **MacKinlay (1997):** event-study method — windows, estimation gap, abnormal returns vs. market index, equal-weighted benchmark.
- **Cengiz et al. (2019):** stacked DiD for design 3.
- **Hughes (2022):** print-run cancellation via set/bucket FE (Q = odds × packs); rarity-label premium; demand-side-label framing.
- **Abadie et al. (2010):** synthetic control.
- **Mota (2026, working draft):** credited only for what's his — reprint announcements as supply shocks in an MTG event study, and his effect sizes. One sentence as the earlier draft; the in-sample reprint estimate is reported against his.

## Order of work
0. **Pull and archive eBay Product Research data for all Game Changers first** (the 3-year window is sliding past the pre-launch period).
1. Rebuild the membership timeline.
2. Scrape about 60 Game Changers (all printings, foil + non-foil, paper only).
3. Derive the floor and d.
4. Define the eligible pool on Scryfall; draw the sample.
5. Scrape batch 1 (50), measure r and s, top up to J ≥ 39.
6. Build a table of reprint events from the "Collecting [Set]" articles.
7. Archive the Mota PDF (Wayback Save Page Now) + local copy with SHA-256; fill the archive URL in Sources.
8. Pre-register.
9. Run the positive control / narrow replication on donor reprints first, then the main analysis.

> **Superseded (Dec 5 2026):** pre-registration now comes before any analysis, and collection runs blind (see `CLAUDE.md` §1). Steps 3–5 compute statistics from Game Changer prices, so their rules have to be written into the prereg before those numbers are computed. The revised order is in `prereg/PREREG.md`.

## Open decisions
Moved to `prereg/OPEN.md`.

## Sources
- WotC Commander Brackets updates: Apr 22 2025, Oct 21 2025, Feb 9 2026 (magic.wizards.com)
- MTGStocks, "5 Reserved List Cards to Watch in a Sideways Market" (RL as market benchmark)
- MTGStocks, "The Big Things: Reserved List Lessons" (RL as price index; tier divergence)
- MTGPrice, "The Mana Math of Tarkir: Dragonstorm" (print runs are estimates only)
- eBay Help, "Terapeak product research" (3-year sold-data window)
- MTGGoldfish, Gaea's Cradle printings page; PriceCharting, "Gaea's Cradle #321 Magic Judge Gift" (sales log)
- Mota, A. (2026, March). Reprint Supply Shocks and Secondary Market Price Discovery in Magic: The Gathering [Working draft]. https://macroconvexity.github.io/arthurmota/papers/Mota%20(2026)%20-%20Reprint%20Supply%20Shocks.pdf (accessed Dec 5, 2026; archived Dec 7, 2026: https://web.archive.org/web/20261208000734/https://macroconvexity.github.io/arthurmota/papers/Mota%20(2026)%20-%20Reprint%20Supply%20Shocks.pdf; SHA-256 in `data/manifests/mota_2026-12-07.sha256`)
- MacKinlay, A. C. (1997). Event Studies in Economics and Finance. Journal of Economic Literature 35(1).
- Cengiz, Dube, Lindner & Zipperer (2019). The Effect of Minimum Wages on Low-Wage Jobs. QJE 134(3) (stacked DiD).
- Abadie, Diamond & Hainmueller (2010). Synthetic Control Methods for Comparative Case Studies. JASA 105(490).
- Hughes (2022), Journal of Industrial Economics 70(1); copy at gwern.net/doc/psychology/collecting/2022-hughes.pdf
- Weber (2021), IUBH Discussion Paper (EconStor 10419/235491)
- van den Akker et al. (2021). Preregistration of secondary data analysis: A template and tutorial. Meta-Psychology 5. doi:10.15626/MP.2020.2625
