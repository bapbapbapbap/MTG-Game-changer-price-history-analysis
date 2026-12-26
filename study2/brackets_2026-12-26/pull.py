import json, time, urllib.request, urllib.parse, csv, re
H={"User-Agent":"game-changer-study/1.0","Accept":"application/json"}
def search(q):
    url="https://api.scryfall.com/cards/search?"+urllib.parse.urlencode({"q":q,"unique":"cards","order":"name"})
    out=[]
    while url:
        j=json.load(urllib.request.urlopen(urllib.request.Request(url,headers=H)))
        out+=j["data"]; url=j.get("next_page"); time.sleep(0.15)
    return out
def text(c):
    if "oracle_text" in c: return c["oracle_text"]
    return "\n//\n".join(f.get("oracle_text","") for f in c.get("card_faces",[]))
sets={"game_changer":"is:gamechanger","mass_land_denial":"otag:mass-land-denial","extra_turn":'(otag:extra-turn or o:"extra turn")'}
allc={}
for k,q in sets.items():
    cs=search(q+" game:paper"); print(k,len(cs))
    for c in cs:
        allc.setdefault(c["oracle_id"],{"c":c,"tags":set()})["tags"].add(k)
json.dump({o:{"name":v["c"]["name"],"tags":sorted(v["tags"]),"type":v["c"]["type_line"],"text":text(v["c"]),
  "commander":v["c"]["legalities"]["commander"],"cmc":v["c"].get("cmc"),"released":v["c"]["released_at"]} for o,v in allc.items()},
  open("cards.json","w"),indent=1)
