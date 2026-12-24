#!/usr/bin/env python3
"""Structural validation for Stage 14A. This is not a substitute for semantic review."""

from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "workzenX-product-strategy" / "stage-14a-audit-corrections"
STAGE14 = ROOT / "workzenX-product-strategy" / "stage-14-production-specifications"
CANONICAL = ROOT / "prototype" / "lib" / "sim" / "canonical.json"

GENERIC_MARKERS = (
    "Current allowed state",
    "Primary action for the module",
    "Next allowed state",
    "reaches the next allowed state for this action",
    "Missing developer contract: actor, inputs, refusal",
)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    errors: list[str] = []
    notes: list[str] = []
    catalog = json.loads(CANONICAL.read_text())
    features = {item["id"]: item for item in catalog["features"]}
    submodules = {item["id"]: item for item in catalog["submodules"]}
    register = read_csv(OUT / "02_CORRECTED_FEATURE_CONTRACT_REGISTER.csv")
    requirements = read_csv(OUT / "03_CORRECTED_REQUIREMENT_TRACEABILITY.csv")
    transitions = read_csv(OUT / "05_DETAILED_WORKFLOW_TRANSITION_REGISTER.csv")
    deferrals = read_csv(OUT / "06_REVISED_DEFERRAL_JUSTIFICATION_REGISTER.csv")

    if len(register) != 443:
        errors.append(f"Feature register has {len(register)} rows, expected 443.")
    if {row["feature_id"] for row in register} != set(features):
        errors.append("Feature register identifiers do not match the canonical catalog.")

    bodies = []
    for row in register:
        feature = features[row["feature_id"]]
        if feature["moduleId"] != row["module_id"] or feature["submoduleId"] != row["submodule_id"]:
            errors.append(f"{row['feature_id']} parent relationship does not match the catalog.")
        if submodules[row["submodule_id"]]["moduleId"] != row["module_id"]:
            errors.append(f"{row['feature_id']} submodule does not belong to the recorded module.")
        body = row["feature_specific_behavior"].replace(row["feature_id"], "").replace(row["feature_name"], "").strip()
        bodies.append(body)
        if not body:
            errors.append(f"{row['feature_id']} has no feature-specific behavior.")
        if row["stage14a_classification"] == "Functionally specified for review":
            errors.append(f"{row['feature_id']} uses the Stage 14 completion label.")
        if row["contract_file"]:
            contract_path = OUT / row["contract_file"]
            if not contract_path.exists():
                errors.append(f"{row['feature_id']} contract file is missing.")
            else:
                text = contract_path.read_text()
                if f"## {row['feature_id']} " not in text:
                    errors.append(f"{row['feature_id']} contract section is missing.")
                section = text.split(f"## {row['feature_id']} ", 1)[1].split("\n## ", 1)[0]
                for required in (
                    "1. Business objective:",
                    "7. Business rules:",
                    "15. Failure:",
                    "16. Recovery:",
                    "17. Acceptance:",
                ):
                    if required not in section:
                        errors.append(f"{row['feature_id']} contract is missing {required}")
                if "10. State change:" in section and "None." in section and "Read-only" not in section and "query" not in section.lower():
                    pass
        for marker in GENERIC_MARKERS:
            if marker in row["feature_specific_behavior"]:
                errors.append(f"{row['feature_id']} still contains generic marker: {marker}")

    shared = [body for body, count in Counter(bodies).items() if count > 1]
    if shared:
        errors.append(f"{len(shared)} feature behavior bodies remain shared after removing identifier and title.")

    if len(requirements) != 500:
        errors.append(f"Requirement traceability has {len(requirements)} rows, expected 500.")
    by_req = {row["requirement_id"]: row for row in requirements}
    for req_id in ("ORG-0001", "ORG-0002"):
        row = by_req[req_id]
        if row["stage14a_status"] != "Document structure":
            errors.append(f"{req_id} is not classified as document structure.")
        if "module" in row["corrected_behavior"].lower() and "activation" in row["corrected_behavior"].lower():
            errors.append(f"{req_id} corrected behavior still describes module activation.")
    for req_id in ("ORG-0156", "ORG-0197", "ORG-0202", "ORG-0340", "ORG-0341"):
        row = by_req[req_id]
        if "Stage 14 cited" not in row["correction_note"]:
            errors.append(f"{req_id} does not record the corrected citation.")
        if row["corrected_section"] in {"Create or execute task", "Create user and access", "Create or update employee", "Facility request, triage, and work order"} and req_id == "ORG-0156":
            errors.append("ORG-0156 still points at an unrelated screen.")
    copied = [row["requirement_id"] for row in requirements if row["stage14a_status"] == "Functionally specified for review"]
    if copied:
        errors.append(f"{len(copied)} requirements copied Stage 14 completion forward.")

    operating = [row for row in transitions if row["contract_id"] != "STAGE14-GENERIC"]
    if len(operating) < 163:
        errors.append("Transition register does not cover the written feature contracts.")
    for row in operating:
        if row["current_state"] == "Current allowed state" or row["resulting_state"] == "Next allowed state":
            errors.append(f"{row['transition_id']} still uses a generic state label.")
        if not row["failure_response"] or not row["recovery"]:
            errors.append(f"{row['transition_id']} is missing failure or recovery.")
        if not row["operation_class"]:
            errors.append(f"{row['transition_id']} is missing an operation class.")

    for row in deferrals:
        if not row["exact_missing_component"] or not row["precise_reason"]:
            errors.append(f"{row['record_id']} deferral lacks a precise justification.")
        if row["precise_reason"] in {"Research backlog. Implementation deferred.", "Specified with open limitation"}:
            errors.append(f"{row['record_id']} deferral reason is too generic.")

    # Stage 14 preservation: historical specification files must still exist.
    if not (STAGE14 / "19_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V3.md").exists():
        errors.append("Stage 14 master specification is missing.")
    notes.append("Stage 14 directory was read and not rewritten by this validator.")

    # Permission scope sanity on priority contracts.
    contract_text = "\n".join(path.read_text() for path in (OUT / "PRIORITY_OPERATIONAL_CONTRACTS").glob("*.md"))
    if "approval permission does not grant" not in contract_text.lower() and "Approval permission does not grant" not in contract_text:
        errors.append("Priority contracts do not preserve the approval-versus-execution rule.")
    if "attendance.clock.execute" not in contract_text:
        errors.append("Original attendance clock permission is missing from priority contracts.")

    report = {
        "errors": errors,
        "notes": notes,
        "feature_rows": len(register),
        "distinct_feature_behaviors": len(set(bodies)),
        "requirement_rows": len(requirements),
        "transition_rows": len(transitions),
        "deferral_rows": len(deferrals),
        "classifications": dict(Counter(row["stage14a_classification"] for row in register)),
    }
    (OUT / "checkpoints" / "VALIDATION.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
