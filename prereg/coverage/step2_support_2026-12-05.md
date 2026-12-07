# Phase D step 2 — floor, ceiling, d, strata (run 2026-12-05)

Script `analysis/floor_strata.py` on `data/derived/goldfish/gc_ever/series_2026-12-05.csv` (sha256 `6c747d04bc265742690eb4bb89d59d6c80df1d74d413330f7186a7fa913e715e`).
Rules: PREREG 12, 13a–d, 13f–g (prereg-v1). Supply intervals: `reveal_events_2026-12-06.csv`, `primary`.

## Results

- Card-stacks entering a confirmatory test with a pre-price: **67**
- Floor F = 0.2069 (**$1.23**); ceiling C = 8.0591 (**$3162.31**)
- d = **0.9990** (59 treated cards; largest decline Imperial Seal, launch-grid weeks -156 → -67)
- Draw screen: Scryfall price ≥ e^F × (1 − d) = **$0.00**

| Segment | Card-stacks | Bins | Edges (USD) | Card-stacks per bin |
|---|---|---|---|---|
| RL | 10 | 5 | [183.99, 276.41, 567.08, 1459.34] | [2, 2, 2, 2, 2] |
| nonRL | 57 | 5 | [8.24, 15.33, 24.24, 41.94] | [12, 12, 11, 11, 11] |

## Every treated card-stack (roles, 13b drops)

Roles: primary (13d), H4_addition, H6_addition. `enters_F` = has a role and an observed pre-price.

| Card | Stack | Change | Segment | 13b drop | Pre weeks | Post weeks | Roles | Pre weeks with price | Enters F |
|---|---|---|---|---|---|---|---|---|---|
| Aura Shards | apr25 | add | nonRL |  | 52 | 17 | primary+H6_addition | 52 | yes |
| Consecrated Sphinx | apr25 | add | nonRL |  | 52 | 17 | primary+H6_addition | 52 | yes |
| Crop Rotation | apr25 | add | nonRL |  | 52 | 17 | primary+H6_addition | 52 | yes |
| Deflecting Swat | apr25 | add | nonRL |  | 52 | 17 | primary+H6_addition | 52 | yes |
| Field of the Dead | apr25 | add | nonRL |  | 52 | 17 | primary+H6_addition | 52 | yes |
| Food Chain | apr25 | add | nonRL |  | 52 | 17 | primary+H4_addition+H6_addition | 52 | yes |
| Gamble | apr25 | add | nonRL |  | 52 | 7 | primary+H6_addition | 52 | yes |
| Humility | apr25 | add | RL |  | 52 | 17 | primary+H6_addition | 52 | yes |
| Intuition | apr25 | add | RL |  | 52 | 17 | primary+H6_addition | 52 | yes |
| Mishra's Workshop | apr25 | add | RL |  | 52 | 17 | primary+H6_addition | 52 | yes |
| Narset, Parter of Veils | apr25 | add | nonRL |  | 24 | 17 | primary+H6_addition | 24 | yes |
| Natural Order | apr25 | add | nonRL |  | 24 | 17 | primary+H6_addition | 24 | yes |
| Necropotence | apr25 | add | nonRL |  | 52 | 17 | primary+H6_addition | 52 | yes |
| Notion Thief | apr25 | add | nonRL |  | 52 | 17 | primary+H6_addition | 52 | yes |
| Orcish Bowmasters | apr25 | add | nonRL |  | 52 | 17 | primary+H6_addition | 52 | yes |
| Seedborn Muse | apr25 | add | nonRL | supply_overlaps_event_or_lead | 0 | 17 |  | 0 | no |
| Teferi's Protection | apr25 | add | nonRL |  | 52 | 17 | primary+H6_addition | 52 | yes |
| Trinisphere | apr25 | remove | nonRL | pre_window_under_9_weeks | 1 | 17 |  | 0 | no |
| Trouble in Pairs | apr25 | remove | nonRL | pre_window_under_9_weeks | 1 | 17 |  | 0 | no |
| Worldly Tutor | apr25 | add | nonRL |  | 52 | 7 | primary+H6_addition | 52 | yes |
| Farewell | feb26 | add | nonRL |  | 21 | 42 | primary+H6_addition | 21 | yes |
| Ad Nauseam | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Ancient Tomb | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Bolas's Citadel | launch | add_launch | nonRL |  | 14 | 1 | H6_addition | 14 | yes |
| Chrome Mox | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Cyclonic Rift | launch | add_launch | nonRL |  | 43 | 1 | H6_addition | 43 | yes |
| Demonic Tutor | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Drannith Magistrate | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Enlightened Tutor | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Expropriate | launch | add_launch | nonRL |  | 52 | 1 | H4_addition+H6_addition | 52 | yes |
| Fierce Guardianship | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Force of Will | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Gaea's Cradle | launch | add_launch | RL |  | 52 | 1 | H6_addition | 52 | yes |
| Glacial Chasm | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Grand Arbiter Augustin IV | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Grim Monolith | launch | add_launch | RL |  | 52 | 1 | H6_addition | 52 | yes |
| Imperial Seal | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Jeska's Will | launch | add_launch | nonRL |  | 39 | 1 | H6_addition | 39 | yes |
| Jin-Gitaxias, Core Augur | launch | add_launch | nonRL |  | 52 | 1 | H4_addition+H6_addition | 52 | yes |
| Kinnan, Bonder Prodigy | launch | add_launch | nonRL |  | 52 | 1 | H4_addition+H6_addition | 52 | yes |
| Lion's Eye Diamond | launch | add_launch | RL |  | 52 | 1 | H6_addition | 52 | yes |
| Mana Vault | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Mox Diamond | launch | add_launch | RL |  | 52 | 1 | H6_addition | 52 | yes |
| Mystical Tutor | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Opposition Agent | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Rhystic Study | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Serra's Sanctum | launch | add_launch | RL |  | 52 | 1 | H6_addition | 52 | yes |
| Smothering Tithe | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Survival of the Fittest | launch | add_launch | RL |  | 52 | 1 | H6_addition | 52 | yes |
| Tergrid, God of Fright // Tergrid's Lantern | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Thassa's Oracle | launch | add_launch | nonRL |  | 14 | 1 | H6_addition | 14 | yes |
| The One Ring | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| The Tabernacle at Pendrell Vale | launch | add_launch | RL |  | 52 | 1 | H6_addition | 52 | yes |
| Trinisphere | launch | add_launch | nonRL |  | 52 | 1 | H4_addition+H6_addition | 52 | yes |
| Trouble in Pairs | launch | add_launch | nonRL |  | 39 | 1 | H4_addition+H6_addition | 39 | yes |
| Underworld Breach | launch | add_launch | nonRL |  | 14 | 1 | H6_addition | 14 | yes |
| Urza, Lord High Artificer | launch | add_launch | nonRL |  | 14 | 1 | H4_addition+H6_addition | 14 | yes |
| Vampiric Tutor | launch | add_launch | nonRL |  | 52 | 1 | H6_addition | 52 | yes |
| Vorinclex, Voice of Hunger | launch | add_launch | nonRL |  | 52 | 1 | H4_addition+H6_addition | 52 | yes |
| Winota, Joiner of Forces | launch | add_launch | nonRL |  | 52 | 1 | H4_addition+H6_addition | 52 | yes |
| Yuriko, the Tiger's Shadow | launch | add_launch | nonRL |  | 52 | 1 | H4_addition+H6_addition | 52 | yes |
| Deflecting Swat | oct25 | remove | nonRL | supply_overlaps_event_or_lead | 17 | 6 |  | 0 | no |
| Expropriate | oct25 | remove | nonRL |  | 27 | 6 | primary | 27 | yes |
| Food Chain | oct25 | remove | nonRL |  | 17 | 6 | primary | 17 | yes |
| Jin-Gitaxias, Core Augur | oct25 | remove | nonRL |  | 27 | 6 | primary | 27 | yes |
| Kinnan, Bonder Prodigy | oct25 | remove | nonRL |  | 27 | 6 | primary | 27 | yes |
| Sway of the Stars | oct25 | remove | nonRL |  | 17 | 6 | primary | 17 | yes |
| Urza, Lord High Artificer | oct25 | remove | nonRL |  | 27 | 6 | primary | 27 | yes |
| Vorinclex, Voice of Hunger | oct25 | remove | nonRL |  | 27 | 6 | primary | 27 | yes |
| Winota, Joiner of Forces | oct25 | remove | nonRL |  | 27 | 6 | primary | 27 | yes |
| Yuriko, the Tiger's Shadow | oct25 | remove | nonRL |  | 27 | 6 | primary | 27 | yes |

## Panel drops (13a, 13c)

- Ad Nauseam · `/price/secrets-of-strixhaven-mystical-archive/155/ad-nauseam-borderless-full-art-japanese-showcase-silver-scroll-foil` · goldfish_empty
- Ad Nauseam · `/price/secrets-of-strixhaven-mystical-archive/25/ad-nauseam-borderless-showcase` · outlier_13c
- Ad Nauseam · `/price/secrets-of-strixhaven-mystical-archive/25/ad-nauseam-borderless-showcase-foil` · outlier_13c
- Ad Nauseam · `/price/secrets-of-strixhaven-mystical-archive/90/ad-nauseam-borderless-full-art-japanese-showcase` · outlier_13c
- Ad Nauseam · `/price/secrets-of-strixhaven-mystical-archive/90/ad-nauseam-borderless-full-art-japanese-showcase-foil` · goldfish_empty
- Ancient Tomb · `/price/edge-of-eternities-stellar-sights/1/ancient-tomb-borderless` · outlier_13c
- Ancient Tomb · `/price/edge-of-eternities-stellar-sights/1/ancient-tomb-borderless-foil` · outlier_13c
- Ancient Tomb · `/price/edge-of-eternities-stellar-sights/136/ancient-tomb-borderless-galaxy foil-poster` · outlier_13c
- Ancient Tomb · `/price/edge-of-eternities-stellar-sights/46/ancient-tomb-borderless-poster` · outlier_13c
- Ancient Tomb · `/price/edge-of-eternities-stellar-sights/46/ancient-tomb-borderless-poster-foil` · outlier_13c
- Ancient Tomb · `/price/edge-of-eternities-stellar-sights/91/ancient-tomb-borderless-galaxy foil` · outlier_13c
- Ancient Tomb · `/price/from-the-vault-realms/1/ancient-tomb` · duplicate_of /price/from-the-vault-realms/1/ancient-tomb-foil
- Ancient Tomb · `/price/tempest/ancient-tomb-foil` · goldfish_empty
- Ancient Tomb · `/price/ultimate-box-topper/36/ancient-tomb` · goldfish_empty
- Ancient Tomb · `/price/ultimate-box-topper/36/ancient-tomb-foil` · outlier_13c
- Ancient Tomb · `/price/vintage-masters/289/ancient-tomb` · goldfish_empty
- Ancient Tomb · `/price/vintage-masters/289/ancient-tomb-foil` · goldfish_empty
- Ancient Tomb · `/price/world-championship-decks-1999/315/ancient-tomb-kai budde` · memorabilia
- Ancient Tomb · `/price/world-championship-decks-1999/315/ancient-tomb-mark le pine` · memorabilia
- Ancient Tomb · `/price/zendikar-expeditions/36/ancient-tomb` · outlier_13c
- Ancient Tomb · `/price/zendikar-expeditions/36/ancient-tomb-foil` · outlier_13c
- Ancient Tomb · `/price/zendikar-rising-expeditions/21/ancient-tomb` · outlier_13c
- Ancient Tomb · `/price/zendikar-rising-expeditions/21/ancient-tomb-foil` · outlier_13c
- Aura Shards · `/price/the-list/182/aura-shards` · goldfish_empty
- Bolas's Citadel · `/price/magic-online-promo/72317/bolass-citadel` · goldfish_empty
- Bolas's Citadel · `/price/magic-online-promo/99975/bolass-citadel` · goldfish_empty
- Bolas's Citadel · `/price/mystery-booster-2/39/bolass-citadel-white-bordered` · goldfish_empty
- Bolas's Citadel · `/price/release-event-cards/79/bolass-citadel-foil` · goldfish_empty
- Bolas's Citadel · `/price/theros-beyond-death-promos/79/bolass-citadel-planeswalker stamp-foil` · duplicate_of /price/war-of-the-spark/79/bolass-citadel-planeswalker stamp-foil
- Bolas's Citadel · `/price/unique-and-miscellaneous-promos/3/bolass-citadel-retro-foil` · goldfish_empty
- Bolas's Citadel · `/price/war-of-the-spark/79/bolass-citadel-planeswalker stamp` · goldfish_empty
- Braids, Cabal Minion · `/price/modern-horizons-2/braids-cabal-minion-prerelease-foil` · goldfish_empty
- Chrome Mox · `/price/kaladesh-inventions/9/chrome-mox` · outlier_13c
- Chrome Mox · `/price/kaladesh-inventions/9/chrome-mox-foil` · outlier_13c
- Chrome Mox · `/price/magic-online-promo/472/chrome-mox` · goldfish_empty
- Chrome Mox · `/price/magic-online-promo/82872/chrome-mox` · goldfish_empty
- Chrome Mox · `/price/special-guests/102/chrome-mox-dft special guest-first place-foil` · goldfish_empty
- Chrome Mox · `/price/special-guests/102/chrome-mox-dft special guest-foil` · outlier_13c
- Chrome Mox · `/price/special-guests/92/chrome-mox-dft special guest` · outlier_13c
- Chrome Mox · `/price/the-zeta-set/219/chrome-mox-Photocopy Negative-full-art` · goldfish_empty
- Chrome Mox · `/price/the-zeta-set/340/chrome-mox-Color Banding-full-art` · goldfish_empty
- Chrome Mox · `/price/the-zeta-set/98/chrome-mox-full-art` · goldfish_empty
- Chrome Mox · `/price/world-championship-decks-2004/152/chrome-mox-aeo paquette` · memorabilia
- Chrome Mox · `/price/world-championship-decks-2004/152/chrome-mox-manuel bevand` · memorabilia
- Consecrated Sphinx · `/price/amonkhet-invocations/8/consecrated-sphinx` · outlier_13c
- Consecrated Sphinx · `/price/amonkhet-invocations/8/consecrated-sphinx-foil` · outlier_13c
- Consecrated Sphinx · `/price/secret-lair-drop-series-2020-mtgo/165/consecrated-sphinx-foil` · goldfish_empty
- Consecrated Sphinx · `/price/secret-lair-drop-series-2020-mtgo/consecrated-sphinx` · goldfish_empty
- Consecrated Sphinx · `/price/secret-lair/1657/consecrated-sphinx-brain dead: creatures-retro-foil` · goldfish_empty
- Consecrated Sphinx · `/price/secret-lair/1697/consecrated-sphinx-brain dead: creatures` · goldfish_empty
- Consecrated Sphinx · `/price/secret-lair/2028/consecrated-sphinx-featuring: imiri sakabashira-foil` · goldfish_empty
- Crop Rotation · `/price/magic-online-promo/62521/crop-rotation` · goldfish_empty
- Crop Rotation · `/price/magic-online-promo/82804/crop-rotation` · goldfish_empty
- Crop Rotation · `/price/secrets-of-strixhaven-mystical-archive/116/crop-rotation-borderless-full-art-japanese-showcase` · outlier_13c
- Crop Rotation · `/price/secrets-of-strixhaven-mystical-archive/116/crop-rotation-borderless-full-art-japanese-showcase-foil` · goldfish_empty
- Crop Rotation · `/price/secrets-of-strixhaven-mystical-archive/181/crop-rotation-borderless-full-art-japanese-showcase-silver-scroll-foil` · goldfish_empty
- Crop Rotation · `/price/secrets-of-strixhaven-mystical-archive/51/crop-rotation-borderless-showcase` · outlier_13c
- Crop Rotation · `/price/secrets-of-strixhaven-mystical-archive/51/crop-rotation-borderless-showcase-foil` · outlier_13c
- Crop Rotation · `/price/the-list/7/crop-rotation` · goldfish_empty
- Cyclonic Rift · `/price/commander-2014/104/cyclonic-rift-foil` · goldfish_empty
- Cyclonic Rift · `/price/magic-online-promo/82816/cyclonic-rift` · goldfish_empty
- Cyclonic Rift · `/price/secrets-of-strixhaven-mystical-archive/14/cyclonic-rift-borderless-showcase` · outlier_13c
- Cyclonic Rift · `/price/secrets-of-strixhaven-mystical-archive/14/cyclonic-rift-borderless-showcase-foil` · outlier_13c
- Cyclonic Rift · `/price/secrets-of-strixhaven-mystical-archive/144/cyclonic-rift-borderless-japanese-showcase-silver-scroll-foil` · goldfish_empty
- Cyclonic Rift · `/price/secrets-of-strixhaven-mystical-archive/79/cyclonic-rift-borderless-full-art-japanese-showcase` · outlier_13c
- Cyclonic Rift · `/price/secrets-of-strixhaven-mystical-archive/79/cyclonic-rift-borderless-full-art-japanese-showcase-foil` · goldfish_empty
- Deflecting Swat · `/price/avatar-the-last-airbender-eternal/311/deflecting-swat-showcase-foil` · goldfish_empty
- Deflecting Swat · `/price/commander-2020/deflecting-swat-foil` · goldfish_empty
- Deflecting Swat · `/price/secret-lair/1552/deflecting-swat-artist series: jesper ejsing-foil` · goldfish_empty
- Demonic Tutor · `/price/30th-anniversary-edition/101/demonic-tutor` · goldfish_empty
- Demonic Tutor · `/price/30th-anniversary-edition/398/demonic-tutor-retro` · goldfish_empty
- Demonic Tutor · `/price/collectors-edition-international/105/demonic-tutor` · goldfish_empty
- Demonic Tutor · `/price/collectors-edition/105/demonic-tutor` · memorabilia
- Demonic Tutor · `/price/judge-promos/demonic-tutor-foil` · outlier_13c
- Demonic Tutor · `/price/judge-promos/demonic-tutor-foil-2691def3-f5f7-42c1-98fd-d1b6072d2fa0` · outlier_13c
- Demonic Tutor · `/price/magic-online-promo/327/demonic-tutor` · goldfish_empty
- Demonic Tutor · `/price/magic-online-promo/327/demonic-tutor-foil` · goldfish_empty
- Demonic Tutor · `/price/masters-edition-iv/77/demonic-tutor` · goldfish_empty
- Demonic Tutor · `/price/masters-edition-iv/77/demonic-tutor-foil` · goldfish_empty
- Demonic Tutor · `/price/secret-lair/1856/demonic-tutor-artist series: kieran yanner-rainbow-foil` · goldfish_empty
- Demonic Tutor · `/price/strixhaven-mystical-archive/27/demonic-tutor` · outlier_13c
- Demonic Tutor · `/price/strixhaven-mystical-archive/27/demonic-tutor-foil` · outlier_13c
- Demonic Tutor · `/price/strixhaven-mystical-archive/27/demonic-tutor-foil-etched` · outlier_13c
- Demonic Tutor · `/price/strixhaven-mystical-archive/90/demonic-tutor-japanese` · outlier_13c
- Demonic Tutor · `/price/strixhaven-mystical-archive/90/demonic-tutor-japanese-foil` · outlier_13c
- Demonic Tutor · `/price/strixhaven-mystical-archive/90/demonic-tutor-japanese-foil-etched` · outlier_13c
- Demonic Tutor · `/price/the-list/49/demonic-tutor` · goldfish_empty
- Demonic Tutor · `/price/ultimate-box-topper/49/demonic-tutor` · goldfish_empty
- Demonic Tutor · `/price/ultimate-box-topper/49/demonic-tutor-foil` · outlier_13c
- Demonic Tutor · `/price/vintage-masters/116/demonic-tutor` · goldfish_empty
- Demonic Tutor · `/price/vintage-masters/116/demonic-tutor-foil` · goldfish_empty
- Drannith Magistrate · `/price/magic-online-promo/80869/drannith-magistrate` · goldfish_empty
- Enlightened Tutor · `/price/arena-promos/9/enlightened-tutor-foil` · unmapped_cn_only_conflict
- Enlightened Tutor · `/price/avatar-the-last-airbender-eternal/305/enlightened-tutor-showcase-foil` · goldfish_empty
- Enlightened Tutor · `/price/judge-promos/9/enlightened-tutor-foil` · outlier_13c
- Enlightened Tutor · `/price/mirage/enlightened-tutor-foil` · goldfish_empty
- Enlightened Tutor · `/price/theme-deck-set/9/enlightened-tutor` · goldfish_empty
- Enlightened Tutor · `/price/world-championship-decks-2000/19/enlightened-tutor-nicolas labarre` · memorabilia
- Enlightened Tutor · `/price/world-championship-decks-2000/19/enlightened-tutor-tom van de logt` · memorabilia
- Expropriate · `/price/special-guests/66/expropriate-dsk special guest` · outlier_13c
- Expropriate · `/price/special-guests/66/expropriate-dsk special guest-foil` · outlier_13c
- Expropriate · `/price/the-list/230/expropriate` · goldfish_empty
- Expropriate · `/price/treasure-chest/65785/expropriate` · goldfish_empty
- Expropriate · `/price/treasure-chest/65785/expropriate-foil` · goldfish_empty
- Farewell · `/price/final-fantasy-commander/242/farewell-foil` · goldfish_empty
- Farewell · `/price/kamigawa-neon-dynasty/13/farewell-planeswalker stamp` · goldfish_empty
- Farewell · `/price/kamigawa-neon-dynasty/13/farewell-planeswalker stamp-foil` · goldfish_empty
- Farewell · `/price/kamigawa-neon-dynasty/417/farewell-foil-etched` · goldfish_empty
- Farewell · `/price/magic-online-promo/10/farewell` · goldfish_empty
- Farewell · `/price/modern-horizons-3-commander/170/farewell-foil` · goldfish_empty
- Farewell · `/price/premier-play-promos/2/farewell-pwcs 2022 autumn` · goldfish_empty
- Farewell · `/price/unhinged/56/farewell-to-arms` · goldfish_other_card
- Field of the Dead · `/price/prerelease-cards/247/field-of-the-dead-foil` · duplicate_of /price/core-set-2020/247/field-of-the-dead-prerelease-foil
- Field of the Dead · `/price/secret-lair/1356/field-of-the-dead-cabin of the dead-the evil dead` · goldfish_empty
- Field of the Dead · `/price/special-guests/28/field-of-the-dead-mkm special guest` · outlier_13c
- Field of the Dead · `/price/special-guests/28/field-of-the-dead-mkm special guest-foil` · outlier_13c
- Fierce Guardianship · `/price/avatar-the-last-airbender-eternal/307/fierce-guardianship-showcase-foil` · goldfish_empty
- Fierce Guardianship · `/price/commander-2020/fierce-guardianship-foil` · goldfish_empty
- Fierce Guardianship · `/price/secret-lair/1823/fierce-guardianship-extra life 2024: pixel perfect-rainbow-foil` · goldfish_empty
- Food Chain · `/price/judge-promos/246/food-chain-foil` · outlier_13c
- Food Chain · `/price/teenage-mutant-ninja-turtles-commander/133/food-chain-bundle` · goldfish_empty
- Force of Will · `/price/amonkhet-invocations/14/force-of-will` · outlier_13c
- Force of Will · `/price/amonkhet-invocations/14/force-of-will-foil` · outlier_13c
- Force of Will · `/price/judge-promos/force-of-will-foil` · outlier_13c
- Force of Will · `/price/magic-online-promo/82842/force-of-will` · goldfish_empty
- Force of Will · `/price/magic-online-promo/949/force-of-will` · goldfish_empty
- Force of Will · `/price/magic-online-promo/949/force-of-will-foil` · goldfish_empty
- Force of Will · `/price/masters-edition/33/force-of-will` · goldfish_empty
- Force of Will · `/price/masters-edition/33/force-of-will-foil` · goldfish_empty
- Force of Will · `/price/secrets-of-strixhaven-mystical-archive/149/force-of-will-borderless-full-art-japanese-showcase-silver-scroll-foil` · goldfish_empty
- Force of Will · `/price/secrets-of-strixhaven-mystical-archive/19/force-of-will-borderless-showcase` · outlier_13c
- Force of Will · `/price/secrets-of-strixhaven-mystical-archive/19/force-of-will-borderless-showcase-foil` · outlier_13c
- Force of Will · `/price/secrets-of-strixhaven-mystical-archive/84/force-of-will-borderless-full-art-japanese-showcase` · outlier_13c
- Force of Will · `/price/secrets-of-strixhaven-mystical-archive/84/force-of-will-borderless-full-art-japanese-showcase-foil` · goldfish_empty
- Force of Will · `/price/vintage-masters/69/force-of-will` · goldfish_empty
- Force of Will · `/price/vintage-masters/69/force-of-will-foil` · goldfish_empty
- Force of Will · `/price/world-championship-decks-1997/28/force-of-will-janosch kuhn` · memorabilia
- Force of Will · `/price/world-championship-decks-1997/28/force-of-will-paul mccabe` · memorabilia
- Gaea's Cradle · `/price/judge-promos/321/gaeas-cradle-foil` · outlier_13c
- Gaea's Cradle · `/price/magic-online-promo/476/gaeas-cradle` · goldfish_empty
- Gaea's Cradle · `/price/magic-online-promo/476/gaeas-cradle-foil` · goldfish_empty
- Gaea's Cradle · `/price/magic-online-promo/59655/gaeas-cradle` · goldfish_empty
- Gaea's Cradle · `/price/urzas-saga/321/gaeas-cradle-foil` · goldfish_empty
- Gaea's Cradle · `/price/world-championship-decks-1999/321/gaeas-cradle-matt linde` · memorabilia
- Gamble · `/price/avatar-the-last-airbender-eternal/312/gamble-showcase-foil` · goldfish_empty
- Gamble · `/price/judge-promos/132/gamble-foil` · outlier_13c
- Gamble · `/price/secret-lair/188/gamble-foil` · goldfish_empty
- Gamble · `/price/special-guests/24/gamble-mkm special guest` · outlier_13c
- Gamble · `/price/special-guests/24/gamble-mkm special guest-foil` · outlier_13c
- Gamble · `/price/urzas-saga/188/gamble-foil` · goldfish_empty
- Gamble · `/price/vintage-masters/162/gamble` · goldfish_empty
- Gamble · `/price/vintage-masters/162/gamble-foil` · goldfish_empty
- Gifts Ungiven · `/price/from-the-vault-exiled/4/gifts-ungiven` · duplicate_of /price/from-the-vault-exiled/4/gifts-ungiven-foil
- Gifts Ungiven · `/price/magic-online-promo/13/gifts-ungiven` · goldfish_empty
- Gifts Ungiven · `/price/magic-online-promo/13/gifts-ungiven-foil` · goldfish_empty
- Gifts Ungiven · `/price/magic-online-promo/70924/gifts-ungiven` · goldfish_empty
- Glacial Chasm · `/price/from-the-vault-realms/7/glacial-chasm` · duplicate_of /price/from-the-vault-realms/7/glacial-chasm-foil
- Glacial Chasm · `/price/masters-edition-ii/229/glacial-chasm` · goldfish_empty
- Glacial Chasm · `/price/masters-edition-ii/229/glacial-chasm-foil` · goldfish_empty
- Grand Arbiter Augustin IV · `/price/judge-promos/6/grand-arbiter-augustin-iv-foil` · outlier_13c
- Grand Arbiter Augustin IV · `/price/magic-online-promo/41/grand-arbiter-augustin-iv` · goldfish_empty
- Grand Arbiter Augustin IV · `/price/magic-online-promo/41/grand-arbiter-augustin-iv-foil` · goldfish_empty
- Grand Arbiter Augustin IV · `/price/secret-lair/1483/grand-arbiter-augustin-iv-fallout vault boy-vault boy, cap collector` · goldfish_empty
- Grim Monolith · `/price/magic-online-promo/61567/grim-monolith` · goldfish_empty
- Grim Monolith · `/price/magic-online-promo/61567/grim-monolith-foil` · goldfish_empty
- Grim Monolith · `/price/world-championship-decks-1999/126/grim-monolith-kai budde` · memorabilia
- Grim Monolith · `/price/world-championship-decks-2000/126/grim-monolith-jon finkel` · memorabilia
- Humility · `/price/tempest-remastered/16/humility` · goldfish_empty
- Humility · `/price/tempest-remastered/16/humility-foil` · goldfish_empty
- Humility · `/price/tempest/humility-foil` · goldfish_empty
- Imperial Seal · `/price/judge-promos/96/imperial-seal-foil` · outlier_13c
- Imperial Seal · `/price/magic-online-promo/20/imperial-seal` · goldfish_empty
- Imperial Seal · `/price/magic-online-promo/20/imperial-seal-foil` · goldfish_empty
- Imperial Seal · `/price/masters-edition-ii/96/imperial-seal` · goldfish_empty
- Imperial Seal · `/price/masters-edition-ii/96/imperial-seal-foil` · goldfish_empty
- Intuition · `/price/judge-promos/54/intuition-foil` · outlier_13c
- Intuition · `/price/magic-online-promo/415/intuition` · goldfish_empty
- Intuition · `/price/tempest-remastered/54/intuition` · goldfish_empty
- Intuition · `/price/tempest-remastered/54/intuition-foil` · goldfish_empty
- Intuition · `/price/tempest/intuition-foil` · goldfish_empty
- Jeska's Will · `/price/magic-online-promo/86058/jeskas-will` · goldfish_empty
- Jeska's Will · `/price/secrets-of-strixhaven-mystical-archive/109/jeskas-will-borderless-japanese-showcase` · outlier_13c
- Jeska's Will · `/price/secrets-of-strixhaven-mystical-archive/109/jeskas-will-borderless-japanese-showcase-foil` · goldfish_empty
- Jeska's Will · `/price/secrets-of-strixhaven-mystical-archive/174/jeskas-will-borderless-japanese-showcase-silver-scroll-foil` · goldfish_empty
- Jeska's Will · `/price/secrets-of-strixhaven-mystical-archive/44/jeskas-will-borderless-showcase` · outlier_13c
- Jeska's Will · `/price/secrets-of-strixhaven-mystical-archive/44/jeskas-will-borderless-showcase-foil` · outlier_13c
- Jin-Gitaxias, Core Augur · `/price/multiverse-legends/11/jin-gitaxias-core-augur` · outlier_13c
- Jin-Gitaxias, Core Augur · `/price/multiverse-legends/11/jin-gitaxias-core-augur-foil` · outlier_13c
- Jin-Gitaxias, Core Augur · `/price/multiverse-legends/141/jin-gitaxias-core-augur-halo foil` · goldfish_empty
- Jin-Gitaxias, Core Augur · `/price/multiverse-legends/141/jin-gitaxias-core-augur-halo foil-a13c1d38-ea07-4044-9503-6325094f6bc2` · outlier_13c
- Jin-Gitaxias, Core Augur · `/price/multiverse-legends/76/jin-gitaxias-core-augur-foil etched` · goldfish_empty
- Jin-Gitaxias, Core Augur · `/price/multiverse-legends/76/jin-gitaxias-core-augur-foil etched-f4beeba5-23c0-4571-99de-0ee34534096b` · goldfish_empty
- Jin-Gitaxias, Core Augur · `/price/secret-lair/210/jin-gitaxias-core-augur-phyrexian praetors` · goldfish_empty
- Jin-Gitaxias, Core Augur · `/price/the-list/668/jin-gitaxias-core-augur-foil` · goldfish_empty
- Kinnan, Bonder Prodigy · `/price/magic-online-promo/80851/kinnan-bonder-prodigy` · goldfish_empty
- Lion's Eye Diamond · `/price/magic-online-promo/1134/lions-eye-diamond` · goldfish_empty
- Lion's Eye Diamond · `/price/magic-online-promo/1134/lions-eye-diamond-foil` · goldfish_empty
- Lion's Eye Diamond · `/price/mirage/lions-eye-diamond-foil` · goldfish_empty
- Lion's Eye Diamond · `/price/vintage-masters/271/lions-eye-diamond` · goldfish_empty
- Lion's Eye Diamond · `/price/vintage-masters/271/lions-eye-diamond-foil` · goldfish_empty
- Lutri, the Spellchaser · `/price/magic-online-promo/80883/lutri-the-spellchaser` · goldfish_empty
- Lutri, the Spellchaser · `/price/multiverse-legends/117/lutri-the-spellchaser-foil etched` · goldfish_empty
- Lutri, the Spellchaser · `/price/multiverse-legends/117/lutri-the-spellchaser-foil etched-c378c5ec-7df1-44ae-bb1a-c44f5c501cd7` · goldfish_empty
- Lutri, the Spellchaser · `/price/multiverse-legends/182/lutri-the-spellchaser-halo foil` · goldfish_empty
- Lutri, the Spellchaser · `/price/multiverse-legends/182/lutri-the-spellchaser-halo foil-e831a43c-0389-453f-a51b-5dcd85c2ef4a` · outlier_13c
- Lutri, the Spellchaser · `/price/multiverse-legends/52/lutri-the-spellchaser` · outlier_13c
- Lutri, the Spellchaser · `/price/multiverse-legends/52/lutri-the-spellchaser-foil` · outlier_13c
- Mana Vault · `/price/30th-anniversary-edition/256/mana-vault` · goldfish_empty
- Mana Vault · `/price/30th-anniversary-edition/553/mana-vault-retro` · goldfish_empty
- Mana Vault · `/price/collectors-edition-international/260/mana-vault` · goldfish_empty
- Mana Vault · `/price/collectors-edition/260/mana-vault` · memorabilia
- Mana Vault · `/price/kaladesh-inventions/17/mana-vault` · outlier_13c
- Mana Vault · `/price/kaladesh-inventions/17/mana-vault-foil` · outlier_13c
- Mana Vault · `/price/magic-online-promo/65/mana-vault` · goldfish_empty
- Mana Vault · `/price/magic-online-promo/65/mana-vault-foil` · goldfish_empty
- Mana Vault · `/price/masters-edition-iv/214/mana-vault` · goldfish_empty
- Mana Vault · `/price/masters-edition-iv/214/mana-vault-foil` · goldfish_empty
- Mana Vault · `/price/secret-lair/796/mana-vault-fallout bonus card` · goldfish_empty
- Mana Vault · `/price/secret-lair/796/mana-vault-fallout: vault boy-rainbow-foil` · goldfish_empty
- Mana Vault · `/price/ultimate-box-topper/17/mana-vault` · goldfish_empty
- Mana Vault · `/price/ultimate-box-topper/17/mana-vault-foil` · outlier_13c
- Mana Vault · `/price/vintage-masters/274/mana-vault` · goldfish_empty
- Mana Vault · `/price/vintage-masters/274/mana-vault-foil` · goldfish_empty
- Mishra's Workshop · `/price/masters-edition-iv/247/mishras-workshop` · goldfish_empty
- Mishra's Workshop · `/price/masters-edition-iv/247/mishras-workshop-foil` · goldfish_empty
- Mishra's Workshop · `/price/vintage-masters/305/mishras-workshop` · goldfish_empty
- Mishra's Workshop · `/price/vintage-masters/305/mishras-workshop-foil` · goldfish_empty
- Mox Diamond · `/price/from-the-vault-relics/10/mox-diamond` · duplicate_of /price/from-the-vault-relics/10/mox-diamond-foil
- Mox Diamond · `/price/stronghold/mox-diamond-foil` · goldfish_empty
- Mox Diamond · `/price/tempest-remastered/228/mox-diamond` · goldfish_empty
- Mox Diamond · `/price/tempest-remastered/228/mox-diamond-foil` · goldfish_empty
- Mystical Tutor · `/price/avatar-the-last-airbender-eternal/308/mystical-tutor-showcase-foil` · goldfish_empty
- Mystical Tutor · `/price/from-the-vault-exiled/8/mystical-tutor` · duplicate_of /price/from-the-vault-exiled/8/mystical-tutor-foil
- Mystical Tutor · `/price/magic-online-promo/70926/mystical-tutor` · goldfish_empty
- Mystical Tutor · `/price/mirage/mystical-tutor-foil` · goldfish_empty
- Mystical Tutor · `/price/world-championship-decks-2000/83/mystical-tutor-tom van de logt` · memorabilia
- Narset, Parter of Veils · `/price/commander-masters/853/narset-parter-of-veils-foil` · goldfish_empty
- Narset, Parter of Veils · `/price/magic-online-promo/72269/narset-parter-of-veils` · goldfish_empty
- Narset, Parter of Veils · `/price/magic-online-promo/78003/narset-parter-of-veils` · goldfish_empty
- Narset, Parter of Veils · `/price/magic-online-promo/78003/narset-parter-of-veils-foil` · goldfish_empty
- Narset, Parter of Veils · `/price/mystery-booster-2/32/narset-parter-of-veils-white-bordered` · goldfish_empty
- Natural Order · `/price/judge-promos/177/natural-order-foil` · outlier_13c
- Natural Order · `/price/magic-online-promo/961/natural-order` · goldfish_empty
- Natural Order · `/price/magic-online-promo/961/natural-order-foil` · goldfish_empty
- Natural Order · `/price/mystery-booster-2/210/natural-order-futureshifted` · goldfish_empty
- Natural Order · `/price/mystery-booster-2/210/natural-order-futureshifted-foil` · goldfish_empty
- Natural Order · `/price/strixhaven-mystical-archive/117/natural-order-japanese` · outlier_13c
- Natural Order · `/price/strixhaven-mystical-archive/117/natural-order-japanese-foil` · outlier_13c
- Natural Order · `/price/strixhaven-mystical-archive/117/natural-order-japanese-foil-etched` · outlier_13c
- Natural Order · `/price/strixhaven-mystical-archive/54/natural-order` · outlier_13c
- Natural Order · `/price/strixhaven-mystical-archive/54/natural-order-foil` · outlier_13c
- Natural Order · `/price/strixhaven-mystical-archive/54/natural-order-foil-etched` · outlier_13c
- Natural Order · `/price/visions/natural-order-foil` · goldfish_empty
- Necropotence · `/price/enchanting-tales/31/necropotence` · outlier_13c
- Necropotence · `/price/enchanting-tales/31/necropotence-foil` · outlier_13c
- Necropotence · `/price/enchanting-tales/74/necropotence-borderless anime` · outlier_13c
- Necropotence · `/price/enchanting-tales/74/necropotence-borderless anime-foil` · outlier_13c
- Necropotence · `/price/enchanting-tales/94/necropotence-borderless anime confetti foil` · outlier_13c
- Necropotence · `/price/from-the-vault-exiled/9/necropotence` · duplicate_of /price/from-the-vault-exiled/9/necropotence-foil
- Necropotence · `/price/masters-edition-ii/107/necropotence` · goldfish_empty
- Necropotence · `/price/masters-edition-ii/107/necropotence-foil` · goldfish_empty
- Necropotence · `/price/pro-tour-collector-set/154/necropotence-leon lindback` · memorabilia
- Necropotence · `/price/vanguard/necropotence-avatar` · goldfish_other_card
- Necropotence · `/price/vintage-masters/130/necropotence` · goldfish_empty
- Necropotence · `/price/vintage-masters/130/necropotence-foil` · goldfish_empty
- Notion Thief · `/price/pioneer-masters/notion-thief` · goldfish_empty
- Notion Thief · `/price/secret-lair/2348/notion-thief-borderless-maho gakuin seishun hakusho` · unmapped_set_only_conflict
- Notion Thief · `/price/secret-lair/2482/notion-thief-mahō gakuin seishun hakusho — 魔法学院青春白書` · goldfish_empty
- Notion Thief · `/price/special-guests/36/notion-thief-otj special guest` · outlier_13c
- Notion Thief · `/price/special-guests/36/notion-thief-otj special guest-foil` · outlier_13c
- Opposition Agent · `/price/magic-online-promo/86078/opposition-agent` · goldfish_empty
- Opposition Agent · `/price/marvel-bonus-sheet/19/opposition-agent-borderless-full-art` · outlier_13c
- Opposition Agent · `/price/marvel-bonus-sheet/19/opposition-agent-borderless-full-art-foil` · outlier_13c
- Opposition Agent · `/price/through-the-omenpaths-brawl/opposition-agent` · goldfish_empty
- Orcish Bowmasters · `/price/the-hobbit-commander/59/orcish-bowmasters-borderless-surge-foil` · goldfish_empty
- Orcish Bowmasters · `/price/the-lord-of-the-rings-tales-of-middle-earth/433/orcish-bowmasters-showcase` · goldfish_empty
- Orcish Bowmasters · `/price/the-lord-of-the-rings-tales-of-middle-earth/433/orcish-bowmasters-showcase-foil` · goldfish_empty
- Orcish Bowmasters · `/price/the-lord-of-the-rings-tales-of-middle-earth/orcish-bowmasters-magic arena rebalanced` · goldfish_other_card
- Panoptic Mirror · `/price/the-zeta-set/110/panoptic-mirror-full-art` · goldfish_empty
- Panoptic Mirror · `/price/the-zeta-set/231/panoptic-mirror-Photocopy Negative-full-art` · goldfish_empty
- Panoptic Mirror · `/price/the-zeta-set/352/panoptic-mirror-Color Banding-full-art` · goldfish_empty
- Rhystic Study · `/price/enchanting-tales/25/rhystic-study` · outlier_13c
- Rhystic Study · `/price/enchanting-tales/25/rhystic-study-foil` · outlier_13c
- Rhystic Study · `/price/enchanting-tales/71/rhystic-study-borderless anime` · outlier_13c
- Rhystic Study · `/price/enchanting-tales/71/rhystic-study-borderless anime-foil` · outlier_13c
- Rhystic Study · `/price/enchanting-tales/91/rhystic-study-borderless anime confetti foil` · outlier_13c
- Rhystic Study · `/price/judge-promos/45/rhystic-study-foil` · outlier_13c
- Rhystic Study · `/price/jumpstart-2022/114/rhystic-study-foil` · goldfish_empty
- Rhystic Study · `/price/legendary-cube/32/rhystic-study` · goldfish_empty
- Rhystic Study · `/price/legendary-cube/32/rhystic-study-foil` · goldfish_empty
- Rhystic Study · `/price/magic-online-promo/69943/rhystic-study` · goldfish_empty
- Rhystic Study · `/price/secret-lair/478/rhystic-study` · goldfish_empty
- Rhystic Study · `/price/secret-lair/478/rhystic-study-unstable harmonics` · goldfish_empty
- Rhystic Study · `/price/the-list/45/rhystic-study` · goldfish_empty
- Rhystic Study · `/price/theme-deck-set/45/rhystic-study` · goldfish_empty
- Serra's Sanctum · `/price/urzas-saga/325/serras-sanctum-foil` · goldfish_empty
- Smothering Tithe · `/price/enchanting-tales/13/smothering-tithe` · outlier_13c
- Smothering Tithe · `/price/enchanting-tales/13/smothering-tithe-foil` · outlier_13c
- Smothering Tithe · `/price/enchanting-tales/67/smothering-tithe-borderless anime` · outlier_13c
- Smothering Tithe · `/price/enchanting-tales/67/smothering-tithe-borderless anime-foil` · outlier_13c
- Smothering Tithe · `/price/enchanting-tales/87/smothering-tithe-borderless anime confetti foil` · outlier_13c
- Smothering Tithe · `/price/magic-online-promo/7/smothering-tithe` · goldfish_empty
- Smothering Tithe · `/price/magic-online-promo/7/smothering-tithe-foil` · goldfish_empty
- Smothering Tithe · `/price/ravnica-allegiance/22/smothering-tithe-planeswalker stamp` · goldfish_empty
- Smothering Tithe · `/price/ravnica-allegiance/22/smothering-tithe-planeswalker stamp-foil` · goldfish_empty
- Smothering Tithe · `/price/theros-beyond-death-promos/22/smothering-tithe-planeswalker stamp` · goldfish_empty
- Smothering Tithe · `/price/theros-beyond-death-promos/22/smothering-tithe-planeswalker stamp-foil` · goldfish_empty
- Survival of the Fittest · `/price/exodus/129/survival-of-the-fittest-foil` · goldfish_empty
- Survival of the Fittest · `/price/judge-promos/199/survival-of-the-fittest-foil` · outlier_13c
- Survival of the Fittest · `/price/magic-online-promo/951/survival-of-the-fittest` · goldfish_empty
- Survival of the Fittest · `/price/magic-online-promo/951/survival-of-the-fittest-foil` · goldfish_empty
- Survival of the Fittest · `/price/tempest-remastered/199/survival-of-the-fittest` · goldfish_empty
- Survival of the Fittest · `/price/tempest-remastered/199/survival-of-the-fittest-foil` · goldfish_empty
- Survival of the Fittest · `/price/vintage-masters/234/survival-of-the-fittest` · goldfish_empty
- Survival of the Fittest · `/price/vintage-masters/234/survival-of-the-fittest-foil` · goldfish_empty
- Survival of the Fittest · `/price/world-championship-decks-1998/129/survival-of-the-fittest-brian selden` · memorabilia
- Teferi's Protection · `/price/judge-promos/8/teferis-protection-foil` · goldfish_empty
- Teferi's Protection · `/price/magic-online-promo/6/teferis-protection` · goldfish_empty
- Teferi's Protection · `/price/magic-online-promo/6/teferis-protection-foil` · goldfish_empty
- Teferi's Protection · `/price/secret-lair-drop-series-2020-mtgo/164/teferis-protection-foil` · goldfish_empty
- Teferi's Protection · `/price/secret-lair-drop-series-2020-mtgo/teferis-protection` · goldfish_empty
- Teferi's Protection · `/price/strixhaven-mystical-archive/11/teferis-protection` · outlier_13c
- Teferi's Protection · `/price/strixhaven-mystical-archive/11/teferis-protection-foil` · outlier_13c
- Teferi's Protection · `/price/strixhaven-mystical-archive/11/teferis-protection-foil-etched` · outlier_13c
- Teferi's Protection · `/price/strixhaven-mystical-archive/74/teferis-protection-japanese` · outlier_13c
- Teferi's Protection · `/price/strixhaven-mystical-archive/74/teferis-protection-japanese-foil` · outlier_13c
- Teferi's Protection · `/price/strixhaven-mystical-archive/74/teferis-protection-japanese-foil-etched` · outlier_13c
- Teferi's Protection · `/price/the-list/178/teferis-protection` · goldfish_empty
- Teferi's Protection · `/price/treasure-chest/65701/teferis-protection` · goldfish_empty
- Teferi's Protection · `/price/treasure-chest/65701/teferis-protection-foil` · goldfish_empty
- Tergrid, God of Fright // Tergrid's Lantern · `/price/magic-online-promo/45/tergrid-god-of-fright` · goldfish_empty
- Tergrid, God of Fright // Tergrid's Lantern · `/price/magic-online-promo/tergrid-god-of-fright` · goldfish_empty
- Thassa's Oracle · `/price/magic-online-promo/79909/thassas-oracle` · goldfish_empty
- Thassa's Oracle · `/price/mystery-booster-2/175/thassas-oracle-futureshifted` · goldfish_empty
- Thassa's Oracle · `/price/mystery-booster-2/175/thassas-oracle-futureshifted-foil` · goldfish_empty
- Thassa's Oracle · `/price/theros-beyond-death/73/thassas-oracle-planeswalker stamp` · duplicate_of /price/theros-beyond-death-promos/73/thassas-oracle-planeswalker stamp
- Thassa's Oracle · `/price/theros-beyond-death/73/thassas-oracle-planeswalker stamp-foil` · duplicate_of /price/theros-beyond-death-promos/73/thassas-oracle-planeswalker stamp-foil
- The One Ring · `/price/the-hobbit-commander/84/the-one-ring-borderless-surge-foil` · goldfish_empty
- The One Ring · `/price/the-lord-of-the-rings-tales-of-middle-earth/380/the-one-ring-extended` · duplicate_of /price/the-lord-of-the-rings-tales-of-middle-earth/380/the-one-ring-extended-faabe2fc-a9bb-48a8-8a72-f5aadfab3a1d
- The One Ring · `/price/the-lord-of-the-rings-tales-of-middle-earth/451/the-one-ring-borderless` · goldfish_empty
- The One Ring · `/price/the-lord-of-the-rings-tales-of-middle-earth/451/the-one-ring-borderless-foil` · goldfish_empty
- The One Ring · `/price/the-lord-of-the-rings-tales-of-middle-earth/451/the-one-ring-showcase` · goldfish_empty
- The One Ring · `/price/the-lord-of-the-rings-tales-of-middle-earth/451/the-one-ring-showcase-foil` · goldfish_empty
- The One Ring · `/price/the-lord-of-the-rings-tales-of-middle-earth/791/the-one-ring-extended-surge foil` · goldfish_empty
- The One Ring · `/price/the-lord-of-the-rings-tales-of-middle-earth/the-one-ring-magic arena rebalanced` · goldfish_other_card
- The One Ring · `/price/the-lord-of-the-rings-tales-of-middle-earth/the-one-ring-one of one-serialized` · goldfish_empty
- The Tabernacle at Pendrell Vale · `/price/magic-online-promo/60450/the-tabernacle-at-pendrell-vale` · goldfish_empty
- The Tabernacle at Pendrell Vale · `/price/masters-edition-iii/212/the-tabernacle-at-pendrell-vale` · goldfish_empty
- The Tabernacle at Pendrell Vale · `/price/masters-edition-iii/212/the-tabernacle-at-pendrell-vale-foil` · goldfish_empty
- Trinisphere · `/price/from-the-vault-exiled/15/trinisphere` · duplicate_of /price/from-the-vault-exiled/15/trinisphere-foil
- Trinisphere · `/price/kaladesh-inventions/52/trinisphere` · outlier_13c
- Trinisphere · `/price/kaladesh-inventions/52/trinisphere-foil` · outlier_13c
- Trouble in Pairs · `/price/teenage-mutant-ninja-turtles-bonus-sheet/3/trouble-in-pairs-borderless` · outlier_13c
- Trouble in Pairs · `/price/teenage-mutant-ninja-turtles-bonus-sheet/trouble-in-pairs-borderless-foil` · outlier_13c
- Underworld Breach · `/price/magic-online-promo/79977/underworld-breach` · goldfish_empty
- Underworld Breach · `/price/mystery-booster-2/200/underworld-breach-futureshifted` · goldfish_empty
- Underworld Breach · `/price/mystery-booster-2/200/underworld-breach-futureshifted-foil` · goldfish_empty
- Underworld Breach · `/price/secret-lair/2045/underworld-breach-raised foil-vroooooommmmmm` · goldfish_empty
- Underworld Breach · `/price/special-guests/9/underworld-breach-lci special guest` · outlier_13c
- Underworld Breach · `/price/special-guests/9/underworld-breach-lci special guest-foil` · outlier_13c
- Underworld Breach · `/price/teenage-mutant-ninja-turtles-bonus-sheet/10/underworld-breach-borderless` · outlier_13c
- Underworld Breach · `/price/teenage-mutant-ninja-turtles-bonus-sheet/underworld-breach-borderless-foil` · outlier_13c
- Underworld Breach · `/price/theros-beyond-death/161/underworld-breach-planeswalker stamp` · duplicate_of /price/theros-beyond-death-promos/161/underworld-breach-planeswalker stamp
- Underworld Breach · `/price/theros-beyond-death/161/underworld-breach-planeswalker stamp-foil` · duplicate_of /price/theros-beyond-death-promos/161/underworld-breach-planeswalker stamp-foil
- Urza, Lord High Artificer · `/price/magic-online-promo/14/urza-lord-high-artificer` · goldfish_empty
- Urza, Lord High Artificer · `/price/mystery-booster-2/244/urza-lord-high-artificer-futureshifted` · goldfish_empty
- Urza, Lord High Artificer · `/price/mystery-booster-2/244/urza-lord-high-artificer-futureshifted-foil` · goldfish_empty
- Vampiric Tutor · `/price/judge-promos/112/vampiric-tutor-foil` · outlier_13c
- Vampiric Tutor · `/price/judge-promos/vampiric-tutor-j18-foil` · outlier_13c
- Vampiric Tutor · `/price/magic-online-promo/422/vampiric-tutor` · goldfish_empty
- Vampiric Tutor · `/price/magic-online-promo/86086/vampiric-tutor` · goldfish_empty
- Vampiric Tutor · `/price/secrets-of-strixhaven-mystical-archive/100/vampiric-tutor-borderless-full-art-japanese-showcase` · outlier_13c
- Vampiric Tutor · `/price/secrets-of-strixhaven-mystical-archive/100/vampiric-tutor-borderless-full-art-japanese-showcase-foil` · goldfish_empty
- Vampiric Tutor · `/price/secrets-of-strixhaven-mystical-archive/165/vampiric-tutor-borderless-full-art-japanese-showcase-silver-scroll-foil` · goldfish_empty
- Vampiric Tutor · `/price/secrets-of-strixhaven-mystical-archive/35/vampiric-tutor-borderless-showcase` · outlier_13c
- Vampiric Tutor · `/price/secrets-of-strixhaven-mystical-archive/35/vampiric-tutor-borderless-showcase-foil` · outlier_13c
- Vampiric Tutor · `/price/vintage-masters/145/vampiric-tutor` · goldfish_empty
- Vampiric Tutor · `/price/vintage-masters/145/vampiric-tutor-foil` · goldfish_empty
- Vampiric Tutor · `/price/visions/vampiric-tutor-foil` · goldfish_empty
- Vampiric Tutor · `/price/world-championship-decks-1999/161/vampiric-tutor-jakub slemr` · memorabilia
- Vorinclex, Voice of Hunger · `/price/multiverse-legends/159/vorinclex-voice-of-hunger-halo foil` · goldfish_empty
- Vorinclex, Voice of Hunger · `/price/multiverse-legends/159/vorinclex-voice-of-hunger-halo foil-0586995d-2fec-46b7-a663-a67c4cc1f5c9` · outlier_13c
- Vorinclex, Voice of Hunger · `/price/multiverse-legends/29/vorinclex-voice-of-hunger` · outlier_13c
- Vorinclex, Voice of Hunger · `/price/multiverse-legends/29/vorinclex-voice-of-hunger-foil` · outlier_13c
- Vorinclex, Voice of Hunger · `/price/multiverse-legends/94/vorinclex-voice-of-hunger-foil etched` · goldfish_empty
- Vorinclex, Voice of Hunger · `/price/multiverse-legends/94/vorinclex-voice-of-hunger-foil etched-e358250d-ce16-446a-8c76-010d5b62c78d` · goldfish_empty
- Vorinclex, Voice of Hunger · `/price/secret-lair/1623/vorinclex-voice-of-hunger-outlaw anthology volume 2: sinister scoundrels` · goldfish_empty
- Vorinclex, Voice of Hunger · `/price/secret-lair/213/vorinclex-voice-of-hunger-phyrexian praetors` · goldfish_empty
- Winota, Joiner of Forces · `/price/ikoria-lair-of-behemoths/winota-joiner-of-forces-magic arena rebalanced` · goldfish_other_card
- Winota, Joiner of Forces · `/price/magic-online-promo/80807/winota-joiner-of-forces` · goldfish_empty
- Worldly Tutor · `/price/avatar-the-last-airbender-eternal/314/worldly-tutor-showcase-foil` · goldfish_empty
- Worldly Tutor · `/price/mirage/worldly-tutor-foil` · goldfish_empty
- Yuriko, the Tiger's Shadow · `/price/judge-promos/52/yuriko-the-tigers-shadow-foil` · outlier_13c
- Yuriko, the Tiger's Shadow · `/price/the-list/1852/yuriko-the-tigers-shadow` · goldfish_empty
- Yuriko, the Tiger's Shadow · `/price/treasure-chest/52/yuriko-the-tigers-shadow-foil` · goldfish_empty
- Yuriko, the Tiger's Shadow · `/price/treasure-chest/70651/yuriko-the-tigers-shadow` · goldfish_empty
