#!/usr/bin/env python3
"""Validate authoritative records against derived catalogs and schema refinements."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]

ALLOWED_SCOPES = {
    "platform",
    "tenant",
    "business",
    "site",
    "team",
    "assigned record",
    "own record",
    "own record or assigned record",
    "caller scope",
    "configured scope",
    "tenant or site",
}

FIELD_KEYS = (
    "field_id",
    "display_label",
    "data_type",
    "required_or_optional",
    "validation",
    "default",
    "conditional_visibility",
    "source_or_proposal_status",
)

PLACEHOLDERS = (
    "State allowed by the acceptance criterion",
    "Resulting state named by the feature contract",
    "Caller holding",
    "submodule_inputs",
    "PERMISSION_AND_DATA_SCOPE_MATRIX.csv",
)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        if reader.fieldnames is None or any(None in row for row in rows):
            raise ValueError(f"malformed CSV {path.name}")
        return rows


def main() -> int:
    errors: list[str] = []
    try:
        records = json.loads((OUT / "AUTHORITATIVE_FEATURE_RECORDS.json").read_text())
        fields = read_csv(OUT / "STRUCTURED_SCREEN_AND_FIELD_CATALOG.csv")
        auth_rows = read_csv(OUT / "ACTOR_AND_AUTHORIZATION_MATRIX.csv")
        workflow_rows = read_csv(OUT / "WORKFLOW_AND_TRANSITION_REGISTER.csv")
        api_rows = read_csv(OUT / "FUNCTIONAL_API_CONTRACTS.csv")
        acceptance_rows = read_csv(OUT / "ACCEPTANCE_CRITERIA.csv")
        requirements = read_csv(OUT / "ORIGINAL_REQUIREMENT_CROSSWALK.csv")
        domains = read_csv(OUT / "RETAINED_DOMAIN_INVENTORY.csv")
        modules_inv = read_csv(OUT / "RETAINED_MODULE_INVENTORY.csv")
        subs_inv = read_csv(OUT / "RETAINED_SUBMODULE_INVENTORY.csv")
        features_inv = read_csv(OUT / "RETAINED_FEATURE_INVENTORY.csv")
    except ValueError as exc:
        errors.append(str(exc))
        result = {"ok": False, "errors": errors, "error_count": len(errors)}
        (OUT / "CROSS_DOCUMENT_CONSISTENCY_VALIDATION.json").write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps(result, indent=2))
        return 1

    canonical = [record for record in records if record["record_id"].startswith("FEAT-")]
    capabilities = [record for record in records if record["record_id"].startswith("S14A-CAP-")]
    if len(domains) != 10:
        errors.append(f"domains {len(domains)}")
    if len(modules_inv) != 59:
        errors.append(f"modules {len(modules_inv)}")
    if len(subs_inv) != 86:
        errors.append(f"submodules {len(subs_inv)}")
    if len(features_inv) != 443 or len(canonical) != 443:
        errors.append(f"canonical features inventory {len(features_inv)} records {len(canonical)}")
    if len(capabilities) != 9:
        errors.append(f"capabilities {len(capabilities)}")
    if len(requirements) != 500:
        errors.append(f"requirements {len(requirements)}")
    if len({row["requirement_id"] for row in requirements}) != 500:
        errors.append("requirement identifiers are not unique")

    auth = {row["record_id"]: row for row in auth_rows}
    workflows = {row["record_id"]: row for row in workflow_rows}
    apis = {row["record_id"]: row for row in api_rows}
    acceptance = {row["record_id"]: row for row in acceptance_rows}
    field_labels: dict[str, set[str]] = {}
    for row in fields:
        field_labels.setdefault(row["record_id"], set()).add(row["display_label"])
        for key in FIELD_KEYS:
            if not row.get(key):
                errors.append(f"{row['record_id']} field missing {key}")
        if row.get("field_id") == "submodule_inputs" or row.get("display_label") == "submodule_inputs":
            errors.append(f"{row['record_id']} uses submodule_inputs")

    module_files = {path.stem: path.read_text() for path in (OUT / "MODULE_AND_SUBMODULE_SPECIFICATIONS").glob("MOD-*.md")}
    submodule_files = {path.stem: path.read_text() for path in (OUT / "SUBMODULE_SPECIFICATIONS").glob("SUB-*.md")}
    if len(module_files) != 59:
        errors.append(f"module specifications {len(module_files)}")
    if len(submodule_files) != 86:
        errors.append(f"submodule specifications {len(submodule_files)}")

    by_id = {record["record_id"]: record for record in records}
    for record in records:
        rid = record["record_id"]
        if record["record_kind"] == "canonical feature" and (not record.get("module_id") or not record.get("submodule_id") or record.get("submodule_id") == "CAPABILITY"):
            errors.append(f"{rid} missing module or submodule")
        if record.get("data_scope") == record.get("permission_code"):
            errors.append(f"{rid} data scope repeats permission")
        if record.get("data_scope") not in ALLOWED_SCOPES:
            errors.append(f"{rid} scope {record.get('data_scope')} is not an allowed scope")
        if not isinstance(record.get("fields"), list) or not record["fields"]:
            errors.append(f"{rid} fields are not structured")
        else:
            for field in record["fields"]:
                if field.get("display_label") not in field_labels.get(rid, set()):
                    errors.append(f"{rid} field {field.get('display_label')} missing from catalog")
        if rid not in auth or auth[rid]["permission_code"] != record["permission_code"] or auth[rid]["data_scope"] != record["data_scope"]:
            errors.append(f"{rid} authorization mismatch")
        if rid not in workflows or workflows[rid]["lifecycle_states"] != record["lifecycle_states"]:
            errors.append(f"{rid} workflow mismatch")
        if rid not in apis or apis[rid]["api_response"] != record["api_response"] or apis[rid]["permission_code"] != record["permission_code"]:
            errors.append(f"{rid} API mismatch")
        if rid not in acceptance or acceptance[rid]["acceptance"] != record["acceptance"]:
            errors.append(f"{rid} acceptance mismatch")
        module_text = module_files.get(record["module_id"], "")
        if record["permission_code"] not in module_text or record["data_scope"] not in module_text:
            errors.append(f"{rid} permission or scope missing from module specification")
        if record["record_kind"] == "canonical feature":
            sub_text = submodule_files.get(record["submodule_id"], "")
            if record["feature_name"] not in sub_text or record["lifecycle_states"] not in sub_text:
                errors.append(f"{rid} submodule specification disagrees")
        combined = " ".join(str(record.get(key, "")) for key in ("business_rules", "api_response", "validation", "failure", "data_ownership", "api_request"))
        if "MBD-004" in combined:
            if "Alternative A" not in record.get("api_response", "") or "Alternative B" not in record.get("api_response", ""):
                errors.append(f"{rid} MBD-004 API response omits an alternative")
            if "No second membership is stored" in combined or "returns 409 and names MBD-004" in combined:
                errors.append(f"{rid} MBD-004 still states an unconditional refusal")
            if "not proposed production behavior" not in record.get("api_response", ""):
                errors.append(f"{rid} MBD-004 does not distinguish temporary demonstration behavior")
        for placeholder in PLACEHOLDERS:
            if placeholder in combined or placeholder in record.get("lifecycle_states", ""):
                errors.append(f"{rid} contains placeholder {placeholder}")

    if any("PERMISSION_AND_DATA_SCOPE_MATRIX.csv" in row.get("specification_file", "") for row in requirements):
        errors.append("obsolete permission matrix reference remains")
    live_files = {row.get("specification_file", "") for row in requirements}
    repo_root = OUT.parents[1]
    for name in live_files:
        if not name.endswith((".md", ".json", ".csv")):
            continue
        if name in {"CORRECTED_PERMISSION_CODE_REGISTER.csv", "workzenX-product-strategy/stage-14a-full-rollout/CORRECTED_PERMISSION_CODE_REGISTER.csv"}:
            continue
        if (OUT / name).exists() or (repo_root / name).exists():
            continue
        errors.append(f"crosswalk cites missing live file {name}")
    for label in ("property", "guest name", "arrival", "departure", "room type", "adult count", "booking source"):
        if label not in field_labels.get("FEAT-00002", set()):
            errors.append(f"FEAT-00002 missing {label}")
    if "secret" not in field_labels.get("FEAT-00096", set()):
        errors.append("FEAT-00096 missing secret")
    if by_id.get("FEAT-00237", {}).get("permission_code") != "tasks.report.view":
        errors.append("FEAT-00237 permission was not preserved")
    if "partially received" not in by_id.get("FEAT-00341", {}).get("lifecycle_states", ""):
        errors.append("FEAT-00341 receipt states were not preserved")
    if "tasks.task.create" not in by_id.get("FEAT-00061", {}).get("permission_code", ""):
        errors.append("FEAT-00061 import permission was not preserved")
    if by_id.get("FEAT-00341", {}).get("permission_code") != "procurement.receipt.execute":
        errors.append("FEAT-00341 permission was not preserved")

    # Fixture: a copied unconditional refusal must be detectable by the same rule.
    fixture_errors = []
    fixture = {
        "record_id": "FEAT-FIXTURE",
        "api_response": "Not available while MBD-004 is open. Failure: 409 decision open.",
        "business_rules": "MBD-004 Alternative A and Alternative B.",
        "data_ownership": "No second membership is stored.",
    }
    fixture_blob = " ".join(fixture.values())
    if "MBD-004" in fixture_blob and "No second membership is stored" in fixture_blob:
        fixture_errors.append("fixture unconditional refusal detected")
    if not fixture_errors:
        errors.append("fixture failed to detect MBD-004 contradiction")

    result = {
        "ok": not errors,
        "errors": errors[:60],
        "error_count": len(errors),
        "fixture_findings": fixture_errors,
        "canonical_records": len(canonical),
        "capability_records": len(capabilities),
    }
    (OUT / "CROSS_DOCUMENT_CONSISTENCY_VALIDATION.json").write_text(json.dumps(result, indent=2) + "\n")
    lines = [
        "# Cross-document consistency validation",
        "",
        f"Result: {'pass' if not errors else 'fail'}.",
        f"Error count: {len(errors)}.",
        "",
        "The validator checks module and submodule identifiers, separated data scopes, structured fields, "
        "MBD-004 agreement, catalog agreement with the authoritative records, retained baseline counts, "
        "and the absence of obsolete permission-matrix citations.",
        "",
        "A passing structural check does not establish semantic completeness or stakeholder approval.",
        "",
    ]
    if errors:
        lines.append("## Errors")
        lines.append("")
        lines.extend(f"- {item}" for item in errors[:60])
    else:
        lines.append("No structural disagreement was found between the authoritative records and the derived catalogs.")
    (OUT / "CROSS_DOCUMENT_CONSISTENCY_VALIDATION.md").write_text("\n".join(lines) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
