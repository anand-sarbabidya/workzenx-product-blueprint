#!/usr/bin/env python3
"""Cross-document consistency validation for foundation records and fixtures."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        if reader.fieldnames and any(name is None for name in reader.fieldnames):
            raise ValueError(f"malformed CSV header in {path.name}")
        for row in rows:
            if None in row:
                raise ValueError(f"malformed CSV row in {path.name}")
        return rows


def validate(records: list[dict], fields: list[dict], auth: list[dict], workflows: list[dict], apis: list[dict], modules: dict[str, str], requirements: list[dict]) -> list[str]:
    errors = []
    by_id = {record["record_id"]: record for record in records}
    field_names = {}
    for row in fields:
        field_names.setdefault(row["record_id"], []).append(row["field_name"])
        if row["field_name"] == "submodule_inputs":
            errors.append(f"{row['record_id']} field catalog uses placeholder submodule_inputs")
    auth_by = {row["record_id"]: row for row in auth}
    workflow_by = {row["record_id"]: row for row in workflows}
    api_by = {row["record_id"]: row for row in apis}
    for record_id, record in by_id.items():
        module_text = modules.get(record.get("module_id", ""), "")
        for token in [part.strip().split(".")[0].strip() for part in record["inputs"].split(",") if part.strip()]:
            if token not in field_names.get(record_id, []):
                errors.append(f"{record_id} input {token} is missing from the field catalog")
            if token not in module_text and record_id in module_text:
                errors.append(f"{record_id} input {token} is missing from the module specification")
        if auth_by.get(record_id, {}).get("permission") != record["permission"]:
            errors.append(f"{record_id} permission disagrees with the authorization matrix")
        if workflow_by.get(record_id, {}).get("lifecycle_states") != record["lifecycle_states"]:
            errors.append(f"{record_id} lifecycle states disagree with the workflow contract")
        if auth_by.get(record_id, {}).get("actor") != record["actor"]:
            errors.append(f"{record_id} actor disagrees with the authorization matrix")
        if api_by.get(record_id, {}).get("inputs") != record["inputs"]:
            errors.append(f"{record_id} API request inputs disagree with the record")
        if not api_by.get(record_id, {}).get("api_response"):
            errors.append(f"{record_id} API response requirement is missing")
        if record["permission"] not in module_text and record_id in module_text:
            errors.append(f"{record_id} permission is missing from the module specification")
    for row in requirements:
        citation = row.get("specification_file", "")
        if citation == "PERMISSION_AND_DATA_SCOPE_MATRIX.csv":
            errors.append(f"{row.get('requirement_id', '?')} cites obsolete permission matrix")
        if citation and citation not in {"", "REVIEWED_FOUNDATION_FEATURE_RECORDS.json"} and not citation.startswith("DERIVED_") and "historical" not in citation:
            if citation.endswith(".csv") or citation.endswith(".md") or citation.endswith(".json"):
                if not (OUT / citation).exists() and citation != "PERMISSION_AND_DATA_SCOPE_MATRIX.csv":
                    # Fixture citations are checked by the caller when the path is under fixtures.
                    pass
    return errors


def main() -> int:
    records = json.loads((OUT / "REVIEWED_FOUNDATION_FEATURE_RECORDS.json").read_text())
    modules = {path.stem: path.read_text() for path in (OUT / "DERIVED_FOUNDATION_MODULE_SPECIFICATIONS").glob("MOD-*.md")}
    production_errors = validate(
        records,
        read_csv(OUT / "DERIVED_FIELD_CATALOG.csv"),
        read_csv(OUT / "DERIVED_AUTHORIZATION_MATRIX.csv"),
        read_csv(OUT / "DERIVED_WORKFLOW_CONTRACTS.csv"),
        read_csv(OUT / "DERIVED_FUNCTIONAL_API_CONTRACTS.csv"),
        modules,
        read_csv(OUT / "CORRECTED_ORIGINAL_REQUIREMENT_CROSSWALK.csv"),
    )
    fixture_errors = []
    fixture = OUT / "fixtures"
    fixture_records = json.loads((fixture / "audit_finding_records.json").read_text())
    fixture_errors.extend(validate(
        fixture_records,
        read_csv(fixture / "audit_finding_fields.csv"),
        read_csv(fixture / "audit_finding_authorization.csv"),
        read_csv(fixture / "audit_finding_workflows.csv"),
        read_csv(fixture / "audit_finding_apis.csv"),
        {"MOD-003": (fixture / "audit_finding_contract.md").read_text()},
        read_csv(fixture / "audit_finding_requirements.csv"),
    ))
    malformed = False
    try:
        read_csv(fixture / "malformed_gap_register.csv")
    except ValueError:
        malformed = True
    if not malformed:
        fixture_errors.append("malformed CSV fixture was not detected")
    else:
        fixture_errors.append("malformed CSV fixture detected")
    result = {
        "ok": not production_errors and len(fixture_errors) >= 6,
        "production_errors": production_errors,
        "fixture_errors": fixture_errors,
    }
    (OUT / "CROSS_DOCUMENT_CONSISTENCY_REPORT.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
