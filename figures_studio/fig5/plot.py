#!/usr/bin/env python3
"""Generate Figure 5: Exact properties of the dephased Bell-state family."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
DATA = HERE / "plot_data.csv"

rows = list(csv.DictReader(DATA.open(encoding="utf-8")))
eta = np.array([float(r["eta"]) for r in rows])
xx = np.array([float(r["XX"]) for r in rows])
zz = np.array([float(r["ZZ"]) for r in rows])
lmin = np.array([float(r["min_partial_transpose_eigenvalue"]) for r in rows])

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
fig, ax = plt.subplots(1, 2, figsize=(7.4, 3.2), layout="constrained")

ax[0].plot(eta, xx, color=blue, ls="-", marker="o", markevery=20, ms=3.5, lw=1.7, label=r"$\langle X \otimes X \rangle = \eta$")
ax[0].plot(eta, zz, color=orange, ls="--", marker="s", markevery=20, ms=3.5, lw=1.7, label=r"$\langle Z \otimes Z \rangle = 1$")
ax[0].set(xlim=(0, 1), ylim=(-0.05, 1.14),
          xlabel=r"Coherence multiplier $\eta$",
          ylabel="Joint expectation (dimensionless)",
          title="(a) Basis-dependent correlation")
ax[0].legend(loc="lower right", frameon=False)

ax[1].plot(eta, lmin, color=blue, ls="-", marker="o", markevery=20, ms=3.5, lw=1.7,
           label=r"$\lambda_{\min}(\omega_\eta^{T_B}) = -\eta/2$")
ax[1].axhline(0.0, color="#333333", lw=0.9, ls="--", label="Separability boundary (0)")
ax[1].scatter([0.0], [0.0], color=orange, zorder=5, s=36)
ax[1].annotate("Separable at $\\eta=0$", xy=(0.02, -0.01), xytext=(0.24, -0.065),
               arrowprops={"arrowstyle": "->", "color": orange, "lw": 0.9},
               fontsize=7.6, color="#9A3412")
ax[1].set(xlim=(0, 1), ylim=(-0.56, 0.08),
          xlabel=r"Coherence multiplier $\eta$",
          ylabel="Minimum eigenvalue",
          title="(b) Partial-transpose witness")
ax[1].legend(loc="lower left", frameon=False)

for ext in ("pdf", "svg", "png"):
    fig.savefig(HERE / f"fig5.{ext}", dpi=600, facecolor="white")
plt.close(fig)
