#!/usr/bin/env python3
"""Export all raw structured evidence catalogues and synthesis tables from 14_J40 into CSV/JSON."""
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path
from typing import Dict, List

BASE = Path(r"<LOCAL_WORKSPACE_REDACTED>")
SRC_TEX = BASE / "overleaf_package" / "main.tex"
OUT_DIR = BASE / "experiments" / "results"


def clean_tex_cell(s: str) -> str:
    s = s.replace(r"\&", "&").replace(r"\%", "%").replace(r"\_", "_").replace("---", "—").replace("--", "-")
    s = re.sub(r"\\allowbreak\{\}", "", s)
    s = re.sub(r"\\cite\{([^}]+)\}", lambda m: "[" + m.group(1) + "]", s)
    s = re.sub(r"\\eqref\{([^}]+)\}", lambda m: "Eq.(" + m.group(1) + ")", s)
    s = re.sub(r"\\shortstack\{([^}]+)\}", lambda m: m.group(1).replace(r"\\", " "), s)
    s = s.replace(r"\-", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def parse_longtable_by_label(tex: str, label: str) -> List[List[str]]:
    m = re.search(
        rf"\\begin\{{longtable\}}.*?\\label\{{{re.escape(label)}\}}.*?\\endlastfoot(.*?)\\end\{{longtable\}}",
        tex,
        flags=re.S,
    )
    if not m:
        raise ValueError(f"Could not find longtable with label {label}")
    body = m.group(1).strip()
    rows: List[List[str]] = []
    # Split rows by \\ followed by newline or end
    raw_rows = re.split(r"\\\\\s*(?:\n|$)", body)
    for rr in raw_rows:
        rr = rr.strip()
        if not rr or rr in (r"\hline", r"\bottomrule"):
            continue
        cells = [clean_tex_cell(c) for c in rr.split("&")]
        rows.append(cells)
    return rows


def write_table(stem: str, headers: List[str], rows: List[Dict[str, str]]) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    csv_p = OUT_DIR / f"{stem}.csv"
    json_p = OUT_DIR / f"{stem}.json"
    with csv_p.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=headers)
        w.writeheader()
        w.writerows(rows)
    json_p.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> None:
    tex = SRC_TEX.read_text(encoding="utf-8")

    # 1. Central Evidence Catalogue (132 studies)
    cat_rows = parse_longtable_by_label(tex, "tab:evidence-catalogue")
    cat_dicts = []
    for cells in cat_rows:
        src = cells[1]
        cite_m = re.search(r"\[([^\]]+)\]", src)
        cite_key = cite_m.group(1) if cite_m else ""
        title = re.sub(r"^\[[^\]]+\]\s*", "", src).strip()
        cat_dicts.append({
            "source_id": cells[0],
            "cite_key": cite_key,
            "title": title,
            "evidence_role": cells[2],
            "principal_evidence_domains": cells[3],
        })
    write_table(
        "central_evidence_catalogue_132",
        ["source_id", "cite_key", "title", "evidence_role", "principal_evidence_domains"],
        cat_dicts,
    )

    # 2. Result-to-Boundary Atlas (82 entries across 4 tables)
    # Wait: check line 1116 of tab:algorithm-results where '&' between Result and Evidence was missing in original TeX!
    res_dicts = []
    for lbl, group in [
        ("tab:hardware-results", "Hardware, Control, QEC, and Fault Tolerance"),
        ("tab:algorithm-results", "Algorithms, Simulation, Optimization, and Classical Frontier"),
        ("tab:qml-results", "QML, QDL, and AI for Quantum"),
        ("tab:network-results", "Networks, Security, Sensing, Software, and Translation"),
    ]:
        for idx, cells in enumerate(parse_longtable_by_label(tex, lbl), 1):
            if len(cells) == 3 and "Singular-value transformation" in cells[0]:
                # Fix original missing '&' before 'Algorithmic unification'
                parts = cells[1].rsplit("Algorithmic unification", 1)
                cells = [cells[0], parts[0].strip(), "Algorithmic unification", cells[2]]
            res_dicts.append({
                "entry_index": str(len(res_dicts) + 1),
                "domain_group": group,
                "area": cells[0],
                "result_and_route": cells[1],
                "evidence_level": cells[2],
                "unresolved_boundary": cells[3],
            })
    write_table(
        "result_to_boundary_atlas_82",
        ["entry_index", "domain_group", "area", "result_and_route", "evidence_level", "unresolved_boundary"],
        res_dicts,
    )

    # 3. 24 Mathematical Bridges
    mb_dicts = []
    for cells in parse_longtable_by_label(tex, "tab:math-atlas"):
        mb_dicts.append({
            "bridge_id": cells[0],
            "mathematical_object_and_source": cells[1],
            "operational_quantum_bridge": cells[2],
            "application_task_and_locator": cells[3],
        })
    write_table(
        "mathematical_bridges_24",
        ["bridge_id", "mathematical_object_and_source", "operational_quantum_bridge", "application_task_and_locator"],
        mb_dicts,
    )

    # 4. Expanded Mathematical Mechanisms (34)
    em_dicts = []
    for idx, cells in enumerate(parse_longtable_by_label(tex, "tab:expanded-math-mechanisms"), 1):
        em_dicts.append({
            "mechanism_id": str(idx),
            "mathematical_object": cells[0],
            "operational_representation": cells[1],
            "established_quantum_use": cells[2],
            "limiting_condition": cells[3],
        })
    write_table(
        "expanded_math_mechanisms_34",
        ["mechanism_id", "mathematical_object", "operational_representation", "established_quantum_use", "limiting_condition"],
        em_dicts,
    )

    # 5. Domain Evaluation Protocols (hardware, qec, algorithm, translation)
    ev_dicts = []
    for lbl, cat in [
        ("tab:hardware-matrix", "Hardware Modality"),
        ("tab:qec-matrix", "QEC Family"),
        ("tab:algorithm-validation", "Algorithm & Learning"),
        ("tab:translation-matrix", "Application Translation"),
    ]:
        for cells in parse_longtable_by_label(tex, lbl):
            ev_dicts.append({
                "matrix_category": cat,
                "entity": cells[0],
                "col_2": cells[1],
                "col_3": cells[2],
                "col_4": cells[3],
            })
    write_table(
        "domain_evaluation_protocols",
        ["matrix_category", "entity", "col_2", "col_3", "col_4"],
        ev_dicts,
    )

    # 6. 16 Gap-Resolution Tests & 15 Domain Status Rows
    gap_dicts = []
    for idx, cells in enumerate(parse_longtable_by_label(tex, "tab:gap-atlas"), 1):
        if len(cells) == 4:
            # Original row 1 merged Transition & Present obstruction
            cells = ["Mathematical objects to mechanisms", cells[0], cells[1], cells[2], cells[3]]
        gap_dicts.append({
            "gap_id": str(idx),
            "transition": cells[0],
            "present_obstruction": cells[1],
            "required_object": cells[2],
            "resolution_test": cells[3],
            "evidence_form": cells[4],
        })
    write_table(
        "gap_resolution_tests_16",
        ["gap_id", "transition", "present_obstruction", "required_object", "resolution_test", "evidence_form"],
        gap_dicts,
    )

    ds_dicts = []
    for cells in parse_longtable_by_label(tex, "tab:domain-status"):
        ds_dicts.append({
            "domain": cells[0],
            "established_boundary": cells[1],
            "remaining_gap": cells[2],
            "next_decisive_evidence": cells[3],
        })
    write_table(
        "domain_status_15",
        ["domain", "established_boundary", "remaining_gap", "next_decisive_evidence"],
        ds_dicts,
    )

    # 7. 10 Public Program Gates & 12 Program Streams
    pg_dicts = []
    for cells in parse_longtable_by_label(tex, "tab:programme-gates"):
        pg_dicts.append({
            "gate": cells[0],
            "question": cells[1],
            "required_evidence": cells[2],
            "failure_or_rescope_condition": cells[3],
            "preserved_output": cells[4],
        })
    write_table(
        "public_program_gates_10",
        ["gate", "question", "required_evidence", "failure_or_rescope_condition", "preserved_output"],
        pg_dicts,
    )

    ps_dicts = []
    for cells in parse_longtable_by_label(tex, "tab:program-families"):
        ps_dicts.append({
            "programme": cells[0],
            "starting_object": cells[1],
            "early_milestone": cells[2],
            "decisive_milestone": cells[3],
            "stop_or_rescope_signal": cells[4],
        })
    write_table(
        "public_program_streams_12",
        ["programme", "starting_object", "early_milestone", "decisive_milestone", "stop_or_rescope_signal"],
        ps_dicts,
    )

    summary = {
        "central_evidence_catalogue": len(cat_dicts),
        "result_to_boundary_atlas": len(res_dicts),
        "mathematical_bridges": len(mb_dicts),
        "expanded_math_mechanisms": len(em_dicts),
        "domain_evaluation_protocols": len(ev_dicts),
        "gap_resolution_tests": len(gap_dicts),
        "domain_status": len(ds_dicts),
        "public_program_gates": len(pg_dicts),
        "public_program_streams": len(ps_dicts),
    }
    (OUT_DIR / "export_manifest.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("EXPORTED SURVEY TABLES:", json.dumps(summary))


if __name__ == "__main__":
    main()
