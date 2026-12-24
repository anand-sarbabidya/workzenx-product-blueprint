#!/usr/bin/env python3
"""Validate the authoritative Stage 14A specification."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    errors = []
    index = (OUT / "MASTER_INDEX.md").read_text()
    if "historical/FINAL_WORKFLOW" in index or "PERMISSION_AND_DATA_SCOPE_MATRIX.csv" in index:
        errors.append("master index still points at a superseded register")
    if (OUT / "FINAL_WORKFLOW_STATE_TRANSITION_REGISTER.csv").exists():
        errors.append("superseded workflow register remains at the package root")
    closure = read_csv(OUT / "FEATURE_LEVEL_SPECIFICATION_CLOSURE_REGISTER.csv")
    required = {
        "feature_id", "module_id", "submodule_id", "dimension", "exact_missing_component",
        "evidence_examined", "original_requirement", "required_work", "proposed_alternatives",
        "dependency", "resolution_status", "specification_reference",
    }
    if not closure or set(closure[0]) != required:
        errors.append("closure register columns are incomplete")
    if len(closure) != 1772:
        errors.append(f"closure register has {len(closure)} rows, expected 1772")
    if len({(row["feature_id"], row["dimension"]) for row in closure}) != 1772:
        errors.append("closure register does not contain one row per feature and dimension")
    contracts = "\n".join(path.read_text() for path in (OUT / "MODULE_AND_SUBMODULE_SPECIFICATIONS").glob("MOD-*.md"))
    for phrase in (
        "State allowed by the acceptance criterion",
        "Resulting state named by the feature contract",
        "Caller holding",
        "Reviewed sources do not define a field table",
        "No reviewed API operation identifier exists",
    ):
        if phrase in contracts:
            errors.append(f"authoritative contracts still contain: {phrase}")
    checkin = contracts.split("## FEAT-00110 ", 1)[1].split("\n## ", 1)[0]
    if "Guest, only when the property has enabled self check-in" not in checkin:
        errors.append("FEAT-00110 actor is not the guest")
    if "reopen with reason" in checkin.lower() or "path: reopening" in checkin.lower():
        errors.append("FEAT-00110 contains an unsupported reopen transition")
    receipt = contracts.split("## FEAT-00341 ", 1)[1].split("\n## ", 1)[0]
    if "procurement.receipt.execute" not in receipt or "partially received or received" not in receipt:
        errors.append("FEAT-00341 restored receipt detail is missing")
    decisions = (OUT / "CONSOLIDATED_REMAINING_DECISION_REGISTER.md").read_text()
    if "Alternative A" not in decisions or "Alternative B" not in decisions:
        errors.append("MBD-004 alternatives are not preserved")
    workflows = read_csv(OUT / "OPERATION_AND_WORKFLOW_CONTRACTS.csv")
    if len(workflows) != 443:
        errors.append("workflow contracts do not cover 443 features")
    apis = read_csv(OUT / "FUNCTIONAL_API_CONTRACTS.csv")
    if len(apis) != 443:
        errors.append("API contracts do not cover 443 features")
    auth = read_csv(OUT / "ACTOR_AND_AUTHORIZATION_MATRIX.csv")
    if len(auth) != 443 or any(not row["permission"] or not row["actor"] for row in auth):
        errors.append("authorization matrix is incomplete")
    result = {"ok": not errors, "errors": errors, "closure_rows": len(closure)}
    (OUT / "checkpoints" / "AUTHORITATIVE_VALIDATION.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
