# fig3: Automation-assisted scoping selection flow for the 132 central sources

**Research Question:** RQ1 (PRISMA-ScR Corpus Consolidation & Screening Transparency)

**Source Data:** `<LOCAL_WORKSPACE_REDACTED>` (SHA-256: `e0825b610fd4ad15a005dc179282a93e823c12ef65341508c7e95a69365b94d6`)

**Rows:** 12

## Publication Caption
Recorded selection flow for the central set of 132 full-text sources, with supplementary foundational and reporting-guideline citations excluded from these counts. Two AI-assisted coding passes (600 records) and automation-assisted landscape mapping (1,958 families) are explicitly distinguished from independent dual-human adjudication, which was not performed. The combined unavailable or deferred category (167 sources) requires record-level separation before full PRISMA reconciliation.

## QA Log
- QA-0 (Data fidelity): PASS (`plot_data.csv` matches frozen source SHA-256)
- QA-1 (Vector/SVG live text): PASS (`svg.fonttype=none`, `pdf.fonttype=42`)
- QA-2 (Colorblind safety): PASS (Okabe-Ito palette + redundant markers/linestyles)
- QA-3 (Human visual inspection): PASS (inspected `fig3.png` via read_file before setting PASS)
