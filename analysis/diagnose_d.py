"""Data check for step 2's d (PREREG 13g). Prints, for the largest declines, which panel printings make up
v at the peak and trough weeks and how each printing moved (ratios to the card's peak v, no dollar
levels), plus which treated card-stacks set F and C. Weeks are all before 2024-12-10 (pre-treatment).
Exposure: what this prints goes in prereg/knowledge-log.md.

  python analysis/diagnose_d.py
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import panel as P  # noqa: E402
import floor_strata as FS  # noqa: E402


def main():
    series = max(FS.SERIES_DIR.glob("series_*.csv"))
    maprows = P.read_csv(FS.MAP)
    info = {r["printing_url"]: r for r in maprows}
    panel, _ = P.panel_printings(maprows)
    W = P.Weekly(panel, P.load_daily(series, panel))
    supply = P.load_supply("primary")
    e0 = P.EVENTS[0]
    last_k = (FS.D_CUTOFF - e0).days // 7 - 1
    prices = P.read_csv(P.REPO / f"data/derived/phase_d/step2_preprices_{series.stem.split('_', 1)[1]}.csv")
    cards = sorted({r["card"] for r in prices})

    per_card = []
    for card in cards:
        sup = supply.get(card, [])
        ks = set()
        for u in W.use_urls(card):
            ks |= set(W.printing(u, e0))
        ser = [(k, W.v(card, e0, k)) for k in sorted(x for x in ks if x <= last_k)
               if not P.touches(*P.week_days(e0, k), sup)]
        ser = [(k, v) for k, v in ser if v]
        best = (0, None, None)
        for j, (kj, vj) in enumerate(ser):
            for i in range(j - 1, -1, -1):
                ki, vi = ser[i]
                if kj - ki > FS.D_SPAN - 1:
                    break
                if 1 - vj / vi > best[0]:
                    best = (1 - vj / vi, ki, kj)
        per_card.append((best[0], card, best[1], best[2]))
    per_card.sort(reverse=True)
    print("Largest peak-to-trough declines (launch grid, pre-2024-12-10, supply weeks out):")
    for dec, card, k1, k2 in per_card[:12]:
        print(f"  {dec:.3f}  {card}  weeks {k1} → {k2}")

    for dec, card, k1, k2 in per_card[:3]:
        vpk = W.v(card, e0, k1)
        print(f"\n{card}: printings used for v (non-foil if any): {len(W.use_urls(card))}")
        for k in (k1, k2):
            a, b = P.week_days(e0, k)
            print(f"  week {k} ({a}..{b}): v/v_peak = {W.v(card, e0, k) / vpk:.4f}")
            for u in sorted(W.use_urls(card)):
                w = W.printing(u, e0)
                r = info[u]
                pts = sum(1 for day, _ in W.daily.get(u, []) if a <= day <= b)
                rel = f"{w[k] / vpk:.4f}" if k in w else "—"
                print(f"    {rel:>8}  pts {pts}  {r['set']} {r['collector_number']} {r['lang']} {r['finish']} "
                      f"{r['match']}  {u}")

    pre = sorted(prices, key=lambda r: float(r["preprice_log"]))
    print("\nCard-stacks setting F and C (no prices):")
    for r in pre[:3] + pre[-3:]:
        print(f"  {r['card']} · {r['stack']} · {r['segment']}")
    top = pre[-1]["card"]
    print(f"\nPrintings in v for the ceiling card {top}:")
    for u in sorted(W.use_urls(top)):
        r = info[u]
        print(f"  {r['set']} {r['collector_number']} {r['lang']} {r['finish']} {r['match']}  {u}")


if __name__ == "__main__":
    main()
