#!/usr/bin/env python3
"""Generate Figure 7: Overlapping coverage signals across 16 registered quantum domains."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
DATA = HERE / "plot_data.csv"

rows = list(csv.DictReader(DATA.open(encoding="utf-8")))
labels = [r["domain_label"] for r in rows]
mapped = np.array([int(r["mapped_work_families"]) for r in rows])
core = np.array([int(r["central_fulltext_work_families"]) for r in rows])

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.4,
    "axes.labelsize": 8.5,
    "axes.titlesize": 9.5,
    "legend.fontsize": 8.0,
    "pdf.fonttype": 42,
    "svg.fonttype": "none",
    "axes.spines.top": False,
    "axes.spines.right": False,
})

y = np.arange(len(labels))
fig, ax = plt.subplots(figsize=(9.2, 6.0), layout="constrained")
ax.barh(y, mapped, color="#B9D7EA", edgecolor="#56B4E9", linewidth=0.7, height=0.72,
        label="Mapped work families (n = 2,231 pool)")
ax.barh(y, core, color="#0072B2", height=0.72,
        label="Central full-text sources (n = 132 corpus)")

for yy, m, c in zip(y, mapped, core):
    ax.text(m + 4, yy, f"{m} ({c} full-text)", va="center", ha="left", fontsize=7.5, color="#1F2937")

ax.set_yticks(y, labels)
ax.invert_yaxis()
ax.set_xlim(0, 322)
ax.set_xlabel("Work-family count (overlapping domain tags)")
ax.set_title("Retrieval and coding coverage signals across the 16 registered quantum domains", pad=26)
ax.grid(axis="x", alpha=0.25, linestyle="--")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2, frameon=True, facecolor="white", edgecolor="#E5E7EB")

for ext in ("pdf", "svg", "png"):
    fig.savefig(HERE / f"fig7.{ext}", dpi=600, facecolor="white")
plt.close(fig)
