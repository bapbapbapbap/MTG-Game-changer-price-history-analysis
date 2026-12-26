import json,re,csv
cards=json.load(open("fastmana_candidates.json"))
def first_add(t):
    # mana symbols in the first "Add ..." clause
    m=re.search(r"[Aa]dd ((?:\{[^}]+\})+)",t)
    if m: return len(re.findall(r"\{[WUBRGC]\}",m.group(1)))
    m=re.search(r"[Aa]dd (one|two|three|four|five) mana",t)
    if m: return {"one":1,"two":2,"three":3,"four":4,"five":5}[m.group(1)]
    if re.search(r"[Aa]dd .* for each",t): return 9  # scaling (Cradle, Sanctum, Academy)
    return 0
rows=[]
for o,c in cards.items():
    t=c["text"]; et="enters tapped" in t or "enters the battlefield tapped" in t
    prod=first_add(t); cmc=c["cmc"] or 0
    land="Land" in c["type"]
    net=prod-cmc
    rows.append({**{k:c[k] for k in("name","type","mana_cost","cmc","commander","gc")},"oracle_id":o,"queries":"+".join(c["q"]),
                 "produces_first":prod,"net_first_turn":net,"enters_tapped":et,"land":land,
                 "auto_fast": (not et) and (prod>=2 if land else net>=1 or (cmc==0 and prod>=1)),
                 "text":" ".join(t.split())[:200]})
rows.sort(key=lambda r:(not r["auto_fast"],r["name"]))
json.dump(rows,open("fastmana_rows.json","w"),indent=1)
print(sum(r["auto_fast"] for r in rows),"auto-flagged of",len(rows))
for r in rows:
    if r["auto_fast"]: print(f'{r["name"]} | {r["type"]} | {r["mana_cost"]} | net {r["net_first_turn"]} | {r["commander"]} | GC {r["gc"]} :: {r["text"][:110]}')
