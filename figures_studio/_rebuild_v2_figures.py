"""Rebuild all 7 V2 publication figures for 14_J40_Quantum_Survey via studio scripts."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

STUDIO = Path(__file__).resolve().parent
SHARED = STUDIO.parents[1] / "_SHARED_Q1_STUDIO_V2"


def main() -> None:
    for name in ("fig1", "fig2", "fig3"):
        subprocess.run(
            [sys.executable, str(SHARED / "compile_tikz.py"),
             str(STUDIO / name / f"{name}.tikz.tex"),
             str(STUDIO / name), name,
             "--overleaf-pdf", str(STUDIO.parent / "overleaf_package" / f"{name}.pdf")],
            check=True,
        )
    for name in ("fig4", "fig5", "fig6", "fig7"):
        subprocess.run([sys.executable, str(STUDIO / name / "script.py")], check=True)
    print("All 7 V2 figures for 14_J40 rebuilt cleanly.")


if __name__ == "__main__":
    main()
