"""Figures for paper/draft.md, drawn only from the committed estimates in results/phase_e/ (no prices).

  python paper/make_figures.py        (needs matplotlib)

  fig1_event_paths.png  model (a): weekly effect around additions and removals, 95% WCR intervals
  fig2_placebo.png      each test's estimate next to the same cards' estimates at fake dates (item 21)
"""
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO = Path(__file__).resolve().parent.parent
RES, OUT = REPO / "results/phase_e", REPO / "paper/figures"
INK, MUTED, GRID, BLUE, ORANGE = "#191919", "#666666", "#e4e4e4", "#257de0", "#f47230"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 9, "text.color": INK, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": GRID, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.unicode_minus": True})
PCT = [-30, -20, -10, 0, 10, 20, 30, 40]


def load(name):
    return json.loads((RES / name).read_text(encoding="utf-8"))


def lg(p):
    return math.log(1 + p / 100)


def pct_axis(axis, ticks):
    axis.set_ticks([lg(p) for p in ticks], [f"{p:+d}%".replace("-", "−") if p else "0%" for p in ticks])


def fig1():
    c = load("confirmatory_2026-12-14.json")
    t, H = c["model_a"]["terms"], c["H_dir"]
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.3), sharey=True, gridspec_kw={"width_ratios": [26, 15]}, layout="constrained")
    for ax, d, name in ((axs[0], "add", "Added to the list"), (axs[1], "rem", "Removed from the list")):
        ks = list(range(-9, H[d]))
        r = [t[f"{d}_k{k:+d}"] for k in ks]
        n = [x["clusters_with_term"] for x in r]
        ax.axhline(0, color=MUTED, lw=0.8)
        ax.axvline(-0.5, color=MUTED, lw=0.8, ls=(0, (3, 3)))
        ax.fill_between(ks, [x["ci95"][0] for x in r], [x["ci95"][1] for x in r], color=BLUE, alpha=0.16, lw=0)
        ax.plot(ks, [x["beta"] for x in r], color=BLUE, lw=2, marker="o", ms=3.5)
        ax.grid(axis="y", color=GRID, lw=0.6)
        ax.set_axisbelow(True)
        ax.tick_params(length=0)
        cards = f"{n[0]} cards" if len(set(n)) == 1 else f"{n[0]} cards, {n[-1]} in the last weeks"
        ax.set_title(f"{name} ({cards})", loc="left", fontsize=9.5, color=INK, pad=8)
        ax.set_xlabel("Weeks from the announcement")
        ax.set_xticks([k for k in range(-8, H[d], 4)])
        ax.set_xlim(ks[0] - 0.6, ks[-1] + 0.6)
    pct_axis(axs[0].yaxis, [-20, -10, 0, 10, 20, 30, 40, 50])
    axs[0].set_ylabel("Price relative to donors and pre-window")
    axs[0].text(-0.2, lg(46), "announcement", fontsize=8, color=MUTED, va="center")
    fig.savefig(OUT / "fig1_event_paths.png", dpi=220, facecolor="white")


def fig2():
    c, p = load("confirmatory_2026-12-14.json"), load("placebo_power_2026-12-14.json")
    delta = c["delta"]
    rows = [("Added, first 17 weeks", c["model_b"]["terms"]["post_add"], p["short"]["add"]),
            ("Removed, first 6 weeks", c["model_b"]["terms"]["post_rem"], p["short"]["rem"]),
            ("Whole time on the list", c["model_c2"]["terms"]["treat_x_listed"], p["h6"])]
    fig, ax = plt.subplots(figsize=(7.2, 2.9), layout="constrained")
    ax.axvline(0, color=MUTED, lw=0.8)
    for s in (-1, 1):
        ax.axvline(s * delta, color=MUTED, lw=0.8, ls=(0, (3, 3)))
        ax.text(s * delta - 0.006, -0.6, "+Δ" if s > 0 else "−Δ", ha="right", fontsize=8.5, color=MUTED)
    for i, (name, real, pl) in enumerate(rows):
        est = [r["beta"] for r in pl["dates"] if "beta" in r]
        ax.scatter(est, [i + 0.17] * len(est), s=26, color=ORANGE, alpha=0.55, lw=0, zorder=3,
                   label="Same cards at fake dates" if i == 0 else None)
        ax.plot([pl["mean"]] * 2, [i + 0.06, i + 0.28], color=INK, lw=1.6, zorder=4, label="Mean of fake dates" if i == 0 else None)
        ax.plot(real["ci95"], [i - 0.17] * 2, color=BLUE, lw=2, zorder=3)
        ax.scatter([real["beta"]], [i - 0.17], s=52, color=BLUE, edgecolor="white", lw=1.2, zorder=4,
                   label="Estimate, 95% interval" if i == 0 else None)
    ax.set_yticks(range(3), [r[0] for r in rows], color=INK)
    ax.set_ylim(2.5, -0.75)
    pct_axis(ax.xaxis, PCT)
    ax.set_xlim(lg(-30), lg(32))
    ax.grid(axis="x", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("Price relative to donors and pre-window")
    h, l = ax.get_legend_handles_labels()
    o = [l.index(x) for x in ("Estimate, 95% interval", "Same cards at fake dates", "Mean of fake dates")]
    fig.legend([h[j] for j in o], [l[j] for j in o], loc="outside upper left", ncols=3, frameon=False, fontsize=8.5,
               handletextpad=0.4, columnspacing=1.6)
    fig.savefig(OUT / "fig2_placebo.png", dpi=220, facecolor="white")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    fig1()
    fig2()
    print("Wrote paper/figures/fig1_event_paths.png and fig2_placebo.png")
