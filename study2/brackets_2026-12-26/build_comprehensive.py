"""Build the comprehensive banlist: every card's status in each Commander bracket under the
December 14, 2026 rules (Wizards of the Coast, Commander Brackets Beta Update).

Inputs (this folder): commander_banned.csv, game_changers.csv, mass_land_denial.csv,
extra_turns.csv, fast_mana.csv, edhrec_early_combos.csv (or spellbook_two_card_pairs.csv).
Outputs (this folder): comprehensive_banlist.csv (one row per card), combo_pairs_banned_B1_B3.csv
(pairs banned together), comprehensive_counts.csv (counts per bracket).

Status per bracket cell:
  banned            the card may not be in the deck
  cap:<rule>        the card is legal but counts against a per-deck cap
  legal             no restriction from any rule
Pairs from the combo rule are kept in their own file: the rule bans a pair, not a card.

Reading rules (each is one line of the December 14 text, turned into a card rule):
  Banlist           banned in every bracket.
  Game Changers     B1-B2 banned. B3: Permanent Fast Mana banned, others cap 3 Game Changers.
                    B4: cap 6 Game Changers, at most 3 of them Permanent Fast Mana. B5 legal.
  Mass land denial  B1-B4 banned, B5 legal. Wizards publishes no list; Scryfall Tagger
                    otag:mass-land-denial stands in.
  Extra turns       B1-B3 rule: "no intent to take more than one extra turn"; Wizards' heuristic
                    is more than one extra-turn card. So a card that can give its controller an
                    extra turn is cap 1 in B1-B3 (two cards, even self-exiling ones, could both be
                    cast in one game), and a card that can give more than one turn in a game by
                    itself is banned there: it repeats from the battlefield, returns to hand, or
                    shuffles itself back into the library (Nexus of Fate, Beacon of Tomorrows).
                    Cards that go to the graveyard need a second card to come back; those loops
                    are two-card combos, covered by the pair list. Cards that only give opponents turns, or only
                    stop extra turns, are not counted. B4-B5 legal.
  Two-card combos   B1-B3 banned as pairs. The December 14 text says "no two-card combos" with no
                    definition and no "infinite" qualifier, so the main count is every
                    Commander-legal two-card combo in Commander Spellbook (spellbook_pairs.py);
                    infinite-only and infinite-or-win counts are reported beside it. A pair is
                    "new" in a bracket when neither card is already banned there by another rule.
                    If spellbook_two_card_pairs.csv is absent, EDHREC's top 100 stand in.
  Fast mana         No bracket rule names fast mana outside the 12 Permanent Fast Mana Game Changers,
                    so fast_mana.csv changes no status. Each card is tagged fast_mana or
                    fast_mana_conditional, and a card on no other list is listed as legal in every
                    bracket: the official reading allows it in Bracket 1.
Game Changer tags carry Wizards' category (December 14, 2026), e.g. game_changer:Tutors.
"""
import pandas as pd

ban = pd.read_csv("commander_banned.csv")
gc = pd.read_csv("game_changers.csv")
mld = pd.read_csv("mass_land_denial.csv")
et = pd.read_csv("extra_turns.csv")
fm = pd.read_csv("fast_mana.csv")
combos = pd.read_csv("edhrec_early_combos.csv")

rows = {}


def row(card, oracle_id):
    if card not in rows:
        rows[card] = dict(card=card, oracle_id=oracle_id, lists=[],
                          B1=[], B2=[], B3=[], B4=[], B5=[])
    return rows[card]


for r in ban.itertuples():
    x = row(r.card, r.oracle_id)
    x["lists"].append("banlist")
    for b in "B1 B2 B3 B4 B5".split():
        x[b].append("banned")

for r in gc.itertuples():
    x = row(r.card, r.oracle_id)
    pfm = str(r.permanent_fast_mana) == "True"
    x["lists"].append(f"game_changer:{r.wotc_category}")
    x["B1"].append("banned"); x["B2"].append("banned")
    x["B3"].append("banned" if pfm else "cap:3_game_changers")
    x["B4"].append("cap:6_game_changers_max3_PFM" if pfm else "cap:6_game_changers")

for r in mld[mld.commander == "legal"].itertuples():
    x = row(r.card, r.oracle_id)
    x["lists"].append("mass_land_denial")
    for b in "B1 B2 B3 B4".split():
        x[b].append("banned")

GIVES_CONTROLLER = {"self", "any_player", "random_player"}
for r in et[(et.commander == "legal") & (et.who_gets_turn.isin(GIVES_CONTROLLER))].itertuples():
    x = row(r.card, r.oracle_id)
    repeats = str(r.repeat) == "repeatable" or r.after_use == "shuffles_self"
    x["lists"].append("extra_turn_repeatable" if repeats else "extra_turn")
    for b in "B1 B2 B3".split():
        x[b].append("banned" if repeats else "cap:1_extra_turn_card")

for r in fm.itertuples():
    x = row(r.card, r.oracle_id)
    x["lists"].append("fast_mana" if r.tier == "unconditional" else "fast_mana_conditional")

import os
combo_cards = {}
if os.path.exists("spellbook_two_card_pairs.csv"):
    sp = pd.read_csv("spellbook_two_card_pairs.csv")
    g = sp.groupby(["card_a", "card_b"]).agg(
        results=("results", lambda x: " | ".join(sorted(set(x)))),
        infinite=("infinite", "max"), wins=("wins", "max"),
        spellbook_ids=("spellbook_id", lambda x: ";".join(map(str, x)))).reset_index()
    g["source"] = "Commander Spellbook bulk 2026-12-26"
    pairs_df = g
else:
    pairs_df = pd.DataFrame([dict(card_a=a.strip(), card_b=b.strip(), results=r.results,
                                  infinite=None, wins=None, source="EDHREC top 100")
                             for r in combos.itertuples() for a, b in [r.cards.split(" + ")]])
for r in pairs_df.itertuples():
    for c in (r.card_a, r.card_b):
        combo_cards[c] = combo_cards.get(c, 0) + 1
pairs = pairs_df


def resolve(cells):
    if not cells:
        return "legal"
    if "banned" in cells:
        return "banned"
    return ";".join(sorted(set(cells)))


out = []
for card, x in rows.items():
    out.append(dict(card=card, oracle_id=x["oracle_id"], lists=";".join(x["lists"]),
                    **{b: resolve(x[b]) for b in "B1 B2 B3 B4 B5".split()},
                    in_listed_combo_pairs=combo_cards.get(card, 0)))
df = pd.DataFrame(out).sort_values("card")
df.to_csv("comprehensive_banlist.csv", index=False)
banned_in = {b: set(df.loc[df[b] == "banned", "card"]) for b in "B1 B2 B3 B4 B5".split()}
for b in ("B1", "B3"):
    pairs[f"new_in_{b}"] = ~(pairs.card_a.isin(banned_in[b]) | pairs.card_b.isin(banned_in[b]))
pairs.to_csv("combo_pairs_banned_B1_B3.csv", index=False)

counts = []
for b in "B1 B2 B3 B4 B5".split():
    s = df[b]
    counts.append(dict(bracket=b,
                       cards_banned=int((s == "banned").sum()),
                       cards_capped=int(s.str.startswith("cap").sum()),
                       pairs_banned=len(pairs) if b in ("B1", "B2", "B3") else 0,
                       pairs_banned_new=int(pairs[f"new_in_{'B3' if b == 'B3' else 'B1'}"].sum()) if b in ("B1", "B2", "B3") else 0,
                       pairs_infinite=int(pairs.infinite.fillna(False).astype(bool).sum()) if b in ("B1", "B2", "B3") else 0,
                       pairs_infinite_or_win=int((pairs.infinite.fillna(False).astype(bool) | pairs.wins.fillna(False).astype(bool)).sum()) if b in ("B1", "B2", "B3") else 0))
cnt = pd.DataFrame(counts)
cnt.to_csv("comprehensive_counts.csv", index=False)

restricted = (df[["B1", "B2", "B3", "B4", "B5"]] != "legal").any(axis=1)
print(f"wrote comprehensive_banlist.csv: {len(df)} cards; {int(restricted.sum())} restricted in at least one bracket, "
      f"{int((~restricted).sum())} listed as fast mana and legal everywhere")
print(f"wrote combo_pairs_banned_B1_B3.csv: {len(pairs)} distinct pairs ({pairs.source.iloc[0]})")
pc = set(pairs.card_a) | set(pairs.card_b)
print(f"distinct cards in a banned pair: {len(pc)}; of those, on no other list: {len(pc - set(df['card']))}")
print("wrote comprehensive_counts.csv:")
print(cnt.to_string(index=False))
FM = df["lists"].str.contains("fast_mana")
only = FM & (df.B1 == "legal")
print(f"fast mana: {int(FM.sum())} cards tagged; legal in Bracket 1: {int(only.sum())} "
      f"({int((only & ~df.lists.str.contains('fast_mana_conditional')).sum())} with no setup)")
print("\nlists per card:")
print(df["lists"].str.split(";").explode().value_counts().to_string())
