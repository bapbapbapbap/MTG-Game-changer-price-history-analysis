import json, csv
d=json.load(open("cards.json"))
# name: (source, who, afterwards, repeat, drawback)
# afterwards (spells): graveyard | exiles_self | shuffles_self | returns_to_hand ; permanents: stays | leaves
M={
"Alchemist's Gambit":("spell","self","graveyard","once","lose_game unless cleaved"),
"Alrund's Epiphany":("spell","self","exiles_self","once",""),
"Beacon of Tomorrows":("spell","any_player","shuffles_self","once",""),
"Capture of Jingzhou":("spell","self","graveyard","once",""),
"Chance for Glory":("spell","self","graveyard","once","lose_game"),
"Emrakul, the Aeons Torn":("cast_trigger","self","n/a","once","banned"),
"Emrakul, the Promised End":("cast_trigger","opponent","n/a","once","gives opponent an extra turn"),
"Eon Frolicker":("etb_trigger","opponent","n/a","once","gives opponent an extra turn"),
"Expropriate":("spell","self","exiles_self","once","vote"),
"Final Fortune":("spell","self","graveyard","once","lose_game"),
"Gerrard's Hourglass Pendant":("stops_extra_turns","none","n/a","n/a","prevents extra turns"),
"Gonti's Aether Heart":("activated","self","leaves (exiles self)","once","energy"),
"H.M.S. Bounty, Unlikely Timeship":("triggered","self","stays","once per game","needs a Whale"),
"Ichormoon Gauntlet":("granted_loyalty","self","stays","repeatable","planeswalker -12"),
"Kang the Conqueror":("activated","self","stays","once (power-up)",""),
"Karn's Temporal Sundering":("spell","any_player","exiles_self","once","legendary sorcery"),
"Last Chance":("spell","self","graveyard","once","lose_game"),
"Lighthouse Chronologist":("triggered","self","stays","repeatable","level 7+"),
"Lost Isle Calling":("activated","self","leaves (exiles self)","once","7+ verse counters"),
"Magistrate's Scepter":("activated","self","stays","repeatable","charge counters"),
"Magosi, the Waterveil":("activated","self","returns_to_hand","repeatable","skip a turn first"),
"Medomai the Ageless":("triggered","self","stays","repeatable","combat damage; not during extra turns"),
"Mu Yanling":("loyalty","self","stays","once","-10"),
"Nexus of Fate":("spell","self","shuffles_self","once",""),
"Notorious Throng":("spell","self","graveyard","once","prowl only"),
"Part the Waterveil":("spell","self","exiles_self","once",""),
"Perch Protection":("spell","opponent","graveyard","once","gift: opponent's extra turn"),
"Phone a Friend":("spell","n/a","n/a","n/a","not tournament legal"),
"Plea for Power":("spell","self","graveyard","once","vote"),
"Ral Zarek":("loyalty","self","stays","once","-7, coin flips"),
"Regenerations Restored":("triggered","self","leaves (exiles self)","once","vanishing 12"),
"Rise of the Eldrazi":("spell","self","exiles_self","once",""),
"Sage of Hours":("activated","self","stays","repeatable","+1/+1 counters"),
"Savor the Moment":("spell","self","graveyard","once","skip untap"),
"Search the City":("triggered","self","leaves (sacrificed)","once",""),
"Second Chance":("triggered","self","leaves (sacrificed)","once","5 or less life"),
"Seedtime":("spell","self","graveyard","once","opponent cast blue"),
"Stitch in Time":("spell","self","graveyard","once","coin flip"),
"Stranglehold":("stops_extra_turns","none","n/a","n/a","prevents opponents' extra turns"),
"Teferi, Master of Time":("loyalty","self","stays","once","-10, two turns"),
"Teferi, Timebender":("loyalty","self","stays","once","-9"),
"Temporal Extortion":("spell","self","graveyard","once","counterable by paying half life"),
"Temporal Manipulation":("spell","self","graveyard","once",""),
"Temporal Mastery":("spell","self","exiles_self","once",""),
"Temporal Trespass":("spell","self","exiles_self","once",""),
"The Legend of Kuruk // Avatar Kuruk":("activated","self","stays","once (exhaust)","waterbend 20"),
"Time Sieve":("activated","self","stays","repeatable","sacrifice five artifacts"),
"Time Stretch":("spell","any_player","graveyard","once","two turns"),
"Time Vault":("activated","self","stays","repeatable","banned"),
"Time Walk":("spell","self","graveyard","once","banned"),
"Time Warp":("spell","any_player","graveyard","once",""),
"Timesifter":("triggered","random_player","stays","repeatable","symmetric"),
"Timestream Navigator":("activated","self","leaves (bottom of library)","once","city's blessing"),
"Trouble in Pairs":("stops_extra_turns","none","n/a","n/a","prevents opponents' extra turns"),
"Twice Upon a Time // Unlikely Meeting":("spell","self","exiles_self","once","two Doctors"),
"Ugin's Nexus":("leaves_trigger","self","leaves (exiles self)","once","also prevents extra turns"),
"Ultimecia, Time Sorceress // Ultimecia, Omnipotent":("transform_trigger","self","stays","once",""),
"Walk the Aeons":("spell","any_player","returns_to_hand","repeatable","buyback: sacrifice three Islands"),
"Wanderwine Prophets":("triggered","self","stays","repeatable","sacrifice a Merfolk"),
"Warrior's Oath":("spell","self","graveyard","once","lose_game"),
"Wormfang Manta":("leaves_trigger","self","n/a","once","skip a turn first"),
}
rows=[]
for o,v in d.items():
    if "extra_turn" not in v["tags"]: continue
    s,who,aft,rep,dr=M[v["name"]]
    loop = ("graveyard (recursion can loop it)" if aft=="graveyard" else
            "returns to hand" if aft=="returns_to_hand" else
            "repeatable on the battlefield" if rep.startswith("repeatable") else
            "shuffles into library" if aft=="shuffles_self" else
            "exiles itself" if aft in("exiles_self",) or "exiles self" in aft else "")
    rows.append({"card":v["name"],"oracle_id":o,"commander":v["commander"],"game_changer":"game_changer" in v["tags"],
                 "source":s,"who_gets_turn":who,"after_use":aft,"repeat":rep,"loop_route":loop,"conditions":dr,
                 "in_scryfall_tag":"otag:extra-turn" ,"mana_value":v["cmc"]})
rows.sort(key=lambda r:r["card"])
with open("extra_turns.csv","w",newline="") as f:
    w=csv.DictWriter(f,list(rows[0])); w.writeheader(); w.writerows(rows)
grants=[r for r in rows if r["who_gets_turn"] not in("none","n/a") and r["commander"]=="legal"]
from collections import Counter
print("legal in Commander, grant an extra turn:",len(grants))
print(Counter(r["loop_route"] or "other" for r in grants))
print("self-only, legal, NOT exiling itself, spells:", [r["card"] for r in grants if r["source"]=="spell" and r["after_use"]=="graveyard" and r["who_gets_turn"] in("self","any_player")])
print("GC among extra-turn cards:",[r["card"] for r in rows if r["game_changer"]])
