#!/usr/bin/env python3
"""Build the offline management visual workflow package from the corrected baseline."""

from __future__ import annotations

import csv
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(newline="") as handle:
        return list(csv.DictReader(handle))


def section(text: str, heading: str) -> str:
    match = re.search(rf"^{re.escape(heading)}\n+(.*?)(?=\n## |\Z)", text, re.S | re.M)
    return match.group(1).strip() if match else ""


def mermaid_blocks(text: str) -> list[str]:
    return [block.strip() for block in re.findall(r"```mermaid\n(.*?)```", text, re.S)]


def bullet(text: str, label: str) -> str:
    match = re.search(rf"- {re.escape(label)}: (.+)", text)
    return match.group(1).strip() if match else ""


def line_field(text: str, label: str) -> str:
    match = re.search(rf"^{re.escape(label)}:\s*(.+)$", text, re.M)
    return match.group(1).strip() if match else ""


def bullets(block: str) -> list[str]:
    items = []
    for line in block.splitlines():
        stripped = line.strip()
        if stripped.startswith("- "):
            items.append(stripped[2:].strip())
        elif re.match(r"\d+\.\s+", stripped):
            items.append(re.sub(r"^\d+\.\s+", "", stripped))
    if items:
        return items
    text = prose(block)
    return [text] if text else []


def prose(block: str) -> str:
    lines = []
    for line in block.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("```"):
            continue
        lines.append(stripped[2:].strip() if stripped.startswith("- ") else stripped)
    return " ".join(lines)


MASTER_FLOW = {
    "title": "Master End-to-End Business Flow",
    "level": "Level 0",
    "start": "workzenX starts when a customer is onboarded and a tenant is created. No business module runs before that tenant and business context exist.",
    "end": "workzenX ends each operating cycle at reporting, analytics, and audit. The next operational cycle then starts again inside the same tenant, for the modules that customer has activated.",
    "scope": "The catalog contains 59 modules. A customer activates only the business modules that customer needs, plus the shared platform services those modules require. Hotel PMS and the other industry modules are not required for every customer.",
    "stages": [
        {
            "id": "onboarding",
            "name": "Customer onboarding",
            "summary": "An authorized operator records the customer and the initial administrator.",
            "modules": ["MOD-050", "MOD-048"],
            "workflows": ["WF-00001", "WF-00002", "WF-00003"],
            "scenarios": ["A"],
        },
        {
            "id": "tenant",
            "name": "Tenant creation",
            "summary": "The tenant becomes the boundary for the customer organization. MBD-001 on the exact meaning of tenant remains proposed.",
            "modules": ["MOD-050"],
            "workflows": ["WF-00001", "WF-00002"],
            "scenarios": ["A"],
        },
        {
            "id": "businesses",
            "name": "Multiple business creation",
            "summary": "One tenant may create more than one business, including businesses of different types. A customer may also operate a single business.",
            "modules": ["MOD-050"],
            "workflows": ["WF-00001", "XWF-0004", "WF-00152"],
            "scenarios": ["A", "B"],
        },
        {
            "id": "entitlement",
            "name": "Module entitlement and activation",
            "summary": "The customer activates the entitled modules for a business. Modules that are not activated are outside that customer's operating path.",
            "modules": ["MOD-050"],
            "workflows": ["WF-00001", "WF-00012", "WF-00018"],
            "scenarios": ["A", "D", "E"],
        },
        {
            "id": "rbac",
            "name": "RBAC configuration",
            "summary": "Identity, roles, and permissions are set for the selected business. An employee in more than one business uses the role of the selected business.",
            "modules": ["MOD-048", "MOD-049"],
            "workflows": ["WF-00003", "WF-00004", "WF-00005", "WF-00006", "XWF-0002"],
            "scenarios": ["C"],
        },
        {
            "id": "master-data",
            "name": "Master data and employee onboarding",
            "summary": "The business loads the master data its activated modules need and onboards employees. Minimum person records are used when Human Resource Management is not purchased.",
            "modules": ["MOD-057", "MOD-029"],
            "workflows": ["WF-00007", "WF-00008", "WF-00009", "WF-00010", "XWF-0001"],
            "scenarios": ["C", "D", "J"],
        },
        {
            "id": "workflow-config",
            "name": "Business-specific workflow configuration",
            "summary": "Each business configures its own task types, statuses, and approval rules. Configurable Workflow Management is optional. Task Management keeps its default path when that product is absent.",
            "modules": ["MOD-023", "MOD-025", "MOD-051"],
            "workflows": ["WF-00018", "WF-00015", "WF-00016", "WF-00021", "XWF-0003"],
            "scenarios": ["B", "E", "F"],
        },
        {
            "id": "operations",
            "name": "Operational execution",
            "summary": "Staff execute only the operations of the activated modules. A hotel stay, a restaurant check, attendance, or a software task are examples, not a required set.",
            "modules": ["MOD-023", "MOD-031", "MOD-003", "MOD-017", "MOD-026"],
            "workflows": ["WF-00018", "WF-00012", "WF-00069", "WF-00070"],
            "scenarios": ["D", "E", "G", "H", "I", "K", "M"],
        },
        {
            "id": "approvals",
            "name": "Approvals and exception handling",
            "summary": "Approval runs only where the activated workflow names an approval. Exceptions are refused or escalated as that workflow specifies. A deadline that has not passed does not refuse a guest request.",
            "modules": ["MOD-023", "MOD-025", "MOD-026", "MOD-051"],
            "workflows": ["WF-00017", "WF-00019", "WF-00070", "WF-00157", "XWF-0010"],
            "scenarios": ["E", "F", "I"],
        },
        {
            "id": "completion",
            "name": "Transaction and task completion",
            "summary": "The activated module records completion of its own transaction or task. A linked task does not replace the owning module's completion record.",
            "modules": ["MOD-023", "MOD-026", "MOD-039", "MOD-005"],
            "workflows": ["WF-00018", "WF-00019", "WF-00070", "XWF-0010"],
            "scenarios": ["E", "G", "I", "L", "M"],
        },
        {
            "id": "reporting",
            "name": "Reporting, analytics and audit",
            "summary": "Reports stay inside the permitted business unless the requester holds a consolidated grant. Audit records the permitted action or the refusal.",
            "modules": ["MOD-056", "MOD-040", "MOD-053"],
            "workflows": ["WF-00042", "WF-00100", "WF-00139", "WF-00153", "WF-00040"],
            "scenarios": ["N"],
        },
        {
            "id": "next-cycle",
            "name": "Next operational cycle",
            "summary": "The tenant, businesses, entitlements, and roles remain. The next cycle returns to operational execution for the modules already activated. Onboarding starts again only for a new customer.",
            "modules": ["MOD-050", "MOD-023", "MOD-031"],
            "workflows": ["WF-00001", "WF-00018", "WF-00012"],
            "scenarios": ["B", "D", "E"],
        },
    ],
    "standalone": {
        "title": "Standalone module customer",
        "summary": "The customer uses the shared platform services and one activated business module, or a small set of modules. The customer does not execute the other modules in the catalog.",
        "steps": [
            "Onboard the customer and create the tenant.",
            "Create the business that will use the purchased module.",
            "Activate only that module and the shared services it requires.",
            "Configure roles, permissions, and the minimum master data for that module.",
            "Use the module's own default workflow. Configurable Workflow Management is not required.",
            "Execute, approve or refuse, and complete work inside that module.",
            "Report and audit only that business scope, then start the next cycle in the same module.",
        ],
        "modules": ["MOD-031", "MOD-023", "MOD-018", "MOD-036"],
        "scenarios": ["D", "E", "M"],
        "workflows": ["WF-00012", "WF-00018", "WF-00149", "WF-00150", "WF-00151"],
    },
    "integrated": {
        "title": "Integrated-suite customer",
        "summary": "The customer activates several modules and uses an optional integration only when both sides are active. An integrated suite is still not a purchase of all 59 modules.",
        "steps": [
            "Onboard the customer, create the tenant, and create each business that will operate.",
            "Activate the entitled modules for each business. A hotel business and a restaurant business may activate different sets.",
            "Configure business-specific roles and workflows. One business may run several workflow definitions.",
            "Execute the activated operations, and connect modules only where the dependency is required or the customer turns the optional integration on.",
            "Keep hotel requests, restaurant settlement, and generic tasks under their owning modules.",
            "Report inside each permitted business. Consolidated reporting requires the grant.",
            "Start the next operational cycle for the modules that remain active.",
        ],
        "modules": ["MOD-050", "MOD-001", "MOD-017", "MOD-023", "MOD-041", "MOD-040"],
        "scenarios": ["A", "B", "G", "H", "L", "M", "N"],
        "workflows": ["WF-00001", "WF-00152", "WF-00153", "XWF-0004"],
    },
}


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content if content.endswith("\n") else content + "\n")


def source(diagram_id: str, body: str) -> None:
    write(OUT / "diagrams" / "sources" / f"{diagram_id}.mmd", body.strip() + "\n")


BUNDLES = [
    {"id": "R3B-001", "name": "Hotel operations", "members": ["MOD-001", "MOD-002", "MOD-003", "MOD-004", "MOD-005", "MOD-006", "MOD-039"]},
    {"id": "R3B-002", "name": "Hotel commercial", "members": ["MOD-007", "MOD-008", "MOD-009", "MOD-010", "MOD-011", "MOD-012"]},
    {"id": "R3B-003", "name": "Guest experience", "members": ["MOD-013", "MOD-014", "MOD-015", "MOD-016", "MOD-045"]},
    {"id": "R3B-004", "name": "Restaurant and outlets", "members": ["MOD-017", "MOD-018", "MOD-019", "MOD-020", "MOD-021", "MOD-022"]},
    {"id": "R3B-005", "name": "Hotel finance and supply", "members": ["MOD-036", "MOD-037", "MOD-038", "MOD-040", "MOD-041", "MOD-042"]},
    {"id": "R3B-006", "name": "Multi-business operator", "members": ["DOM-10"]},
    {"id": "R3B-007", "name": "Horizontal operations", "members": ["MOD-013", "MOD-023", "MOD-024", "MOD-025", "MOD-029", "MOD-031", "MOD-032", "MOD-033", "MOD-034", "MOD-037", "MOD-027"]},
    {"id": "R3B-008", "name": "Software company operations", "members": ["MOD-023", "MOD-024", "MOD-025"]},
    {"id": "R3B-009", "name": "Specialist hospitality", "members": ["MOD-043", "MOD-044", "MOD-045", "MOD-047"]},
]

MBD = [
    ("MBD-001", "Whether a tenant is the customer organization, the contracting party, or a technical isolation boundary."),
    ("MBD-002", "Whether a business is a legal entity, an operating unit, a property, a brand, or a configurable business type."),
    ("MBD-003", "How parent companies, subsidiaries, branches, departments, and properties nest."),
    ("MBD-004", "Whether one employee may belong to several businesses with different roles, and which role applies to a cross-business task."),
    ("MBD-005", "Which master data is shared at tenant level and which data is isolated at business level."),
    ("MBD-006", "Whether a business may run several workflows of the same type, and whether a workflow may span businesses."),
    ("MBD-007", "Whether workflow templates are platform-supplied, business-supplied, or both."),
    ("MBD-008", "How consolidated reporting coexists with business-level and tenant-level data isolation."),
    ("MBD-009", "Whether module activation is per business, per tenant, or per commercial package."),
    ("MBD-010", "Whether industry-specific workflows are required defaults or optional templates."),
]

SCENARIOS = [
    {
        "id": "A",
        "title": "Tenant onboarding and multi-business creation",
        "summary": "An operator onboards a tenant and the tenant administrator creates more than one business.",
        "required": ["Onboard the tenant and record the initial administrator.", "Create the first business inside the tenant.", "Create a second business of a different type inside the same tenant."],
        "optional": ["Invite users after the businesses exist.", "Activate modules separately for each business."],
        "unresolved": ["MBD-001 tenant meaning remains proposed.", "MBD-002 business meaning remains proposed.", "MBD-009 packaging of activation remains proposed."],
        "diagram": """flowchart TD
  Start[Authorized operator starts onboarding]
  S1[Record the tenant and initial administrator]
  S2[Create the first business]
  D{Is the tenant active and the administrator authorized?}
  S3[Create a second business of another type]
  X[Refuse the request and audit]
  End[Both businesses exist inside one tenant]
  Start --> S1 --> D
  D -->|Yes| S2 --> S3 --> End
  D -->|No| X
""",
    },
    {
        "id": "B",
        "title": "Hotel and software company task workflows in one tenant",
        "summary": "One tenant operates a hotel and a software company. Each business keeps its own task workflow.",
        "required": ["Keep hotel tasks in the hotel business.", "Keep software tasks in the software business.", "Allow more than one workflow definition in a business."],
        "optional": ["Activate Configurable Workflow Management for a business that wants a custom path.", "Use the default task path when that product is absent."],
        "unresolved": ["MBD-006 cross-business workflow ownership remains proposed.", "MBD-010 industry defaults remain proposed."],
        "diagram": """flowchart LR
  Tenant[One tenant]
  Hotel[Hotel business]
  Software[Software business]
  H1[Hotel housekeeping task workflow]
  H2[Hotel guest-request task workflow]
  S1[Software defect workflow]
  S2[Software delivery workflow]
  Tenant --> Hotel
  Tenant --> Software
  Hotel --> H1
  Hotel --> H2
  Software --> S1
  Software --> S2
""",
    },
    {
        "id": "C",
        "title": "Employee working in multiple businesses",
        "summary": "One employee belongs to two businesses and receives a different role in each.",
        "required": ["Record membership in each authorized business.", "Require the employee to select an authorized business context.", "Apply the role of the selected business."],
        "optional": ["Grant an explicit cross-business permission for a named action."],
        "unresolved": ["MBD-004 role selection remains proposed.", "MBD-005 shared employee master data remains proposed."],
        "diagram": """flowchart TD
  Start[Employee signs in]
  S1[Show authorized businesses]
  D{Is the selected business authorized?}
  Hotel[Use the hotel role and hotel permissions]
  Office[Use the corporate-office role and office permissions]
  X[Refuse the business context]
  Start --> S1 --> D
  D -->|Hotel| Hotel
  D -->|Office| Office
  D -->|No| X
""",
    },
    {
        "id": "D",
        "title": "Standalone Attendance Management",
        "summary": "Attendance clocks, corrects, and reports time without Hotel PMS, Payroll, or Task Management.",
        "required": ["Activate Attendance for the business.", "Use identity, roles, business context, notifications, audit, and reporting.", "Keep or import the minimum employee record when HRM is absent."],
        "optional": ["Export approved time to Payroll.", "Use schedule context from Workforce Scheduling."],
        "unresolved": ["Commercial standalone packaging is not approved.", "MBD-009 remains proposed."],
        "diagram": """flowchart TD
  Start[Employee opens attendance in the business]
  S1[Clock in or clock out]
  D{Is the clock event valid for this business?}
  S2[Store the attendance event]
  S3[Correct or approve time when required]
  X[Refuse the event and audit]
  End[Attendance report is available without PMS, payroll, or tasks]
  Start --> S1 --> D
  D -->|Yes| S2 --> S3 --> End
  D -->|No| X
""",
    },
    {
        "id": "E",
        "title": "Standalone Task Management on the default workflow",
        "summary": "Task Management creates, assigns, and completes work without Configurable Workflow Management.",
        "required": ["Activate Task Management.", "Use business task types, statuses, and assignment.", "Apply the task-type approval flag on the default path."],
        "optional": ["Replace the default path with a published workflow when Configurable Workflow Management is activated.", "Use HR employee records when HRM is purchased."],
        "unresolved": ["DEP-0009 is optional. Absence of Configurable Workflow Management does not block tasks."],
        "diagram": """flowchart TD
  Start[Authorized user creates a task]
  S1[Assign the task in the business]
  D{Does the task type require approval?}
  S2[Complete the task]
  S3[Approver approves or rejects]
  X[Refuse an unauthorized task action]
  Start --> S1 --> D
  D -->|No| S2
  D -->|Yes| S3
  S1 -->|Wrong business| X
""",
    },
    {
        "id": "F",
        "title": "Custom workflow execution and version management",
        "summary": "A business customizes a template, publishes a version, runs instances, and later publishes a new version.",
        "required": ["Keep the definition lifecycle separate from the instance lifecycle.", "Publish a version before new instances use it.", "Keep an in-flight instance on the version it started."],
        "optional": ["Start from a platform template or a business template."],
        "unresolved": ["MBD-007 template authority remains proposed.", "MBD-006 remains proposed."],
        "diagram": """flowchart TD
  T[Create or copy a template]
  C[Customize stages for the business]
  P[Publish a version]
  I[Start an instance]
  R[Reject, escalate, or rework the instance]
  N[Publish a later version]
  D[Deactivate the definition for new instances]
  T --> C --> P --> I --> R
  P --> N
  N --> D
""",
    },
    {
        "id": "G",
        "title": "Hotel reservation through guest checkout",
        "summary": "A property reserves, assigns, checks in, and checks out a guest. Checkout readiness is decided after check-in.",
        "required": ["Create the reservation.", "Assign a room.", "Check the guest in.", "Decide whether the stay is ready for checkout.", "Check the guest out."],
        "optional": ["Post folio charges.", "Take a payment."],
        "unresolved": ["Express checkout rules remain proposed where the specification says so."],
        "diagram": """flowchart TD
  Start[Reservation agent starts]
  S1[Create reservation]
  S2[Assign room]
  S3[Check in]
  D{Is the stay ready for checkout?}
  S4[Check out]
  X[Refuse checkout and audit]
  Start --> S1 --> S2 --> S3 --> D
  D -->|Yes| S4
  D -->|No| X
""",
    },
    {
        "id": "H",
        "title": "Checkout through housekeeping, inspection, maintenance, and room release",
        "summary": "After checkout the room is cleaned, inspected, and released only when inspection passes and no blocking restriction remains.",
        "required": ["Release the departed room to housekeeping.", "Clean the room.", "Inspect the cleaned room.", "Return a failed inspection to rework.", "Release the room after a passed inspection."],
        "optional": ["Create a maintenance work order from a finding.", "Restrict the room while maintenance requires it."],
        "unresolved": ["Inspection policy details remain as specified in the housekeeping draft."],
        "diagram": """flowchart TD
  Start[Guest checked out]
  S1[Create the cleaning task]
  S2[Clean the room]
  S3[Inspect the room]
  D{Did inspection pass?}
  S4[Release the room]
  R[Return the room to cleaning rework]
  Start --> S1 --> S2 --> S3 --> D
  D -->|Yes| S4
  D -->|No| R --> S2
""",
    },
    {
        "id": "I",
        "title": "Guest service request through assignment, escalation, and resolution",
        "summary": "A guest request is recorded, assigned, escalated when overdue, and resolved.",
        "required": ["Record the request in the property business.", "Assign a department.", "Complete the work.", "Record the outcome."],
        "optional": ["Escalate an overdue request.", "Refer maintenance work when the request requires it."],
        "unresolved": ["Escalation timing remains a configurable or proposed policy where the specification says so."],
        "diagram": """flowchart TD
  Start[Record the guest request]
  S1[Assign the department]
  D{Is the request overdue?}
  S2[Escalate the request]
  S3[Complete the work]
  End[Record resolution]
  Start --> S1 --> D
  D -->|Yes| S2 --> S3 --> End
  D -->|No| S3 --> End
""",
    },
    {
        "id": "J",
        "title": "Recruitment through payroll",
        "summary": "A business hires, onboards, records attendance and leave, schedules work, and runs payroll.",
        "required": ["Post the job and collect intake.", "Onboard the employee.", "Record attendance.", "Record leave when requested.", "Publish the schedule.", "Run payroll for the payroll scope."],
        "optional": ["Each people module may be activated without the others where the specification allows a fallback."],
        "unresolved": ["Payroll statutory rules are not decided in this presentation.", "MBD-005 remains proposed for shared employee data."],
        "diagram": """flowchart TD
  S1[Recruit and hire]
  S2[Onboard the employee]
  S3[Record attendance]
  S4[Decide leave]
  S5[Publish the schedule]
  S6[Run payroll]
  S1 --> S2 --> S3 --> S4 --> S5 --> S6
""",
    },
    {
        "id": "K",
        "title": "Software project planning through delivery",
        "summary": "A software business plans a project, executes tasks, reviews work, and delivers.",
        "required": ["Create the project in the owning business.", "Create and assign tasks.", "Review completed work.", "Record delivery."],
        "optional": ["Use a custom workflow when Configurable Workflow Management is active.", "Use the default task approval flag otherwise."],
        "unresolved": ["Testing and delivery workflow detail remains proposed where competitor evidence is incomplete."],
        "diagram": """flowchart TD
  S1[Plan the project]
  S2[Create and assign tasks]
  S3[Execute the work]
  D{Does the review accept the work?}
  S4[Record delivery]
  R[Return the work for rework]
  S1 --> S2 --> S3 --> D
  D -->|Yes| S4
  D -->|No| R --> S3
""",
    },
    {
        "id": "L",
        "title": "Procurement through receiving, inventory, and supplier payable",
        "summary": "A buyer orders goods, the storekeeper receives them, inventory changes, and accounting records the payable.",
        "required": ["Create and approve the purchase order.", "Record goods received.", "Update stock when inventory is active.", "Record the supplier payable without paying it."],
        "optional": ["Inventory may be inactive, in which case the receipt is recorded and stock is left unchanged.", "Accounting may be inactive."],
        "unresolved": ["Accounts payable procedure FSEED-057 remains unresolved."],
        "diagram": """flowchart TD
  S1[Create and approve the purchase order]
  S2[Record goods received]
  D{Is inventory active?}
  S3[Increase stock]
  S4[Leave stock unchanged]
  S5[Record the unpaid supplier payable]
  S1 --> S2 --> D
  D -->|Yes| S3 --> S5
  D -->|No| S4 --> S5
""",
    },
    {
        "id": "M",
        "title": "Restaurant service through kitchen and billing",
        "summary": "Restaurant service opens, the kitchen prepares the ticket, and settlement stays on the restaurant record unless an optional folio integration is used.",
        "required": ["Open the service period.", "Seat the table or open the order.", "Send the kitchen ticket.", "Mark the ticket prepared.", "Settle or leave settlement pending on the restaurant record."],
        "optional": ["Post the charge to a hotel folio when that integration is active.", "Take payment through point of sale."],
        "unresolved": ["Hotel PMS is not required for restaurant service."],
        "diagram": """flowchart TD
  S1[Open restaurant service]
  S2[Seat the table]
  S3[Send the kitchen ticket]
  S4[Mark the ticket prepared]
  D{Is optional folio posting requested and available?}
  S5[Post to the folio]
  S6[Settle on the restaurant record]
  S1 --> S2 --> S3 --> S4 --> D
  D -->|Yes| S5
  D -->|No| S6
""",
    },
    {
        "id": "N",
        "title": "Authorized consolidated reporting across businesses",
        "summary": "A requester sees business results for permitted businesses and consolidated results only with a grant.",
        "required": ["Limit ordinary reports to the permitted business.", "Return consolidated results only when the grant exists.", "Refuse an unauthorized consolidated request."],
        "optional": ["A parent-level manager may hold the grant for named businesses."],
        "unresolved": ["MBD-008 remains proposed."],
        "diagram": """flowchart TD
  Start[Requester asks for a report]
  D{Is this a consolidated request?}
  B[Return only the permitted business results]
  G{Does the requester hold the consolidated grant?}
  C[Return the authorized consolidated results]
  X[Refuse the unauthorized consolidated request]
  Start --> D
  D -->|No| B
  D -->|Yes| G
  G -->|Yes| C
  G -->|No| X
""",
    },
]


def official_source(source_type: str) -> bool:
    lowered = source_type.lower()
    return lowered.startswith("official") or lowered == "api documentation"


def feature_origin(note: str) -> str:
    if "Origin:" not in note:
        return ""
    return note.split("Origin:", 1)[1].split(".", 1)[0].strip()


def unique_registered_product(company_name: str, product_name: str, companies: dict, products: dict) -> str:
    if not company_name or not product_name:
        return ""
    matches = []
    for product in products.values():
        company = companies.get(product.get("company_id", ""), {})
        if product.get("product_name") == product_name and company.get("display_name") == company_name:
            matches.append(product["product_id"])
    return matches[0] if len(matches) == 1 else ""


def competitor_key(item: dict) -> str:
    if item.get("browse_key"):
        return item["browse_key"]
    if item.get("product_id"):
        return item["product_id"]
    company = item.get("company_name") or ""
    product = item.get("product_name") or ""
    if company or product:
        return "name:" + company + "|" + product
    return ""


def research_for_workflow(workflow, trace_rows, companies, products, sources, claims, capabilities, evidence_by_claim, features_by_id, requirements_by_id):
    references = []
    product_keys = set()
    pending = []
    for trace in trace_rows:
        feature = features_by_id.get(trace.get("feature_id", ""), {})
        requirement = requirements_by_id.get(trace.get("requirement_id", ""), {})
        note = feature.get("notes", "")
        item = {
            "trace_id": trace["trace_id"],
            "rationale_type": trace["rationale_type"],
            "feature_id": trace.get("feature_id", ""),
            "feature_name": feature.get("feature_name", ""),
            "feature_status": feature.get("verification_status", ""),
            "feature_origin": feature_origin(note),
            "feature_note": note,
            "requirement_id": trace.get("requirement_id", ""),
            "requirement_statement": requirement.get("requirement_statement", ""),
            "requirement_status": requirement.get("verification_status", ""),
            "company_id": trace.get("company_id", "") if trace["rationale_type"] == "competitor_evidence" else "",
            "company_name": "",
            "product_id": trace.get("product_id", "") if trace["rationale_type"] == "competitor_evidence" else "",
            "product_name": "",
            "identity_basis": "",
            "capability_id": trace.get("discovered_capability_id", "") if trace["rationale_type"] == "competitor_evidence" else "",
            "capability": "",
            "claim_id": trace.get("claim_id", "") if trace["rationale_type"] == "competitor_evidence" else "",
            "claim_statement": "",
            "claim_status": "",
            "source_id": trace.get("source_id", "") if trace["rationale_type"] == "competitor_evidence" else "",
            "source_title": "",
            "source_url": "",
            "source_type": "",
            "source_status": "",
            "document_section": "",
            "evidence_id": "",
            "retrieval_status": "",
            "influence": "",
        }
        if trace["rationale_type"] == "stakeholder_requirement":
            item["influence"] = (
                "Trace " + trace["trace_id"] + " records "
                + (trace.get("requirement_id") or "this requirement")
                + " as a stakeholder requirement. The trace names no competitor company, product, claim, or source."
            )
            if note:
                item["influence"] += " Feature note: " + note
            references.append(item)
            continue
        source = sources.get(trace.get("source_id", ""))
        claim = claims.get(trace.get("claim_id", "")) if trace.get("claim_id") else None
        if item["company_id"] and item["company_id"] in companies:
            item["company_name"] = companies[item["company_id"]]["display_name"]
            item["identity_basis"] = "trace"
        elif source and source.get("company_name"):
            item["company_name"] = source["company_name"]
            item["identity_basis"] = "source record"
        if item["product_id"] and item["product_id"] in products:
            item["product_name"] = products[item["product_id"]]["product_name"]
            if not item["identity_basis"]:
                item["identity_basis"] = "trace"
        elif source and source.get("product_name"):
            item["product_name"] = source["product_name"]
            if item["identity_basis"] != "trace":
                item["identity_basis"] = item["identity_basis"] or "source record"
        if item["product_id"]:
            item["browse_key"] = item["product_id"]
        else:
            matched = unique_registered_product(item["company_name"], item["product_name"], companies, products)
            if matched:
                item["browse_key"] = matched
                item["browse_note"] = (
                    "The source record names this company and product. Exactly one product register entry has those names. "
                    "The trace itself does not record a product identifier."
                )
            else:
                item["browse_key"] = competitor_key(item)
        key = competitor_key(item)
        if key:
            product_keys.add(key)
        capability = capabilities.get(item["capability_id"]) if item["capability_id"] else None
        if capability:
            item["capability"] = capability.get("capability_description") or capability.get("vendor_term", "")
        if claim:
            item["claim_statement"] = claim.get("claim_statement", "")
            item["claim_status"] = claim.get("verification_status", "")
        if source:
            item["source_title"] = source.get("source_title", "")
            item["source_url"] = source.get("source_url", "")
            item["source_type"] = source.get("source_type", "")
            item["source_status"] = source.get("verification_status", "")
        evidence_rows = evidence_by_claim.get(item["claim_id"], []) if item["claim_id"] else []
        chosen = next((row for row in evidence_rows if row.get("source_id") == item["source_id"]), None)
        if chosen:
            item["evidence_id"] = chosen.get("evidence_id", "")
            item["document_section"] = chosen.get("chapter_or_section") or chosen.get("passage_locator", "")
            item["retrieval_status"] = chosen.get("retrieval_status", "")
            if chosen.get("exact_url"):
                item["source_url"] = chosen["exact_url"]
            if chosen.get("document_title"):
                item["source_title"] = chosen["document_title"]
        reasons = []
        if not item["claim_id"]:
            reasons.append("the trace names no evidence claim")
        elif claim is None:
            reasons.append("claim " + item["claim_id"] + " is not in the claim register")
        elif claim.get("verification_status") != "VERIFIED":
            reasons.append("claim status is " + claim.get("verification_status", "unrecorded"))
        if not source:
            reasons.append("the trace names no source record")
        else:
            if not official_source(source.get("source_type", "")):
                reasons.append("source type is " + source.get("source_type", "unrecorded"))
            if source.get("verification_status") != "VERIFIED":
                reasons.append("source status is " + source.get("verification_status", "unrecorded"))
            if not item["source_url"]:
                reasons.append("no documentation URL is recorded")
        if chosen is None:
            reasons.append("no claim-source evidence row is recorded for this claim")
        elif chosen.get("retrieval_status") != "retrieved":
            reasons.append("evidence retrieval is " + chosen.get("retrieval_status", "unrecorded"))
        if not item["product_id"]:
            reasons.append("the trace names no product identifier")
        if not item["company_name"] or not item["product_name"]:
            reasons.append("company or product is not named on the trace or its source record")
        if reasons:
            pending.append(trace["trace_id"] + ": " + "; ".join(reasons))
        influence = "Trace " + trace["trace_id"] + " links " + (trace.get("requirement_id") or "the requirement")
        if item["product_name"]:
            influence += " to " + item["product_name"]
            if item["company_name"]:
                influence += " (" + item["company_name"] + ")"
        elif item["source_id"]:
            influence += " to source " + item["source_id"]
        if item["claim_id"]:
            influence += " through claim " + item["claim_id"]
        influence += "."
        if item["identity_basis"] == "source record":
            influence += " Company and product names are taken from the source record because the trace does not record those identifiers."
        if item["feature_origin"]:
            influence += " The feature note records the origin as " + item["feature_origin"] + "."
        if claim and claim.get("claim_statement"):
            influence += " The claim states: " + claim["claim_statement"]
        elif note:
            influence += " Feature note: " + note
        item["influence"] = influence
        references.append(item)

    labels = []
    claim_statuses = {item["claim_status"] for item in references if item["claim_status"]}
    feature_statuses = {item["feature_status"] for item in references if item["feature_status"]}
    requirement_statuses = {item["requirement_status"] for item in references if item["requirement_status"]}
    notes = " ".join(item["feature_note"] for item in references)
    origins = {item["feature_origin"] for item in references if item["feature_origin"]}
    if "VERIFIED" in claim_statuses:
        labels.append("Competitor-supported functionality")
    if (
        "PARTIALLY VERIFIED" in claim_statuses
        or "PARTIALLY VERIFIED" in feature_statuses
        or "PARTIALLY VERIFIED" in requirement_statuses
    ):
        labels.append("Partially supported functionality")
    if len(product_keys) > 1:
        labels.append("Workflows synthesized from multiple products")
    if "proposed" in origins or "original mandate seed" in notes.lower() or "specified as proposed" in notes.lower():
        labels.append("Original workzenX proposals")
    if any(item["rationale_type"] == "stakeholder_requirement" for item in references) or "stakeholder-requested" in origins or "stakeholder-requested" in notes.lower():
        labels.append("Stakeholder requirements")
    competitor_refs = [item for item in references if item["rationale_type"] == "competitor_evidence"]
    if pending or not competitor_refs or any(status != "VERIFIED" for status in claim_statuses):
        labels.append("Evidence pending")
    if not labels:
        labels.append("Evidence pending")
    further_reasons = list(pending)
    if not competitor_refs:
        further_reasons.append("No competitor evidence trace is recorded for this workflow.")
    if "Partially supported functionality" in labels:
        further_reasons.append("At least one linked claim, feature, or requirement is partially verified.")
    return {
        "labels": labels,
        "references": references,
        "product_keys": sorted(product_keys),
        "supported_requirements": list(dict.fromkeys(item["requirement_id"] for item in references if item["requirement_id"])),
        "supported_features": list(dict.fromkeys(item["feature_id"] for item in references if item["feature_id"])),
        "step_note": "The research records do not assign a claim to an individual workflow step. Evidence is recorded against the traced requirements and features. Each operational step is listed so the gap is visible.",
        "pending_reasons": pending,
        "further_research": bool(further_reasons),
        "further_reasons": further_reasons,
    }


def scenario_workflow_map() -> dict[str, list[str]]:
    mapping = {scenario["id"]: [] for scenario in SCENARIOS}

    def add(scenario_ids: list[str], workflow_ids: list[str]) -> None:
        for scenario_id in scenario_ids:
            for workflow_id in workflow_ids:
                if workflow_id not in mapping[scenario_id]:
                    mapping[scenario_id].append(workflow_id)

    for stage in MASTER_FLOW["stages"]:
        add(stage["scenarios"], stage["workflows"])
    add(MASTER_FLOW["standalone"]["scenarios"], MASTER_FLOW["standalone"]["workflows"])
    add(MASTER_FLOW["integrated"]["scenarios"], MASTER_FLOW["integrated"]["workflows"])
    return mapping


def competitor_index(workflow_rows: list[dict], companies: dict, products: dict) -> list[dict]:
    grouped: dict[str, dict] = {}
    for workflow in workflow_rows:
        for item in workflow["research"]["references"]:
            if item["rationale_type"] != "competitor_evidence":
                continue
            key = competitor_key(item)
            if not key:
                continue
            entry = grouped.setdefault(key, {
                "key": key,
                "company_id": item["company_id"],
                "company_name": item["company_name"],
                "product_id": item["product_id"] or (key if key.startswith("PR-") else ""),
                "product_name": item["product_name"],
                "identity_basis": item["identity_basis"],
                "source_only_traces": [],
                "modules": [],
                "features": [],
                "workflows": [],
                "capabilities": [],
                "sources": [],
            })
            if workflow["module_id"] not in entry["modules"]:
                entry["modules"].append(workflow["module_id"])
            if item["feature_id"] and item["feature_id"] not in entry["features"]:
                entry["features"].append(item["feature_id"])
            if workflow["workflow_id"] not in entry["workflows"]:
                entry["workflows"].append(workflow["workflow_id"])
            if item["capability"] and item["capability"] not in entry["capabilities"]:
                entry["capabilities"].append(item["capability"])
            if item["source_url"] and item["source_url"] not in entry["sources"]:
                entry["sources"].append(item["source_url"])
            if not item["product_id"] and item["trace_id"] not in entry["source_only_traces"]:
                entry["source_only_traces"].append(item["trace_id"])
    rows = []
    for entry in grouped.values():
        if entry["product_id"] and entry["product_id"] in products:
            product = products[entry["product_id"]]
            entry["product_name"] = entry["product_name"] or product["product_name"]
            entry["company_id"] = entry["company_id"] or product.get("company_id", "")
        if entry["company_id"] and entry["company_id"] in companies:
            entry["company_name"] = entry["company_name"] or companies[entry["company_id"]]["display_name"]
        entry["modules"].sort()
        entry["features"].sort()
        entry["workflows"].sort()
        rows.append(entry)
    rows.sort(key=lambda row: ((row["company_name"] or "").lower(), (row["product_name"] or "").lower(), row["key"]))
    return rows


def recorded_urls(sources: dict, evidence_by_claim: dict) -> set[str]:
    urls = {row["source_url"] for row in sources.values() if row.get("source_url")}
    for rows in evidence_by_claim.values():
        for row in rows:
            if row.get("exact_url"):
                urls.add(row["exact_url"])
    return urls


def validate_research(workflow_rows, traces, claims, sources, companies, products, urls) -> list[str]:
    problems = []
    if len(workflow_rows) != 197:
        problems.append("workflow count is " + str(len(workflow_rows)))
    trace_ids = {row["trace_id"] for row in traces}
    for workflow in workflow_rows:
        research = workflow.get("research") or {}
        references = research.get("references") or []
        if len(references) != len(workflow.get("traces") or []):
            problems.append(workflow["workflow_id"] + " reference count does not match its traces")
        for item in references:
            if item["trace_id"] not in trace_ids:
                problems.append(item["trace_id"] + " is not a recorded trace")
            if item["rationale_type"] == "stakeholder_requirement":
                if item["company_name"] or item["product_name"] or item["claim_id"] or item["source_url"]:
                    problems.append(item["trace_id"] + " stakeholder reference names competitor evidence")
                continue
            if item["claim_id"] and item["claim_id"] not in claims:
                problems.append(item["trace_id"] + " claim is not recorded")
            if item["source_id"] and item["source_id"] not in sources:
                problems.append(item["trace_id"] + " source is not recorded")
            if item["company_id"] and item["company_id"] not in companies:
                problems.append(item["trace_id"] + " company is not recorded")
            if item["product_id"] and item["product_id"] not in products:
                problems.append(item["trace_id"] + " product is not recorded")
            if item["source_url"] and item["source_url"] not in urls:
                problems.append(item["trace_id"] + " URL is not a recorded source or evidence URL")
            if item["company_id"] and item["company_name"] and companies[item["company_id"]]["display_name"] != item["company_name"]:
                problems.append(item["trace_id"] + " company name does not match the company register")
            if item["product_id"] and item["product_name"] and products[item["product_id"]]["product_name"] != item["product_name"]:
                problems.append(item["trace_id"] + " product name does not match the product register")
    return problems


def coverage_report(workflow_rows: list[dict]) -> str:
    further = [row for row in workflow_rows if row["research"]["further_research"]]
    label_counts: dict[str, int] = {}
    for row in workflow_rows:
        for label in row["research"]["labels"]:
            label_counts[label] = label_counts.get(label, 0) + 1
    lines = [
        "# Reference coverage report",
        "",
        "This report uses the existing Phase 0–5 trace, claim, source, company, and product registers. It does not add evidence.",
        "",
        f"Workflows checked: {len(workflow_rows)}.",
        f"Workflows that require further research: {len(further)}.",
        f"Workflows with no further-research flag: {len(workflow_rows) - len(further)}.",
        "",
        "## Label counts",
        "",
    ]
    for label, count in label_counts.items():
        lines.append(f"- {label}: {count}")
    lines.extend(["", "## Workflows that require further research", ""])
    for row in further:
        lines.append(f"### {row['workflow_id']} {row['workflow_name']}")
        lines.append("")
        lines.append("Labels: " + "; ".join(row["research"]["labels"]) + ".")
        lines.append("")
        for reason in row["research"]["further_reasons"]:
            lines.append("- " + reason)
        lines.append("")
    return "\n".join(lines)


def spec_line(text: str) -> str:
    match = re.search(r"^Status:\s*(.+)$", text, re.M)
    return match.group(1).strip() if match else ""


def module_scope(text: str, module: dict[str, str]) -> str:
    scoped = bullet(text, "Functional scope")
    if scoped:
        return scoped
    purpose = bullet(text, "Business purpose")
    return purpose or module["notes"]


def module_spec(module_id: str) -> str:
    matches = list((ROOT / "04_module_specifications").glob(f"{module_id}-*.md"))
    return matches[0].read_text() if matches else ""


def workflow_doc(workflow_id: str) -> Path:
    matches = list((ROOT / "05_workflows").rglob(f"{workflow_id}-*.md")) + list((ROOT / "05_workflows").rglob(f"{workflow_id}.md"))
    if not matches:
        raise SystemExit(f"missing workflow document {workflow_id}")
    return matches[0]


def use_case_doc(use_case_id: str) -> str:
    path = ROOT / "06_use_cases" / "catalog" / f"{use_case_id}.md"
    return path.read_text() if path.exists() else ""


def main() -> None:
    for folder in ["diagrams/sources", "diagrams/svg", "reports", "assets", "vendor"]:
        (OUT / folder).mkdir(parents=True, exist_ok=True)

    domains = read_csv("domains.csv")
    modules = read_csv("modules.csv")
    submodules = read_csv("submodules.csv")
    features = read_csv("features.csv")
    requirements = read_csv("functional_requirements.csv")
    workflows = read_csv("workflows.csv")
    use_cases = read_csv("use_cases.csv")
    rules = read_csv("business_rules.csv")
    dependencies = read_csv("module_dependencies.csv")
    traces = read_csv("requirements_traceability.csv")
    acceptance = read_csv("acceptance_criteria.csv")
    roles = read_csv("roles.csv")
    permissions = read_csv("permissions.csv")
    assignments = read_csv("role_permission_assignments.csv")
    companies = {row["company_id"]: row for row in read_csv("companies.csv")}
    products = {row["product_id"]: row for row in read_csv("products.csv")}
    sources = {row["source_id"]: row for row in read_csv("sources.csv")}
    claims = {row["claim_id"]: row for row in read_csv("evidence_claims.csv")}
    capabilities = {row["discovered_capability_id"]: row for row in read_csv("discovered_capabilities.csv")}
    evidence_by_claim: dict[str, list[dict[str, str]]] = {}
    for row in read_csv("claim_source_evidence.csv"):
        evidence_by_claim.setdefault(row["claim_id"], []).append(row)
    features_by_id = {row["feature_id"]: row for row in features}
    requirements_by_id = {row["requirement_id"]: row for row in requirements}

    module_rows = []
    for module in modules:
        spec = module_spec(module["module_id"])
        unresolved = section(spec, "## Unresolved decisions").replace("\n", " ")
        actors = []
        module_rows.append({
            **module,
            "purpose": bullet(spec, "Business purpose") or module["notes"],
            "scope": module_scope(spec, module),
            "standalone": bullet(spec, "Standalone product applicability") or module["standalone_viability_status"],
            "readiness": spec_line(spec) or module["specification_status"],
            "unresolved": unresolved,
            "actors": "",
        })

    traces_by_wf: dict[str, list[dict[str, str]]] = {}
    for trace in traces:
        if trace.get("workflow_id"):
            traces_by_wf.setdefault(trace["workflow_id"], []).append(trace)

    uc_text = {row["use_case_id"]: use_case_doc(row["use_case_id"]) for row in use_cases}
    workflow_rows = []
    for workflow in sorted(workflows, key=lambda row: row["workflow_id"]):
        path = workflow_doc(workflow["workflow_id"])
        text = path.read_text()
        blocks = mermaid_blocks(text)
        while len(blocks) < 3:
            blocks.append("flowchart TD\n  Missing[Diagram missing from source workflow]\n")
        kinds = ["flowchart", "swimlane", "state"]
        for kind, block in zip(kinds, blocks[:3]):
            source(f"{workflow['workflow_id']}-{kind}", block)
        reqs = re.findall(r"FR-\d{6}", section(text, "## Related functional requirements") or text)
        related_ucs = [uc_id for uc_id, body in uc_text.items() if workflow["workflow_id"] in body]
        trace_rows = traces_by_wf.get(workflow["workflow_id"], [])
        actors_match = re.search(r"(?:Primary and supporting actors|Actors):\s*(.+)", text)
        objective = ""
        obj_match = re.search(r"Business objective:\s*(.+)", text)
        if obj_match:
            objective = obj_match.group(1).strip()
        unresolved = ""
        if "unresolved" in text.lower() or "MBD-" in text or "FSEED" in text:
            unresolved = "This workflow retains unresolved policy or proposed decisions from the source specification."
        mentioned = [
            item for item in dict.fromkeys(re.findall(r"(?:WF-\d{5}|XWF-\d{4})", text))
            if item != workflow["workflow_id"]
        ]
        workflow_rows.append({
            **workflow,
            "objective": objective or workflow["workflow_name"],
            "actors": actors_match.group(1).strip() if actors_match else "",
            "start_event": line_field(text, "Trigger"),
            "preconditions": line_field(text, "Preconditions"),
            "operational_steps": bullets(section(text, "## Normal flow")),
            "decisions": prose(section(text, "## Decision and conditional path")),
            "successful_end": section(text, "## Expected outcome").replace("\n", " ").strip(),
            "alternative_ends": prose(section(text, "## Alternative flow") + "\n" + section(text, "## Exception flow")),
            "alternative_flow": prose(section(text, "## Alternative flow")),
            "exception_flow": prose(section(text, "## Exception flow")),
            "state_transitions": prose(section(text, "## Entity state transitions")),
            "output": section(text, "## Postconditions").replace("\n", " ").strip(),
            "next_workflows": mentioned,
            "requirements": list(dict.fromkeys(reqs)),
            "use_cases": related_ucs,
            "traces": [row["trace_id"] for row in trace_rows],
            "trace_requirements": [row["requirement_id"] for row in trace_rows if row.get("requirement_id")],
            "unresolved": unresolved,
            "flowchart_source": blocks[0],
            "source_path": str(path.relative_to(ROOT)),
        })

    for workflow in workflow_rows:
        workflow["research"] = research_for_workflow(
            workflow,
            traces_by_wf.get(workflow["workflow_id"], []),
            companies,
            products,
            sources,
            claims,
            capabilities,
            evidence_by_claim,
            features_by_id,
            requirements_by_id,
        )

    scenario_workflows = scenario_workflow_map()
    competitors = competitor_index(workflow_rows, companies, products)
    research_problems = validate_research(
        workflow_rows, traces, claims, sources, companies, products, recorded_urls(sources, evidence_by_claim)
    )
    if research_problems:
        raise SystemExit("Research reference validation failed:\n" + "\n".join(research_problems[:40]))

    for module in module_rows:
        named = [row["actors"] for row in workflow_rows if row["module_id"] == module["module_id"] and row["actors"]]
        module["actors"] = named[0] if named else ""

    use_case_rows = []
    for use_case in use_cases:
        body = uc_text[use_case["use_case_id"]]
        summary = ""
        for line in body.splitlines():
            if line.startswith("- Trigger:"):
                summary = line.split(":", 1)[1].strip()
                break
        use_case_rows.append({
            **use_case,
            "summary": summary,
            "workflows": sorted(set(re.findall(r"(?:WF|XWF)-\d+", body))),
        })

    # Overview diagrams
    overview = ["flowchart TD", "  WZ[workzenX ecosystem]"]
    for domain in domains:
        overview.append(f"  {domain['domain_id'].replace('-', '')}[{domain['domain_id']} {domain['domain_name']}]")
        overview.append(f"  WZ --> {domain['domain_id'].replace('-', '')}")
    source("ECO-OVERVIEW", "\n".join(overview))

    for domain in domains:
        lines = ["flowchart TD", f"  {domain['domain_id'].replace('-', '')}[{domain['domain_id']} {domain['domain_name']}]"]
        for module in modules:
            if module["domain_id"] != domain["domain_id"]:
                continue
            node = module["module_id"].replace("-", "")
            lines.append(f"  {node}[{module['module_id']} {module['module_name']}]")
            lines.append(f"  {domain['domain_id'].replace('-', '')} --> {node}")
        source(domain["domain_id"], "\n".join(lines))
        source("DOM-" + domain["domain_id"], "\n".join(lines))

    for module in modules:
        lines = ["flowchart TD", f"  {module['module_id'].replace('-', '')}[{module['module_id']} {module['module_name']}]"]
        for sub in submodules:
            if sub["module_id"] != module["module_id"]:
                continue
            node = sub["submodule_id"].replace("-", "")
            lines.append(f"  {node}[{sub['submodule_id']} {sub['submodule_name']}]")
            lines.append(f"  {module['module_id'].replace('-', '')} --> {node}")
        source(module["module_id"], "\n".join(lines))

    for sub in submodules:
        lines = ["flowchart TD", f"  {sub['submodule_id'].replace('-', '')}[{sub['submodule_id']} {sub['submodule_name']}]"]
        for feat in features:
            if feat["submodule_id"] != sub["submodule_id"]:
                continue
            node = feat["feature_id"].replace("-", "")
            label = feat["feature_name"].replace("[", "(").replace("]", ")")
            lines.append(f"  {node}[{feat['feature_id']} {label}]")
            lines.append(f"  {sub['submodule_id'].replace('-', '')} --> {node}")
        source(sub["submodule_id"], "\n".join(lines))

    source("MODEL-TENANT", """flowchart TD
  Tenant[One tenant]
  Hotel[Hotel business]
  Software[Software company]
  Restaurant[Restaurant business]
  Retail[Retail business]
  Office[Corporate office]
  Tenant --> Hotel
  Tenant --> Software
  Tenant --> Restaurant
  Tenant --> Retail
  Tenant --> Office
  Hotel --> HD1[Hotel workflow definition]
  Hotel --> HD2[Second hotel workflow definition]
  Software --> SD1[Software workflow definition]
  HD1 --> HI1[Hotel workflow instance]
  HD1 --> HI2[Another hotel instance]
""")
    source("MODEL-SCOPE", """flowchart TD
  Ent[Tenant entitlement]
  Act[Business module activation]
  Role[Business-specific roles and permissions]
  Conf[Business configuration, task types, and approval policy]
  Shared[Shared platform services]
  Iso[Business data isolation]
  Cross[Authorized cross-business activity]
  Report[Consolidated reporting only with a grant]
  Ent --> Act --> Role --> Conf
  Shared --> Act
  Conf --> Iso
  Role --> Cross
  Iso --> Report
""")
    source("ENGINE-DEFINITION", """flowchart TD
  T[Create a template]
  C[Customize it for the business]
  S[Configure stages and transitions]
  A[Configure assignment rules]
  K[Configure conditions and approvals]
  P[Publish a version]
  V[Publish a later version]
  D[Deactivate the definition]
  T --> C --> S --> A --> K --> P --> V --> D
""")
    source("ENGINE-INSTANCE", """flowchart TD
  I[Create an instance from a published version]
  E[Execute the current stage]
  Q{What is the stage outcome?}
  N[Advance to the next stage]
  R[Reject and return for rework]
  X[Escalate]
  C[Complete the instance]
  Z[Cancel the instance]
  I --> E --> Q
  Q -->|Advance| N --> E
  Q -->|Reject| R --> E
  Q -->|Escalate| X --> E
  Q -->|Complete| C
  Q -->|Cancel| Z
""")
    source("ENGINE-CONCURRENT", """flowchart LR
  Tenant[One tenant]
  Business[One business]
  D1[Published definition A]
  D2[Published definition B]
  I1[Instance A1]
  I2[Instance A2]
  I3[Instance B1]
  Tenant --> Business
  Business --> D1
  Business --> D2
  D1 --> I1
  D1 --> I2
  D2 --> I3
""")
    dep_lines = ["flowchart LR", "  MOD023[MOD-023 Task Management]", "  MOD025[MOD-025 Configurable Workflow Management]", "  MOD023 -.->|optional default path remains| MOD025"]
    source("DEP-MAP", "\n".join(dep_lines + [
        "  ATT[MOD-031 Attendance]",
        "  PMS[MOD-001 Hotel PMS]",
        "  ATT -.->|not required| PMS",
    ]))
    for bundle in BUNDLES:
        lines = ["flowchart TD", f"  {bundle['id'].replace('-', '')}[{bundle['id']} {bundle['name']}]"]
        for member in bundle["members"]:
            node = member.replace("-", "")
            lines.append(f"  {node}[{member}]")
            lines.append(f"  {bundle['id'].replace('-', '')} --> {node}")
        source(bundle["id"], "\n".join(lines))
    standalone = [module for module in modules if module["standalone_viability_status"] == "viable_standalone_candidate"]
    stand_lines = ["flowchart TD", "  Root[Standalone commercial candidates]"]
    for module in standalone:
        node = module["module_id"].replace("-", "")
        stand_lines.append(f"  {node}[{module['module_id']} {module['module_name']}]")
        stand_lines.append(f"  Root --> {node}")
    source("STANDALONE", "\n".join(stand_lines))
    for scenario in SCENARIOS:
        source("SCENARIO-" + scenario["id"], scenario["diagram"])
    source("MASTER-FLOW", """flowchart TD
  Start[Customer onboarding]
  Tenant[Tenant creation]
  Biz[Multiple business creation]
  Ent[Module entitlement and activation]
  Rbac[RBAC configuration]
  Master[Master data and employee onboarding]
  Conf[Business-specific workflow configuration]
  Ops[Operational execution]
  Appr[Approvals and exception handling]
  Done[Transaction and task completion]
  Rep[Reporting, analytics and audit]
  Next[Next operational cycle]
  Start --> Tenant --> Biz --> Ent --> Rbac --> Master --> Conf --> Ops --> Appr --> Done --> Rep --> Next
  Next --> Ops
""")
    source("MASTER-STANDALONE", """flowchart TD
  Start[Customer onboarding and tenant creation]
  Biz[Create the business]
  Act[Activate the chosen module only]
  Ready[Configure roles and minimum master data]
  Ops[Run that module default workflow]
  End[Complete, report, and audit that scope]
  Next[Next cycle in the same module]
  Start --> Biz --> Act --> Ready --> Ops --> End --> Next --> Ops
""")
    source("MASTER-INTEGRATED", """flowchart TD
  Start[Customer onboarding and tenant creation]
  Biz[Create each operating business]
  Act[Activate the entitled modules for each business]
  Ready[Configure roles, master data, and business workflows]
  Ops[Run the activated operations]
  Link{Is an optional integration active on both sides?}
  Join[Use the optional integration]
  Own[Keep each record with its owning module]
  End[Report permitted businesses and audit]
  Next[Next operational cycle]
  Start --> Biz --> Act --> Ready --> Ops --> Link
  Link -->|Yes| Join --> End
  Link -->|No| Own --> End
  End --> Next --> Ops
""")

    payload = {
        "counts": {
            "domains": len(domains),
            "modules": len(modules),
            "business_modules": sum(1 for row in modules if row["functional_placement"] == "business_module"),
            "shared_services": sum(1 for row in modules if row["functional_placement"] == "shared_platform_service"),
            "submodules": len(submodules),
            "features": len(features),
            "workflows": len(workflows),
            "requirements": len(requirements),
            "use_cases": len(use_cases),
        },
        "domains": domains,
        "modules": module_rows,
        "submodules": submodules,
        "features": features,
        "requirements": requirements,
        "workflows": workflow_rows,
        "workflow_types": sorted({row["workflow_type"] for row in workflows}),
        "use_cases": use_case_rows,
        "rules": rules,
        "acceptance_criteria": acceptance,
        "traces": traces,
        "roles": roles,
        "permissions": permissions,
        "role_assignments": assignments,
        "vision": {
            "statement": "workzenX will be a comprehensive, modular, enterprise-grade, multi-tenant software ecosystem initially focused on the hospitality industry.",
            "principle": "Every major module must be designed as a complete, independently deployable, independently configurable, and independently marketable software solution while also being capable of seamless integration with the complete workzenX ecosystem.",
            "purchase": "A customer should be able to purchase one module, multiple modules, an industry-specific bundle, or the complete enterprise suite.",
            "boundary": "workzenX is hospitality-first, not hospitality-exclusive. Hotel PMS is not required for every customer.",
            "source": "Approved research mandate, product vision. This presentation does not approve implementation.",
        },
        "dependencies": dependencies,
        "bundles": BUNDLES,
        "mbd": [{"id": item[0], "question": item[1]} for item in MBD],
        "confirmed_model": [
            "One tenant may operate more than one business, including businesses of different types.",
            "A user may hold membership in more than one business inside the same tenant.",
            "A user who belongs to more than one business selects an authorized business context before business-scoped actions.",
            "Business-scoped records stay inside the authorized business unless an explicit grant allows otherwise.",
            "Consolidated reports are limited to a requester who holds the required grant.",
            "A business may operate more than one workflow. The baseline does not impose one workflow per tenant.",
            "Task Management remains operational on its default path when Configurable Workflow Management is not activated.",
        ],
        "scenarios": [
            {**{k: v for k, v in scenario.items() if k != "diagram"}, "workflow_ids": scenario_workflows[scenario["id"]]}
            for scenario in SCENARIOS
        ],
        "master_flow": MASTER_FLOW,
        "competitors": competitors,
        "reference_coverage": {
            "workflow_count": len(workflow_rows),
            "further_research_count": sum(1 for row in workflow_rows if row["research"]["further_research"]),
            "workflows": [
                {
                    "workflow_id": row["workflow_id"],
                    "workflow_name": row["workflow_name"],
                    "labels": row["research"]["labels"],
                    "further_research": row["research"]["further_research"],
                    "reasons": row["research"]["further_reasons"],
                }
                for row in workflow_rows
            ],
        },
    }
    write(OUT / "assets" / "data.js", "window.WZ = " + json.dumps(payload, ensure_ascii=False) + ";\n")
    write(OUT / "reports" / "REFERENCE_COVERAGE_REPORT.md", coverage_report(workflow_rows))
    write(OUT / "reports" / "REFERENCE_VALIDATION.md", "\n".join([
        "# Reference validation",
        "",
        f"Checked {len(workflow_rows)} workflows against the trace, claim, source, company, and product registers.",
        "Every displayed documentation URL is a recorded source URL or claim-source evidence URL.",
        "Stakeholder traces name no competitor company, product, claim, or source.",
        "No validation problem was recorded.",
        "",
    ]))

    vendor_src = Path("/tmp/wz-render/node_modules/mermaid/dist/mermaid.min.js")
    if vendor_src.exists():
        shutil.copy(vendor_src, OUT / "vendor" / "mermaid.min.js")

    write_docs(payload)
    print(json.dumps(payload["counts"]))


def write_docs(payload: dict) -> None:
    counts = payload["counts"]
    write(OUT / "WORKZENX_MASTER_ECOSYSTEM.md", "\n".join([
        "# workzenX master ecosystem",
        "",
        "Status: Draft management presentation. Not implementation approval.",
        "",
        f"The baseline contains {counts['domains']} domains, {counts['modules']} canonical modules, {counts['submodules']} submodules, and {counts['features']} features.",
        f"{counts['business_modules']} modules are business modules. {counts['shared_services']} modules are shared platform services.",
        "",
        "Open `index.html` and use the domain tree. The overview diagram shows domains only. Module, submodule, and feature detail is reached by drill-down.",
        "",
        "Industry solution bundles are a provisional commercial view. They do not change functional ownership. Hotel PMS is one industry bundle and is not required for every customer.",
        "",
        "Standalone commercial candidates are listed from `standalone_viability_status`. A candidate status is not packaging approval.",
        "",
        "## Domains",
        "",
        *[f"- {row['domain_id']} {row['domain_name']}: {row['definition']}" for row in payload["domains"]],
        "",
    ]))
    write(OUT / "WORKZENX_MULTI_BUSINESS_OPERATING_MODEL.md", "\n".join([
        "# workzenX multi-business operating model",
        "",
        "Status: Draft. Confirmed requirements are separated from proposed MBD decisions.",
        "",
        "One tenant may operate a hotel, a software company, a restaurant, a retail business, and a corporate office. Each business may hold several workflow definitions and several running instances. The model does not impose one workflow per tenant.",
        "",
        "## Confirmed requirements",
        "",
        *[f"- {item}" for item in payload["confirmed_model"]],
        "",
        "## Proposed MBD decisions",
        "",
        *[f"- {item['id']}: {item['question']} This remains proposed." for item in payload["mbd"]],
        "",
        "Tenant entitlement and business module activation are shown as separate controls. Business-specific roles, permissions, configurations, task types, and approval policies belong to the business. Shared platform services are not a substitute for those business controls.",
        "",
        "Employees may belong to more than one business. Shared versus business-specific data, and the exact cross-business grant model, remain subject to MBD-004 and MBD-005.",
        "",
    ]))
    dep_lines = [
        "# workzenX module dependency map",
        "",
        "Status: Draft. Required and optional dependencies are taken from the corrected dependency register.",
        "",
        "Shared platform services required for standalone operation are identity, roles, tenant and business context, module activation, notifications, audit, and reporting where the module specification names them.",
        "",
        "DEP-0009 is optional. If Configurable Workflow Management is absent, Task Management uses its default task path.",
        "",
        "| ID | Module | Depends on | Type | Fallback if absent |",
        "| --- | --- | --- | --- | --- |",
    ]
    for dep in payload["dependencies"]:
        dep_lines.append(f"| {dep['dependency_id']} | {dep['module_id']} | {dep['depends_on_id']} | {dep['dependency_type']} | {dep['fallback_if_absent']} |")
    write(OUT / "WORKZENX_MODULE_DEPENDENCY_MAP.md", "\n".join(dep_lines) + "\n")

    index = [
        "# workzenX visual workflow index",
        "",
        "Status: Draft. Each workflow keeps its identifier and links to requirements, specifications, and use cases in the viewer.",
        "",
        "| Workflow | Name | Type | Module |",
        "| --- | --- | --- | --- |",
    ]
    for workflow in payload["workflows"]:
        index.append(f"| {workflow['workflow_id']} | {workflow['workflow_name']} | {workflow['workflow_type']} | {workflow['module_id']} |")
    write(OUT / "WORKZENX_VISUAL_WORKFLOW_INDEX.md", "\n".join(index) + "\n")

    trace = [
        "# Traceability documentation",
        "",
        "The viewer links each workflow to the requirements named in the workflow document and to the requirement on its traceability records.",
        "",
        "Stage A retargeted split-workflow traces to the requirement that matches the workflow title. Historical trace identifiers were retained.",
        "",
    ]
    write(OUT / "WORKZENX_TRACEABILITY.md", "\n".join(trace))
    write(OUT / "EXECUTIVE_PRESENTATION_SUMMARY.md", "\n".join([
        "# Executive presentation summary",
        "",
        "workzenX starts at customer onboarding and tenant creation. Each operating cycle ends at reporting, analytics, and audit, then continues with the next cycle for the modules that customer activated.",
        "",
        "workzenX is presented here as a multi-business operating system of independent business modules and mandatory shared platform services. A customer does not purchase or execute all 59 modules.",
        "",
        "A customer may operate several businesses in one tenant. A hotel and a software company can run different task workflows at the same time. An employee can belong to more than one business with a different role in each.",
        "",
        "Attendance can operate without Hotel PMS, Payroll, or Task Management. Task Management can operate on its default workflow without Configurable Workflow Management.",
        "",
        "Hotel reservation, checkout, housekeeping, guest requests, restaurant service, procurement, and people operations are shown as end-to-end scenarios. Optional integrations and unresolved decisions are marked separately from required steps.",
        "",
        "MBD-001 through MBD-010 remain proposed. This package does not approve pricing, architecture, or implementation.",
        "",
    ]))
    write(OUT / "OPENING_AND_NAVIGATION.md", "\n".join([
        "# Opening and navigation",
        "",
        "Open `index.html` in a browser from this folder. No server and no internet connection are required.",
        "",
        "The first page is the Management View. It explains workzenX, the operating model, and the Master End-to-End Business Flow. Business Analyst and QA, and Developer, are separate views of the same records.",
        "Use the left tree to expand a domain, then a module, then a submodule.",
        "Search by name or canonical identifier such as `MOD-023`, `WF-00171`, or `FR-000355`.",
        "Open Workflows to filter by workflow type, industry grouping, or standalone candidate.",
        "Research references on a workflow stay collapsed in the Management View. Competitor research lists the existing systems named on the recorded traces.",
        "On a diagram, use zoom and fullscreen. Previous and next move between workflows.",
        "Print the current page from the browser. Navigation is hidden in the print layout.",
        "",
        "The yellow banner marks draft status. Proposed MBD decisions are labeled on the multi-business page.",
        "",
    ]))
    write(OUT / "README.md", (OUT / "OPENING_AND_NAVIGATION.md").read_text())


if __name__ == "__main__":
    main()
