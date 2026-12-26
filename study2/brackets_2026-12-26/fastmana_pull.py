import json, time, urllib.request, urllib.parse, re
H={"User-Agent":"game-changer-study/1.0","Accept":"application/json"}
def search(q):
    url="https://api.scryfall.com/cards/search?"+urllib.parse.urlencode({"q":q+" game:paper","unique":"cards","order":"name"})
    out=[]
    while url:
        try: j=json.load(urllib.request.urlopen(urllib.request.Request(url,headers=H)))
        except urllib.error.HTTPError as e: print(q, e); return out
        out+=j["data"]; url=j.get("next_page"); time.sleep(0.15)
    return out
Q={"rock_cmc_le2":"otag:mana-rock cmc<=2",
   "ritual":"otag:ritual",
   "zero_cost_mana":'cmc=0 o:"add {" -t:land',
   "exile_from_hand_mana":'o:"exile this card from your hand: add"',
   "land_multi":'t:land (o:"add {C}{C}" or o:"for each" o:"add" or o:"add {B}{B}{B}" or o:"two mana" or o:"three mana")',
   "land_free_first":'t:land o:"opening hand"'}
cards={}
for k,q in Q.items():
    cs=search(q); print(k,len(cs))
    for c in cs:
        t=c.get("oracle_text") or " // ".join(f.get("oracle_text","") for f in c.get("card_faces",[]))
        e=cards.setdefault(c["oracle_id"],{"name":c["name"],"cmc":c.get("cmc"),"mana_cost":c.get("mana_cost") or (c.get("card_faces") or [{}])[0].get("mana_cost",""),
            "type":c["type_line"],"text":t,"commander":c["legalities"]["commander"],"gc":bool(c.get("game_changer")),"q":[]})
        e["q"].append(k)
json.dump(cards,open("fastmana_candidates.json","w"),indent=1); print("total",len(cards))
