#!/usr/bin/env python3
"""Generate Figure 6: Matched one-use probability vs divergent composition."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
DATA = HERE / "plot_data.csv"

rows = list(csv.DictReader(DATA.open(encoding="utf-8")))
n = np.array([int(r["uses_n"]) for r in rows])
coh = np.array([float(r["coherent_minus_probability"]) for r in rows])
sto = np.array([float(r["stochastic_minus_probability"]) for r in rows])

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.labelsize": 8.5,
    "axes.titlesize": 9.2,
    "legend.fontsize": 7.8,
    "pdf.fonttype": 42,
    "svg.fonttype": "none",
    "axes.spines.top": False,
    "axes.spines.right": False,
})

blue, orange = "#0072B2", "#D55E00"
fig, ax = plt.subplots(figsize=(7.2, 3.25), layout="constrained")
ax.plot(n, coh, "o-", color=blue, lw=1.7, ms=3.6, markevery=4, label="Fixed coherent rotation")
ax.plot(n, sto, "s--", color=orange, lw=1.7, ms=3.6, markevery=4, label="Independent phase flips")

ax.annotate("Matched at $n=1$\n($p=0.0062$)", xy=(1.0, coh[1]), xytext=(1.2, 0.42),
            arrowprops={"arrowstyle": "->", "color": "#333333", "lw": 0.85}, fontsize=7.6)
ax.annotate("Peak divergence at $n=20$\n(1.000 vs 0.110)", xy=(20.3, 1.00), xytext=(26.0, 0.88),
            arrowprops={"arrowstyle": "->", "color": blue, "lw": 0.85}, fontsize=7.6, color="#005282")
ax.annotate("Coherent revival\nat $n=40$", xy=(39.9, 0.01), xytext=(33.8, 0.44),
            arrowprops={"arrowstyle": "->", "color": blue, "lw": 0.85}, fontsize=7.6, color="#005282")

ax.set(xlim=(0, 40.8), ylim=(-0.05, 1.09),
       xlabel="Number of identical channel uses n",
       ylabel=r"$X$-minus outcome probability",
       title=r"Equal one-use statistics diverge under composition ($\theta=\pi/20$)")
ax.legend(loc="upper left", frameon=False)

for ext in ("pdf", "svg", "png"):
    fig.savefig(HERE / f"fig6.{ext}", dpi=600, facecolor="white")
plt.close(fig)
