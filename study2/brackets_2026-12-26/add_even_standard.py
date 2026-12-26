"""Additions under the even standard (2026-12-26). Run once from this folder; prints what it changed.

Mass land denial: Scryfall Tagger's list already takes cards that keep lands tapped or make
players sacrifice them for as long as the card stays (Static Orb, Winter Orb, Choke, Pox).
Five legal cards do the same and were missing; one-turn effects (Exhaustion, Mana Short) and
enters-tapped hosers (Kismet, Root Maze) stay out, as Tagger leaves them out.

Fast mana: Irencrag Feat (+3, no setup) was missed because petal_scan.py read "Add seven {R}"
as zero mana.

Game Changers: Wizards' five categories from the December 14, 2026 article.
"""
import pandas as pd

MLD_ADD = [("Vorinclex, Voice of Hunger", "dbf0ad03-ab31-49d2-89b1-05b45948a61f", "Legendary Creature"),
           ("Tangle Wire", "c4ea0931-43e0-4214-9e0b-213eee3a7e69", "Artifact"),
           ("Mana Web", "82909ff4-f6f7-44f1-bbd0-6e54afa5ee6d", "Artifact"),
           ("Opposition", "bf0b252d-1295-44e4-bac3-113b5732a2a9", "Enchantment"),
           ("Smokestack", "fda61506-ed79-47fd-badd-639185297913", "Artifact")]
SRC = "even standard: same class as Tagger's Static Orb / Winter Orb / Choke / Pox (Claude, 2026-12-26)"
mld = pd.read_csv("mass_land_denial.csv")
new = [dict(card=c, oracle_id=o, commander="legal", game_changer=False, type_line=t, source=SRC)
       for c, o, t in MLD_ADD if c not in set(mld.card)]
mld = pd.concat([mld, pd.DataFrame(new)]).sort_values("card")
mld.to_csv("mass_land_denial.csv", index=False)
print(f"mass_land_denial.csv: +{len(new)} -> {len(mld)} rows ({(mld.commander=='legal').sum()} legal)")

fm = pd.read_csv("fast_mana.csv")
if "Irencrag Feat" not in set(fm.card):
    fm = pd.concat([fm, pd.DataFrame([dict(card="Irencrag Feat", oracle_id="2d550e17-7340-4b11-8b25-1d4f1a58f82f",
        tier="unconditional", kind_or_condition="ritual (+3; then only one more spell this turn)", commander="legal",
        game_changer=False, permanent_fast_mana_WotC=False, allowed_every_bracket=True, named_by_community="")])])
    fm.to_csv("fast_mana.csv", index=False)
    print(f"fast_mana.csv: +Irencrag Feat -> {len(fm)} rows")

CAT = {
 "Disruption": ["Aura Shards", "Braids, Cabal Minion", "Cyclonic Rift", "Drannith Magistrate", "Farewell",
   "Fierce Guardianship", "Force of Will", "Glacial Chasm", "Grand Arbiter Augustin IV", "Humility",
   "Narset, Parter of Veils", "Notion Thief", "Opposition Agent", "Orcish Bowmasters", "Teferi's Protection",
   "Tergrid, God of Fright // Tergrid's Lantern", "The Tabernacle at Pendrell Vale"],
 "Tutors": ["Crop Rotation", "Demonic Consultation", "Demonic Tutor", "Enlightened Tutor", "Entomb", "Gamble",
   "Gifts Ungiven", "Imperial Seal", "Intuition", "Mystical Tutor", "Natural Order", "Survival of the Fittest",
   "Tainted Pact", "Vampiric Tutor", "Worldly Tutor"],
 "Resource Advantage": ["Bolas's Citadel", "Field of the Dead", "Griselbrand", "Jeska's Will", "Mana Drain",
   "Necropotence", "Rhystic Study", "Seedborn Muse", "Smothering Tithe", "Sylvan Primordial", "The One Ring"],
 "Permanent Fast Mana": ["Ancient Tomb", "Chrome Mox", "Gaea's Cradle", "Gemstone Caverns", "Grim Monolith",
   "Lion's Eye Diamond", "Mana Vault", "Mishra's Workshop", "Mox Amber", "Mox Diamond", "Mox Opal", "Serra's Sanctum"],
 "Combo Pieces": ["Ad Nauseam", "Displacer Kitten", "Thassa's Oracle", "Underworld Breach"]}
lookup = {c: k for k, v in CAT.items() for c in v}
gc = pd.read_csv("game_changers.csv")
gc["wotc_category"] = gc.card.map(lookup)
miss = gc[gc.wotc_category.isna()].card.tolist()
assert not miss, f"no category for {miss}"
assert sum(map(len, CAT.values())) == len(gc) == 59
assert set(gc.loc[gc.permanent_fast_mana.astype(str) == "True", "card"]) == set(CAT["Permanent Fast Mana"])
gc.to_csv("game_changers.csv", index=False)
print("game_changers.csv: wotc_category added;", gc.wotc_category.value_counts().to_dict())
