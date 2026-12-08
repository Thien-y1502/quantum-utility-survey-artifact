"""Generate Figure 7: Overlapping coverage signals across 16 registered quantum domains (cmr10 Springer V2)."""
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
labels = [r["domain_label"] for r in rows]
mapped = np.array([int(r["mapped_work_families"]) for r in rows])
core = np.array([int(r["central_fulltext_work_families"]) for r in rows])

y = np.arange(len(labels))
fig, ax = plt.subplots(figsize=(6.20, 4.95), constrained_layout=True)
ax.barh(y, mapped, color="#B9D7EA", edgecolor=qk.OI["sky"], linewidth=0.75, height=0.72,
        label=r"Mapped families ($n = 2{,}231$)")
ax.barh(y, core, color=qk.OI["blue"], height=0.72,
        label=r"Central full-text ($n = 132$)")

for yy, m, c in zip(y, mapped, core):
    ax.text(m + 5, yy, f"{m} ({c} full-text)", va="center", ha="left", fontsize=8.8, color=qk.OI["black"])

ax.set_yticks(y)
ax.set_yticklabels(labels)
ax.invert_yaxis()
ax.set_xlim(0, 365)
ax.set_xlabel("Work-family count (overlapping domain tags)")
ax.set_title("Retrieval and coding coverage across 16 quantum domains", pad=28)
qk.style_axes(ax, grid="major")
ax.grid(axis="y", visible=False)
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2, fontsize=9.0, borderpad=0.22)

qk.export_figure(
    fig, HERE, "fig7",
    overleaf_pdf=PAPER / "overleaf_package" / "fig7.pdf",
    source_csvs=[DATA],
    preset="springer_snjnl",
    dpi=600,
    notes="V2 cmr10 Springer 16-domain coverage horizontal bar chart.",
)
