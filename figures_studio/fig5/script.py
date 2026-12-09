"""Generate Figure 5: Exact properties of dephased Bell-state family (cmr10 Springer V2)."""
import csv
import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, r"<LOCAL_WORKSPACE_REDACTED>")
import q1_figure_kit as qk

qk.apply_style("springer_snjnl", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=8.8)
HERE = Path(__file__).resolve().parent
PAPER = HERE.parents[1]
DATA = HERE / "plot_data.csv"

rows = list(csv.DictReader(DATA.open(encoding="utf-8")))
eta = np.array([float(r["eta"]) for r in rows])
xx = np.array([float(r["XX"]) for r in rows])
zz = np.array([float(r["ZZ"]) for r in rows])
lmin = np.array([float(r["min_partial_transpose_eigenvalue"]) for r in rows])

fig, ax = plt.subplots(1, 2, figsize=(6.5, 3.60))
fig.subplots_adjust(wspace=0.33, top=0.73, bottom=0.17, left=0.10, right=0.98)

ax[0].plot(eta, xx, color=qk.OI["blue"], ls="-", marker="o", markevery=20, ms=4.2, lw=1.8, label=r"$\langle X \otimes X \rangle = \eta$")
ax[0].plot(eta, zz, color=qk.OI["orange"], ls="--", marker="s", markevery=20, ms=4.2, lw=1.8, label=r"$\langle Z \otimes Z \rangle = 1$")
ax[0].set(xlim=(-0.04, 1.04), ylim=(-0.05, 1.15),
          xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
          xlabel=r"Coherence multiplier $\eta$",
          ylabel="Joint expectation")
ax[0].set_title("(a) Basis-dependent correlation")
qk.style_axes(ax[0])
qk.place_panel_top_legend(ax[0], ncol=2, fontsize=8.5, pad=5.5, columnspacing=0.55)

ax[1].plot(eta, lmin, color=qk.OI["blue"], ls="-", marker="o", markevery=20, ms=4.2, lw=1.8,
           label=r"$\lambda_{\min}(\omega_\eta^{T_B}) = -\eta/2$")
ax[1].axhline(0.0, color=qk.OI["slate"], lw=1.0, ls="--", label="Separability (0)")
ax[1].scatter([0.0], [0.0], color=qk.OI["orange"], zorder=5, s=44)
qk.add_clean_lateral_callout(
    ax[1],
    xy=(0.0, 0.0),
    xytext=(0.14, -0.36),
    text=r"Separable ($\eta=0$)",
    color=qk.OI["orange"],
    side="right",
    shrinkB=5.5,
    fontsize=8.8,
    bold=True,
)
ax[1].set(xlim=(-0.04, 1.04), ylim=(-0.56, 0.08),
          xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
          xlabel=r"Coherence multiplier $\eta$",
          ylabel="Minimum eigenvalue")
ax[1].set_title("(b) Partial-transpose witness")
qk.style_axes(ax[1])
qk.place_panel_top_legend(ax[1], ncol=2, fontsize=8.5, pad=5.5, columnspacing=0.55)

qk.export_figure(
    fig, HERE, "fig5",
    overleaf_pdf=PAPER / "overleaf_package" / "fig5.pdf",
    source_csvs=[DATA],
    preset="springer_snjnl",
    dpi=600,
    notes="V2 cmr10 Springer dephased Bell-state witness with external top legends.",
)
