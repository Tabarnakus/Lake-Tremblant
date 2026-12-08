"""Figures du modèle A0 Tremblant (lit a0_figures_data.json).

Usage : python a0_figures.py        -> figures/ (français, avec titres et notes)
        python a0_figures.py en     -> figures/en/ (anglais, sans titre : pour le papier, la légende porte le texte)
"""
import json
import os
import sys

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

LANG = sys.argv[1] if len(sys.argv) > 1 else "fr"
OUT = "figures" if LANG == "fr" else os.path.join("figures", "en")
os.makedirs(OUT, exist_ok=True)
PAPER = LANG != "fr"

TXT = {
    "fr": dict(
        f1_stop="Arrêt de l'ensemencement (médiane)", f1_keep="Ensemencement maintenu (stable par hypothèse)",
        f1_x="Années après l'arrêt de l'ensemencement", f1_y="Touladi, abondance relative (aujourd'hui = 1)",
        f1_t="Touladi du lac Tremblant sans ensemencement, mortalité actuelle",
        f1_n="Modèle A0, hypothèses T1–T4. Bande : 5e–95e centiles des paramètres tirés ; "
             "l'incertitude structurelle n'y est pas incluse.",
        f2_l=("Mortalité observée 32 % (2002)", "Mortalité observée 42 % (2019)", "Mortalité observée 46 % (2009)"),
        f2_a="Au-dessus de 1 : il faut aussi améliorer la survie des jeunes",
        f2_x="Mortalité annuelle des touladis de 4 ans et plus, visée (%)",
        f2_y="Survie des jeunes requise (× actuelle)",
        f2_t="Ce qu'il faut pour que le touladi se remplace sans ensemencement",
        f2_n="Cas central : 42,5 % de poissons ensemencés dans les captures, maturité à 9 ans. Courbe = remplacement exact.",
        f3_rows=("Œuf → recrue (1 an), requise", "Larve → recrue, éclosion naturelle", "Larve → recrue, incubateur"),
        f3_ref="Survie larvaire sur 45 jours, lac Champlain (21 %)",
        f3_x="Survie requise pour que l'éperlan se remplace (échelle log)",
        f3_t="L'éperlan se remplace avec très peu de survivants, si les œufs éclosent",
        f3_n="Point : médiane ; trait : 5e–95e centiles sur 20 000 tirages. Paramètres d'analogues (hors Tremblant).",
    ),
    "en": dict(
        f1_stop="Stocking stopped (median)", f1_keep="Stocking maintained (stable by assumption)",
        f1_x="Years after stocking stops", f1_y="Lake trout, relative abundance (today = 1)",
        f2_l=("Observed mortality 32% (2002)", "Observed mortality 42% (2019)", "Observed mortality 46% (2009)"),
        f2_a="Above 1: juvenile survival must also improve",
        f2_x="Target annual mortality, lake trout aged 4+ (%)",
        f2_y="Required juvenile survival (× current)",
        f3_rows=("Egg → age-1 recruit, required", "Larva → recruit, natural hatch", "Larva → recruit, incubator"),
        f3_ref="45-day larval survival, Lake Champlain (21%)",
        f3_x="Survival required for smelt replacement (log scale)",
    ),
}[LANG]

INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
S1, S2, S3 = "#257de0", "#f47230", "#00b894"
plt.rcParams.update({
    "font.size": 11, "axes.edgecolor": AXIS, "axes.labelcolor": INK2,
    "xtick.color": INK2, "ytick.color": INK2, "axes.titlecolor": INK,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
})
def _pct(v, _=None):
    return f"{v * 100:.0f}%" if LANG == "en" else f"{v * 100:.0f} %"


pct = matplotlib.ticker.FuncFormatter(_pct)

d = json.load(open("a0_figures_data.json", encoding="utf-8"))
years = np.array(d["years"])


def finish(fig, key):
    if not PAPER:
        fig.text(0.01, 0.005, TXT[key + "_n"], fontsize=8, color=INK2)
        fig.tight_layout(rect=(0, 0.03, 1, 1))
    else:
        fig.tight_layout()


# Figure 1 : touladi sans ensemencement
fig, ax = plt.subplots(figsize=(8, 4.6), dpi=160)
ax.fill_between(years, d["traj"]["5"], d["traj"]["95"], color=S1, alpha=0.18, linewidth=0)
ax.plot(years, d["traj"]["50"], color=S1, lw=2, label=TXT["f1_stop"])
ax.plot(years, np.ones_like(years), color=S2, lw=2, ls="--", label=TXT["f1_keep"])
for yr in (10, 25, 40):
    v = d["traj"]["50"][yr]
    ax.plot([yr], [v], "o", ms=8, color=S1, mec="white", mew=2, zorder=3)
    ax.annotate(_pct(v), (yr, v), textcoords="offset points", xytext=(0, 10), ha="center", color=INK, fontsize=10)
ax.set_xlim(0, 40); ax.set_ylim(0, 1.1)
ax.set_xlabel(TXT["f1_x"]); ax.set_ylabel(TXT["f1_y"])
ax.yaxis.set_major_formatter(pct)
if not PAPER:
    ax.set_title(TXT["f1_t"], loc="left", fontsize=12)
ax.legend(frameon=False, loc="lower left", fontsize=9, labelcolor=INK2)
finish(fig, "f1")
fig.savefig(os.path.join(OUT, "fig1_touladi_sans_ensemencement.png"))

# Figure 2 : compromis mortalité adulte / survie des jeunes
fig, ax = plt.subplots(figsize=(8, 4.6), dpi=160)
A = np.array(d["A_grid"])
for key, col, lab in zip(("0.32", "0.42", "0.46"), (S3, S1, S2), TXT["f2_l"]):
    ax.plot(A * 100, np.array(d["compromis"][key], dtype=float), color=col, lw=2, label=lab)
ax.axhline(1.0, color=AXIS, lw=1)
ax.annotate(TXT["f2_a"], (11, 1.03), color=INK2, fontsize=9)
ax.set_xlim(10, 47); ax.set_ylim(0, 2.0)
ax.set_xlabel(TXT["f2_x"]); ax.set_ylabel(TXT["f2_y"])
if not PAPER:
    ax.set_title(TXT["f2_t"], loc="left", fontsize=12)
ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0, 0.93), fontsize=9, labelcolor=INK2)
finish(fig, "f2")
fig.savefig(os.path.join(OUT, "fig2_compromis_mortalite_survie.png"))

# Figure 3 : éperlan, survies requises (point = médiane, trait = 5e–95e)
fig, ax = plt.subplots(figsize=(8, 3.4), dpi=160)
rows = (("s_req", S2), ("sl_req_nat", S1), ("sl_req_inc", S3))
for i, ((k, col), lab) in enumerate(zip(rows, TXT["f3_rows"])):
    lo, med, hi = d["eperlan"][k]
    y = len(rows) - 1 - i
    ax.plot([lo, hi], [y, y], color=col, lw=3, solid_capstyle="round")
    ax.plot([med], [y], "o", ms=9, color=col, mec="white", mew=2, zorder=3)
ax.axvline(d["champlain_45j"], color=INK2, lw=1, ls="--")
ax.annotate(TXT["f3_ref"], (d["champlain_45j"], 2.35), ha="right", xytext=(-4, 0),
            textcoords="offset points", fontsize=9, color=INK2)
ax.set_xscale("log"); ax.set_xlim(3e-5, 1)
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(
    lambda v, _: (f"{v * 100:g}%" if LANG == "en" else f"{v * 100:g} %".replace(".", ","))))
ax.set_yticks(range(len(rows))); ax.set_yticklabels(list(TXT["f3_rows"])[::-1])
ax.set_ylim(-0.6, 2.7); ax.grid(axis="y", visible=False)
ax.set_xlabel(TXT["f3_x"])
if not PAPER:
    fig.suptitle(TXT["f3_t"], x=0.01, ha="left", fontsize=12, color=INK)
finish(fig, "f3")
fig.savefig(os.path.join(OUT, "fig3_eperlan_survies_requises.png"))
print("ok", OUT)
