#!/usr/bin/env python3
"""Build the post-reconciliation coverage register.

Historical classifications in 02_ORIGINAL_REQUIREMENT_REGISTER.csv are read
and preserved. This script does not rewrite them.
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "02_ORIGINAL_REQUIREMENT_REGISTER.csv"
OUTPUT = ROOT / "23_POST_RECONCILIATION_COVERAGE_REGISTER.csv"

FIELD_SPECS = "\n".join(
    path.read_text()
    for path in sorted((ROOT / "14_SCREEN_AND_FIELD_SPECIFICATIONS").glob("*.md"))
)

FULLY_SPECIFIED_NAV = {
    "Clock in/out",
    "Lost and found",
    "Assign rooms",
    "Inspect room",
    "Asset scan",
    "Service request triage",
    "Create meeting",
    "Webhooks",
    "Audit trail",
    "Users",
    "Sites and location hierarchy",
    "Employees",
    "Attendance corrections",
    "Module configuration",
}

PARTIAL_NAV = {
    "Tenant/company provisioning",
    "Module catalog",
    "Platform users",
    "Security/audit",
    "Company setup",
    "Roles and permissions",
    "Integrations",
    "Reports",
    "Audit",
    "Attendance exceptions",
    "Task oversight",
    "Housekeeping readiness",
    "Approvals",
    "My attendance",
    "My tasks",
    "Requests",
    "Task assignment",
    "Task verification",
    "Today's rooms",
    "Accept assignment",
    "Start cleaning",
    "Checklist",
    "Amenities/linen",
    "Report issue",
    "Submit for inspection",
    "Room board",
    "Inspection queue",
    "Rework",
    "Consumables/linen",
    "My work orders",
    "Accept/arrive/start",
    "Time log",
    "Parts",
    "Photos",
    "Hold/pending parts",
    "Complete work",
    "Dispatch board",
    "Work order assignment",
    "Verification",
    "Calendar",
    "Participants",
    "Resource booking",
    "Agenda",
    "Convert to task",
    "Connected apps",
    "Scopes",
    "Test connection",
    "Event logs",
    "Retry/dead-letter",
    "Sessions",
    "Devices",
    "Denied actions",
    "Mobile sync conflicts",
    "Security events",
    "Export audit",
}

CLARIFY_NAV = {"Minutes", "Action items", "Meetings"}

DEFERRED_NAV = {
    "Asset scan",
    "Assets",
    "Amenities/linen",
    "Consumables/linen",
}

PROPOSED_DASHBOARDS = {
    "Tenants by status",
    "Module adoption",
    "Integration health",
    "Active headcount",
    "On leave",
    "Missing checkout",
    "Pending corrections",
    "Upcoming shifts",
    "Dirty",
    "Assigned",
    "Cleaning",
    "Pending Inspection",
    "Rework",
    "Ready",
    "DND/OOO",
    "Staff workload",
    "Present/absent",
}

INCOMPLETE_DASHBOARDS = {
    "Subscriptions/plans",
    "Platform/API usage",
    "System/security alerts",
    "Late",
    "Average turnaround",
    "SLA due soon",
    "SLA risk",
    "SLA monitor",
    "Facility SLA",
}


def field_present(field_name: str) -> bool:
    return bool(field_name) and f"| {field_name} |" in FIELD_SPECS


def classify(row: dict) -> tuple[str, str, str, str, str, str]:
    kind = row["requirement_type"]
    text = row["original_requirement"]
    field = row["field_name"]
    previous = row["classification"]
    section = row["pdf_section"]

    spec = "23 register only"
    section_name = "Registered"
    status = "Registered only"
    limitation = "No Stage 8-12 specification section restates this requirement in operational detail."
    evidence = "02_ORIGINAL_REQUIREMENT_REGISTER.csv"
    prototype = "Not represented"

    if kind == "document note":
        return (
            "Fully specified",
            "04_REQUIREMENT_GAP_ANALYSIS.md",
            "What was examined",
            "Blank page confirmed. No functional content was omitted.",
            "PDF extraction; 04_REQUIREMENT_GAP_ANALYSIS.md",
            "Not applicable",
        )

    if kind == "technical convention" or (
        kind == "metadata contract" and "Metadata-generated forms" in text
    ) or (kind == "metadata contract" and "List metadata" in text):
        return (
            "Awaiting stakeholder clarification",
            "17_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V2.md",
            "Section status; Outstanding decisions",
            "Historical technical convention is preserved. AR-DEC-004 remains open. This is not an approved architecture.",
            "Original PDF page 1 or 43-44; AR-DEC-004",
            "Not applicable",
        )

    if kind == "implied requirement" or "Minutes" in text and kind != "field":
        if kind == "implied requirement":
            return (
                "Awaiting stakeholder clarification",
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md",
                "Meeting Organizer.1 Create meeting",
                "AR-DEC-001. Minutes and action-item fields are required by the workflow and are not tabulated.",
                "Original PDF pages 33-34; AR-DEC-001",
                "Not represented",
            )

    if previous == "Conflicting" or "PASS sets Ready" in text:
        return (
            "Conflicting and unresolved",
            "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/03_HOUSEKEEPING.md",
            "Housekeeping Supervisor.2 Inspect room",
            "PDF says PASS sets Ready. Later research separates room release. HRS-DEC-003 remains open. Neither text is removed.",
            "Original PDF page 26; HRS-DEC-003; FEAT-00317",
            "Partially represented",
        )

    if kind == "field":
        present = field_present(field)
        spec = "14_SCREEN_AND_FIELD_SPECIFICATIONS"
        section_name = section
        evidence = "Original PDF field table; screen and field specifications"
        if not present:
            return (
                "Registered only",
                "02_ORIGINAL_REQUIREMENT_REGISTER.csv",
                section,
                "Field name was not found in the field specifications.",
                evidence,
                "Not represented",
            )
        if field in {"linen_usage", "amenity_usage"}:
            return (
                "Specified with open limitation",
                "14_SCREEN_AND_FIELD_SPECIFICATIONS/03_HOUSEKEEPING_FIELDS.md",
                "Execute room cleaning",
                "Field rule is restored. FEAT-00321 remains deferred in the historical baseline. Amenity usage has no canonical feature.",
                "Original PDF pages 20-21; FEAT-00321",
                "Not represented",
            )
        if field in {"scan_value", "site_context", "manual_code", "meter_reading"}:
            return (
                "Specified with open limitation",
                "14_SCREEN_AND_FIELD_SPECIFICATIONS/04_FACILITY_MEETINGS_CONNECT_AND_AUDIT.md",
                "Scan asset or execute work order",
                "Field rule is restored. MOD-028 remains deferred in the historical baseline.",
                "Original PDF pages 27-29; MOD-028",
                "Not represented",
            )
        if field == "sla_policy_id":
            return (
                "Specified with open limitation",
                "14_SCREEN_AND_FIELD_SPECIFICATIONS/04_FACILITY_MEETINGS_CONNECT_AND_AUDIT.md",
                "Triage service request",
                "Field is restored. SLA calculation is not defined. PX-LIM-006.",
                "Original PDF pages 30-31; PX-LIM-006",
                "Not represented",
            )
        if row["actor"] == "HR / Workforce Admin" and field in {
            "employee_no",
            "first_name",
            "last_name",
            "work_email",
            "work_phone",
            "employment_type",
            "employment_status",
            "job_title",
            "primary_site_id",
            "department_id",
            "team_id",
            "manager_employee_id",
            "hire_date",
            "termination_date",
            "attendance_required",
        }:
            return (
                "Specified with open limitation",
                "14_SCREEN_AND_FIELD_SPECIFICATIONS/01_ADMIN_AND_WORKFORCE_FIELDS.md",
                "Create or update employee",
                "PDF field rule is restored. WFM-DEC-002 still leaves the minimum employee record unconfirmed.",
                "Original PDF pages 10-11; WFM-DEC-002",
                "Not represented",
            )
        if field in {"result", "notes"} and "Inspection" in section:
            return (
                "Specified with open limitation",
                "14_SCREEN_AND_FIELD_SPECIFICATIONS/03_HOUSEKEEPING_FIELDS.md",
                "Inspect room",
                "Inspection fields are restored. PASS and room Ready remain subject to HRS-DEC-003.",
                "Original PDF page 26; HRS-DEC-003",
                "Partially represented",
            )
        if row["actor"] == "Meeting Organizer / Manager":
            return (
                "Specified with open limitation",
                "14_SCREEN_AND_FIELD_SPECIFICATIONS/04_FACILITY_MEETINGS_CONNECT_AND_AUDIT.md",
                "Create meeting",
                "Meeting fields are restored. No canonical module owns internal meetings. AR-DEC-005.",
                "Original PDF pages 33-34; AR-DEC-005",
                "Not represented",
            )
        if field in {"status"} and "Lost" in section:
            return (
                "Specified with open limitation",
                "14_SCREEN_AND_FIELD_SPECIFICATIONS/03_HOUSEKEEPING_FIELDS.md",
                "Lost and found",
                "Custody states are restored. Ownership between FEAT-00322 and FEAT-00072 remains AR-DEC-002.",
                "Original PDF page 22; AR-DEC-002",
                "Not represented",
            )
        return (
            "Fully specified",
            spec,
            section_name,
            "Field name, type, required rule, and validation are restated for functional review. Not implemented.",
            evidence,
            "Not represented",
        )

    if kind == "permission code":
        code = row["permission_code"]
        return (
            "Specified with open limitation",
            "10_SECURITY_AND_ACCESS_CONTROL_SPECIFICATION.md",
            "Permission codes",
            "Code is preserved and tied to an actor. A complete role-to-code grant matrix is not tabulated.",
            f"Original PDF; {code}",
            "Not represented",
        )

    if kind == "data scope":
        if "COMPANY" in text:
            return (
                "Awaiting stakeholder clarification",
                "10_SECURITY_AND_ACCESS_CONTROL_SPECIFICATION.md",
                "Authorization and scopes",
                "Any scope that includes COMPANY remains open under AR-DEC-003, MBD-001, and MBD-002.",
                "Original PDF pages 2-3; AR-DEC-003",
                "Partially represented",
            )
        return (
            "Fully specified",
            "10_SECURITY_AND_ACCESS_CONTROL_SPECIFICATION.md",
            "Authorization and scopes",
            "Scope meaning is restated. Cross-business membership remains MBD-004.",
            "Original PDF pages 2-3",
            "Partially represented",
        )

    if kind == "activity":
        activity_map = {
            "Create User": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/01_PLATFORM_AND_COMPANY_ADMIN.md",
                "Company Admin.1 Create user and access",
                "08_API_FUNCTIONAL_CONTRACTS/01_USER_ACCESS.md",
            ),
            "Configure Site": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/01_PLATFORM_AND_COMPANY_ADMIN.md",
                "Company Admin.2 Configure site and location",
                "08_API_FUNCTIONAL_CONTRACTS/02_SITE_LOCATION.md",
            ),
            "Create / Update Employee": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md",
                "HR / Workforce Admin.1 Create or update employee",
                "WFM-DEC-002",
            ),
            "Attendance Correction": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md",
                "HR / Workforce Admin.2 Attendance correction review",
                "WFM-SCN-004",
            ),
            "Clock In": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md",
                "Employee.1 Clock in or out",
                "08_API_FUNCTIONAL_CONTRACTS/04_CLOCK_EVENT.md",
            ),
            "Create / Execute Task": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md",
                "Employee.2 Create or execute task",
                "08_API_FUNCTIONAL_CONTRACTS/06_TASK.md",
            ),
            "Create Service Request": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md",
                "Employee.3 Create service request",
                "08_API_FUNCTIONAL_CONTRACTS/08_FACILITY_AND_ASSETS.md",
            ),
            "Execute Room Cleaning": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/03_HOUSEKEEPING.md",
                "Housekeeping Staff.1 Execute room cleaning",
                "08_API_FUNCTIONAL_CONTRACTS/07_HOUSEKEEPING.md",
            ),
            "Lost and Found": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/03_HOUSEKEEPING.md",
                "Housekeeping Staff.2 Lost and found",
                "AR-DEC-002",
            ),
            "Assign Rooms": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/03_HOUSEKEEPING.md",
                "Housekeeping Supervisor.1 Assign rooms",
                "HRS-DEC-010",
            ),
            "Inspect Room": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/03_HOUSEKEEPING.md",
                "Housekeeping Supervisor.2 Inspect room",
                "HRS-DEC-003",
            ),
            "Execute Work Order": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/04_FACILITY_AND_ASSETS.md",
                "Facility Technician.1 Execute work order",
                "08_API_FUNCTIONAL_CONTRACTS/08_FACILITY_AND_ASSETS.md",
            ),
            "Scan Asset": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/04_FACILITY_AND_ASSETS.md",
                "Facility Technician.2 Scan asset",
                "MOD-028 deferred",
            ),
            "Triage Service Request": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/04_FACILITY_AND_ASSETS.md",
                "Facility Supervisor.1 Triage service request",
                "PX-LIM-006",
            ),
            "Assign / Verify": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/04_FACILITY_AND_ASSETS.md",
                "Facility Supervisor.2 Assign and verify work order",
                "08_API_FUNCTIONAL_CONTRACTS/08_FACILITY_AND_ASSETS.md",
            ),
            "Create Meeting": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md",
                "Meeting Organizer.1 Create meeting",
                "AR-DEC-001; AR-DEC-005",
            ),
            "Approval Decision": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md",
                "Approver.1 Approval decision",
                "08_API_FUNCTIONAL_CONTRACTS/09_MEETINGS_AND_APPROVALS.md",
            ),
            "Configure Integration": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md",
                "Integration Admin.1 Configure integration",
                "AR-SRC-004",
            ),
            "Webhook Endpoint": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md",
                "Integration Admin.2 Webhook endpoint",
                "AR-SRC-001; AR-SRC-002",
            ),
            "Audit Review": (
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md",
                "Security / Audit Admin.1 Audit review",
                "AR-DEC-006",
            ),
        }
        for key, (file_name, heading, extra) in activity_map.items():
            if key in section or key in text:
                limited = extra.startswith(("AR-DEC", "WFM-DEC", "HRS-DEC", "PX-LIM")) or "deferred" in extra
                status = "Specified with open limitation" if limited else "Fully specified"
                limitation = (
                    f"Activity has actor, permission, fields, workflow, and acceptance. Open item: {extra}."
                    if limited
                    else "Activity is specified for functional review, including fields, permission, workflow, and acceptance. API contract is proposed, not an approved production design. Not implemented."
                )
                proto = "Partially represented" if key in {"Clock In", "Inspect Room", "Execute Room Cleaning", "Create / Execute Task", "Approval Decision"} else "Not represented"
                return (status, file_name, heading, limitation, f"Original PDF; {extra}", proto)
        return (
            "Partially specified",
            "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/00_INDEX.md",
            "Actor-wise functionality catalog",
            "Activity was not matched to a detailed specification section.",
            "Original PDF",
            "Not represented",
        )

    if kind == "workflow":
        if "PASS sets Ready" in text:
            return (
                "Conflicting and unresolved",
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/03_HOUSEKEEPING.md",
                "Housekeeping Supervisor.2 Inspect room",
                "HRS-DEC-003 remains open.",
                "Original PDF page 26; HRS-DEC-003",
                "Partially represented",
            )
        if "minutes" in text:
            return (
                "Specified with open limitation",
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md",
                "Meeting Organizer.1 Create meeting",
                "Workflow is restored. Minutes field table awaits AR-DEC-001.",
                "Original PDF page 34; AR-DEC-001",
                "Not represented",
            )
        return (
            "Fully specified",
            "13_ACTOR_WISE_FUNCTIONALITY_CATALOG",
            section,
            "Workflow steps are restated in the actor specification. Not implemented.",
            "Original PDF workflow",
            "Not represented",
        )

    if kind == "navigation":
        item = text
        if item in CLARIFY_NAV or item == "Meetings":
            return (
                "Awaiting stakeholder clarification",
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md",
                "Meeting Organizer.1 Create meeting",
                "Meeting navigation is preserved. Minutes and action-item fields await AR-DEC-001. Internal meetings have no canonical module.",
                "Original PDF; AR-DEC-001; AR-DEC-005",
                "Not represented",
            )
        if item in {"Amenities/linen", "Consumables/linen"}:
            return (
                "Deferred",
                "04_REQUIREMENT_GAP_ANALYSIS.md",
                "Priority investigation",
                "Navigation item is preserved. Historical linen research remains deferred under FEAT-00321. Cleaning usage fields are specified separately.",
                "FEAT-00321; original PDF",
                "Not represented",
            )
        if item in {"Assets"}:
            return (
                "Deferred",
                "04_REQUIREMENT_GAP_ANALYSIS.md",
                "Priority investigation",
                "Asset navigation is preserved. MOD-028 remains deferred. Scan and meter fields are specified separately.",
                "MOD-028",
                "Not represented",
            )
        if item in FULLY_SPECIFIED_NAV:
            return (
                "Fully specified",
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG",
                item,
                "The navigation item opens an activity that has a field specification. Not implemented.",
                "Original PDF sidebar; actor catalog",
                "Partially represented" if item in {"Clock in/out", "Inspect room"} else "Not represented",
            )
        if item in PARTIAL_NAV:
            return (
                "Partially specified",
                "13_ACTOR_WISE_FUNCTIONALITY_CATALOG",
                item,
                "The item is named and related to an activity or control, but it does not have its own complete screen and field specification.",
                "Original PDF sidebar",
                "Not represented",
            )
        return (
            "Referenced",
            "13_ACTOR_WISE_FUNCTIONALITY_CATALOG",
            item,
            "The sidebar item is preserved by name. No dedicated screen, field list, or workflow was specified for this item.",
            "Original PDF sidebar",
            "Not represented",
        )

    if kind == "dashboard":
        item = text
        if item in INCOMPLETE_DASHBOARDS or item in {"SLA due soon", "SLA risk"}:
            return (
                "Partially specified",
                "11_REPORTING_AND_KPI_CATALOG.md",
                "Reporting and KPI catalog",
                "Metric is preserved. Formula is evidence-incomplete or blocked by an undefined SLA or grace rule.",
                "Original PDF dashboard; 11_REPORTING_AND_KPI_CATALOG.md",
                "Not represented",
            )
        if item in PROPOSED_DASHBOARDS:
            return (
                "Proposed",
                "11_REPORTING_AND_KPI_CATALOG.md",
                "Reporting and KPI catalog",
                "A calculation is proposed. It is not a tested or stakeholder-approved formula.",
                "11_REPORTING_AND_KPI_CATALOG.md",
                "Not represented",
            )
        return (
            "Referenced",
            "11_REPORTING_AND_KPI_CATALOG.md",
            "Reporting and KPI catalog",
            "The metric is named. Source, formula, filters, and drill-down are not fully defined.",
            "Original PDF dashboard",
            "Not represented",
        )

    if kind == "field convention":
        return (
            "Referenced",
            "14_SCREEN_AND_FIELD_SPECIFICATIONS/00_INDEX.md",
            "Screen and field specifications",
            "The input type is preserved in the register. The Stage 11 library does not restate each web and mobile control. Ant Design and Flutter controls remain historical conventions under AR-DEC-004.",
            "Original PDF page 2",
            "Not represented",
        )

    if kind in {"list", "interface state", "detail page"}:
        return (
            "Fully specified",
            "12_INTERFACE_PATTERN_LIBRARY.md",
            "Interface pattern library",
            "The original interface rule is restated for functional review. It is not implemented.",
            "Original PDF pages 6 and 43",
            "Not represented",
        )

    if kind == "api":
        return (
            "Proposed",
            "08_API_FUNCTIONAL_CONTRACTS/00_INDEX.md",
            "API functional contracts",
            "The original API rule is restated as a proposed functional contract. It is not an approved production API design.",
            "Original PDF API contract",
            "Not represented",
        )

    if kind == "metadata contract":
        return (
            "Partially specified",
            "12_INTERFACE_PATTERN_LIBRARY.md",
            "Record creation and editing",
            "The functional rule is restated. The JSON contract remains a historical technical convention awaiting AR-DEC-004.",
            "Original PDF page 44",
            "Not represented",
        )

    if kind == "acceptance":
        return (
            "Referenced",
            "17_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V2.md",
            "Permissions, reporting, and acceptance",
            "The definition-of-done item is retained by reference. It is not restated as a tested result for each activity.",
            "Original PDF page 44",
            "Not applicable",
        )

    if kind == "screen structure":
        return (
            "Partially specified",
            "17_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V2.md",
            "Modules",
            "Module placement is mapped. The full PDF screen sequence is not redrawn as a screen inventory.",
            "Original PDF page 43",
            "Not represented",
        )

    if kind == "actor":
        return (
            "Partially specified",
            "13_ACTOR_WISE_FUNCTIONALITY_CATALOG",
            row["actor"],
            "Actor, scope, and primary activities are preserved. Supervising actors do not have a field table for every sidebar item.",
            "Original PDF actor matrix",
            "Partially represented",
        )

    if kind in {"audience", "structure", "reading model", "permission", "validation", "audit", "offline"}:
        status = "Fully specified" if kind in {"reading model", "permission", "validation", "audit"} else "Partially specified"
        if kind == "offline":
            status = "Specified with open limitation"
        if kind in {"audience", "structure"}:
            status = "Referenced"
        return (
            status,
            "17_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V2.md",
            "Product vision; Business rules",
            "The global rule is carried into the V2 specification for functional review.",
            "Original PDF pages 1-2",
            "Not represented",
        )

    return (status, spec, section_name, limitation, evidence, prototype)


def main() -> None:
    rows = list(csv.DictReader(SOURCE.open()))
    if len(rows) != 500:
        raise SystemExit(f"expected 500 historical rows, found {len(rows)}")
    historical = Counter(row["classification"] for row in rows)
    expected = {
        "Missing": 254,
        "Partially covered": 177,
        "Previously deferred": 51,
        "Enhanced through research": 7,
        "Requires stakeholder clarification": 6,
        "Retained": 3,
        "Conflicting": 2,
    }
    if historical != expected:
        raise SystemExit(f"historical classifications changed: {historical}")

    fieldnames = [
        "requirement_id",
        "pdf_page",
        "pdf_section",
        "original_requirement",
        "previous_coverage_classification",
        "current_coverage_status",
        "specification_file",
        "specification_section",
        "canonical_module",
        "canonical_submodule",
        "canonical_feature",
        "outstanding_limitations",
        "evidence_references",
        "prototype_readiness",
        "specification_depth",
    ]
    depth = {
        "Fully specified": "fully_specified",
        "Specified with open limitation": "specified_with_limitation",
        "Partially specified": "partially_specified",
        "Referenced": "referenced",
        "Registered only": "registered_only",
        "Proposed": "proposed",
        "Deferred": "deferred",
        "Awaiting stakeholder clarification": "awaiting_clarification",
        "Conflicting and unresolved": "conflicting",
    }
    counts: Counter[str] = Counter()
    with OUTPUT.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            status, spec, section, limitation, evidence, prototype = classify(row)
            counts[status] += 1
            writer.writerow(
                {
                    "requirement_id": row["requirement_id"],
                    "pdf_page": row["pdf_page"],
                    "pdf_section": row["pdf_section"],
                    "original_requirement": row["original_requirement"],
                    "previous_coverage_classification": row["classification"],
                    "current_coverage_status": status,
                    "specification_file": spec,
                    "specification_section": section,
                    "canonical_module": row["canonical_module"],
                    "canonical_submodule": row["canonical_submodule"],
                    "canonical_feature": row["canonical_feature"],
                    "outstanding_limitations": limitation,
                    "evidence_references": evidence,
                    "prototype_readiness": prototype,
                    "specification_depth": depth[status],
                }
            )
    print(f"wrote {OUTPUT}")
    for key, value in counts.most_common():
        print(f"{key}: {value}")
    if counts["Fully specified"] == 500:
        raise SystemExit("refusing to mark every requirement fully specified")


if __name__ == "__main__":
    main()
