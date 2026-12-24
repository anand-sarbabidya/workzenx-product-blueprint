#!/usr/bin/env python3
"""Check that the Stage 15 package is present and that open limitations remain open."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STAGE15 = Path(__file__).resolve().parents[1]
ROLLOUT = ROOT / "workzenX-product-strategy" / "stage-14a-full-rollout"

REQUIRED = [
    "01_ARCHITECTURE_PRINCIPLES_AND_CONSTRAINTS.md",
    "02_ARCHITECTURE_OPTIONS_COMPARISON.md",
    "03_RECOMMENDED_LOGICAL_ARCHITECTURE.md",
    "04_PLATFORM_AND_MODULE_BOUNDARY_DESIGN.md",
    "05_MULTI_TENANT_AND_MULTI_BUSINESS_DESIGN.md",
    "06_LOGICAL_DATA_MODEL_AND_ER.md",
    "07_IDENTITY_AND_AUTHORIZATION_ARCHITECTURE.md",
    "08_CONFIGURABLE_SOLUTION_ARCHITECTURE.md",
    "09_WORKFLOW_RUNTIME_ARCHITECTURE.md",
    "10_API_AND_INTEGRATION_ARCHITECTURE.md",
    "11_SECURITY_ISOLATION_AND_AUDIT_ARCHITECTURE.md",
    "12_NON_FUNCTIONAL_REQUIREMENTS.md",
    "13_CROSS_INDUSTRY_ARCHITECTURE_VALIDATION.md",
    "14_TECHNOLOGY_STACK_RECOMMENDATION.md",
    "15_ARCHITECTURE_DECISION_RECORDS.md",
    "16_REMAINING_SPECIFICATION_CLOSURE_REGISTER.md",
    "17_PRODUCTION_DEVELOPMENT_ROADMAP.md",
    "18_STAKEHOLDER_ARCHITECTURE_APPROVAL.md",
    "MASTER_INDEX.md",
    "README.md",
]


def main() -> None:
    errors: list[str] = []
    for name in REQUIRED:
        path = STAGE15 / name
        if not path.exists():
            errors.append(f"missing {name}")
            continue
        text = path.read_text()
        if "approved" in text.lower() and "not approved" not in text.lower() and name.startswith("1"):
            # Approval document and ADRs must say they are not approved.
            if name in {
                "15_ARCHITECTURE_DECISION_RECORDS.md",
                "18_STAKEHOLDER_ARCHITECTURE_APPROVAL.md",
            }:
                errors.append(f"{name} does not keep approval open")

    for name in (
        "15_ARCHITECTURE_DECISION_RECORDS.md",
        "18_STAKEHOLDER_ARCHITECTURE_APPROVAL.md",
        "01_ARCHITECTURE_PRINCIPLES_AND_CONSTRAINTS.md",
    ):
        text = (STAGE15 / name).read_text().lower()
        if "not approved" not in text and "awaiting" not in text:
            errors.append(f"{name} must state that the architecture is not approved")

    closure = (STAGE15 / "16_REMAINING_SPECIFICATION_CLOSURE_REGISTER.md").read_text()
    for token in ("280", "73", "17", "1081"):
        if token not in closure:
            errors.append(f"closure register missing limitation count {token}")

    multi = (STAGE15 / "05_MULTI_TENANT_AND_MULTI_BUSINESS_DESIGN.md").read_text()
    for mbd in [f"MBD-00{i}" for i in range(1, 10)] + ["MBD-010"]:
        if mbd not in multi:
            errors.append(f"multi-business design missing {mbd}")
    if "Alternative A" not in multi or "Alternative B" not in multi:
        errors.append("MBD-004 alternatives are not both preserved")

    validation = json.loads((ROLLOUT / "REQUIREMENT_CITATION_VALIDATION.json").read_text())
    if not validation.get("ok") or validation.get("master_specification_citations") != 0:
        errors.append("requirement citation validation is not clean")

    rows = list(csv.DictReader((ROLLOUT / "FEATURE_DISPOSITION_REGISTER.csv").open()))
    if len(rows) != 443:
        errors.append("feature disposition register does not contain 443 features")
    if sum(1 for row in rows if "permission not named" in row["permission_disposition"]) != 280:
        errors.append("unnamed permission count changed")
    if sum(1 for row in rows if "functional API operation not named" in row["api_disposition"]) != 280:
        errors.append("unnamed API count changed")
    if sum(1 for row in rows if "field list not named" in row["field_disposition"]) != 73:
        errors.append("unnamed field-list count changed")
    if sum(1 for row in rows if "lifecycle state name not recorded" in row["lifecycle_disposition"]) != 17:
        errors.append("missing lifecycle count changed")
    if sum(1 for row in rows if row["architecture_blocking"] == "yes") != 16:
        errors.append("architecture-blocking feature count changed")

    journeys = (STAGE15 / "13_CROSS_INDUSTRY_ARCHITECTURE_VALIDATION.md").read_text()
    for heading in (
        "SaaS onboarding",
        "Hotel reservation",
        "Restaurant order",
        "Employee registration",
        "Project and task",
        "Procurement and inventory",
        "Facility and maintenance",
        "Remaining canonical",
    ):
        if heading not in journeys:
            errors.append(f"cross-industry validation missing {heading}")

    report = {
        "ok": not errors,
        "required_files": len(REQUIRED),
        "error_count": len(errors),
        "errors": errors,
    }
    (STAGE15 / "STAGE_15_VALIDATION.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
