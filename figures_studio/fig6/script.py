"""Generate Figure 6: Matched one-use probability vs divergent composition (cmr10 Springer V2)."""
import csv
import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, r"<LOCAL_WORKSPACE_REDACTED>")
import q1_figure_kit as qk

qk.apply_style("springer_snjnl", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=9.0)
HERE = Path(__file__).resolve().parent
PAPER = HERE.parents[1]
DATA = HERE / "plot_data.csv"

rows = list(csv.DictReader(DATA.open(encoding="utf-8")))
n = np.array([int(r["uses_n"]) for r in rows])
coh = np.array([float(r["coherent_minus_probability"]) for r in rows])
sto = np.array([float(r["stochastic_minus_probability"]) for r in rows])

fig, ax = plt.subplots(figsize=(6.20, 3.15), constrained_layout=True)
ax.plot(n, coh, "o-", color=qk.OI["blue"], lw=1.85, ms=4.2, markevery=4, label="Fixed coherent rotation")
ax.plot(n, sto, "s--", color=qk.OI["orange"], lw=1.85, ms=4.2, markevery=4, label="Independent phase flips")

qk.ortho_callout(
    ax, "Matched at $n=1$\n($p=0.0062$)",
    xy=(1.0, coh[1]), xytext=(6.8, 0.56),
    color=qk.OI["slate"], mode="hv", fontsize=9.0,
)
qk.ortho_callout(
    ax, "Peak divergence ($n=20$)\n($1.000$ vs. $0.110$)",
    xy=(20.0, 1.00), xytext=(33.0, 0.96),
    color=qk.OI["blue"], mode="hv", fontsize=9.0,
)
qk.ortho_callout(
    ax, "Coherent revival\n($n=40$)",
    xy=(40.0, coh[-1]), xytext=(34.5, 0.58),
    color=qk.OI["blue"], mode="hv", fontsize=9.0,
)

ax.set(xlim=(-0.5, 41.5), ylim=(-0.05, 1.18),
       xlabel=r"Number of identical channel uses $n$",
       ylabel=r"$X$-minus outcome probability",
       title=r"Equal one-use statistics diverge under composition ($\theta=\pi/20$)")
qk.style_axes(ax)
ax.legend(loc="upper left", fontsize=9.0, borderpad=0.25)

qk.export_figure(
    fig, HERE, "fig6",
    overleaf_pdf=PAPER / "overleaf_package" / "fig6.pdf",
    source_csvs=[DATA],
    preset="springer_snjnl",
    dpi=600,
    notes="V2 cmr10 Springer channel composition divergence with ortho_callout.",
)
