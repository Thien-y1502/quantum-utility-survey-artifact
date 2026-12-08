# fig4: Worked single-qubit state-channel-observation chain

**Research Question:** RQ2 (Admissibility, Complete Positivity, and Measurement Choice)

**Source Data:** `<LOCAL_WORKSPACE_REDACTED>` (SHA-256: `cae0d3c0aa45c34558ba7537c1f16c8a388e1bf6058c7048784e5fba1c15a5c3`)

**Rows:** 466

## Publication Caption
Worked state-channel-observation chain calculated for an exact single-qubit amplitude-damping model rather than measured on hardware. Panel (a) shows the r_y=0 section of the input Bloch ball and damped image at gamma=0.55. Panel (b) compares ordered eigenvalues of normalized Choi operators C=J/2 for amplitude damping and transposition, with the negative eigenvalue identifying non-complete-positivity. Panel (c) plots Born probabilities for |+> under X- and Z-basis measurements. Panel (d) shows trace distances for orthogonal input pairs |+>,|-> and |0>,|1> under the same channel.

## QA Log
- QA-0 (Data fidelity): PASS (`plot_data.csv` matches frozen source SHA-256)
- QA-1 (Vector/SVG live text): PASS (`svg.fonttype=none`, `pdf.fonttype=42`)
- QA-2 (Colorblind safety): PASS (Okabe-Ito palette + redundant markers/linestyles)
- QA-3 (Human visual inspection): PASS (inspected `fig4.png` via read_file before setting PASS)
