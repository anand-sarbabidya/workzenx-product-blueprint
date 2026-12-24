#!/usr/bin/env python3
"""Validate the Stage 15 refinement package."""

from __future__ import annotations

import csv
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
STAGE15 = OUT.parent
ROLLOUT = STAGE15.parent / "stage-14a-full-rollout"

REQUIRED = [
    "RESEARCH_DRIVEN_SOLUTION_RECOMMENDATIONS.md",
    "ARCHITECTURE_BLOCKING_FEATURE_SOLUTION_REGISTER.csv",
    "PROPOSED_FEATURE_SPECIFICATION_ENHANCEMENTS/README.md",
    "RESEARCH_TO_SOLUTION_TRACEABILITY_MATRIX.csv",
    "RECOMMENDED_STAKEHOLDER_DECISION_REGISTER.md",
    "ARCHITECTURE_IMPACT_AND_REFINEMENT_REPORT.md",
    "UPDATED_STAKEHOLDER_ARCHITECTURE_APPROVAL.md",
    "REMAINING_IMPLEMENTATION_READINESS_BACKLOG.md",
]


def main() -> None:
    errors: list[str] = []
    for name in REQUIRED:
        if not (OUT / name).exists():
            errors.append(f"missing {name}")

    solutions = list(csv.DictReader((OUT / "ARCHITECTURE_BLOCKING_FEATURE_SOLUTION_REGISTER.csv").open()))
    if len(solutions) != 16:
        errors.append("blocking solution register does not contain 16 features")
    for row in solutions:
        if row.get("approval_status") != "proposed; not approved":
            errors.append(f"{row.get('feature_id')} is not marked proposed")
        for key in ("permission_code", "api_operation", "required_fields", "acceptance", "evidence"):
            if not row.get(key):
                errors.append(f"{row.get('feature_id')} missing {key}")
        enhancement = OUT / "PROPOSED_FEATURE_SPECIFICATION_ENHANCEMENTS" / "blocking" / f"{row['feature_id']}.md"
        if not enhancement.exists():
            errors.append(f"missing enhancement {row['feature_id']}")

    backlog = list(csv.DictReader((OUT / "PROPOSED_SPECIFICATION_BACKLOG.csv").open()))
    if sum(1 for row in backlog if row["proposed_permission"]) != 280:
        errors.append("permission proposal count is not 280")
    if sum(1 for row in backlog if row["proposed_api_operation"]) != 280:
        errors.append("API proposal count is not 280")
    if sum(1 for row in backlog if row["proposed_field_list"]) != 73:
        errors.append("field-list proposal count is not 73")
    if sum(1 for row in backlog if row["proposed_lifecycle"]) != 17:
        errors.append("lifecycle proposal count is not 17")

    types = list(csv.DictReader((OUT / "PROPOSED_FIELD_TYPE_REGISTER.csv").open()))
    if len(types) != 1056:
        errors.append("proposed field-type register does not contain 1056 current unnamed types")

    decisions = (OUT / "RECOMMENDED_STAKEHOLDER_DECISION_REGISTER.md").read_text()
    for mbd in [f"MBD-00{i}" for i in range(1, 10)] + ["MBD-010"]:
        if mbd not in decisions:
            errors.append(f"decision register missing {mbd}")
    if "Alternative A" not in decisions or "not approved" not in decisions.lower():
        errors.append("decision register does not keep recommendations unapproved")

    approval = (OUT / "UPDATED_STAKEHOLDER_ARCHITECTURE_APPROVAL.md").read_text().lower()
    if "not approved" not in approval:
        errors.append("updated approval document does not remain unapproved")

    disposition = list(csv.DictReader((ROLLOUT / "FEATURE_DISPOSITION_REGISTER.csv").open()))
    if sum(1 for row in disposition if "permission not named" in row["permission_disposition"]) != 280:
        errors.append("Stage 14A unnamed permission count changed")

    for name in (
        "01_ARCHITECTURE_PRINCIPLES_AND_CONSTRAINTS.md",
        "18_STAKEHOLDER_ARCHITECTURE_APPROVAL.md",
    ):
        if not (STAGE15 / name).exists():
            errors.append(f"original evaluation missing {name}")

    report = {"ok": not errors, "error_count": len(errors), "errors": errors}
    (OUT / "REFINEMENT_VALIDATION.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
