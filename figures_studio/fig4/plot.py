#!/usr/bin/env python3
"""Generate Figure 4: Worked single-qubit state-channel-observation chain."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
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

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.labelsize": 8.5,
    "axes.titlesize": 9.2,
    "legend.fontsize": 7.6,
    "pdf.fonttype": 42,
    "svg.fonttype": "none",
    "axes.spines.top": False,
    "axes.spines.right": False,
})

blue, orange = "#0072B2", "#D55E00"
fig, axs = plt.subplots(2, 2, figsize=(7.6, 6.1), layout="constrained")

# Panel (a)
a = axs[0, 0]
a.plot(gx, gz, color=blue, lw=1.7, label="Input Bloch boundary")
a.plot(ox, oz, color=orange, ls="--", lw=1.7, label="Damped image (gamma=0.55)")
gstar = 0.55
for t in np.linspace(0, 2 * np.pi, 8, endpoint=False):
    x, z = np.cos(t), np.sin(t)
    a.annotate("", xy=(np.sqrt(1 - gstar) * x, (1 - gstar) * z + gstar), xytext=(x, z),
               arrowprops={"arrowstyle": "->", "color": "0.5", "lw": 0.7})
a.set(xlabel=r"Bloch coordinate $r_x$", ylabel=r"Bloch coordinate $r_z$",
      xlim=(-1.15, 1.15), ylim=(-1.35, 1.18),
      title="(a) Bloch section ($r_y=0$, $\\gamma=0.55$)")
a.set_aspect("equal")
a.legend(loc="lower center", frameon=False, ncol=1)

# Panel (b)
a = axs[0, 1]
a.axhline(0.0, color="#333333", lw=0.8, ls=":")
a.plot(idx - 0.06, ev_ad, "o", color=blue, ms=5.5, label="Amplitude damping (CPTP)")
a.plot(idx + 0.06, ev_tr, "s", color=orange, ms=5.5, label="Transpose (non-CP)")
a.set(xlabel="Ordered eigenvalue index", ylabel=r"Eigenvalue of $C = J/2$",
      title="(b) Reference-system validity", xticks=[1, 2, 3, 4], ylim=(-0.65, 0.92))
a.legend(frameon=False, loc="upper left")

# Panel (c)
a = axs[1, 0]
a.plot(gamma, px, color=blue, ls="-", marker="o", markevery=20, ms=3.5, lw=1.6, label=r"$p_{X+}$ (X basis)")
a.plot(gamma, pz, color=orange, ls="--", marker="s", markevery=20, ms=3.5, lw=1.6, label=r"$p_{Z1}$ (Z basis)")
a.set(xlabel=r"Decay probability $\gamma$", ylabel="Born outcome probability",
      title=r"(c) Measurement choice on $|+\rangle$", xlim=(0, 1), ylim=(-0.03, 1.06))
a.legend(frameon=False, loc="lower left")

# Panel (d)
a = axs[1, 1]
a.plot(gamma, dx, color=blue, ls="-", marker="o", markevery=20, ms=3.5, lw=1.6, label=r"$D_x$: $|+\rangle, |-\rangle$")
a.plot(gamma, dz, color=orange, ls="--", marker="s", markevery=20, ms=3.5, lw=1.6, label=r"$D_z$: $|0\rangle, |1\rangle$")
a.set(xlabel=r"Decay probability $\gamma$", ylabel="Trace distance",
      title="(d) Input-pair discrimination", xlim=(0, 1), ylim=(-0.03, 1.06))
a.legend(frameon=False, loc="lower left")

for ext in ("pdf", "svg", "png"):
    fig.savefig(HERE / f"fig4.{ext}", dpi=600, facecolor="white")
plt.close(fig)
