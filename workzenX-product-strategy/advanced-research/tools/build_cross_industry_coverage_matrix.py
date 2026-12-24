#!/usr/bin/env python3
"""Build the cross-industry technical coverage matrix from existing research.

The historical canonical baseline is read and not modified.
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT.parents[1] / "workzenX-research" / "data"
SPECS = ROOT.parents[1] / "workzenX-research" / "04_module_specifications"
OUTPUT = ROOT / "CROSS_INDUSTRY_TECHNICAL_COVERAGE_MATRIX.csv"

SYSTEM = {
    "MOD-001": "Hospitality Management",
    "MOD-002": "Hospitality Management",
    "MOD-003": "Hospitality Management",
    "MOD-004": "Hospitality Management",
    "MOD-005": "Hospitality Management",
    "MOD-006": "Hospitality Management",
    "MOD-026": "Hospitality Management",
    "MOD-017": "Restaurant Management",
    "MOD-019": "Restaurant Management",
    "MOD-024": "Project Management",
    "MOD-023": "Task Management",
    "MOD-029": "Human Resource Management",
    "MOD-030": "Human Resource Management",
    "MOD-035": "Human Resource Management",
    "MOD-031": "Attendance Management",
    "MOD-033": "Workforce Scheduling",
    "MOD-032": "Leave Management",
    "MOD-034": "Payroll Management",
    "MOD-042": "Inventory Management",
    "MOD-041": "Procurement Management",
    "MOD-018": "Point of Sale",
    "MOD-028": "Asset Management",
    "MOD-027": "Facility and Maintenance Management",
    "MOD-036": "Accounting and Financial Management",
    "MOD-037": "Accounting and Financial Management",
    "MOD-038": "Accounting and Financial Management",
    "MOD-039": "Accounting and Financial Management",
    "MOD-040": "Accounting and Financial Management",
    "MOD-013": "Customer Relationship Management",
    "MOD-014": "Customer Relationship Management",
    "MOD-015": "Customer Relationship Management",
    "MOD-016": "Customer Relationship Management",
    "MOD-025": "Configurable Workflow Management",
    "MOD-007": "Distribution and revenue",
    "MOD-008": "Distribution and revenue",
    "MOD-009": "Distribution and revenue",
    "MOD-010": "Distribution and revenue",
    "MOD-011": "Distribution and revenue",
    "MOD-012": "Distribution and revenue",
    "MOD-020": "Spa, golf, and events",
    "MOD-021": "Spa, golf, and events",
    "MOD-022": "Spa, golf, and events",
    "MOD-043": "Specialist operations",
    "MOD-044": "Specialist operations",
    "MOD-045": "Specialist operations",
    "MOD-046": "Specialist operations",
    "MOD-047": "Specialist operations",
}

for number in range(48, 60):
    SYSTEM[f"MOD-{number:03d}"] = "Shared platform"

DIMENSIONS = [
    "Business objectives",
    "Actors and responsibilities",
    "Module and submodule hierarchy",
    "Industry-specific business rules",
    "Operational workflows",
    "Data entities and ownership",
    "Screen and field requirements",
    "Permission and data scopes",
    "API and integration requirements",
    "Cross-module handoffs",
    "Standalone operation",
    "Configuration flexibility",
    "Failure and recovery behavior",
    "Reporting requirements",
    "Technical dependencies",
    "Acceptance criteria",
]

PRIORITY_FIELDS = {"MOD-006", "MOD-023", "MOD-027", "MOD-029", "MOD-031", "MOD-048", "MOD-049", "MOD-050", "MOD-053", "MOD-054", "MOD-057"}
PRIORITY_API = {"MOD-006", "MOD-023", "MOD-027", "MOD-029", "MOD-031", "MOD-048", "MOD-050", "MOD-053", "MOD-054"}
DEFERRED = {"MOD-028"}
EVIDENCE_LIMITED = {
    "MOD-002", "MOD-011", "MOD-012", "MOD-014", "MOD-015", "MOD-016", "MOD-017",
    "MOD-020", "MOD-021", "MOD-030", "MOD-035", "MOD-040", "MOD-043", "MOD-044",
    "MOD-045", "MOD-046", "MOD-047",
}
JOURNEY = {
    "MOD-001", "MOD-002", "MOD-003", "MOD-004", "MOD-005", "MOD-006",
    "MOD-017", "MOD-018", "MOD-023", "MOD-024", "MOD-027", "MOD-029",
    "MOD-031", "MOD-032", "MOD-033", "MOD-034", "MOD-041", "MOD-042",
    "MOD-048", "MOD-049", "MOD-050", "MOD-057",
}


def status_for(module: dict, dimension: str) -> tuple[str, str, str]:
    mid = module["module_id"]
    spec = next(SPECS.glob(f"{mid}-*.md"), None)
    evidence = spec.name if spec else "canonical module register"
    gap = ""

    if dimension == "Module and submodule hierarchy":
        return "Fully specified", "workzenX-research/data/submodules.csv", "Catalog hierarchy is specified. Activation level remains MBD-009."

    if mid in DEFERRED and dimension in {
        "Industry-specific business rules",
        "Acceptance criteria",
        "Operational workflows",
        "Data entities and ownership",
    }:
        return "Deferred", evidence, "Asset-management research remains deferred. The original scan and meter requirements are preserved in the facility contracts and are not treated as completed asset-management research."

    if mid in DEFERRED and dimension in {
        "Screen and field requirements",
        "API and integration requirements",
    }:
        return "Partially specified", "advanced-research/08_API_FUNCTIONAL_CONTRACTS/08_FACILITY_AND_ASSETS.md", "Scan and meter fields are specified. The asset register lifecycle remains deferred."

    if dimension == "Business objectives":
        return "Partially specified", evidence, "Draft module purpose exists. It is not implementation approval."

    if dimension == "Actors and responsibilities":
        return "Partially specified", "workzenX-research/08_roles_and_permissions/ROLE_AND_PERMISSION_REQUIREMENTS.md", "Role drafts exist. A complete actor-to-permission matrix is not tabulated for every module."

    if dimension == "Industry-specific business rules":
        if mid in EVIDENCE_LIMITED or mid in DEFERRED:
            return "Further technical investigation", evidence, "Draft rules exist, and material operating rules remain evidence-dependent."
        return "Partially specified", evidence, "Draft business rules exist. They are not stakeholder-approved."

    if dimension == "Operational workflows":
        if mid in JOURNEY:
            return "Partially specified", "workzenX-research/data/workflows.csv", "Canonical workflows exist. Representative journey detail is uneven outside the priority technical journeys."
        return "Partially specified", "workzenX-research/data/workflows.csv", "Draft workflows exist. Developer-level state contracts are not complete."

    if dimension == "Data entities and ownership":
        if mid.startswith("MOD-0") and int(mid[-3:]) >= 48:
            return "Partially specified", "advanced-research/05_LOGICAL_DATA_REQUIREMENTS.md", "Platform entities are drafted. Physical design is not chosen."
        if mid in PRIORITY_FIELDS:
            return "Partially specified", "advanced-research/05_LOGICAL_DATA_REQUIREMENTS.md", "Ownership rules exist. Industry record fields are not all contracted."
        return "Further technical investigation", "workzenX-research/09_data_and_integrations/README.md", "Historical data research was not started. Module drafts name records without a technical entity contract."

    if dimension == "Screen and field requirements":
        if mid in PRIORITY_FIELDS:
            return "Partially specified", "advanced-research/14_SCREEN_AND_FIELD_SPECIFICATIONS", "Priority activity fields are specified. Other screens in the module are not."
        return "Further technical investigation", evidence, "No developer-level field contract exists for this module."

    if dimension == "Permission and data scopes":
        if mid in PRIORITY_FIELDS:
            return "Partially specified", "advanced-research/10_SECURITY_AND_ACCESS_CONTROL_SPECIFICATION.md", "Permission codes and scopes exist for the original activities. COMPANY scope remains AR-DEC-003."
        return "Partially specified", "workzenX-research/data/permissions.csv", "Draft permissions exist. Module-specific scope rules are incomplete."

    if dimension == "API and integration requirements":
        if mid in PRIORITY_API:
            return "Partially specified", "advanced-research/08_API_FUNCTIONAL_CONTRACTS", "Proposed functional contracts exist. They are not approved production APIs."
        return "Further technical investigation", "advanced-research/07_INTEGRATION_REQUIREMENTS.md", "No module-specific proposed API contract exists."

    if dimension == "Cross-module handoffs":
        return "Partially specified", "workzenX-research/data/module_dependencies.csv", "Dependency fallbacks are recorded. Payload contracts are incomplete."

    if dimension == "Standalone operation":
        viability = module["standalone_viability_status"]
        if viability == "viable_standalone_candidate":
            return "Partially specified", "stage-7 standalone assessment", "Standalone path is identified. Minimum records are not all confirmed."
        if viability == "dependent_component":
            return "Partially specified", "modules.csv", "The module depends on another business module and is not a standalone solution."
        if viability == "industry_solution_bundle":
            return "Partially specified", "modules.csv", "The module coordinates activated lodging modules. It is not a standalone replacement."
        if viability == "shared_platform_service":
            return "Partially specified", "modules.csv", "Shared service. It is not a customer management system by itself."
        return "Further technical investigation", "modules.csv", "Standalone viability still requires additional evidence."

    if dimension == "Configuration flexibility":
        if mid in {"MOD-025", "MOD-048", "MOD-049", "MOD-050", "MOD-057"}:
            return "Partially specified", "advanced-research/15_CONFIGURABLE_SOLUTION_BUILDER_SPECIFICATION.md", "Configuration path is drafted. MBD decisions remain open."
        return "Partially specified", evidence, "Business settings are named in the draft. Eligible submodule configuration is not fully contracted."

    if dimension == "Failure and recovery behavior":
        if mid in JOURNEY or mid in PRIORITY_API:
            return "Partially specified", "advanced-research/29_TECHNICAL_PATTERN_RESEARCH.md", "Shared recovery patterns are proposed. Module-specific recovery is incomplete."
        return "Further technical investigation", evidence, "Draft fallback text exists for some dependencies. Technical recovery is not specified."

    if dimension == "Reporting requirements":
        if mid in {"MOD-006", "MOD-027", "MOD-031", "MOD-053", "MOD-054", "MOD-056"}:
            return "Partially specified", "advanced-research/11_REPORTING_AND_KPI_CATALOG.md", "Named metrics exist. Several formulas remain evidence-incomplete."
        return "Further technical investigation", evidence, "Module reports are not technically defined."

    if dimension == "Technical dependencies":
        return "Partially specified", "workzenX-research/data/module_dependencies.csv", "Canonical dependencies are recorded. Runtime enforcement design is proposed, not approved."

    if dimension == "Acceptance criteria":
        if mid in JOURNEY:
            return "Partially specified", "advanced-research/30_PRIORITY_JOURNEY_DEVELOPER_SPECIFICATIONS.md", "Representative acceptance scenarios exist for the priority journeys only."
        return "Partially specified", "workzenX-research/04_module_specifications/ACCEPTANCE_CRITERIA_REGISTER.md", "Draft acceptance criteria exist. They are not tested."

    return "Further technical investigation", evidence, gap


def main() -> None:
    modules = list(csv.DictReader((DATA / "modules.csv").open()))
    if len(modules) != 59:
        raise SystemExit(f"expected 59 modules, found {len(modules)}")
    missing = [m["module_id"] for m in modules if m["module_id"] not in SYSTEM]
    if missing:
        raise SystemExit(f"unmapped modules: {missing}")

    with OUTPUT.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "management_system",
                "module_id",
                "module_name",
                "domain_id",
                "functional_placement",
                "standalone_viability_status",
                "assessment_dimension",
                "coverage_status",
                "evidence_reference",
                "material_gap",
            ],
        )
        writer.writeheader()
        for module in modules:
            for dimension in DIMENSIONS:
                status, evidence, gap = status_for(module, dimension)
                writer.writerow(
                    {
                        "management_system": SYSTEM[module["module_id"]],
                        "module_id": module["module_id"],
                        "module_name": module["module_name"],
                        "domain_id": module["domain_id"],
                        "functional_placement": module["functional_placement"],
                        "standalone_viability_status": module["standalone_viability_status"],
                        "assessment_dimension": dimension,
                        "coverage_status": status,
                        "evidence_reference": evidence,
                        "material_gap": gap,
                    }
                )
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
