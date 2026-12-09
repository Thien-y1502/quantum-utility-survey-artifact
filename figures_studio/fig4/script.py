"""Generate Figure 4: Worked single-qubit state-channel-observation chain (cmr10 Springer V2)."""
import csv
import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, r"<LOCAL_WORKSPACE_REDACTED>")
import q1_figure_kit as qk

qk.apply_style("springer_snjnl", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=8.7)
HERE = Path(__file__).resolve().parent
PAPER = HERE.parents[1]
DATA = HERE / "plot_data.csv"

rows = list(csv.DictReader(DATA.open(encoding="utf-8")))
curves = [r for r in rows if r["record_type"] == "curve"]
geom = [r for r in rows if r["record_type"] == "geom"]
spec = [r for r in rows if r["record_type"] == "spec"]

gamma = np.array([float(r["gamma"]) for r in curves])
px = np.array([float(r["p_X_plus"]) for r in curves])
pz = np.array([float(r["p_Z_one"]) for r in curves])
dx = np.array([float(r["D_x"]) for r in curves])
dz = np.array([float(r["D_z"]) for r in curves])

gx = np.array([float(r["input_rx"]) for r in geom])
gz = np.array([float(r["input_rz"]) for r in geom])
ox = np.array([float(r["output_rx"]) for r in geom])
oz = np.array([float(r["output_rz_or_idx"]) for r in geom])

idx = np.array([int(r["output_rz_or_idx"]) for r in spec])
ev_ad = np.array([float(r["amplitude_damping"]) for r in spec])
ev_tr = np.array([float(r["transpose"]) for r in spec])

fig, axs = plt.subplots(2, 2, figsize=(7.0, 6.75))
fig.subplots_adjust(hspace=0.68, wspace=0.30, top=0.89, bottom=0.09, left=0.10, right=0.98)

a = axs[0, 0]
a.plot(gx, gz, color=qk.OI["blue"], lw=1.8, label="Input Bloch boundary")
a.plot(ox, oz, color=qk.OI["orange"], ls="--", lw=1.8, label=r"Damped ($\gamma=0.55$)")
gstar = 0.55
for t in np.linspace(0, 2 * np.pi, 8, endpoint=False):
    x, z = np.cos(t), np.sin(t)
    a.annotate("", xy=(np.sqrt(1 - gstar) * x, (1 - gstar) * z + gstar), xytext=(x, z),
               arrowprops={"arrowstyle": "-|>", "color": qk.OI["grey"], "lw": 0.8})
a.set(xlabel=r"Bloch coordinate $r_x$", ylabel=r"Bloch coordinate $r_z$",
      xlim=(-1.22, 1.22), ylim=(-1.25, 1.22))
a.set_title(r"(a) Bloch section ($r_y=0$, $\gamma=0.55$)", pad=30)
a.set_aspect("equal")
qk.style_axes(a)
a.legend(loc="lower center", bbox_to_anchor=(0.5, 1.02), ncol=2, fontsize=8.5, columnspacing=0.6, handlelength=1.4, frameon=True)

a = axs[0, 1]
a.axhline(0.0, color=qk.OI["slate"], lw=0.9, ls=":")
a.plot(idx - 0.08, ev_ad, "o", color=qk.OI["blue"], ms=6.2, label="Amplitude damping (CPTP)")
a.plot(idx + 0.08, ev_tr, "s", color=qk.OI["orange"], ms=6.2, label="Transpose (non-CP)")
a.set(xlabel="Ordered eigenvalue index", ylabel=r"Eigenvalue of $C = J/2$",
      xticks=[1, 2, 3, 4], ylim=(-0.65, 0.85))
a.set_title("(b) Reference-system validity", pad=42)
qk.style_axes(a)
a.legend(loc="lower center", bbox_to_anchor=(0.5, 1.02), ncol=1, fontsize=8.6, frameon=True)

a = axs[1, 0]
a.plot(gamma, px, color=qk.OI["blue"], ls="-", marker="o", markevery=20, ms=4.2, lw=1.75, label=r"$p_{X+}$ ($X$ basis)")
a.plot(gamma, pz, color=qk.OI["orange"], ls="--", marker="s", markevery=20, ms=4.2, lw=1.75, label=r"$p_{Z1}$ ($Z$ basis)")
a.set(xlabel=r"Decay probability $\gamma$", ylabel="Born outcome probability",
      xlim=(0, 1), ylim=(-0.04, 1.08))
a.set_title(r"(c) Measurement choice on $|+\rangle$", pad=30)
qk.style_axes(a)
a.legend(loc="lower center", bbox_to_anchor=(0.5, 1.02), ncol=2, fontsize=8.6, columnspacing=0.6, frameon=True)

a = axs[1, 1]
a.plot(gamma, dx, color=qk.OI["blue"], ls="-", marker="o", markevery=20, ms=4.2, lw=1.75, label=r"$D_x$: $|+\rangle, |-\rangle$")
a.plot(gamma, dz, color=qk.OI["orange"], ls="--", marker="s", markevery=20, ms=4.2, lw=1.75, label=r"$D_z$: $|0\rangle, |1\rangle$")
a.set(xlabel=r"Decay probability $\gamma$", ylabel="Trace distance",
      xlim=(0, 1), ylim=(-0.04, 1.08))
a.set_title("(d) Input-pair discrimination", pad=30)
qk.style_axes(a)
a.legend(loc="lower center", bbox_to_anchor=(0.5, 1.02), ncol=2, fontsize=8.6, columnspacing=0.6, frameon=True)

qk.export_figure(
    fig, HERE, "fig4",
    overleaf_pdf=PAPER / "overleaf_package" / "fig4.pdf",
    source_csvs=[DATA],
    preset="springer_snjnl",
    dpi=600,
    notes="V2 cmr10 Springer single-qubit worked example with external top legends.",
)
