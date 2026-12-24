#!/usr/bin/env python3
"""Extract reviewed foundation contracts into structured records and render derived files."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "workzenX-product-strategy" / "stage-14a-audit-corrections" / "PRIORITY_OPERATIONAL_CONTRACTS" / "01_SHARED_FOUNDATION.md"
CAPABILITY = ROOT / "workzenX-product-strategy" / "stage-14a-authoritative-specification" / "API_AND_INTEGRATION_CONTRACTS" / "CAPABILITY_AND_MULTI_BUSINESS_CONTRACTS.md"
ORIGINAL = ROOT / "workzenX-product-strategy" / "advanced-research" / "02_ORIGINAL_REQUIREMENT_REGISTER.csv"
CANONICAL = ROOT / "prototype" / "lib" / "sim" / "canonical.json"

FOUNDATION = [
    "FEAT-00012", "FEAT-00013", "FEAT-00062", "FEAT-00096", "FEAT-00100", "FEAT-00103",
    "FEAT-00115", "FEAT-00119", "FEAT-00152", "FEAT-00184", "FEAT-00186", "FEAT-00216",
    "FEAT-00217", "FEAT-00218", "FEAT-00219", "FEAT-00220", "FEAT-00221", "FEAT-00222",
    "FEAT-00223", "FEAT-00229", "FEAT-00230", "FEAT-00231", "FEAT-00232", "FEAT-00235",
]

LABELS = {
    "1. Business objective": "business_objective",
    "2. Actor": "actor",
    "3. Permission and scope": "permission",
    "4. Entry point": "navigation",
    "5. Inputs": "inputs",
    "6. Preconditions": "preconditions",
    "7. Business rules": "business_rules",
    "8. Validation": "validation",
    "9. Success": "outputs",
    "10. State change": "lifecycle_states",
    "11. Records": "records",
    "12. Cross-module effects": "cross_module_effects",
    "13. Notification and audit": "audit",
    "14. API": "api_request",
    "15. Failure": "failure",
    "16. Recovery": "recovery",
    "17. Acceptance": "acceptance",
    "18. Sources": "evidence",
    "19. Unresolved": "limitations",
    "20. Dependencies": "dependencies",
}


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def parse_contracts() -> dict[str, dict[str, str]]:
    found = {}
    for part in re.split(r"^## ", SOURCE.read_text(), flags=re.M)[1:]:
        match = re.match(r"(FEAT-\d+)\s+(.*)", part)
        if not match:
            continue
        record = {"record_id": match.group(1), "feature_name": match.group(2).strip()}
        operation = re.search(r"Operation class: (.+)", part)
        module = re.search(r"Module: (MOD-\d+)", part)
        record["operation_class"] = operation.group(1).strip() if operation else ""
        record["module_id"] = module.group(1) if module else ""
        for line in part.splitlines():
            for prefix, key in LABELS.items():
                if line.startswith(prefix + ":"):
                    record[key] = line.split(":", 1)[1].strip()
        found[record["record_id"]] = record
    return found


def review(record: dict[str, str]) -> dict[str, str]:
    record["record_kind"] = "canonical feature"
    record["data_scope"] = record.get("permission", "")
    record["api_response"] = record.get("outputs", "") + " Failure: " + record.get("failure", "")
    record["proposed_decisions"] = "Any permission that is not an original stakeholder code is a controlled recommendation and is not approved."
    record["approval_status"] = "unapproved"
    if record["record_id"] in {"FEAT-00230", "FEAT-00235", "FEAT-00152"}:
        record["business_rules"] = (
            record.get("business_rules", "")
            + " Later improvement retained: MBD-004 remains open. Alternative A stores membership in each business and assigns roles separately. Alternative B refuses a second membership until the stakeholder decides. Neither alternative is approved. A temporary refusal is not a permanent product rule."
        )
        record["limitations"] = (record.get("limitations", "") + " MBD-004 alternatives remain unapproved.").strip()
        if record["record_id"] == "FEAT-00230":
            record["lifecycle_states"] = "Decision-dependent. Alternative A can store a second membership. Alternative B stores none until decided. Neither alternative is approved."
            record["outputs"] = "The result depends on the unapproved MBD-004 alternative. The first membership remains."
            record["acceptance"] = "The first membership remains. A second membership is not treated as finally refused or finally allowed."
    if record["record_id"] == "FEAT-00096":
        record["inputs"] = "sign-in identifier, secret. The secret is never returned."
    return record


def capability_records() -> list[dict[str, str]]:
    text = CAPABILITY.read_text()
    specs = [
        ("S14A-CAP-001", "Publish the platform catalog", "Platform administrator", "Platform authority, SYSTEM", "catalog module identifier, publication state", "Published catalog item", "A tenant cannot activate an unpublished module."),
        ("S14A-CAP-002", "Apply a workspace template", "Company administrator", "core.tenant.configure", "template identifier, business", "Template preselection stored without activation", "A draft template cannot be applied. Empty configuration is allowed. MBD-007 and PX-DEC-006 remain open."),
        ("S14A-CAP-003", "Select a management solution", "Company administrator", "core.tenant.configure", "business, selected module identifiers", "Selection recorded for the business", "Activation is refused when a mandatory dependency is inactive. One customer is not required to buy the full suite."),
        ("S14A-CAP-004", "Activate or deactivate a submodule", "Company administrator", "core.tenant.configure", "business, submodule identifier, action", "Submodule active or inactive", "A submodule cannot be activated unless its parent module is active. Deactivation stops new transactions. Existing authorized records remain readable."),
    ]
    records = []
    for record_id, name, actor, permission, inputs, outputs, rules in specs:
        if name.split()[0] not in text and record_id not in text:
            raise SystemExit(f"capability source missing {record_id}")
        records.append({
            "record_id": record_id,
            "record_kind": "capability contract",
            "module_id": "MOD-057",
            "submodule_id": "",
            "feature_name": name,
            "business_objective": name,
            "actor": actor,
            "permission": permission,
            "data_scope": permission,
            "navigation": name,
            "inputs": inputs,
            "outputs": outputs,
            "business_rules": rules,
            "validation": rules,
            "lifecycle_states": outputs,
            "operation_class": "configuration command",
            "api_request": f"Proposed operation for {record_id}. Request inputs: {inputs}.",
            "api_response": outputs,
            "failure": "A refused configuration change leaves the previous configuration.",
            "recovery": "Correct the refused input and retry.",
            "audit": "Configuration change audited.",
            "acceptance": rules,
            "evidence": "API_AND_INTEGRATION_CONTRACTS/CAPABILITY_AND_MULTI_BUSINESS_CONTRACTS.md",
            "proposed_decisions": "Capability contract. Not a new canonical feature.",
            "limitations": rules,
            "approval_status": "unapproved",
            "preconditions": "Authorized administrator.",
            "records": "Configuration record.",
            "cross_module_effects": rules,
            "dependencies": "FEAT-00219, FEAT-00220",
        })
    return records


def split_inputs(text: str) -> list[str]:
    parts = []
    for item in text.split(","):
        name = item.strip()
        if not name:
            continue
        parts.append(name.split(".")[0].strip())
    return parts


def render(records: list[dict[str, str]], canonical: dict) -> None:
    features = {item["id"]: item for item in canonical["features"]}
    auth, fields, workflows, apis, acceptance = [], [], [], [], []
    modules: dict[str, list[str]] = {}
    for record in records:
        feature = features.get(record["record_id"])
        record["submodule_id"] = feature["submoduleId"] if feature else record.get("submodule_id", "")
        auth.append({
            "record_id": record["record_id"],
            "actor": record["actor"],
            "permission": record["permission"],
            "data_scope": record["data_scope"],
            "approval_status": record["approval_status"],
        })
        for field_name in split_inputs(record["inputs"]):
            fields.append({
                "record_id": record["record_id"],
                "field_name": field_name,
                "source_input_text": record["inputs"],
                "required_rule": "Required when the reviewed input list names the field as required by the operation.",
            })
        workflows.append({
            "record_id": record["record_id"],
            "operation_class": record["operation_class"],
            "lifecycle_states": record["lifecycle_states"],
            "actor": record["actor"],
            "permission": record["permission"],
            "acceptance": record["acceptance"],
        })
        apis.append({
            "record_id": record["record_id"],
            "api_request": record["api_request"],
            "inputs": record["inputs"],
            "permission": record["permission"],
            "api_response": record["api_response"],
            "failure": record["failure"],
            "recovery": record["recovery"],
        })
        acceptance.append({
            "record_id": record["record_id"],
            "acceptance": record["acceptance"],
            "approval_status": record["approval_status"],
        })
        block = [
            f"## {record['record_id']} {record['feature_name']}",
            "",
            f"- Record kind: {record['record_kind']}",
            f"- Module: {record['module_id']}",
            f"- Approval status: {record['approval_status']}",
            "",
            f"1. Actor: {record['actor']}",
            f"2. Permission and scope: {record['permission']}",
            f"3. Navigation: {record['navigation']}",
            f"4. Inputs: {record['inputs']}",
            f"5. Business rules: {record['business_rules']}",
            f"6. Validation: {record['validation']}",
            f"7. Lifecycle states: {record['lifecycle_states']}",
            f"8. API request: {record['api_request']}",
            f"9. API response: {record['api_response']}",
            f"10. Failure and recovery: {record['failure']} Recovery: {record['recovery']}",
            f"11. Audit: {record['audit']}",
            f"12. Acceptance: {record['acceptance']}",
            f"13. Evidence: {record['evidence']}",
            f"14. Limitations: {record['limitations']}",
            "",
        ]
        modules.setdefault(record["module_id"], []).extend(block)
    module_dir = OUT / "DERIVED_FOUNDATION_MODULE_SPECIFICATIONS"
    module_dir.mkdir(exist_ok=True)
    for module_id, lines in modules.items():
        (module_dir / f"{module_id}.md").write_text(
            f"# {module_id} foundation specification\n\nDerived from REVIEWED_FOUNDATION_FEATURE_RECORDS.json. Not approved.\n\n" + "\n".join(lines)
        )
    write_csv(OUT / "DERIVED_AUTHORIZATION_MATRIX.csv", auth)
    write_csv(OUT / "DERIVED_FIELD_CATALOG.csv", fields)
    write_csv(OUT / "DERIVED_WORKFLOW_CONTRACTS.csv", workflows)
    write_csv(OUT / "DERIVED_FUNCTIONAL_API_CONTRACTS.csv", apis)
    write_csv(OUT / "DERIVED_ACCEPTANCE_CRITERIA.csv", acceptance)


def traceability(records: list[dict[str, str]]) -> None:
    ids = {record["record_id"] for record in records}
    rows = []
    with ORIGINAL.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("canonical_feature") in ids:
                rows.append({
                    "requirement_id": row["requirement_id"],
                    "original_requirement": row["original_requirement"],
                    "record_id": row["canonical_feature"],
                    "trace": "REVIEWED_FOUNDATION_FEATURE_RECORDS.json",
                })
    if not rows:
        rows = [{"requirement_id": "NONE", "original_requirement": "No original row names a foundation feature identifier.", "record_id": "", "trace": ""}]
    write_csv(OUT / "DERIVED_REQUIREMENT_TRACEABILITY.csv", rows)


def main() -> None:
    canonical = json.loads(CANONICAL.read_text())
    parsed = parse_contracts()
    records = [review(parsed[feature_id]) for feature_id in FOUNDATION]
    records.extend(capability_records())
    (OUT / "REVIEWED_FOUNDATION_FEATURE_RECORDS.json").write_text(json.dumps(records, indent=2) + "\n")
    render(records, canonical)
    traceability(records)
    print(f"records {len(records)} canonical {sum(1 for item in records if item['record_kind']=='canonical feature')}")


if __name__ == "__main__":
    main()
