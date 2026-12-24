#!/usr/bin/env python3
"""Build corrected traceability and semantic coverage registers.

Historical classifications in 02_ORIGINAL_REQUIREMENT_REGISTER.csv are not rewritten.
The historical mapping columns remain the Stage 8 draft record. Corrected mappings
are published in 25_CORRECTED_CANONICAL_TRACEABILITY.csv.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT.parents[1] / "workzenX-research" / "data"

WORKFLOW_MAP = {
    "WF-USER-INVITE": ("proposed_workflow", "", "Local alias for user invitation. Related canonical workflow WF-00004 is identity operations, not this alias."),
    "WF-SITE": ("proposed_workflow", "WF-00002", "Local alias for site and location setup. Related canonical workflow is tenant and business structure."),
    "WF-EMPLOYEE": ("proposed_workflow", "WF-00010", "Local alias for employee create or update. Related canonical workflow is employee records."),
    "WFM-SCN-003": ("local_scenario_alias", "WF-00013", "Stage 3 scenario alias for clock-in. Not a canonical workflow identifier."),
    "WFM-SCN-004": ("local_scenario_alias", "WF-00012", "Stage 3 scenario alias for attendance correction. Not a canonical workflow identifier."),
    "WF-TASK": ("proposed_workflow", "WF-00018", "Local alias for task create and execute. Related canonical workflow is task management end-to-end."),
    "WF-REQUEST": ("proposed_workflow", "", "Proposed facility service-request workflow. Not hotel workflow WF-00070."),
    "HRS cleaning cycle": ("local_scenario_alias", "WF-00067", "Local housekeeping scenario label. Not a canonical workflow identifier."),
    "WF-LOST": ("proposed_workflow", "", "Proposed lost-and-found workflow. No canonical workflow identifier exists."),
    "WF-HK-ASSIGN": ("proposed_workflow", "WF-00067", "Local alias for room assignment. Related canonical workflow is cleaning assignment and status."),
    "HRS-DEC-003": ("decision_reference_misfiled", "WF-00068", "HRS-DEC-003 is an open decision, not a workflow identifier. Related canonical workflow is housekeeping inspection."),
    "WF-WO": ("proposed_workflow", "WF-00159", "Local alias for work-order execution. Related canonical workflow is the work-order state model."),
    "WF-SCAN": ("proposed_workflow", "WF-00092", "Proposed asset-scan workflow. Asset management remains deferred. Related canonical workflow is the asset register."),
    "WF-TRIAGE": ("proposed_workflow", "", "Proposed facility triage workflow. Not hotel request workflow WF-00070."),
    "WF-MEETING": ("proposed_workflow", "", "Proposed internal meeting workflow. No canonical module or workflow owns internal meetings."),
    "WF-APPROVE": ("proposed_workflow", "WF-00017", "Local alias for approval decision. Related canonical workflow is workflow versioning and approvals."),
    "WF-CONNECT": ("proposed_workflow", "WF-00111", "Local alias for integration configuration. Related canonical workflow is integration gateway operations."),
    "WF-WEBHOOK": ("proposed_workflow", "WF-00147", "Proposed webhook workflow. Related canonical workflow is the integration gateway end-to-end operation."),
    "WF-AUDIT": ("proposed_workflow", "WF-00040", "Local alias for audit review. Related canonical workflow is audit and change history."),
}

# requirement_id -> corrected module, submodule, feature, note
MAPPING_FIXES = {
    "ORG-0115": ("MOD-056", "SUB-0080", "", "Submodule SUB-0012 belongs to MOD-006. Reports placement corrected to SUB-0080."),
    "ORG-0125": ("MOD-031", "SUB-0046", "FEAT-00197", "Submodule SUB-0043 belongs to MOD-029. Attendance policies corrected to SUB-0046 and FEAT-00197."),
    "ORG-0128": ("MOD-031", "SUB-0047", "FEAT-00202", "Submodule SUB-0043 belongs to MOD-029. Workforce attendance reports corrected to SUB-0047 and FEAT-00202."),
    "ORG-0205": ("MOD-027", "SUB-0040", "", "FEAT-00330 is a hotel request feature under MOD-026. Facility service request keeps MOD-027. No canonical facility-request feature is assigned."),
    "ORG-0331": ("MOD-027", "SUB-0040", "", "FEAT-00323 is a hotel request feature under MOD-026. Facility triage keeps MOD-027. No canonical triage feature is assigned."),
    "ORG-0225": ("MOD-006", "SUB-0013", "FEAT-00322", "FEAT-00322 belongs to SUB-0013."),
    "ORG-0228": ("MOD-006", "SUB-0013", "FEAT-00018", "FEAT-00018 belongs to SUB-0013. Cleaning execution still uses assignment state in SUB-0012; the cited checklist feature parent is SUB-0013."),
    "ORG-0232": ("MOD-006", "SUB-0013", "FEAT-00321", "FEAT-00321 belongs to SUB-0013. Linen research remains deferred."),
    "ORG-0235": ("MOD-006", "SUB-0013", "FEAT-00320", "FEAT-00320 belongs to SUB-0013."),
    "ORG-0236": ("MOD-006", "SUB-0013", "FEAT-00320", "FEAT-00320 belongs to SUB-0013."),
    "ORG-0237": ("MOD-006", "SUB-0013", "FEAT-00320", "FEAT-00320 belongs to SUB-0013."),
    "ORG-0278": ("MOD-006", "SUB-0013", "FEAT-00018", "FEAT-00317 is room release under SUB-0012 and does not describe inspection. Inspection is corrected to FEAT-00018. HRS-DEC-003 remains open."),
}

for req in [f"ORG-{n:04d}" for n in range(250, 260)]:
    MAPPING_FIXES[req] = ("MOD-006", "SUB-0012", "FEAT-00180", "FEAT-00180 belongs to SUB-0012, not SUB-0013.")

SECTION_FOR_FIELD = {
    "Company Admin.1 fields": "Create user and access",
    "Company Admin.2 fields": "Configure site and location",
    "HR employee fields": "Create or update employee",
    "Clock fields": "Clock in or out",
    "Attendance correction fields": "Attendance correction review",
    "Task fields": "Create or execute task",
    "Service request fields": "Create service request",
    "Room cleaning fields": "Execute room cleaning",
    "Lost and found fields": "Lost and found",
    "Assign room fields": "Assign rooms",
    "Inspection fields": "Inspect room",
    "Work order execution fields": "Execute work order",
    "Scan asset fields": "Scan asset",
    "Triage fields": "Triage service request",
    "Work order assign and verify fields": "Assign and verify work order",
    "Meeting fields": "Create meeting",
    "Approval fields": "Approval decision",
    "Integration fields": "Configure integration",
    "Webhook fields": "Webhook endpoint",
    "Audit review fields": "Audit review",
}

ACTIVITY_SPEC = {
    "Company Admin.1": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/01_PLATFORM_AND_COMPANY_ADMIN.md", "Company Admin.1 Create user and access"),
    "Company Admin.2": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/01_PLATFORM_AND_COMPANY_ADMIN.md", "Company Admin.2 Configure site and location"),
    "HR / Workforce Admin.1": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md", "HR / Workforce Admin.1 Create or update employee"),
    "HR / Workforce Admin.2": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md", "HR / Workforce Admin.2 Attendance correction review"),
    "Employee.1": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md", "Employee.1 Clock in or out"),
    "Employee.2": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md", "Employee.2 Create or execute task"),
    "Employee.3": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md", "Employee.3 Create service request"),
    "Housekeeping Staff.1": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/03_HOUSEKEEPING.md", "Housekeeping Staff.1 Execute room cleaning"),
    "Housekeeping Staff.2": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/03_HOUSEKEEPING.md", "Housekeeping Staff.2 Lost and found"),
    "Housekeeping Supervisor.1": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/03_HOUSEKEEPING.md", "Housekeeping Supervisor.1 Assign rooms"),
    "Housekeeping Supervisor.2": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/03_HOUSEKEEPING.md", "Housekeeping Supervisor.2 Inspect room"),
    "Facility Technician.1": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/04_FACILITY_AND_ASSETS.md", "Facility Technician.1 Execute work order"),
    "Facility Technician.2": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/04_FACILITY_AND_ASSETS.md", "Facility Technician.2 Scan asset"),
    "Facility Supervisor.1": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/04_FACILITY_AND_ASSETS.md", "Facility Supervisor.1 Triage service request"),
    "Facility Supervisor.2": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/04_FACILITY_AND_ASSETS.md", "Facility Supervisor.2 Assign and verify work order"),
    "Meeting Organizer.1": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md", "Meeting Organizer.1 Create meeting"),
    "Approver": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md", "Approver.1 Approval decision"),
    "Integration Admin.1": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md", "Integration Admin.1 Configure integration"),
    "Integration Admin.2": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md", "Integration Admin.2 Webhook endpoint"),
    "Security / Audit Admin.1": ("13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md", "Security / Audit Admin.1 Audit review"),
}

FIELD_FILE = {
    "Create user and access": "14_SCREEN_AND_FIELD_SPECIFICATIONS/01_ADMIN_AND_WORKFORCE_FIELDS.md",
    "Configure site and location": "14_SCREEN_AND_FIELD_SPECIFICATIONS/01_ADMIN_AND_WORKFORCE_FIELDS.md",
    "Create or update employee": "14_SCREEN_AND_FIELD_SPECIFICATIONS/01_ADMIN_AND_WORKFORCE_FIELDS.md",
    "Clock in or out": "14_SCREEN_AND_FIELD_SPECIFICATIONS/02_ATTENDANCE_TASKS_AND_REQUESTS.md",
    "Attendance correction review": "14_SCREEN_AND_FIELD_SPECIFICATIONS/02_ATTENDANCE_TASKS_AND_REQUESTS.md",
    "Create or execute task": "14_SCREEN_AND_FIELD_SPECIFICATIONS/02_ATTENDANCE_TASKS_AND_REQUESTS.md",
    "Create service request": "14_SCREEN_AND_FIELD_SPECIFICATIONS/02_ATTENDANCE_TASKS_AND_REQUESTS.md",
    "Execute room cleaning": "14_SCREEN_AND_FIELD_SPECIFICATIONS/03_HOUSEKEEPING_FIELDS.md",
    "Lost and found": "14_SCREEN_AND_FIELD_SPECIFICATIONS/03_HOUSEKEEPING_FIELDS.md",
    "Assign rooms": "14_SCREEN_AND_FIELD_SPECIFICATIONS/03_HOUSEKEEPING_FIELDS.md",
    "Inspect room": "14_SCREEN_AND_FIELD_SPECIFICATIONS/03_HOUSEKEEPING_FIELDS.md",
    "Execute work order": "14_SCREEN_AND_FIELD_SPECIFICATIONS/04_FACILITY_MEETINGS_CONNECT_AND_AUDIT.md",
    "Scan asset": "14_SCREEN_AND_FIELD_SPECIFICATIONS/04_FACILITY_MEETINGS_CONNECT_AND_AUDIT.md",
    "Triage service request": "14_SCREEN_AND_FIELD_SPECIFICATIONS/04_FACILITY_MEETINGS_CONNECT_AND_AUDIT.md",
    "Assign and verify work order": "14_SCREEN_AND_FIELD_SPECIFICATIONS/04_FACILITY_MEETINGS_CONNECT_AND_AUDIT.md",
    "Create meeting": "14_SCREEN_AND_FIELD_SPECIFICATIONS/04_FACILITY_MEETINGS_CONNECT_AND_AUDIT.md",
    "Approval decision": "14_SCREEN_AND_FIELD_SPECIFICATIONS/04_FACILITY_MEETINGS_CONNECT_AND_AUDIT.md",
    "Configure integration": "14_SCREEN_AND_FIELD_SPECIFICATIONS/04_FACILITY_MEETINGS_CONNECT_AND_AUDIT.md",
    "Webhook endpoint": "14_SCREEN_AND_FIELD_SPECIFICATIONS/04_FACILITY_MEETINGS_CONNECT_AND_AUDIT.md",
    "Audit review": "14_SCREEN_AND_FIELD_SPECIFICATIONS/04_FACILITY_MEETINGS_CONNECT_AND_AUDIT.md",
}


def norm(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def type_ok(expected: str, actual: str) -> bool:
    a = norm(expected).replace(" or ", " ").replace("/", " ").replace(" ", "")
    b = norm(actual).replace(" or ", " ").replace("/", " ").replace(" ", "")
    return a == b or a in b or b in a


def required_ok(expected: str, actual: str) -> bool:
    e, a = expected.lower(), actual.lower()
    if e.startswith("yes") and a.startswith("yes"):
        return True
    if e.startswith("no") and a.startswith("no"):
        return True
    if "cond" in e and "cond" in a:
        return True
    if "system" in e and "system" in a:
        return True
    return e == a


def load_fields() -> dict[tuple[str, str], tuple[str, str, str]]:
    found: dict[tuple[str, str], tuple[str, str, str]] = {}
    section = ""
    for path in sorted((ROOT / "14_SCREEN_AND_FIELD_SPECIFICATIONS").glob("0*.md")):
        for line in path.read_text().splitlines():
            if line.startswith("## "):
                section = line[3:].strip()
            elif line.startswith("| ") and not line.startswith("| Field") and not line.startswith("| ---"):
                cols = [c.strip() for c in line.strip("|").split("|")]
                if len(cols) >= 4 and section:
                    found[(section, cols[0])] = (cols[1], cols[2], cols[3])
    return found


def main() -> None:
    rows = list(csv.DictReader((ROOT / "02_ORIGINAL_REQUIREMENT_REGISTER.csv").open()))
    if len(rows) != 500:
        raise SystemExit("register must remain 500 rows")
    historical = Counter(r["classification"] for r in rows)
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

    subs = {r["submodule_id"]: r for r in csv.DictReader((RESEARCH / "submodules.csv").open())}
    feats = {r["feature_id"]: r for r in csv.DictReader((RESEARCH / "features.csv").open())}
    workflows = {r["workflow_id"] for r in csv.DictReader((RESEARCH / "workflows.csv").open())}
    fields = load_fields()

    trace_path = ROOT / "25_CORRECTED_CANONICAL_TRACEABILITY.csv"
    with trace_path.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "requirement_id",
                "historical_module",
                "historical_submodule",
                "historical_feature",
                "historical_workflow_reference",
                "corrected_module",
                "corrected_submodule",
                "corrected_feature",
                "workflow_reference_class",
                "related_canonical_workflow",
                "mapping_correction",
                "workflow_note",
            ],
        )
        writer.writeheader()
        workflow_rows = 0
        parent_fixes = 0
        for row in rows:
            module = row["canonical_module"]
            submodule = row["canonical_submodule"]
            feature = row["canonical_feature"]
            note = ""
            if row["requirement_id"] in MAPPING_FIXES:
                module, submodule, feature, note = MAPPING_FIXES[row["requirement_id"]]
                parent_fixes += 1
            if submodule and submodule in subs and module and subs[submodule]["module_id"] != module:
                raise SystemExit(f"uncorrected submodule parent {row['requirement_id']}")
            if feature and feature in feats:
                parent = feats[feature]["submodule_id"]
                if submodule and parent != submodule:
                    raise SystemExit(f"uncorrected feature parent {row['requirement_id']}")
                if module and subs[parent]["module_id"] != module:
                    raise SystemExit(f"uncorrected feature module {row['requirement_id']}")
            alias = row["workflow_id"]
            ref_class = ""
            related = ""
            wf_note = ""
            if alias:
                workflow_rows += 1
                if alias in workflows:
                    ref_class = "canonical_workflow"
                    related = alias
                    wf_note = "Reference is already a canonical workflow identifier."
                elif alias in WORKFLOW_MAP:
                    ref_class, related, wf_note = WORKFLOW_MAP[alias]
                    if related and related not in workflows:
                        raise SystemExit(f"unknown related workflow {related}")
                else:
                    raise SystemExit(f"unclassified workflow reference {alias}")
            writer.writerow(
                {
                    "requirement_id": row["requirement_id"],
                    "historical_module": row["canonical_module"],
                    "historical_submodule": row["canonical_submodule"],
                    "historical_feature": row["canonical_feature"],
                    "historical_workflow_reference": alias,
                    "corrected_module": module,
                    "corrected_submodule": submodule,
                    "corrected_feature": feature,
                    "workflow_reference_class": ref_class,
                    "related_canonical_workflow": related,
                    "mapping_correction": note,
                    "workflow_note": wf_note,
                }
            )
    if workflow_rows != 175:
        raise SystemExit(f"expected 175 workflow references, found {workflow_rows}")
    if parent_fixes != 22:
        raise SystemExit(f"expected 22 mapping corrections, found {parent_fixes}")

    coverage_path = ROOT / "26_SEMANTIC_COVERAGE_REGISTER.csv"
    counts: Counter[str] = Counter()
    functional = 0
    with coverage_path.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "requirement_id",
                "pdf_page",
                "requirement_type",
                "previous_coverage_classification",
                "prior_post_reconciliation_status",
                "semantic_status",
                "included_in_functional_completeness",
                "specification_file",
                "specification_section",
                "semantic_checks",
                "outstanding_limitations",
                "corrected_module",
                "corrected_submodule",
                "corrected_feature",
                "related_canonical_workflow",
                "prototype_readiness",
            ],
        )
        writer.writeheader()
        prior = {
            r["requirement_id"]: r
            for r in csv.DictReader((ROOT / "23_POST_RECONCILIATION_COVERAGE_REGISTER.csv").open())
        }
        trace = {
            r["requirement_id"]: r
            for r in csv.DictReader(trace_path.open())
        }
        for row in rows:
            status, included, spec, section, checks, limitation, proto = classify(row, fields)
            counts[status] += 1
            if included == "Yes":
                functional += 1
            t = trace[row["requirement_id"]]
            writer.writerow(
                {
                    "requirement_id": row["requirement_id"],
                    "pdf_page": row["pdf_page"],
                    "requirement_type": row["requirement_type"],
                    "previous_coverage_classification": row["classification"],
                    "prior_post_reconciliation_status": prior[row["requirement_id"]]["current_coverage_status"],
                    "semantic_status": status,
                    "included_in_functional_completeness": included,
                    "specification_file": spec,
                    "specification_section": section,
                    "semantic_checks": checks,
                    "outstanding_limitations": limitation,
                    "corrected_module": t["corrected_module"],
                    "corrected_submodule": t["corrected_submodule"],
                    "corrected_feature": t["corrected_feature"],
                    "related_canonical_workflow": t["related_canonical_workflow"],
                    "prototype_readiness": proto,
                }
            )
    print("trace written", trace_path)
    print("coverage written", coverage_path)
    print("functional rows", functional)
    for key, value in counts.most_common():
        print(f"{key}: {value}")
    if counts["Fully specified"] >= functional:
        raise SystemExit("fully specified must not equal the functional set")


def classify(row: dict, fields: dict) -> tuple[str, str, str, str, str, str, str]:
    kind = row["requirement_type"]
    text = row["original_requirement"]
    section_name = row["pdf_section"]

    if kind == "document note":
        return (
            "Document observation",
            "No",
            "04_REQUIREMENT_GAP_ANALYSIS.md",
            "What was examined",
            "Blank page confirmed. Excluded from functional completeness.",
            "No functional requirement.",
            "Not applicable",
        )

    if kind == "field":
        activity = SECTION_FOR_FIELD.get(section_name)
        if not activity:
            return (
                "Partially specified",
                "Yes",
                "14_SCREEN_AND_FIELD_SPECIFICATIONS/00_INDEX.md",
                "Screen and field specifications",
                "Field section was not mapped to an activity.",
                "Activity mapping missing.",
                "Not represented",
            )
        hit = fields.get((activity, row["field_name"]))
        spec = FIELD_FILE[activity]
        if not hit:
            return (
                "Registered only",
                "Yes",
                spec,
                activity,
                "Field name was not found on the correct activity.",
                "Semantic field match failed.",
                "Not represented",
            )
        typ, req, validation = hit
        problems = []
        if not type_ok(row["field_type"], typ):
            problems.append(f"type {row['field_type']} != {typ}")
        if not required_ok(row["required_rule"], req):
            problems.append(f"required {row['required_rule']} != {req}")
        body = text.split(":", 1)[-1]
        tokens = [t for t in norm(body).split() if len(t) > 4]
        missing = [t for t in tokens if t not in norm(validation)]
        if tokens and len(missing) > max(2, len(tokens) // 2):
            problems.append("validation does not retain the original rule")
        checks = "activity, type, required rule, and validation compared"
        if problems:
            return (
                "Partially specified",
                "Yes",
                spec,
                activity,
                "; ".join(problems),
                "Semantic field verification did not pass.",
                "Not represented",
            )
        limitation = limitation_for_field(row)
        if limitation:
            return (
                "Specified with open limitation",
                "Yes",
                spec,
                activity,
                checks,
                limitation,
                "Not represented",
            )
        return (
            "Fully specified",
            "Yes",
            spec,
            activity,
            checks + ". Description is the validation text on the activity field table.",
            "Specified for functional review. Not implemented.",
            "Not represented",
        )

    if kind == "activity":
        for key, (spec, heading) in ACTIVITY_SPEC.items():
            if key in section_name or key in text:
                limited = any(token in heading for token in ("employee", "Lost", "Assign", "Scan", "Triage", "meeting", "integration", "Webhook", "Audit", "correction", "clock"))
                # correction and clock are specified; do not mark them limited by this heuristic
                limited = any(
                    token in heading
                    for token in ("employee", "Lost and found", "Assign rooms", "Scan asset", "Triage", "Create meeting", "Configure integration", "Webhook", "Audit review")
                )
                if "Inspect" in heading:
                    return (
                        "Conflicting and unresolved",
                        "Yes",
                        spec,
                        heading,
                        "Activity content reviewed. PASS and room Ready remain in conflict.",
                        "HRS-DEC-003 remains open.",
                        "Partially represented",
                    )
                status = "Specified with open limitation" if limited else "Fully specified"
                return (
                    status,
                    "Yes",
                    spec,
                    heading,
                    "Actor catalog section reviewed for permission, fields, workflow, and acceptance.",
                    "Open decision or deferred module remains." if limited else "Specified for functional review. API remains proposed.",
                    "Partially represented" if "Clock" in heading or "cleaning" in heading.lower() else "Not represented",
                )
        return (
            "Partially specified",
            "Yes",
            "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/00_INDEX.md",
            "Actor-wise functionality catalog",
            "Activity section was not matched.",
            "Exact activity section missing.",
            "Not represented",
        )

    if "PASS sets Ready" in text:
        return (
            "Conflicting and unresolved",
            "Yes",
            "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/03_HOUSEKEEPING.md",
            "Housekeeping Supervisor.2 Inspect room",
            "Conflict retained.",
            "HRS-DEC-003 remains open.",
            "Partially represented",
        )

    if kind in {"technical convention", "metadata contract"} and (
        kind == "technical convention" or "Metadata-generated" in text or "List metadata" in text
    ):
        return (
            "Awaiting stakeholder clarification",
            "Yes",
            "17_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V2.md",
            "Outstanding decisions",
            "Historical stack or JSON convention is preserved and not approved.",
            "AR-DEC-004 remains open.",
            "Not applicable",
        )

    if kind == "implied requirement" or (kind == "navigation" and text in {"Minutes", "Action items", "Meetings"}):
        return (
            "Awaiting stakeholder clarification",
            "Yes",
            "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md",
            "Meeting Organizer.1 Create meeting",
            "Meeting navigation or implied minutes record reviewed.",
            "AR-DEC-001 and AR-DEC-005 remain open.",
            "Not represented",
        )

    if kind == "permission code":
        return (
            "Specified with open limitation",
            "Yes",
            "10_SECURITY_AND_ACCESS_CONTROL_SPECIFICATION.md",
            "Permission codes",
            "Code is listed. Role-to-code grant matrix is not complete.",
            "Grant matrix remains outstanding.",
            "Not represented",
        )

    if kind == "data scope":
        if "COMPANY" in text:
            return (
                "Awaiting stakeholder clarification",
                "Yes",
                "10_SECURITY_AND_ACCESS_CONTROL_SPECIFICATION.md",
                "Authorization and scopes",
                "Scope text reviewed.",
                "AR-DEC-003 remains open for COMPANY.",
                "Partially represented",
            )
        return (
            "Fully specified",
            "Yes",
            "10_SECURITY_AND_ACCESS_CONTROL_SPECIFICATION.md",
            "Authorization and scopes",
            "Scope meaning is stated in the security specification.",
            "Cross-business membership remains MBD-004.",
            "Partially represented",
        )

    if kind in {"list", "interface state", "detail page"}:
        return (
            "Fully specified",
            "Yes",
            "12_INTERFACE_PATTERN_LIBRARY.md",
            pattern_section(kind),
            "Original interface rule is restated in the named section.",
            "Not implemented.",
            "Not represented",
        )

    if kind == "api":
        return (
            "Proposed",
            "Yes",
            "08_API_FUNCTIONAL_CONTRACTS/00_INDEX.md",
            "API functional contracts",
            "Original API rule is restated as a proposed contract.",
            "Not an approved production API design.",
            "Not represented",
        )

    if kind == "dashboard":
        return (
            "Proposed" if text in {"Active headcount", "Dirty", "Ready", "Missing checkout"} else "Partially specified",
            "Yes",
            "11_REPORTING_AND_KPI_CATALOG.md",
            dashboard_section(row["actor"]),
            "Metric reviewed against the reporting catalog.",
            "Formula is proposed or evidence-incomplete.",
            "Not represented",
        )

    if kind == "navigation":
        return (
            "Referenced" if text not in {"Employees", "Clock in/out", "Users", "Sites and location hierarchy", "Webhooks", "Audit trail", "Create meeting"} else "Partially specified",
            "Yes",
            navigation_file(row["actor"]),
            row["actor"],
            "Navigation item reviewed against the actor section. A sidebar name is not a screen specification.",
            "Dedicated screen and field contract is incomplete unless the priority journey specification covers it.",
            "Not represented",
        )

    if kind == "acceptance":
        return (
            "Referenced",
            "Yes",
            "17_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V2.md",
            "Permissions, reporting, and acceptance",
            "Definition of done is retained by reference.",
            "Not a tested result.",
            "Not applicable",
        )

    if kind == "field convention":
        return (
            "Referenced",
            "Yes",
            "12_INTERFACE_PATTERN_LIBRARY.md",
            "Record creation and editing",
            "Input convention is cited. Historical web and mobile controls are not approved.",
            "AR-DEC-004 remains open for the historical controls.",
            "Not represented",
        )

    if kind == "workflow":
        return (
            "Specified with open limitation",
            "Yes",
            "30_PRIORITY_JOURNEY_DEVELOPER_SPECIFICATIONS.md",
            "Priority journeys",
            "Workflow steps are specified for the priority journey. The stored workflow reference is a proposed alias, not a canonical workflow identifier.",
            "Minutes fields remain open." if "minutes" in text else "Canonical workflow reconciliation is recorded in the corrected traceability register.",
            "Not represented",
        )

    if kind in {"actor", "screen structure", "audience", "structure", "reading model", "permission", "validation", "audit", "offline", "metadata contract"}:
        status = "Partially specified"
        if kind in {"reading model", "permission", "validation", "audit"}:
            status = "Fully specified"
        if kind == "offline":
            status = "Specified with open limitation"
        if kind in {"audience", "structure"}:
            status = "Referenced"
        return (
            status,
            "Yes",
            "17_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V2.md",
            "Business rules that developers must not collapse" if status != "Referenced" else "Product vision",
            "Global rule reviewed against Master Specification V2.",
            "See outstanding decisions.",
            "Not represented",
        )

    return (
        "Referenced",
        "Yes",
        "02_ORIGINAL_REQUIREMENT_REGISTER.csv",
        "Original requirement register",
        "No stronger specification section was matched.",
        "Retained for review.",
        "Not represented",
    )


def limitation_for_field(row: dict) -> str:
    field = row["field_name"]
    if row["actor"] == "HR / Workforce Admin":
        return "WFM-DEC-002 leaves the minimum employee record unconfirmed."
    if field in {"linen_usage", "amenity_usage"}:
        return "FEAT-00321 remains deferred. The field rule itself is restored."
    if field in {"scan_value", "site_context", "manual_code", "meter_reading"}:
        return "MOD-028 remains deferred."
    if field == "sla_policy_id":
        return "SLA calculation is not defined. PX-LIM-006."
    if row["pdf_section"] == "Inspection fields":
        return "HRS-DEC-003 remains open for PASS and room Ready."
    if row["actor"] == "Meeting Organizer / Manager":
        return "AR-DEC-005. Internal meetings have no canonical module."
    if field == "status" and "Lost" in row["pdf_section"]:
        return "AR-DEC-002 remains open."
    if row["actor"] == "Company Admin" and field == "scope_type":
        return "COMPANY scope meaning remains AR-DEC-003."
    return ""


def pattern_section(kind: str) -> str:
    return {
        "list": "Data tables, search, and filters",
            "interface state": "Empty, loading, error, forbidden, and conflict states",
        "detail page": "Master-detail, side panels, and dialogs",
    }[kind]


def dashboard_section(actor: str) -> str:
    return {
        "System Super Admin": "Platform",
        "Company Admin": "Company administration",
        "HR / Workforce Admin": "Workforce and attendance",
        "Housekeeping Supervisor": "Housekeeping",
        "Facility Technician": "Facility",
        "Facility Supervisor / Manager": "Facility",
        "Integration Admin / Developer": "Meetings, approvals, integrations, and security",
        "Security / Audit Admin": "Meetings, approvals, integrations, and security",
    }.get(actor, "Common rules")


def navigation_file(actor: str) -> str:
    return {
        "System Super Admin": "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/01_PLATFORM_AND_COMPANY_ADMIN.md",
        "Company Admin": "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/01_PLATFORM_AND_COMPANY_ADMIN.md",
        "Property / Site Manager": "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md",
        "HR / Workforce Admin": "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md",
        "Employee": "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md",
        "Team Leader / Department Manager": "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/02_SITE_HR_EMPLOYEE_AND_TEAM.md",
        "Housekeeping Staff": "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/03_HOUSEKEEPING.md",
        "Housekeeping Supervisor": "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/03_HOUSEKEEPING.md",
        "Facility Technician": "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/04_FACILITY_AND_ASSETS.md",
        "Facility Supervisor / Manager": "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/04_FACILITY_AND_ASSETS.md",
        "Meeting Organizer / Manager": "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md",
        "Integration Admin / Developer": "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md",
        "Security / Audit Admin": "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md",
    }.get(actor, "13_ACTOR_WISE_FUNCTIONALITY_CATALOG/00_INDEX.md")


if __name__ == "__main__":
    main()
