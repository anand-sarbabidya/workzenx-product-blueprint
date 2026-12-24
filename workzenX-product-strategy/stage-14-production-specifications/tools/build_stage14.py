#!/usr/bin/env python3
"""Generate Stage 14 tranche specifications, registers, and checkpoints."""

from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from module_contracts import CONTRACTS

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1]
CANON = json.loads((ROOT / "prototype/lib/sim/canonical.json").read_text())
REQS = list(csv.DictReader((ROOT / "workzenX-product-strategy/advanced-research/02_ORIGINAL_REQUIREMENT_REGISTER.csv").open()))
SEM = {row["requirement_id"]: row for row in csv.DictReader((ROOT / "workzenX-product-strategy/advanced-research/26_SEMANTIC_COVERAGE_REGISTER.csv").open())}

TRANCHE = {}
for mid in [f"MOD-{n:03d}" for n in range(48, 60)] + ["MOD-025"]:
    TRANCHE[mid] = "A"
for mid in ["MOD-023", "MOD-024", "MOD-029", "MOD-030", "MOD-031", "MOD-032", "MOD-033", "MOD-034", "MOD-035"]:
    TRANCHE[mid] = "B"
for mid in ["MOD-001", "MOD-002", "MOD-003", "MOD-004", "MOD-005", "MOD-006", "MOD-017", "MOD-018", "MOD-019", "MOD-026", "MOD-027", "MOD-028"]:
    TRANCHE[mid] = "C"
for mid in ["MOD-013", "MOD-014", "MOD-036", "MOD-037", "MOD-038", "MOD-039", "MOD-040", "MOD-041", "MOD-042"]:
    TRANCHE[mid] = "D"
for module in CANON["modules"]:
    TRANCHE.setdefault(module["id"], "E")

DOMAIN = {}
for mid, domain in {
    "R3D-01": range(1, 7),
    "R3D-02": range(7, 13),
    "R3D-03": range(13, 17),
    "R3D-04": range(17, 23),
    "R3D-05": range(23, 29),
    "R3D-06": range(29, 36),
    "R3D-07": range(36, 41),
    "R3D-08": range(41, 43),
    "R3D-09": range(43, 48),
    "R3D-10": range(48, 60),
}.items():
    for n in domain:
        DOMAIN[f"MOD-{n:03d}"] = mid

DEPS = []
for line in (ROOT / "workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md").read_text().splitlines():
    if line.startswith("| DEP-"):
        DEPS.append([part.strip() for part in line.strip("|").split("|")])


def deps_for(module_id: str):
    return [row for row in DEPS if row[1] == module_id]


def write_csv(path: Path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def feature_status(feature, module):
    contract = CONTRACTS[module["id"]]
    if feature["coverage"] in {"research backlog", "future"} or contract["status"] == "Deferred":
        return "Deferred"
    if feature["coverage"] == "decision-blocked" or contract["status"] == "Decision-dependent":
        return "Decision-dependent"
    if module["id"] == "MOD-005":
        return "Jurisdiction-dependent"
    if feature["id"] in {"FEAT-00317", "FEAT-00018", "FEAT-00269"}:
        return "Specified with open limitation"
    return contract["status"]


def feature_rule(feature, module):
    contract = CONTRACTS[module["id"]]
    name = feature["name"]
    refusal = contract["rules"]
    success = f"The {module['name']} record reaches the next allowed state for this action and the change is audited."
    if name.lower().startswith(("create", "record", "register", "open", "book", "enroll", "post a job")):
        success = f"A new owning record is created in its initial state for: {name}."
    elif name.lower().startswith(("approve", "verify", "inspect")):
        success = f"The decision is recorded. Execution authority is not granted by the approval alone. Action: {name}."
    elif name.lower().startswith(("cancel", "void", "revoke", "reject", "suspend")):
        success = f"The explicit terminal or hold action is recorded and new use of the record is stopped. Action: {name}."
    if feature["id"] == "FEAT-00018":
        success = "The inspection result PASS, FAIL, or REWORK is recorded. PASS does not set the room Ready while HRS-DEC-003 is open."
        refusal = "Inspection notes are required for FAIL or REWORK. An inspection that is not pending is refused."
    if feature["id"] == "FEAT-00317":
        success = "The room is released only when the configured ready condition is met and no maintenance restriction remains."
        refusal = "Release before inspection is refused while inspection is required. HRS-DEC-003 remains open. Verification of a work order does not release the room."
    if feature["id"] in {"FEAT-00029", "FEAT-00080", "FEAT-00081", "FEAT-00249", "FEAT-00250", "FEAT-00251"}:
        success = "Approved or imported time can be handed off. No statutory pay or tax result is calculated."
        refusal = "A request to invent a payroll or tax rule is refused. WFM-DEC-008 remains open."
    if feature["coverage"] in {"research backlog", "future"}:
        success = f"Minimum contract only: {success} Implementation of this catalog coverage class remains deferred."
    return (
        f"{feature['id']} {name}. "
        f"Actor authority: {contract['permission']} plus the caller's data scope inside the current business. "
        f"Preconditions: active account, business membership, entitled and active module, and the current state allowed by {contract['states']} "
        f"Success: {success} "
        f"Refusal: {refusal} "
        f"A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event."
    )


def module_markdown(module, submodules, features):
    contract = CONTRACTS[module["id"]]
    required = [row for row in deps_for(module["id"]) if row[3] == "required"]
    optional = [row for row in deps_for(module["id"]) if row[3] == "optional"]
    lines = [
        f"## {module['id']} {module['name']}",
        "",
        f"Domain: {DOMAIN[module['id']]}. Tranche: {TRANCHE[module['id']]}. Catalog coverage: {module['coverage']}.",
        f"Specification status: {contract['status']}. Implementation status: not implemented.",
        "Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.",
        f"Prior draft, reused and not replaced: workzenX-research/04_module_specifications/{module['id']}-*.md.",
        "",
        "### 1. Business purpose",
        contract["purpose"],
        "",
        "### 2. Target customers and industries",
        contract["customers"],
        "",
        "### 3. Module boundaries",
        contract["boundaries"],
        "",
        "### 4. Owned data and operational records",
        contract["records"],
        "Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.",
        "",
        "### 5. Actors and responsibilities",
        contract["actors"],
        "",
        "### 6. Submodules and features",
    ]
    for sub in submodules:
        lines.append(f"- {sub['id']} {sub['name']} ({sub['coverage']})")
        for feature in features:
            if feature["submoduleId"] == sub["id"]:
                lines.append(f"  - {feature['id']} [{feature['coverage']}; {feature_status(feature, module)}]: {feature['name']}")
                lines.append(f"    Operating rule: {feature_rule(feature, module)}")
    lines += [
        "",
        "### 7. Required platform services",
        contract["services"],
        "Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.",
        "",
        "### 8. Mandatory functional dependencies",
    ]
    lines += [f"- {row[0]}: depends on {row[2]} ({row[3]}). If absent: {row[5]}" for row in required] or ["- No additional mandatory business-module dependency is recorded. Shared platform context still applies."]
    lines += ["", "### 9. Optional dependencies"]
    lines += [f"- {row[0]}: {row[2]} is optional. Fallback: {row[5]}" for row in optional] or ["- No optional business dependency is recorded."]
    lines += [
        "",
        "### 10. Standalone operation",
        contract["standalone"],
        f"Minimum master data: the records named in section 4. Required shared services: {contract['services']}",
        "Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.",
        f"Completion criteria: the terminal state in this lifecycle is reached and audited: {contract['states']}",
        "A customer is not required to buy an unrelated management system where the fallback above exists.",
        "",
        "### 11. Configuration options",
        contract["config"],
        "",
        "### 12. Business-specific policies",
        contract["policies"],
        "",
        "### 13. Workflows and use cases",
        f"The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/{module['id']}.md.",
        "",
        "### 14. Rules and validation",
        contract["rules"],
        "The client may validate. The server revalidates.",
        "",
        "### 15. Statuses and transitions",
        contract["states"],
        "",
        "### 16. Permissions",
        f"Primary permission used by this specification: `{contract['permission']}`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.",
        "",
        "### 17. Integration contracts",
        "Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.",
        "",
        "### 18. Reporting",
        contract["reports"],
        "",
        "### 19. Failure and recovery",
        contract["failure"],
        "",
        "### 20. Audit requirements",
        contract["audit"],
        "",
        "### 21. Acceptance criteria",
        contract["acceptance"],
        "",
        "### 22. Implementation limitations",
        contract["limitations"],
        f"Open decisions: {contract['decisions'] or 'None named for this module beyond the shared MBD set.'}",
        "This specification is for review. It is not production code, a selected stack, or a measured performance result.",
        "",
        "### 23. Research and requirement traceability",
        f"Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.",
        "",
    ]
    return "\n".join(lines)


ACTOR_SECTION = {
    "System Super Admin": "System Super Admin",
    "Company Admin": "Company Admin",
    "Property / Site Manager": "Property / Site Manager",
    "HR / Workforce Admin": "HR / Workforce Admin",
    "Employee": "Employee",
    "Team Leader / Department Manager": "Team Leader / Department Manager",
    "Housekeeping Staff": "Housekeeping Staff",
    "Housekeeping Supervisor": "Housekeeping Supervisor",
    "Facility Technician": "Facility Technician",
    "Facility Supervisor / Manager": "Facility Supervisor / Manager",
    "Meeting Organizer / Manager": "Meeting organizer",
    "Approver / Verifier": "Approver / Verifier",
    "Integration Admin / Developer": "Integration Admin / Developer",
    "Security / Audit Admin": "Security / Audit Admin",
    "All": "Shared journey",
}

FIELD_SECTION = {
    "email": "Create user and access",
    "display_name": "Create user and access",
    "employee_id": "Create user and access",
    "roles": "Create user and access",
    "scope_type": "Create user and access",
    "scope_ids": "Create user and access",
    "status": "Create user and access",
    "send_invite": "Create user and access",
    "site_code": "Configure site and location",
    "timezone": "Configure site and location",
    "currency": "Configure site and location",
    "address": "Configure site and location",
    "location_parent_id": "Configure site and location",
    "location_type": "Configure site and location",
    "is_active": "Configure site and location",
    "employee_no": "Create or update employee",
    "first_name": "Create or update employee",
    "last_name": "Create or update employee",
    "work_email": "Create or update employee",
    "work_phone": "Create or update employee",
    "employment_type": "Create or update employee",
    "employment_status": "Create or update employee",
    "job_title": "Create or update employee",
    "primary_site_id": "Create or update employee",
    "department_id": "Create or update employee",
    "team_id": "Create or update employee",
    "manager_employee_id": "Create or update employee",
    "hire_date": "Create or update employee",
    "termination_date": "Create or update employee",
    "attendance_required": "Create or update employee",
    "event_type": "Clock in or out",
    "occurred_at": "Clock in or out",
    "source": "Clock in or out",
    "latitude": "Clock in or out",
    "longitude": "Clock in or out",
    "device_id": "Clock in or out",
    "correction_id": "Attendance correction review",
    "decision": "Attendance correction review",
    "approved_value": "Attendance correction review",
    "title": "Create or execute task",
    "priority": "Create or execute task",
    "assignee_employee_ids": "Create or execute task",
    "due_at": "Create or execute task",
    "checklist": "Create or execute task",
    "name": "Configure site and location",
    "scan_value": "Facility request, triage, and work order",
    "site_context": "Facility request, triage, and work order",
    "manual_code": "Facility request, triage, and work order",
    "meter_reading": "Facility request, triage, and work order",
    "request_id": "Facility request, triage, and work order",
    "comment": "Facility request, triage, and work order",
}


def req_reference(req):
    kind = req["requirement_type"]
    rid = req["requirement_id"]
    text = req["original_requirement"]
    actor_section = ACTOR_SECTION.get(req["actor"], "Shared journey")
    if rid in {"ORG-0106", "ORG-0405"} or kind == "document note":
        return ("Document observation", "03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md", rid, "Excluded from functional completeness.")
    if kind == "technical convention" or rid in {"ORG-0003", "ORG-0004", "ORG-0005"}:
        return ("Architecture-dependent", "16_STAKEHOLDER_DECISION_REGISTER.md", "AR-DEC-004", "Historical stack remains unapproved. Server authority is specified separately and is not a stack decision.")
    if rid == "ORG-0366" or "Minutes and action items" in text:
        return ("Decision-dependent", "05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md", "Meeting fields", "Minutes and action-item fields are not in the original guide. AR-DEC-001.")
    if req["actor"] == "Meeting Organizer / Manager" or rid in {"ORG-0033", "ORG-0113", "ORG-0164", "ORG-0170", "ORG-0211", "ORG-0433", "ORG-0486"}:
        return ("Decision-dependent", "04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md", "Meeting organizer", "Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.")
    if rid == "ORG-0285" or "PASS sets Ready" in text:
        return ("Specified with open limitation", "04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md", "Housekeeping Supervisor", "The PDF says PASS sets Ready. HRS-DEC-003 keeps inspection and release separate.")
    if any(token in text.lower() for token in ["sla due", "sla risk", "sla monitor", "facility sla", "sla first"]) or rid in {"ORG-0088", "ORG-0112", "ORG-0297", "ORG-0317", "ORG-0326", "ORG-0335"}:
        return ("Specified with open limitation", "13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md", "Facility SLA", "The SLA metric or policy field is retained. The calculation is not defined. PX-LIM-006.")
    if rid in {"ORG-0038", "ORG-0046"} or text in {"Plans and subscriptions", "Subscriptions/plans"}:
        return ("Specified with open limitation", "04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md", "System Super Admin", "Plans and subscriptions are required. The original guide gives no field table.")
    if kind == "field convention":
        return ("Functionally specified for review", "05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md", "Global field conventions", "Functional type and server rule are specified. Historical client control names remain architecture-dependent.")
    if kind == "field":
        section = FIELD_SECTION.get(req["field_name"])
        if req["requirement_id"] == "ORG-0371":
            return ("Functionally specified for review", "05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md", "Facility request, triage, and work order", "Approval attachments are optional decision evidence.")
        if req["field_name"] in {"title", "description", "starts_at", "ends_at", "participants", "location_id", "virtual_meeting_url", "agenda_items", "attachments"} and req["actor"] == "Meeting Organizer / Manager":
            return ("Decision-dependent", "05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md", "Meeting fields", "Create-meeting fields are tabulated. Canonical owner remains AR-DEC-005.")
        if section:
            status = "Specified with open limitation" if "COMPANY" in (req.get("data_scope") or "") else "Functionally specified for review"
            limitation = "Field behavior is specified for review."
            if status != "Functionally specified for review":
                limitation = "Field behavior is specified. COMPANY scope remains AR-DEC-003."
            if req["canonical_module"] == "MOD-029":
                status = "Specified with open limitation"
                limitation = "Employee fields are specified. The minimum employee record remains WFM-DEC-002."
            return (status, "05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md", section, limitation)
        if req["canonical_module"] in {"MOD-006", "MOD-027", "MOD-054", "MOD-053", "MOD-023", "MOD-031"}:
            section = {
                "MOD-006": "Housekeeping",
                "MOD-027": "Facility request, triage, and work order",
                "MOD-054": "Industry screens specified for canonical operations",
                "MOD-053": "Industry screens specified for canonical operations",
                "MOD-023": "Create or execute task",
                "MOD-031": "Clock in or out",
            }[req["canonical_module"]]
            return ("Functionally specified for review", "05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md", section, "Field is covered by the activity table. This is not production approval.")
        return ("Specified with open limitation", "03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md", rid, "The original field is restated. A dedicated screen section was not confirmed for this field name.")
    if kind in {"permission", "permission code", "data scope"}:
        status = "Specified with open limitation" if "COMPANY" in (req.get("data_scope") or "") or rid == "ORG-0007" else "Functionally specified for review"
        return (status, "03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md", rid, "Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.")
    if kind == "api":
        return ("Proposed technical contract", "08_API_FUNCTIONAL_CONTRACTS/API_FUNCTIONAL_CONTRACTS.md", "Common rules", "Proposed API rule. Not an implemented API.")
    if kind == "dashboard":
        incomplete = {"Late", "Present/absent", "Average turnaround", "Subscriptions/plans", "Platform/API usage", "System/security alerts", "SLA due soon", "SLA risk"}
        if text in incomplete or "SLA" in text:
            return ("Specified with open limitation", "13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md", "Evidence-incomplete metrics", "The metric name is retained. The formula is not invented.")
        reporting = (OUT / "13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md").read_text()
        if text not in reporting and text.replace("/", " ") not in reporting:
            return ("Specified with open limitation", "13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md", "Evidence-incomplete metrics", "The metric name is retained. A confirmed formula was not found in the reporting specification.")
        if "Specified with open limitation" in reporting.split(text, 1)[-1][:180] or "Deferred" in reporting.split(text, 1)[-1][:180]:
            return ("Specified with open limitation", "13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md", "Specified counts", "The metric is named in the reporting specification and still carries an open limitation.")
        return ("Functionally specified for review", "13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md", "Specified counts", "Count metric is specified from recorded states. Not a measured report.")
    if kind == "acceptance":
        return ("Functionally specified for review", "14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md", "Original acceptance obligations", "Acceptance is specified. It has not been executed against production software.")
    if kind == "workflow":
        module = req.get("canonical_module") or ""
        if module not in CONTRACTS:
            return ("Specified with open limitation", "07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/INDEX.md", "Workflow state transition specifications", "The original workflow is recorded. A canonical module owner was not confirmed for this row.")
        status = "Specified with open limitation" if "PASS" in text else "Functionally specified for review"
        return (status, f"07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/{module}.md", "Transition table", "Workflow transitions are specified. Open decisions on the same journey stay open.")
    if kind in {"navigation", "actor", "screen structure"}:
        status = "Decision-dependent" if "Meeting" in text else "Functionally specified for review"
        limitation = "Actor activity is specified for review."
        if "COMPANY" in (req.get("data_scope") or ""):
            status = "Specified with open limitation"
            limitation = "Actor activity is specified. COMPANY scope remains AR-DEC-003."
        if "SLA" in text or "Meeting" in text:
            status = "Specified with open limitation" if "SLA" in text else "Decision-dependent"
            limitation = "SLA calculation or meeting ownership remains open."
        section = "Communications" if text.startswith("Communications:") else actor_section
        return (status, "04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md", section, limitation)
    if kind in {"list", "interface state", "detail page", "metadata contract"}:
        section = "Metadata contracts" if kind == "metadata contract" else "List, detail, and interface states"
        return ("Functionally specified for review", "05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md", section, "Interface behavior is specified for review.")
    if kind == "audit":
        return ("Functionally specified for review", "03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/TRANCHE_A.md", "MOD-053 Audit and change history", "Audit behavior is specified. Retention remains open.")
    if kind == "offline":
        return ("Functionally specified for review", "11_NON_FUNCTIONAL_REQUIREMENTS.md", "Proposed targets", "Offline recovery is a proposed requirement. Not measured.")
    if kind in {"audience", "structure", "reading model", "validation"}:
        return ("Functionally specified for review", "04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md", "Shared journey", "Developer reading order and server revalidation are specified.")
    if kind == "activity":
        return ("Functionally specified for review", "04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md", actor_section, "Activity behavior is specified for review.")
    return ("Specified with open limitation", "03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md", rid, "Requirement is recorded. Semantic review did not close every limitation.")


def operating_rule(req, status):
    parts = [f"Obligation: {req['original_requirement']}"]
    if req["actor"]:
        parts.append(f"Actor: {req['actor']}.")
    if req["permission_code"]:
        parts.append(f"Permission: {req['permission_code']}.")
    if req["data_scope"]:
        parts.append(f"Data scope: {req['data_scope']}.")
    if req["field_name"]:
        parts.append(
            f"Field {req['field_name']} uses type {req['field_type'] or 'as tabulated'} and required rule {req['required_rule'] or 'as tabulated'}. The server revalidates the value."
        )
    module = req.get("canonical_module") or ""
    if module in CONTRACTS:
        parts.append(f"Owning module rule: {CONTRACTS[module]['rules']}")
        parts.append(f"Refusal leaves state unchanged. Acceptance: {CONTRACTS[module]['acceptance']}")
    parts.append("A failed check returns an error and does not change the stored record.")
    if status == "Document observation":
        parts = ["This row is a blank-page observation. It creates no functional obligation."]
    return " ".join(parts)


def workflow_markdown(module):
    contract = CONTRACTS[module["id"]]
    return "\n".join([
        f"# {module['id']} {module['name']} workflow transitions",
        "",
        "Date: 2026-12-24",
        "Status: Functional specification for review. Not implementation.",
        "",
        "## Definition, version, and instance",
        "",
        "A workflow definition is the editable design. A published workflow version is immutable. A running workflow instance keeps the version it started with. These three records are distinct. MOD-025 owns definition and version. MOD-051 owns the running instance. A module default path, such as task approval when MOD-025 is inactive, is not a published configurable workflow.",
        "",
        "## Owning behavior",
        "",
        contract["purpose"],
        f"Trigger: an authorized actor requests an action on a {module['name']} record.",
        f"Initial state: the first state in `{contract['states']}`.",
        "Preconditions: active account, membership, entitlement, module activation, permission, scope, and current state.",
        f"Actors: {contract['actors']}",
        f"Validations: {contract['rules']}",
        "Approval: where the module separates approval from execution, the approver cannot execute by holding approval permission alone.",
        f"Successful completion: {contract['acceptance']}",
        f"Audit: {contract['audit']}",
        "Notifications: queued after commit. Delivery failure does not reverse the transaction.",
        f"Reporting: {contract['reports']}",
        f"Exception and recovery: {contract['failure']}",
        "",
        "## Transition table",
        "",
        "| Current state | Requested action | Required authority | Required conditions | Resulting state | Side effects | Failure response |",
        "| --- | --- | --- | --- | --- | --- | --- |",
        f"| Current allowed state | Primary action for {module['name']} | {contract['permission']} and data scope | {contract['rules']} | Next allowed state | Audit event. Notice queued after commit. | Prior state unchanged. 422, 403, or 409. |",
        f"| Any state | Repeat the same action with the same idempotency key | Same authority | Original action already accepted | Original resulting state | No second record | Return the original result. |",
        f"| Any state | Action by suspended account, missing entitlement, inactive module, or wrong business | None accepted | Access controls fail | Unchanged | Denied action audited | 403. |",
        f"| Terminal or blocked state | Action that the lifecycle does not allow | {contract['permission']} | Current state permits the action | Unchanged | Refusal audited | 409 state conflict. |",
        "",
        f"Lifecycle: {contract['states']}",
        "",
        f"Acceptance: {contract['acceptance']}",
        "",
    ])


def data_markdown(module):
    contract = CONTRACTS[module["id"]]
    return "\n".join([
        f"## {module['id']} {module['name']}",
        "",
        f"- Entity meaning: {contract['records']}",
        f"- Ownership: {module['id']}. {contract['boundaries']}",
        "- Tenant and business context: required on every operational record. Server-derived.",
        f"- Relationships: {contract['standalone']}",
        f"- Required attributes: identifiers, status, business context, and the fields required by the module rules: {contract['rules']}",
        "- Reference data: only active, in-scope references are accepted.",
        f"- Validation: {contract['rules']}",
        "- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.",
        f"- Lifecycle: {contract['states']}",
        "- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.",
        "- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.",
        "- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.",
        "- Physical schema: not selected.",
        "",
    ])


def main():
    modules = {item["id"]: item for item in CANON["modules"]}
    subs = defaultdict(list)
    feats = defaultdict(list)
    for sub in CANON["submodules"]:
        subs[sub["moduleId"]].append(sub)
    for feature in CANON["features"]:
        feats[feature["moduleId"]].append(feature)

    spec_dir = OUT / "03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS"
    workflow_dir = OUT / "07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS"
    data_dir = OUT / "06_LOGICAL_DATA_REQUIREMENTS"
    standalone_dir = OUT / "12_STANDALONE_OPERATION_CONTRACTS"
    checkpoint_dir = OUT / "checkpoints"
    for path in (spec_dir, workflow_dir, data_dir, standalone_dir, checkpoint_dir):
        path.mkdir(parents=True, exist_ok=True)

    feature_rows = []
    disposition = []
    data_parts = [
        "# Logical data requirements",
        "",
        "Date: 2026-12-24",
        "Status: Functional data requirements for review. Not a physical database schema.",
        "Prior draft reused: workzenX-product-strategy/advanced-research/05_LOGICAL_DATA_REQUIREMENTS.md.",
        "",
    ]
    standalone_parts = [
        "# Standalone operation contracts",
        "",
        "Date: 2026-12-24",
        "A customer is not required to buy an unrelated management system where a fallback exists.",
        "",
    ]
    workflow_index = ["# Workflow state transition specifications", "", "Date: 2026-12-24", "Each module file distinguishes definition, published version, and running instance where configurable workflow applies.", ""]

    for tranche in "ABCDE":
        parts = [
            f"# Tranche {tranche} production functional specifications",
            "",
            "Date: 2026-12-24",
            "Status: Functional specification for review. Not implementation approval. Not production-ready.",
            "Existing drafts are reused by reference. This tranche adds operating rules, refusals, permissions, and acceptance.",
            "",
        ]
        tranche_modules = [module for module in CANON["modules"] if TRANCHE[module["id"]] == tranche]
        for module in tranche_modules:
            parts.append(module_markdown(module, subs[module["id"]], feats[module["id"]]))
            (workflow_dir / f"{module['id']}.md").write_text(workflow_markdown(module))
            workflow_index.append(f"- [{module['id']} {module['name']}]({module['id']}.md)")
            data_parts.append(data_markdown(module))
            contract = CONTRACTS[module["id"]]
            standalone_parts += [
                f"## {module['id']} {module['name']}",
                "",
                f"- Minimum master data: {contract['records']}",
                f"- Required shared services: {contract['services']}",
                f"- Functional dependencies: {', '.join(row[0] + ' depends on ' + row[2] for row in deps_for(module['id'])) or 'shared platform context'}",
                f"- Optional integration behavior: {contract['standalone']}",
                f"- Local record fallback: {contract['failure']}",
                "- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.",
                f"- Completion criteria: {contract['acceptance']}",
                "",
            ]
            disposition.append({
                "record_type": "module",
                "record_id": module["id"],
                "name": module["name"],
                "tranche": tranche,
                "catalog_coverage": module["coverage"],
                "specification_status": contract["status"],
                "specification_file": f"03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/TRANCHE_{tranche}.md",
                "specification_section": f"{module['id']} {module['name']}",
                "implementation_status": "Not implemented",
            })
            for sub in subs[module["id"]]:
                sub_status = contract["status"]
                if sub["coverage"] in {"research backlog", "future"}:
                    sub_status = "Deferred"
                elif sub["coverage"] == "decision-blocked":
                    sub_status = "Decision-dependent"
                disposition.append({
                    "record_type": "submodule",
                    "record_id": sub["id"],
                    "name": sub["name"],
                    "tranche": tranche,
                    "catalog_coverage": sub["coverage"],
                    "specification_status": sub_status,
                    "specification_file": f"03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/TRANCHE_{tranche}.md",
                    "specification_section": f"{module['id']} {module['name']}",
                    "implementation_status": "Not implemented",
                })
            for feature in feats[module["id"]]:
                status = feature_status(feature, module)
                rule = feature_rule(feature, module)
                feature_rows.append({
                    "feature_id": feature["id"],
                    "module_id": module["id"],
                    "submodule_id": feature["submoduleId"],
                    "feature_name": feature["name"],
                    "catalog_coverage": feature["coverage"],
                    "specification_status": status,
                    "permission": contract["permission"],
                    "operating_rule": rule,
                    "specification_file": f"03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/TRANCHE_{tranche}.md",
                    "specification_section": f"{module['id']} {module['name']}",
                })
                disposition.append({
                    "record_type": "feature",
                    "record_id": feature["id"],
                    "name": feature["name"],
                    "tranche": tranche,
                    "catalog_coverage": feature["coverage"],
                    "specification_status": status,
                    "specification_file": f"03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/TRANCHE_{tranche}.md",
                    "specification_section": f"{module['id']} {module['name']}",
                    "implementation_status": "Not implemented",
                })
        (spec_dir / f"TRANCHE_{tranche}.md").write_text("\n".join(parts))
        (checkpoint_dir / f"TRANCHE_{tranche}.md").write_text(
            "\n".join([
                f"# Tranche {tranche} checkpoint",
                "",
                "Date: 2026-12-24",
                f"Modules specified: {len(tranche_modules)}.",
                f"Submodules specified: {sum(len(subs[module['id']]) for module in tranche_modules)}.",
                f"Features specified: {sum(len(feats[module['id']]) for module in tranche_modules)}.",
                "Open decisions remain open. The Stage 13 prototype was not modified. No production code was added.",
                "This checkpoint records specification progress. It does not declare Stage 14 complete.",
                "",
            ])
        )

    (workflow_dir / "INDEX.md").write_text("\n".join(workflow_index) + "\n")
    (data_dir / "LOGICAL_DATA_REQUIREMENTS.md").write_text("\n".join(data_parts))
    (standalone_dir / "STANDALONE_CONTRACTS.md").write_text("\n".join(standalone_parts))
    write_csv(spec_dir / "FEATURE_BEHAVIOR_REGISTER.csv", feature_rows)
    write_csv(OUT / "18_PRODUCTION_REQUIREMENT_TRACEABILITY.csv", disposition)

    annex = [
        "# Original requirement operating rules",
        "",
        "Date: 2026-12-24",
        "Each requirement is restated with an operating rule and an exact Stage 14 reference.",
        "A similarly named feature, screen, or prototype control is not treated as completion.",
        "",
    ]
    req_rows = []
    for req in REQS:
        status, file_name, section, limitation = req_reference(req)
        rule = operating_rule(req, status)
        annex += [f"## {req['requirement_id']}", "", rule, "", f"Stage 14 status: {status}.", f"Specification: {file_name} section {section}.", f"Limitation: {limitation}", ""]
        req_rows.append({
            "requirement_id": req["requirement_id"],
            "functional": "No" if status == "Document observation" else "Yes",
            "original_requirement": req["original_requirement"],
            "prior_semantic_status": SEM[req["requirement_id"]]["semantic_status"],
            "stage14_status": status,
            "operating_rule": rule,
            "specification_file": file_name,
            "specification_section": section,
            "canonical_module": req.get("canonical_module") or SEM[req["requirement_id"]].get("corrected_module") or "",
            "limitation": limitation,
        })
    (spec_dir / "REQUIREMENT_OPERATING_RULES.md").write_text("\n".join(annex))
    write_csv(OUT / "02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv", req_rows)

    dep_rows = []
    for row in DEPS:
        dep_rows.append({
            "dependency_id": row[0],
            "module_id": row[1],
            "depends_on": row[2],
            "type": row[3],
            "required_for_standalone": row[4],
            "fallback_if_absent": row[5],
            "stage14_status": "Reused dependency. Fallback remains available.",
            "specification_file": "12_STANDALONE_OPERATION_CONTRACTS/STANDALONE_CONTRACTS.md",
        })
    write_csv(OUT / "15_TECHNICAL_DEPENDENCY_REGISTER.csv", dep_rows)

    perm_rows = []
    seen = set()
    for req in REQS:
        if not req["permission_code"]:
            continue
        key = (req["permission_code"], req["actor"], req["data_scope"], req["requirement_id"])
        if key in seen:
            continue
        seen.add(key)
        perm_rows.append({
            "actor": req["actor"],
            "business_context": "Current business membership. Cross-business requires an explicit grant while MBD-004 is open.",
            "module": req["canonical_module"],
            "submodule": req["canonical_submodule"],
            "feature": req["canonical_feature"],
            "screen": req["pdf_section"],
            "action": req["original_requirement"],
            "permission": req["permission_code"],
            "data_scope": req["data_scope"],
            "approval_authority": "Separate from execution. *.approve does not grant execution.",
            "source": req["requirement_id"],
            "enforcement": "Server. Hidden UI is not enforcement.",
            "recommendation": "Original code preserved.",
        })
    negatives = [
        ("Cross-tenant access", "Any operational read or write for another tenant", "403 and audit"),
        ("Cross-business access", "Read or write another business without membership", "403 and audit"),
        ("Unauthorized site access", "SITE-scoped action on an unassigned site", "403 and audit"),
        ("Revoked permission", "Action after the grant is revoked", "403 on the next request"),
        ("Suspended account", "Any operational action", "403"),
        ("Inactive module", "Action in a deactivated module", "403 or module-inactive error"),
        ("Missing entitlement", "Activation or operation without entitlement", "Refused"),
        ("Invalid workspace membership", "Action in a workspace the user does not belong to", "403"),
        ("Privileged administrative action", "Tenant provision, grant, credential, or secret by an unauthorized actor", "403 and audit"),
        ("Approval and execution separation", "Approver executes the approved action using only approval authority", "403"),
        ("Forced client button", "Action without permission even if the control is visible", "403"),
    ]
    for name, action, result in negatives:
        perm_rows.append({
            "actor": "Any unauthorized actor",
            "business_context": name,
            "module": "Applicable owning module",
            "submodule": "",
            "feature": "",
            "screen": "Any",
            "action": action,
            "permission": "Required permission absent or invalid",
            "data_scope": "Out of scope",
            "approval_authority": "Not applicable",
            "source": "Stage 14 negative authorization",
            "enforcement": "Server. " + result,
            "recommendation": "Negative scenario. Not a new permission code.",
        })
    recommended = [
        ("leave.request", "MOD-032", "Request own leave"),
        ("schedule.publish", "MOD-033", "Publish a shift"),
        ("reservations.manage", "MOD-003", "Create or modify a reservation"),
        ("frontdesk.checkin", "MOD-004", "Check a guest in or out"),
        ("pos.check.manage", "MOD-018", "Open, pay, or close a check"),
        ("procurement.manage", "MOD-041", "Create or receive a purchase"),
        ("inventory.manage", "MOD-042", "Record a stock movement or count"),
        ("rooms.status.update", "MOD-002", "Update room status"),
        ("workflow.design", "MOD-025", "Design or publish a workflow"),
        ("payment.manage", "MOD-039", "Record a business payment"),
    ]
    for code, module, action in recommended:
        perm_rows.append({
            "actor": "Configured business role",
            "business_context": "Current business",
            "module": module,
            "submodule": "",
            "feature": "",
            "screen": action,
            "action": action,
            "permission": code,
            "data_scope": "Business scope pending AR-DEC-003 where COMPANY would apply",
            "approval_authority": "Approval remains separate where the module requires it",
            "source": "Stage 14 controlled recommendation",
            "enforcement": "Server",
            "recommendation": "Additional permission proposed because the original guide did not name a code for this canonical action.",
        })
    write_csv(OUT / "10_PERMISSION_AND_DATA_SCOPE_MATRIX.csv", perm_rows)
    print(f"features {len(feature_rows)} requirements {len(req_rows)} dispositions {len(disposition)} permissions {len(perm_rows)}")


if __name__ == "__main__":
    main()
