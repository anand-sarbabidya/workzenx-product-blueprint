#!/usr/bin/env python3
"""Validate Stage 14 coverage, references, and canonical counts."""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1]
CANON = json.loads((ROOT / "prototype/lib/sim/canonical.json").read_text())


def main():
    errors = []
    if len(CANON["modules"]) != 59 or len(CANON["submodules"]) != 86 or len(CANON["features"]) != 443:
        errors.append("Canonical counts changed.")
    reqs = list(csv.DictReader((OUT / "02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv").open()))
    if len(reqs) != 500:
        errors.append(f"Requirement rows {len(reqs)}")
    functional = [row for row in reqs if row["functional"] == "Yes"]
    if len(functional) != 498:
        errors.append(f"Functional rows {len(functional)}")
    disp = list(csv.DictReader((OUT / "18_PRODUCTION_REQUIREMENT_TRACEABILITY.csv").open()))
    counts = Counter(row["record_type"] for row in disp)
    if counts["module"] != 59 or counts["submodule"] != 86 or counts["feature"] != 443:
        errors.append(f"Disposition counts {counts}")
    feats = list(csv.DictReader((OUT / "03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv").open()))
    if len(feats) != 443:
        errors.append("Feature behavior count")
    if len({row["feature_id"] for row in feats}) != 443:
        errors.append("Duplicate feature ids")
    for row in reqs:
        path = OUT / row["specification_file"]
        if not path.exists():
            errors.append(f"Missing file {row['specification_file']}")
            continue
        if row["specification_section"] not in path.read_text():
            errors.append(f"Missing section {row['requirement_id']} {row['specification_section']}")
        if row["functional"] == "Yes" and row["stage14_status"] == "Document observation":
            errors.append(f"Functional row marked observation {row['requirement_id']}")
        if row["stage14_status"] == "Functionally specified for review" and not row["operating_rule"].strip():
            errors.append(f"Empty rule {row['requirement_id']}")
    for required in [
        "01_STAGE14_EXECUTION_PLAN.md",
        "10_PERMISSION_AND_DATA_SCOPE_MATRIX.csv",
        "11_NON_FUNCTIONAL_REQUIREMENTS.md",
        "15_TECHNICAL_DEPENDENCY_REGISTER.csv",
        "16_STAKEHOLDER_DECISION_REGISTER.md",
        "17_CONTROLLED_REQUIREMENT_CHANGES.md",
        "19_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V3.md",
        "20_PRODUCTION_SPECIFICATION_COMPLETION_REPORT.md",
        "21_ARCHITECTURE_READINESS_ASSESSMENT.md",
    ]:
        if not (OUT / required).exists():
            errors.append(f"Missing deliverable {required}")
    deps = list(csv.DictReader((OUT / "15_TECHNICAL_DEPENDENCY_REGISTER.csv").open()))
    if len(deps) != 95:
        errors.append(f"Dependency rows {len(deps)}")
    workflows = list((OUT / "07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS").glob("MOD-*.md"))
    if len(workflows) != 59:
        errors.append(f"Workflow files {len(workflows)}")
    report = [
        "# Stage 14 validation results",
        "",
        f"Canonical modules: {len(CANON['modules'])}",
        f"Canonical submodules: {len(CANON['submodules'])}",
        f"Canonical features: {len(CANON['features'])}",
        f"Requirement rows: {len(reqs)}",
        f"Functional requirements: {len(functional)}",
        f"Disposition rows: {len(disp)}",
        f"Requirement status counts: {dict(Counter(row['stage14_status'] for row in reqs))}",
        f"Canonical status counts: {dict(Counter(row['specification_status'] for row in disp))}",
        f"Errors: {len(errors)}",
        "",
    ]
    report += [f"- {error}" for error in errors] or ["- No validation errors."]
    (OUT / "checkpoints/VALIDATION.md").write_text("\n".join(report) + "\n")
    print("\n".join(report))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
