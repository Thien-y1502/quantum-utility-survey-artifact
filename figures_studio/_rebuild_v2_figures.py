#!/usr/bin/env python3
"""Rebuild all V2 figures (fig1..fig3 TikZ lmodern --| + fig4..fig7 Matplotlib cmr10) for 14_J40_Quantum_Survey."""
from __future__ import annotations

import csv
import subprocess
import sys
from pathlib import Path

import numpy as np

STUDIO_V2 = Path(r"<LOCAL_WORKSPACE_REDACTED>")
PAPER = Path(r"<LOCAL_WORKSPACE_REDACTED>")
FS_DIR = PAPER / "figures_studio"
OV_DIR = PAPER / "overleaf_package"


def compile_tikz_fig(fig_num: int, tex_code: str) -> None:
    fdir = FS_DIR / f"fig{fig_num}"
    fdir.mkdir(parents=True, exist_ok=True)
    tex_path = fdir / f"fig{fig_num}.tikz.tex"
    tex_path.write_text(tex_code, encoding="utf-8")
    subprocess.run(
        [
            sys.executable,
            str(STUDIO_V2 / "compile_tikz.py"),
            str(tex_path),
            str(fdir),
            f"fig{fig_num}",
            "--overleaf-pdf",
            str(OV_DIR / f"fig{fig_num}.pdf"),
            "--dpi",
            "600",
        ],
        check=True,
    )
    for old_py in ("script.py", "plot.py"):
        p = fdir / old_py
        if p.exists():
            p.unlink()


def build_fig1_tikz() -> None:
    tex = r"""\documentclass[border=6pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb}
\usepackage{xcolor}
\usepackage{tikz}
\usetikzlibrary{arrows.meta, positioning, calc, fit, backgrounds}

\definecolor{oiBlue}{HTML}{0072B2}
\definecolor{oiBlueBg}{HTML}{EFF6FB}
\definecolor{oiGreen}{HTML}{009E73}
\definecolor{oiGreenBg}{HTML}{EEF8F4}
\definecolor{oiOrange}{HTML}{D55E00}
\definecolor{oiOrangeBg}{HTML}{FDF2EB}
\definecolor{oiPurple}{HTML}{CC79A7}
\definecolor{oiPurpleBg}{HTML}{FAF1F6}
\definecolor{oiGold}{HTML}{B87D00}
\definecolor{oiGoldBg}{HTML}{FDF8EA}
\definecolor{oiSlate}{HTML}{2C3E50}
\definecolor{oiSlateBg}{HTML}{F4F6F8}

\newcommand{\btitle}[1]{{\rmfamily\fontsize{9.8}{11.4}\selectfont\bfseries #1}}

\begin{document}
\begin{tikzpicture}[
  font=\rmfamily\fontsize{9.5}{11.2}\selectfont,
  >=Stealth,
  line cap=round,
  line join=round,
  oarr/.style={->, line width=1.15pt, rounded corners=3pt},
  lblpill/.style={
    font=\rmfamily\fontsize{8.8}{10.2}\selectfont\bfseries,
    fill=white, inner sep=2.5pt, rounded corners=1.5pt, align=center
  },
  box/.style={
    draw=#1, fill=#1Bg, line width=1.05pt, rounded corners=3.5pt,
    inner sep=5.5pt, align=center
  },
  hdr/.style={
    font=\rmfamily\fontsize{10.4}{12.0}\selectfont\bfseries, anchor=center
  },
  layerframe/.style={
    draw=#1, fill=#1Bg!30!white, line width=1.10pt, dashed, rounded corners=5pt,
    inner sep=9pt
  }
]

% Core 6-stage horizontal chain (uniform height 2.05cm, uniform width 2.75cm)
\node[box=oiSlate, text width=2.55cm, minimum height=2.05cm] (s1) at (0,0) {
  \btitle{1. Problem \&}\\[1pt]\btitle{Endpoint}\\[4pt]
  Scientific target,\\
  observable, or\\
  operational threshold
};
\node[box=oiBlue, text width=2.55cm, minimum height=2.05cm, right=0.52cm of s1] (s2) {
  \btitle{2. Mathematical}\\[1pt]\btitle{Object}\\[4pt]
  Hilbert/operator\\
  space, bounds, and\\
  explicit assumptions
};
\node[box=oiPurple, text width=2.55cm, minimum height=2.05cm, right=0.52cm of s2] (s3) {
  \btitle{3. Quantum}\\[1pt]\btitle{Mechanism}\\[4pt]
  Accessible resource,\\
  channel, encoding,\\
  or protocol
};
\node[box=oiGold, text width=2.55cm, minimum height=2.05cm, right=0.52cm of s3] (s4) {
  \btitle{4. Engineered}\\[1pt]\btitle{Stack}\\[4pt]
  Hardware, control,\\
  QEC/FTQC, compiler,\\
  and runtime
};
\node[box=oiGreen, text width=2.55cm, minimum height=2.05cm, right=0.52cm of s4] (s5) {
  \btitle{5. Comparative}\\[1pt]\btitle{Audit}\\[4pt]
  Matched classical\\
  baseline, $C_{\mathrm{total}}$,\\
  and uncertainty
};
\node[box=oiOrange, text width=2.55cm, minimum height=2.05cm, right=0.52cm of s5] (s6) {
  \btitle{6. Bounded}\\[1pt]\btitle{Utility}\\[4pt]
  Verified regime,\\
  failure mode, and\\
  falsifiable boundary
};

\draw[oarr, oiSlate] (s1.east) -- (s2.west);
\draw[oarr, oiBlue] (s2.east) -- (s3.west);
\draw[oarr, oiPurple] (s3.east) -- (s4.west);
\draw[oarr, oiGold] (s4.east) -- (s5.west);
\draw[oarr, oiGreen] (s5.east) -- (s6.west);

% Lower Audit & Comparator Inputs (aligned flush under s1..s3 and s4..s6)
\path let \p1=(s1.west), \p2=(s3.east), \n1={\x2-\x1-13pt} in
  node[box=oiBlue, dashed, text width=\n1, minimum height=1.25cm, anchor=north west] (aud1)
  at ($(s1.south west) + (0, -0.82cm)$) {
  \btitle{Classical \& Dequantized Frontier}\\[3pt]
  Tensor networks, low-rank surrogates, and access-matched classical solvers
};

\path let \p1=(s4.west), \p2=(s6.east), \n1={\x2-\x1-13pt} in
  node[box=oiGold, dashed, text width=\n1, minimum height=1.25cm, anchor=north west] (aud2)
  at ($(s4.south west) + (0, -0.82cm)$) {
  \btitle{Cross-Layer Evidence Controls}\\[3pt]
  Access boundary, noise/leakage tails, scaling, and standards provenance
};

% Orthogonal --| inputs into s5.south (zero curved arrows!)
\coordinate (busMidY) at ($(s5.south)!0.50!(aud2.north)$);
\coordinate (s5L) at ($(s5.south) + (-0.42cm, 0)$);
\coordinate (s5R) at ($(s5.south) + (0.42cm, 0)$);
\draw[oarr, oiBlue, dashed] (aud1.north -| s3.east) -- ($(aud1.north -| s3.east) + (0, 0.35cm)$) -| (s5L);
\draw[oarr, oiGold, dashed] (aud2.north -| s5R) -- (s5R);

% Orthogonal bottom falsification feedback loop (s6.south -> bottom channel -> s1.south)
\coordinate (fbDropY) at ($(aud1.south) + (0, -0.68cm)$);
\coordinate (s6outerX) at ($(s6.east) + (0.45cm, 0)$);
\coordinate (s1outerX) at ($(s1.west) + (-0.45cm, 0)$);
\draw[oarr, oiOrange, dotted, line width=1.25pt]
  (s6.east) -- (s6outerX) -- (s6outerX |- fbDropY) -- (s1outerX |- fbDropY) |- (s1.west);
\coordinate (mid34) at ($(s3.south)!0.50!(s4.south)$);
\node[lblpill, text=oiOrange, draw=oiOrange!70, line width=0.65pt]
  at (mid34 |- fbDropY)
  {Falsification \& boundary feedback loop: negative results refine scope, assumptions, and resource envelope};

% Title above chain
\node[hdr, text=oiSlate] (T1) at ($(s3.north)!0.50!(s4.north) + (0, 0.55cm)$)
  {Full-Stack Quantum Evidence Chain: Formal Mathematical Structure to Bounded Utility};

\begin{scope}[on background layer]
  \node[layerframe=oiSlate, draw=oiSlate!35, fill=oiSlateBg!20!white, fit=(T1)(s1)(s6)(aud1)(aud2)(s1outerX)(s6outerX)(fbDropY)] {};
\end{scope}

\end{tikzpicture}
\end{document}
"""
    compile_tikz_fig(1, tex)


def build_fig2_tikz() -> None:
    # Crisp layered concentric --| architecture replacing tiny octagon wheel & curved arrows!
    tex = r"""\documentclass[border=6pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb}
\usepackage{xcolor}
\usepackage{tikz}
\usetikzlibrary{arrows.meta, positioning, calc, fit, backgrounds}

\definecolor{oiBlue}{HTML}{0072B2}
\definecolor{oiBlueBg}{HTML}{EFF6FB}
\definecolor{oiGreen}{HTML}{009E73}
\definecolor{oiGreenBg}{HTML}{EEF8F4}
\definecolor{oiOrange}{HTML}{D55E00}
\definecolor{oiOrangeBg}{HTML}{FDF2EB}
\definecolor{oiPurple}{HTML}{CC79A7}
\definecolor{oiPurpleBg}{HTML}{FAF1F6}
\definecolor{oiGold}{HTML}{B87D00}
\definecolor{oiGoldBg}{HTML}{FDF8EA}
\definecolor{oiSlate}{HTML}{2C3E50}
\definecolor{oiSlateBg}{HTML}{F4F6F8}

\newcommand{\btitle}[1]{{\rmfamily\fontsize{9.6}{11.2}\selectfont\bfseries #1}}

\begin{document}
\begin{tikzpicture}[
  font=\rmfamily\fontsize{9.5}{11.0}\selectfont,
  >=Stealth,
  line cap=round,
  line join=round,
  oarr/.style={->, line width=1.15pt, rounded corners=3pt},
  darr/.style={<->, line width=1.05pt, rounded corners=3pt},
  lblpill/.style={
    font=\rmfamily\fontsize{8.8}{10.2}\selectfont\bfseries,
    fill=white, inner sep=2.5pt, rounded corners=1.5pt, align=center
  },
  box/.style={
    draw=#1, fill=#1Bg, line width=1.05pt, rounded corners=3.5pt,
    inner sep=5.5pt, align=center
  },
  hdr/.style={
    font=\rmfamily\fontsize{10.2}{11.8}\selectfont\bfseries, anchor=center
  },
  ringframe/.style={
    draw=#1, fill=#1Bg!26!white, line width=1.10pt, dashed, rounded corners=5pt,
    inner sep=10pt
  }
]

% Left Band: Layers 1-4 (Physical -> Logical -> Algorithmic -> Learning)
\node[box=oiBlue, text width=4.55cm, minimum height=1.22cm] (L1) at (0, 0) {
  \btitle{1. Hardware, Control \& Drift}\\[2pt]
  Lindblad control, leakage, calibration
};
\node[box=oiGreen, text width=4.55cm, minimum height=1.22cm, below=0.45cm of L1] (L2) {
  \btitle{2. QEC \& Fault Tolerance}\\[2pt]
  Stabilizers, decoders, factories ($\mathbf{R}_{\mathrm{FT}}$)
};
\node[box=oiPurple, text width=4.55cm, minimum height=1.22cm, below=0.45cm of L2] (L3) {
  \btitle{3. Algorithms \& Simulation}\\[2pt]
  QSVT, chemistry, inclusive $C_{\mathrm{total}}$
};
\node[box=oiGold, text width=4.55cm, minimum height=1.22cm, below=0.45cm of L3] (L4) {
  \btitle{4. QML, QDL \& AI-for-Quantum}\\[2pt]
  Kernels, barren plateaus, control guards
};

% Center Concentric Core Substrate (vertically centered between L1 and L4!)
\coordinate (midLeftY) at ($(L1.north)!0.50!(L4.south)$);
\coordinate (coreX) at ($(L1.east) + (3.25cm, 0)$);
\node[box=oiPurple, line width=1.55pt, text width=3.95cm, minimum height=3.15cm, anchor=center] (core)
  at (coreX |- midLeftY) {
  \btitle{Core Mathematical,}\\[1pt]
  \btitle{Information \& Resource}\\[1pt]
  \btitle{Substrate}\\[6pt]
  Hilbert spaces, CPTP maps,\\
  entropy \& Fisher geometry,\\
  block encodings, tensor rank,\\
  and resource monotones
};

% Right Band: Layers 5-8 (Sensing -> Networks -> Software -> Classical Frontier)
\coordinate (rightX) at ($(core.east) + (1.28cm, 0)$);
\node[box=oiOrange, text width=4.55cm, minimum height=1.22cm, anchor=west] (L5)
  at (rightX |- L1.center) {
  \btitle{5. Sensing \& Metrology}\\[2pt]
  Fisher bounds under equal aperture/loss
};
\node[box=oiPurple, text width=4.55cm, minimum height=1.22cm, below=0.45cm of L5] (L6) {
  \btitle{6. Networks, QKD \& Security}\\[2pt]
  Bell-pair service $\mathcal{S}$, composable secrecy
};
\node[box=oiSlate, text width=4.55cm, minimum height=1.22cm, below=0.45cm of L6] (L7) {
  \btitle{7. Software \& Standards}\\[2pt]
  Circuit IR, provenance, conformance
};
\node[box=oiBlue, text width=4.55cm, minimum height=1.22cm, below=0.45cm of L7] (L8) {
  \btitle{8. Evidence \& Classical Frontier}\\[2pt]
  Tensor networks, dequantization, surrogates
};

% Orthogonal distribution buses from Core Hub -> Left Band (L1..L4) and Core Hub -> Right Band (L5..L8)
\coordinate (busL) at ($(L1.east)!0.50!(core.west)$);
\coordinate (busR) at ($(core.east)!0.50!(L5.west)$);

\draw[line width=1.15pt, oiBlue] (core.west) -- (busL |- core.west);
\draw[line width=1.15pt, oiBlue] (busL |- L1.center) -- (busL |- L4.center);
\draw[oarr, oiBlue] (busL |- L1.center) -- (L1.east);
\draw[oarr, oiBlue] (busL |- L2.center) -- (L2.east);
\draw[oarr, oiBlue] (busL |- L3.center) -- (L3.east);
\draw[oarr, oiBlue] (busL |- L4.center) -- (L4.east);

\draw[line width=1.15pt, oiBlue] (core.east) -- (busR |- core.east);
\draw[line width=1.15pt, oiBlue] (busR |- L5.center) -- (busR |- L8.center);
\draw[oarr, oiBlue] (busR |- L5.center) -- (L5.west);
\draw[oarr, oiBlue] (busR |- L6.center) -- (L6.west);
\draw[oarr, oiBlue] (busR |- L7.center) -- (L7.west);
\draw[oarr, oiBlue] (busR |- L8.center) -- (L8.west);

% Orthogonal bidirectional cross-layer perimeter links along outer left & outer right gutters
\coordinate (outL) at ($(L1.west) + (-0.42cm, 0)$);
\coordinate (outR) at ($(L5.east) + (0.42cm, 0)$);
\draw[darr, oiOrange, dashed] (L1.west) -- (outL |- L1.center) -- (outL |- L4.center) -- (L4.west);
\draw[darr, oiOrange, dashed] (L2.west) -- (outL |- L2.center);
\draw[darr, oiOrange, dashed] (L3.west) -- (outL |- L3.center);

\draw[darr, oiOrange, dashed] (L5.east) -- (outR |- L5.center) -- (outR |- L8.center) -- (L8.east);
\draw[darr, oiOrange, dashed] (L6.east) -- (outR |- L6.center);
\draw[darr, oiOrange, dashed] (L7.east) -- (outR |- L7.center);

% Bottom Concentric Falsification & Reproducibility Audit Spine
\path let \p1=(L1.west), \p2=(L5.east), \n1={\x2-\x1-13pt} in
  node[box=oiSlate, text width=\n1, minimum height=1.05cm, anchor=north west] (auditbar)
  at ($(L4.south west) + (0, -0.68cm)$) {
  \btitle{Outer Cross-Layer Audit \& Falsification Loop (G0--G9)}\\[2pt]
  Domain value $\to$ inclusive resources $\to$ matched classical comparator $\to$ independent reproduction $\to$ operational utility
};

% Orthogonal return arrows from L4, L8, and auditbar back to Core
\draw[oarr, oiSlate, dashed] (L4.south) -- (L4.south |- auditbar.north);
\draw[oarr, oiSlate, dashed] (L8.south) -- (L8.south |- auditbar.north);
\draw[oarr, oiOrange, dashed] (auditbar.north) -- (core.south);
\node[lblpill, text=oiOrange, draw=oiOrange!60, line width=0.5pt]
  at ($(auditbar.north)!0.50!(core.south)$) {Falsification return};

% Outer concentric title & frame
\node[hdr, text=oiSlate] (T2) at ($(core.north |- L1.north) + (0, 0.58cm)$)
  {Layered Concentric Quantum Full-Stack Evidence \& Cross-Layer Audit Architecture};

\begin{scope}[on background layer]
  \node[ringframe=oiSlate, fit=(T2)(outL)(outR)(L1)(L4)(L5)(L8)(auditbar)] {};
\end{scope}

\end{tikzpicture}
\end{document}
"""
    compile_tikz_fig(2, tex)


def build_fig3_tikz() -> None:
    tex = r"""\documentclass[border=6pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb}
\usepackage{xcolor}
\usepackage{tikz}
\usetikzlibrary{arrows.meta, positioning, calc, fit, backgrounds}

\definecolor{oiBlue}{HTML}{0072B2}
\definecolor{oiBlueBg}{HTML}{EFF6FB}
\definecolor{oiGreen}{HTML}{009E73}
\definecolor{oiGreenBg}{HTML}{EEF8F4}
\definecolor{oiOrange}{HTML}{D55E00}
\definecolor{oiOrangeBg}{HTML}{FDF2EB}
\definecolor{oiSlate}{HTML}{2C3E50}
\definecolor{oiSlateBg}{HTML}{F4F6F8}

\newcommand{\btitle}[1]{{\rmfamily\fontsize{9.6}{11.2}\selectfont\bfseries #1}}

\begin{document}
\begin{tikzpicture}[
  font=\rmfamily\fontsize{9.5}{11.0}\selectfont,
  >=Stealth,
  line cap=round,
  line join=round,
  oarr/.style={->, line width=1.15pt, rounded corners=3pt},
  box/.style={
    draw=#1, fill=#1Bg, line width=1.05pt, rounded corners=3.5pt,
    inner sep=5.5pt, align=center
  },
  hdr/.style={
    font=\rmfamily\fontsize{10.2}{11.8}\selectfont\bfseries, anchor=center
  },
  frame/.style={
    draw=#1, fill=#1Bg!26!white, line width=1.05pt, dashed, rounded corners=5pt,
    inner sep=9pt
  }
]

% Main vertical flow (left column)
\node[box=oiBlue, text width=6.80cm, minimum height=1.02cm] (m1) at (0,0) {
  \btitle{Identification rows ($n = 3{,}041$)}\\[1.5pt]
  OpenAlex, Crossref, targeted search, and local library
};
\node[box=oiBlue, text width=6.80cm, minimum height=1.02cm, below=0.38cm of m1] (m2) {
  \btitle{Global merge pool ($n = 2{,}800$)}\\[1.5pt]
  Within-source consolidation ($241$ repeated hits merged)
};
\node[box=oiBlue, text width=6.80cm, minimum height=1.02cm, below=0.38cm of m2] (m3) {
  \btitle{Unique work families ($n = 2{,}558$)}\\[1.5pt]
  Exact DOI, repository ID, and title deduplication
};
\node[box=oiBlue, text width=6.80cm, minimum height=1.06cm, below=0.38cm of m3] (m4) {
  \btitle{Map-level screening ($n = 2{,}558$)}\\[1.5pt]
  $600$ dual AI passes ($\kappa=0.448$) + $1{,}958$ rule map
};
\node[box=oiBlue, text width=6.80cm, minimum height=1.02cm, below=0.38cm of m4] (m5) {
  \btitle{Map-retained families ($n = 2{,}231$)}\\[1.5pt]
  $2{,}193$ direct retained + $38$ cross-domain bridges
};
\node[box=oiBlue, text width=6.80cm, minimum height=1.02cm, below=0.38cm of m5] (m6) {
  \btitle{Prioritized full-text queue ($n = 300$)}\\[1.5pt]
  Selected by role, readability, and SJR triage
};
\node[box=oiBlue, text width=6.80cm, minimum height=1.02cm, below=0.38cm of m6] (m7) {
  \btitle{Full-text assessed ($n = 133$)}\\[1.5pt]
  Source-level verification and bridge extraction
};
\node[box=oiGreen, line width=1.40pt, text width=6.80cm, minimum height=1.08cm, below=0.38cm of m7] (m8) {
  \btitle{Central synthesis corpus ($n = 132$)}\\[1.5pt]
  $6$ anchors, $59$ core candidates, $67$ context ($122$ Q1 / $10$ Q2)
};

% Straight downward arrows
\foreach \a/\b in {m1/m2, m2/m3, m3/m4, m4/m5, m5/m6, m6/m7, m7/m8} {
  \draw[oarr, oiBlue] (\a.south) -- (\b.north);
}

% Right-side orthogonal exclusion / deferral boxes aligned identically with m2, m3, m4, m5, m6, m7!
\node[box=oiOrange, text width=5.25cm, minimum height=1.02cm, right=0.85cm of m2] (e2) {
  \btitle{Within-source repeats ($n = 241$)}\\[1.5pt]
  Removed prior to global merge
};
\node[box=oiOrange, text width=5.25cm, minimum height=1.02cm, right=0.85cm of m3] (e3) {
  \btitle{Exact duplicates ($n = 242$)}\\[1.5pt]
  Collapsed into unique work families
};
\node[box=oiOrange, text width=5.25cm, minimum height=1.06cm, right=0.85cm of m4] (e4) {
  \btitle{Map-level exclusions ($n = 327$)}\\[1.5pt]
  Out-of-scope records excluded at map tier
};
\node[box=oiOrange, text width=5.25cm, minimum height=1.02cm, right=0.85cm of m5] (e5) {
  \btitle{Not prioritized ($n = 1{,}931$)}\\[1.5pt]
  Retained in landscape map outside queue
};
\node[box=oiOrange, text width=5.25cm, minimum height=1.02cm, right=0.85cm of m6] (e6) {
  \btitle{Unavailable / deferred ($n = 167$)}\\[1.5pt]
  Combined unresolved access/deferral bin
};
\node[box=oiOrange, text width=5.25cm, minimum height=1.02cm, right=0.85cm of m7] (e7) {
  \btitle{Excluded after check ($n = 1$)}\\[1.5pt]
  Removed during full-text appraisal
};

\foreach \m/\e in {m2/e2, m3/e3, m4/e4, m5/e5, m6/e6, m7/e7} {
  \draw[oarr, oiOrange] (\m.east) -- (\e.west);
}

% Footer note spanning flush width from m8.west to e7.east
\path let \p1=(m8.west), \p2=(e7.east), \n1={\x2-\x1-13pt} in
  node[box=oiSlate, text width=\n1, minimum height=0.85cm, anchor=north west] (fn)
  at ($(m8.south west) + (0, -0.45cm)$) {
  \btitle{Methodological Disclosure:}\; Two AI-assisted passes coded $600$ titles/abstracts ($\kappa=0.448$) and $1{,}958$ families via conservative map rules;\\
  independent record-by-record dual-human adjudication was not performed, and supplementary textbook/guideline refs are excluded from counts.
};

\coordinate (e2top) at (e2.east |- m1.north);
\node[hdr, text=oiSlate] (T3) at ($(m1.north west)!0.50!(e2top) + (0, 0.52cm)$)
  {Automation-Assisted Scoping Selection Flow (3,041 Identification Rows to 132 Central Sources)};

\begin{scope}[on background layer]
  \node[frame=oiSlate, fit=(T3)(m1)(m8)(e2)(e7)(fn)] {};
\end{scope}

\end{tikzpicture}
\end{document}
"""
    compile_tikz_fig(3, tex)


def write_and_run_mpl(fig_num: int, script_code: str) -> None:
    fdir = FS_DIR / f"fig{fig_num}"
    sp = fdir / "script.py"
    sp.write_text(script_code, encoding="utf-8")
    subprocess.run([sys.executable, str(sp)], check=True)


def build_fig4_script() -> None:
    code = r'''"""Generate Figure 4: Worked single-qubit state-channel-observation chain (cmr10 Springer V2)."""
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

fig, axs = plt.subplots(2, 2, figsize=(6.20, 5.45), constrained_layout=True)

a = axs[0, 0]
a.plot(gx, gz, color=qk.OI["blue"], lw=1.8, label="Input Bloch boundary")
a.plot(ox, oz, color=qk.OI["orange"], ls="--", lw=1.8, label=r"Damped ($\gamma=0.55$)")
gstar = 0.55
for t in np.linspace(0, 2 * np.pi, 8, endpoint=False):
    x, z = np.cos(t), np.sin(t)
    a.annotate("", xy=(np.sqrt(1 - gstar) * x, (1 - gstar) * z + gstar), xytext=(x, z),
               arrowprops={"arrowstyle": "-|>", "color": qk.OI["grey"], "lw": 0.8})
a.set(xlabel=r"Bloch coordinate $r_x$", ylabel=r"Bloch coordinate $r_z$",
      xlim=(-1.22, 1.22), ylim=(-1.72, 1.22),
      title=r"(a) Bloch section ($r_y=0$, $\gamma=0.55$)")
a.set_aspect("equal")
qk.style_axes(a)
a.legend(loc="lower center", fontsize=8.8, ncol=1, borderpad=0.22)

a = axs[0, 1]
a.axhline(0.0, color=qk.OI["slate"], lw=0.9, ls=":")
a.plot(idx - 0.08, ev_ad, "o", color=qk.OI["blue"], ms=6.2, label="Amplitude damping (CPTP)")
a.plot(idx + 0.08, ev_tr, "s", color=qk.OI["orange"], ms=6.2, label="Transpose (non-CP)")
a.set(xlabel="Ordered eigenvalue index", ylabel=r"Eigenvalue of $C = J/2$",
      title="(b) Reference-system validity", xticks=[1, 2, 3, 4], ylim=(-0.65, 1.05))
qk.style_axes(a)
a.legend(loc="upper left", fontsize=8.8, borderpad=0.22)

a = axs[1, 0]
a.plot(gamma, px, color=qk.OI["blue"], ls="-", marker="o", markevery=20, ms=4.2, lw=1.75, label=r"$p_{X+}$ ($X$ basis)")
a.plot(gamma, pz, color=qk.OI["orange"], ls="--", marker="s", markevery=20, ms=4.2, lw=1.75, label=r"$p_{Z1}$ ($Z$ basis)")
a.set(xlabel=r"Decay probability $\gamma$", ylabel="Born outcome probability",
      title=r"(c) Measurement choice on $|+\rangle$", xlim=(0, 1), ylim=(-0.04, 1.08))
qk.style_axes(a)
a.legend(loc="lower left", fontsize=8.8, borderpad=0.22)

a = axs[1, 1]
a.plot(gamma, dx, color=qk.OI["blue"], ls="-", marker="o", markevery=20, ms=4.2, lw=1.75, label=r"$D_x$: $|+\rangle, |-\rangle$")
a.plot(gamma, dz, color=qk.OI["orange"], ls="--", marker="s", markevery=20, ms=4.2, lw=1.75, label=r"$D_z$: $|0\rangle, |1\rangle$")
a.set(xlabel=r"Decay probability $\gamma$", ylabel="Trace distance",
      title="(d) Input-pair discrimination", xlim=(0, 1), ylim=(-0.04, 1.08))
qk.style_axes(a)
a.legend(loc="lower left", fontsize=8.8, borderpad=0.22)

qk.export_figure(
    fig, HERE, "fig4",
    overleaf_pdf=PAPER / "overleaf_package" / "fig4.pdf",
    source_csvs=[DATA],
    preset="springer_snjnl",
    dpi=600,
    notes="V2 cmr10 Springer single-qubit worked example.",
)
'''
    write_and_run_mpl(4, code)


def build_fig5_script() -> None:
    code = r'''"""Generate Figure 5: Exact properties of dephased Bell-state family (cmr10 Springer V2)."""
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
eta = np.array([float(r["eta"]) for r in rows])
xx = np.array([float(r["XX"]) for r in rows])
zz = np.array([float(r["ZZ"]) for r in rows])
lmin = np.array([float(r["min_partial_transpose_eigenvalue"]) for r in rows])

fig, ax = plt.subplots(1, 2, figsize=(6.20, 2.95), constrained_layout=True)

ax[0].plot(eta, xx, color=qk.OI["blue"], ls="-", marker="o", markevery=20, ms=4.2, lw=1.8, label=r"$\langle X \otimes X \rangle = \eta$")
ax[0].plot(eta, zz, color=qk.OI["orange"], ls="--", marker="s", markevery=20, ms=4.2, lw=1.8, label=r"$\langle Z \otimes Z \rangle = 1$")
ax[0].set(xlim=(0, 1), ylim=(-0.05, 1.15),
          xlabel=r"Coherence multiplier $\eta$",
          ylabel="Joint expectation",
          title="(a) Basis-dependent correlation")
qk.style_axes(ax[0])
ax[0].legend(loc="lower right", fontsize=9.0, borderpad=0.22)

ax[1].plot(eta, lmin, color=qk.OI["blue"], ls="-", marker="o", markevery=20, ms=4.2, lw=1.8,
           label=r"$\lambda_{\min}(\omega_\eta^{T_B}) = -\eta/2$")
ax[1].axhline(0.0, color=qk.OI["slate"], lw=1.0, ls="--", label="Separability (0)")
ax[1].scatter([0.0], [0.0], color=qk.OI["orange"], zorder=5, s=44)
qk.ortho_callout(
    ax[1], r"Separable ($\eta=0$)",
    xy=(0.0, 0.0), xytext=(0.45, -0.09),
    color=qk.OI["orange"], mode="hv", fontsize=9.0,
)
ax[1].set(xlim=(-0.03, 1.0), ylim=(-0.56, 0.09),
          xlabel=r"Coherence multiplier $\eta$",
          ylabel="Minimum eigenvalue",
          title="(b) Partial-transpose witness")
qk.style_axes(ax[1])
ax[1].legend(loc="lower left", fontsize=9.0, borderpad=0.22)

qk.export_figure(
    fig, HERE, "fig5",
    overleaf_pdf=PAPER / "overleaf_package" / "fig5.pdf",
    source_csvs=[DATA],
    preset="springer_snjnl",
    dpi=600,
    notes="V2 cmr10 Springer dephased Bell-state witness with ortho_callout.",
)
'''
    write_and_run_mpl(5, code)


def build_fig6_script() -> None:
    code = r'''"""Generate Figure 6: Matched one-use probability vs divergent composition (cmr10 Springer V2)."""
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
    xy=(1.0, coh[1]), xytext=(6.2, 0.44),
    color=qk.OI["slate"], mode="vh", fontsize=9.0,
)
qk.ortho_callout(
    ax, "Peak divergence ($n=20$)\n($1.000$ vs. $0.110$)",
    xy=(20.0, 1.00), xytext=(30.8, 0.84),
    color=qk.OI["blue"], mode="vh", fontsize=9.0,
)
qk.ortho_callout(
    ax, "Coherent revival\n($n=40$)",
    xy=(40.0, coh[-1]), xytext=(33.0, 0.42),
    color=qk.OI["blue"], mode="hv", fontsize=9.0,
)

ax.set(xlim=(-0.5, 41.2), ylim=(-0.05, 1.15),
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
'''
    write_and_run_mpl(6, code)


def build_fig7_script() -> None:
    code = r'''"""Generate Figure 7: Overlapping coverage signals across 16 registered quantum domains (cmr10 Springer V2)."""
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
'''
    write_and_run_mpl(7, code)


if __name__ == "__main__":
    build_fig1_tikz()
    build_fig2_tikz()
    build_fig3_tikz()
    build_fig4_script()
    build_fig5_script()
    build_fig6_script()
    build_fig7_script()
    print("ALL 7 V2 FIGURES REBUILT FOR 14_J40!")
