#!/usr/bin/env python3
"""Validate semantic correction registers with the same rules used for fixtures."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]

PLACEHOLDERS = (
    "State allowed by the acceptance criterion",
    "Resulting state named by the feature contract",
    "Caller holding",
    "See contract state rule",
    "Named in the contract permission section",
)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def validate_transitions(rows: list[dict[str, str]]) -> list[str]:
    errors = []
    for row in rows:
        blob = " ".join(row.values())
        for phrase in PLACEHOLDERS:
            if phrase in blob:
                errors.append(f"{row.get('transition_id', '?')} contains placeholder: {phrase}")
        if row.get("path") == "reopening" and "reopen" not in (row.get("current_state", "") + row.get("resulting_state", "") + row.get("acceptance", "")).lower():
            errors.append(f"{row.get('transition_id', '?')} reopening path is not supported by the reviewed state or acceptance")
        if row.get("path") == "reassignment" and "reassign" not in (row.get("trigger", "") + row.get("acceptance", "") + row.get("current_state", "")).lower() and "assignee" not in row.get("resulting_state", "").lower():
            errors.append(f"{row.get('transition_id', '?')} reassignment path is not supported")
        if not row.get("current_state") or not row.get("resulting_state") or not row.get("actor") or not row.get("permission_code"):
            errors.append(f"{row.get('transition_id', '?')} is missing state, actor, or permission")
    return errors


def validate_requirements(rows: list[dict[str, str]]) -> list[str]:
    errors = []
    for row in rows:
        if row.get("final_classification", "").startswith("Fully") and "ORIGINAL_" in row.get("specification_file", ""):
            errors.append(f"{row.get('requirement_id', '?')} is fully specified from a restatement register")
        if row.get("requirement_id") in {"ORG-0001", "ORG-0002"} and row.get("corrected_module"):
            errors.append(f"{row['requirement_id']} still has an operating module")
    return errors


def validate_contracts(folder: Path) -> list[str]:
    errors = []
    text = "\n".join(path.read_text() for path in folder.glob("MOD-*.md"))
    if "No original field table names this feature" in text:
        errors.append("generic input description remains")
    if "API functional contract: Proposed operation for FEAT-" in text:
        errors.append("generic API description remains")
    if "procurement.receipt.execute" not in text:
        errors.append("FEAT-00341 restored receipt permission is missing")
    if "Posted to partially received or received" not in text:
        errors.append("FEAT-00341 partial and full receipt states are missing")
    return errors


def main() -> int:
    errors = []
    errors.extend(validate_transitions(read_csv(OUT / "CORRECTED_OPERATION_TRANSITION_REGISTER.csv")))
    errors.extend(validate_requirements(read_csv(OUT / "ORIGINAL_REQUIREMENT_SEMANTIC_CLOSURE_REGISTER.csv")))
    errors.extend(validate_contracts(OUT / "MODULE_AND_SUBMODULE_SPECIFICATIONS"))
    regressions = read_csv(OUT / "PRIOR_SPECIFICATION_REGRESSION_REGISTER.csv")
    if len(regressions) != 163:
        errors.append("regression register does not cover 163 prior contracts")
    fixture_errors = []
    fixture_errors.extend(validate_transitions(read_csv(OUT / "fixtures" / "invalid_semantic_transitions.csv")))
    fixture_errors.extend(validate_requirements(read_csv(OUT / "fixtures" / "invalid_semantic_requirements.csv")))
    if len(fixture_errors) < 3:
        errors.append("invalid fixtures were not detected by the production rules")
    result = {
        "ok": not errors,
        "production_errors": errors,
        "fixture_errors": fixture_errors,
    }
    (OUT / "checkpoints" / "SEMANTIC_VALIDATION.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
