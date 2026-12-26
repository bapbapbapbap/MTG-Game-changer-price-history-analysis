import json, re, sys, csv
sys.path.insert(0, sys.argv[1] + "/scrapers")
import reveal_dates as R
NUM={"one":1,"two":2,"three":3,"four":4,"five":5,"six":6,"seven":7}
def manasyms(s): return len(re.findall(r"\{[WUBRGC]\}", s))
def cost_val(s):
    v=0
    for t in re.findall(r"\{([^}]+)\}", s):
        if t.isdigit(): v+=int(t)
        elif t in "WUBRGC" or "/" in t: v+=1
    return v
def produced(eff):
    if re.search(r"for each|an amount of|equal to", eff): return "X"
    m=re.search(r"[Aa]dd ((?:\{[WUBRGC]\})+)", eff)
    if m: return manasyms(m.group(1))
    m=re.search(r"[Aa]dd (one|two|three|four|five|six|seven) mana", eff)
    if m: return NUM[m.group(1)]
    if re.search(r"[Aa]dd (?:\{[WUBRGC]\}|one mana[^.]*?) for each|[Aa]dd an amount of", eff): return "X"
    return 0
seen,out=set(),[]
for o in R.iter_bulk(R.DEFAULT_BULK):
    oid=o.get("oracle_id")
    if not oid or oid in seen or "paper" not in (o.get("games") or []): continue
    leg=o.get("legalities",{}).get("commander")
    if leg not in ("legal","banned"): continue
    seen.add(oid)
    faces=o.get("card_faces") or [o]
    for f in faces[:1] if o.get("layout") not in ("modal_dfc",) else faces:
        text=f.get("oracle_text") or o.get("oracle_text") or ""
        if not re.search(r"[Aa]dd (\{|one|two|three|four|five|an amount)", text): continue
        tl=f.get("type_line") or o.get("type_line",""); cmc=cost_val(f.get("mana_cost") or o.get("mana_cost") or "")
        land="Land" in tl; creature="Creature" in tl; spell=("Instant" in tl or "Sorcery" in tl)
        etb_tapped=bool(re.search(r"enters (the battlefield )?tapped", text))
        best=None
        # spells: the Add clause in the spell's own text
        if spell:
            p=produced(text); best=("spell", cmc, p)
        # pitch from hand
        m=re.search(r"Exile this card from your hand: (Add[^.]*)", text)
        if m: best=("pitch",0,produced(m.group(1)))
        # permanents: each activated ability "cost: Add ..."
        if not spell and not m:
            for line in text.split("\n"):
                mm=re.match(r"^([^:\"]+): (Add[^\"]*)$", line.strip())
                if not mm: continue
                c,eff=mm.groups()
                if "{T}" in c and (creature or etb_tapped) : continue   # summoning sick / tapped
                if re.search(r"(Remove|counter|Exile .* from your graveyard|Return)", c, re.I) and "Sacrifice" not in c: continue
                act=cost_val(c)
                p=produced(eff)
                base=1 if land else 0
                cand=("land" if land else "permanent", (0 if land else cmc)+act, p, base)
                if best is None or (p!="X" and best[2]!="X" and p-best[1]>(best[2] or 0)-best[1]): best=cand
        if not best: continue
        kind,cost,p=best[0],best[1],best[2]; base=best[3] if len(best)>3 else 0
        net = "X" if p=="X" else p-cost-base
        if net=="X" or net>=1:
            out.append({"card":o["name"],"oracle_id":oid,"commander":leg,"game_changer":bool(o.get("game_changer")),"kind":kind,"type":tl,"cost_turn_played":cost,"produces":p,"net_vs_petal":net,"text":" ".join(text.split())[:220]})
        break
out.sort(key=lambda r:r["card"])
with open(sys.argv[2],"w",newline="",encoding="utf-8") as fh:
    w=csv.DictWriter(fh,list(out[0])); w.writeheader(); w.writerows(out)
print(len(seen),"oracle cards scanned;",len(out),"pass Petal math (incl. scaling X)")
