#!/usr/bin/env python3
"""Build original-requirement registers from the actor-wise PDF extract.

The historical research baseline is not modified. Classifications follow the
advanced-research rules: a related module is not treated as coverage.
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXTRACT = Path("/tmp/wz-original-guide.txt")

# classification, module, submodule, feature, workflow, evidence, original_more_detailed
# feature may be blank when the canonical feature name is broader than the PDF field.

ROWS: list[dict] = []


def add(
    page: str,
    section: str,
    actor: str,
    kind: str,
    text: str,
    classification: str,
    module: str,
    submodule: str,
    feature: str,
    workflow: str,
    evidence: str,
    permission: str = "",
    scope: str = "",
    field: str = "",
    field_type: str = "",
    required: str = "",
    more_detail: str = "Yes",
) -> None:
    ROWS.append(
        {
            "page": page,
            "section": section,
            "actor": actor,
            "kind": kind,
            "text": text,
            "classification": classification,
            "module": module,
            "submodule": submodule,
            "feature": feature,
            "workflow": workflow,
            "evidence": evidence,
            "permission": permission,
            "scope": scope,
            "field": field,
            "field_type": field_type,
            "required": required,
            "more_detail": more_detail,
        }
    )


def main() -> None:
    if not EXTRACT.exists():
        raise SystemExit("PDF extract missing")

    # Global and technical conventions
    add("1", "Document use", "All", "audience", "The guide is written for backend, React web, Flutter mobile, QA, UI/UX, and solution architects.", "Retained", "MOD-057", "SUB-0081", "", "", "Historical audience remains valid. Later research did not replace the developer reading model.", more_detail="Yes")
    add("1", "Document use", "All", "structure", "Developers read Actor, Workspace, Activity, Screen, Fields, Validation, List, Dashboard, Workflow, Journey, and API.", "Partially covered", "MOD-057", "SUB-0081", "", "", "Later research used scenarios and modules. It did not keep this actor-to-API reading order as a specification structure.")
    add("1", "Backend rule", "All", "technical convention", "Laravel is authoritative for tenant isolation, RBAC, workflow state, and validation.", "Requires stakeholder clarification", "", "", "", "", "Historical technical-stack assumption. Later research did not approve a production architecture. The rule is preserved as a historical requirement, not as an approved architecture.")
    add("1", "Web rule", "All", "technical convention", "The web client is React, TypeScript, and Ant Design, with ordinary CRUD generated from metadata JSON.", "Requires stakeholder clarification", "", "", "", "", "Historical web-stack assumption. Not an approved future architecture decision.")
    add("1", "Mobile rule", "All", "technical convention", "The mobile client is Flutter, with a role-aware operational experience and dedicated workflow screens.", "Requires stakeholder clarification", "MOD-059", "SUB-0083", "FEAT-00022", "", "Historical mobile-stack assumption. Localization and mobile access remain MOD-059. Flutter is not an approved architecture decision.")
    add("2", "How developers should read this guide", "All", "reading model", "Start from the actor, not from the database table. Each actor sees only the activities required for the job.", "Enhanced through research", "MOD-049", "SUB-0073", "FEAT-00013", "", "Later access research added five separate controls. The actor-first reading rule remains required.", more_detail="No")
    add("2", "How developers should read this guide", "All", "permission", "Each activity states the required action and data scope.", "Partially covered", "MOD-049", "SUB-0073", "FEAT-00013", "", "Role and scope rules exist. The PDF permission codes and named scopes are absent from later research.")
    add("2", "How developers should read this guide", "All", "validation", "The client validates, and the server revalidates.", "Partially covered", "MOD-048", "SUB-0072", "", "", "Server authority is stated in later research. Field-level revalidation rules from the PDF were not specified.")
    add("2", "How developers should read this guide", "All", "audit", "Each activity states which changes and actions must be traceable.", "Partially covered", "MOD-053", "SUB-0077", "", "", "MOD-053 covers audit of access, entitlement, activation, and operational changes. Per-activity audit fields are not specified.")
    add("2", "How developers should read this guide", "All", "offline", "Each activity states what must refresh, invalidate, or sync.", "Previously deferred", "MOD-059", "SUB-0083", "", "", "Data, integration, and offline behavior were marked not started. The PDF offline and cache rules remain original requirements.")

    conventions = [
        ("text", "Short free text. Web Ant Design Input. Mobile TextFormField."),
        ("textarea", "Descriptions, notes, and reasons. Web TextArea. Mobile multiline field."),
        ("number/decimal", "Quantity, score, or reading. Decimal rules are server-side."),
        ("select", "Controlled enumeration or reference."),
        ("remote select", "Server-filtered site, employee, asset, or reference data."),
        ("multi-select", "Assignees, roles, scopes, or participants."),
        ("date/datetime", "Store UTC. Display the user or site timezone."),
        ("switch", "Boolean configuration."),
        ("upload", "Evidence or document. File policy applies. Mobile camera, gallery, or file picker."),
        ("scanner", "Resolve public asset or location identifiers. Mobile QR or barcode scanner."),
        ("workflow action", "Never an editable arbitrary status dropdown. Web button or modal. Mobile bottom action sheet."),
        ("dynamic checklist", "Required responses are enforced before the transition."),
    ]
    for name, meaning in conventions:
        add("2", "Global field and UI conventions", "All", "field convention", f"{name}: {meaning}", "Missing", "MOD-057", "SUB-0081", "", "", "Later research did not specify field types, client controls, or server revalidation for these conventions.")

    actors = [
        ("2", "System Super Admin", "Platform owner", "SYSTEM", "Tenant and company provisioning, plans and subscriptions, module catalog, platform users, system health, feature flags, global integration monitoring, and security or audit.", "MOD-050", "SUB-0074", "Partially covered", "Platform administration exists in Stage 6 and Stage 7. Plans, feature flags, system health, and global integration monitoring are not field-specified."),
        ("2", "Company Admin", "Customer administrator", "COMPANY", "Company setup, sites and location hierarchy, users, roles and permissions, employees, module configuration, approval rules, integrations, reports, and audit.", "MOD-050", "SUB-0074", "Enhanced through research", "Later research separated tenant, company, legal entity, business, branch, and workspace. The PDF treats company scope as the whole customer. MBD-001 and MBD-002 remain open."),
        ("2-3", "Property / Site Manager", "Operational manager", "SITE", "Site dashboard, workforce overview, attendance exceptions, task oversight, housekeeping readiness, facility SLA, meetings, approvals, and reports.", "MOD-050", "SUB-0074", "Partially covered", "Hotel property roles exist. The PDF site-manager dashboard, facility SLA view, and meeting oversight are not specified as this actor's activities."),
        ("3", "HR / Workforce Admin", "Workforce administrator", "COMPANY/SITE", "Employees, departments, teams, shifts and rosters, attendance policies, attendance corrections, leave, and workforce reports.", "MOD-029", "SUB-0043", "Partially covered", "Workforce modules exist. PDF company-or-site scope, department and team administration, and correction review fields are not fully specified."),
        ("3", "Employee", "General workforce user", "OWN", "My Day, clock in or out, my attendance, my schedule, my tasks, meetings, requests, inbox, and profile.", "MOD-031", "SUB-0046", "Partially covered", "Employee clock and assigned work are research rules. Meetings, requests, inbox, and the My Day composition are not specified to the PDF detail."),
        ("3", "Team Leader / Department Manager", "People and work manager", "TEAM/DEPARTMENT", "Team dashboard, team attendance, task assignment, task verification, approvals, meetings, workload, and reports.", "MOD-023", "SUB-0032", "Partially covered", "Manager assignment exists. TEAM and DEPARTMENT scopes and verification queues are not specified as named scopes."),
        ("3", "Housekeeping Staff", "Operational worker", "OWN/ASSIGNED", "Today's rooms, accept assignment, start cleaning, checklist, amenities and linen, report issue, lost and found, submit for inspection, and shift handover.", "MOD-006", "SUB-0012", "Partially covered", "Cleaning assignment is retained. Amenities, linen, lost-and-found custody, and shift handover are not specified to the PDF lifecycle."),
        ("3", "Housekeeping Supervisor", "Housekeeping controller", "DEPARTMENT/SITE", "Room board, assign rooms, workload, inspection queue, inspect room, rework, consumables and linen, lost and found, handover, and reports.", "MOD-006", "SUB-0013", "Partially covered", "Inspection and rework features exist. Linen, consumables, lost-and-found custody, and the supervisor dashboard states are not specified to the PDF detail."),
        ("3", "Facility Technician", "Maintenance worker", "OWN/ASSIGNED", "My work orders, accept, arrive, start, checklist, time log, parts, photos, asset scan, hold or pending parts, and complete work.", "MOD-027", "SUB-0040", "Partially covered", "Work-order create, start, and complete exist. Accept, arrive, hold, parts, time log, scan, and meter reading are not specified."),
        ("3", "Facility Supervisor / Manager", "Facility controller", "DEPARTMENT/SITE", "Service request triage, dispatch board, work order assignment, SLA monitor, verification, assets, preventive maintenance, technician workload, and reports.", "MOD-027", "SUB-0040", "Partially covered", "Work orders and preventive maintenance are retained. Triage decisions, SLA monitor, and verification fields are not specified. PX-LIM-006 records that an SLA procedure was not verified."),
        ("3", "Meeting Organizer / Manager", "Collaboration user", "OWN/TEAM", "Calendar, create meeting, participants, resource booking, agenda, minutes, action items, and convert to task.", "MOD-022", "SUB-0031", "Missing", "FEAT-00140 is group meeting sales opportunity identification under a deferred module. Internal meetings, rooms, agendas, minutes, and action items are not that feature."),
        ("3", "Approver / Verifier", "Workflow decision maker", "CONFIGURED", "My approvals, review request, approve or reject, verification, rework, and decision history.", "MOD-051", "SUB-0075", "Partially covered", "Approval authority is separated from execution. The PDF configured scope, verification, rework, and decision history are not specified as this inbox."),
        ("3", "Integration Admin / Developer", "Integration operator", "COMPANY", "Connected apps, API clients, scopes, webhooks, mappings, sync rules, test connection, event logs, retry and dead-letter, and API usage.", "MOD-054", "SUB-0078", "Previously deferred", "MOD-054 is retained as an integration gateway. Webhook, mapping, retry, and dead-letter detail was not started."),
        ("3", "Security / Audit Admin", "Security reviewer", "COMPANY/SYSTEM", "Audit trail, sessions, devices, denied actions, mobile sync conflicts, security events, and export audit.", "MOD-053", "SUB-0077", "Partially covered", "Audit history is retained. Sessions, devices, denied actions, sync conflicts, and security events are named in the PDF and not specified later."),
    ]
    for page, actor, purpose, scope, activities, module, submodule, classification, evidence in actors:
        add(page, "Actor and scope matrix", actor, "actor", f"{actor}: {purpose}. Default scope {scope}. Primary activities: {activities}", classification, module, submodule, "", "", evidence, scope=scope)

    # Super admin and company admin shells
    for item in [
        "Tenant/company provisioning",
        "Plans and subscriptions",
        "Module catalog",
        "Platform users",
        "System health",
        "Feature flags",
        "Global integration monitoring",
        "Security/audit",
    ]:
        add("4", "System Super Admin sidebar", "System Super Admin", "navigation", item, "Partially covered" if item in {"Tenant/company provisioning", "Module catalog", "Platform users", "Security/audit"} else "Missing", "MOD-057", "SUB-0081", "", "", "Stage 6 covers catalog, customer, and administrator activation. Plans, health, feature flags, and global integration monitoring are not specified.", scope="SYSTEM")
    for item in [
        "Tenants by status",
        "Subscriptions/plans",
        "Module adoption",
        "Platform/API usage",
        "Integration health",
        "System/security alerts",
    ]:
        add("4", "System Super Admin dashboard", "System Super Admin", "dashboard", item, "Missing", "MOD-056", "SUB-0080", "", "", "Actor dashboard metrics are not defined in later reporting research. MOD-056 exists; the metric definition does not.", scope="SYSTEM")

    for item in [
        "Company setup",
        "Sites and location hierarchy",
        "Users",
        "Roles and permissions",
        "Employees",
        "Module configuration",
        "Approval rules",
        "Integrations",
        "Reports",
        "Audit",
    ]:
        add("5", "Company Admin sidebar", "Company Admin", "navigation", item, "Enhanced through research" if item in {"Company setup", "Users", "Roles and permissions", "Module configuration"} else "Partially covered", "MOD-050", "SUB-0074", "", "", "Onboarding and activation research covers company, users, roles, and module activation. Sites, employees, approval rules, integrations, reports, and audit lack the PDF field specifications.", scope="COMPANY")
    for item in [
        "Sites/properties",
        "Active users/employees",
        "Enabled modules",
        "Pending approvals",
        "Integration health",
        "Audit/security exceptions",
    ]:
        add("5", "Company Admin dashboard", "Company Admin", "dashboard", item, "Partially covered", "MOD-056", "SUB-0080", "", "", "The prototype and Stage 7 show enabled modules and pending work in places. Metric calculation, filters, and drill-down are not specified.", scope="COMPANY")

    add("5-6", "Company Admin.1 Create User / Access", "Company Admin", "activity", "Create or invite a user, assign roles and data scope, and send an invitation. Permission core.user.create and core.role.manage.", "Partially covered", "MOD-048", "SUB-0072", "", "WF-USER-INVITE", "Invitation lifecycle is specified. The PDF permission codes, scope_type, scope_ids, and field rules are not.", "core.user.create / core.role.manage", "COMPANY")
    user_fields = [
        ("email", "email", "Yes", "Normalize. Unique according to the identity model."),
        ("display_name", "text", "Yes", "Name shown in the interface."),
        ("employee_id", "remote select", "No", "Optional employee link. Must belong to the tenant."),
        ("roles", "multi-select", "Yes", "Only roles the administrator can grant."),
        ("scope_type", "select", "Yes", "OWN, TEAM, DEPARTMENT, SITE, or COMPANY. SYSTEM is platform only."),
        ("scope_ids", "multi-select", "Conditional", "Required for a non-company scoped assignment."),
        ("status", "workflow", "Yes", "ACTIVE, INVITED, SUSPENDED, and related account states."),
        ("send_invite", "switch", "No", "Send the onboarding email."),
    ]
    for field, ftype, required, rule in user_fields:
        add("5-6", "Company Admin.1 fields", "Company Admin", "field", f"{field}: {rule}", "Partially covered" if field in {"email", "display_name", "status", "send_invite"} else "Missing", "MOD-048", "SUB-0072", "", "WF-USER-INVITE", "Account lifecycle exists. This field rule is not in later research.", "core.user.create", "COMPANY", field, ftype, required)
    add("6", "Company Admin.1 workflow", "Company Admin", "workflow", "Administration, Users, invite or create, role and scope, send invite, user activates, audit.", "Partially covered", "MOD-048", "SUB-0072", "", "WF-USER-INVITE", "Stage 6 specifies invitation and activation. Scope assignment on the invitation is not specified to the PDF fields.", "core.user.create")

    add("6-7", "Company Admin.2 Configure Site / Location", "Company Admin", "activity", "Configure a site and location hierarchy. Permission core.tenant.configure.", "Partially covered", "MOD-050", "SUB-0074", "", "WF-SITE", "Organization structure distinguishes business and branch. Site code, timezone, currency, and location tree rules are not specified.", "core.tenant.configure", "COMPANY")
    site_fields = [
        ("site_code", "text", "Yes", "Tenant-unique site or property code."),
        ("name", "text", "Yes", "Property or site display name."),
        ("timezone", "select", "Yes", "IANA timezone used for operations."),
        ("currency", "select", "No", "Default operational currency."),
        ("address", "textarea", "No", "Site address."),
        ("location_parent_id", "tree select", "Conditional", "Building, floor, or zone parent. No cycles."),
        ("location_type", "select", "Conditional", "BUILDING, FLOOR, ZONE, ROOM, SPACE, and similar."),
        ("is_active", "switch", "Yes", "Availability for new transactions."),
    ]
    for field, ftype, required, rule in site_fields:
        add("7", "Company Admin.2 fields", "Company Admin", "field", f"{field}: {rule}", "Missing", "MOD-050", "SUB-0074", "", "WF-SITE", "Site and location field specifications are absent from later research.", "core.tenant.configure", "COMPANY", field, ftype, required)

    # Repeated contracts, recorded once as global requirements and once per activity as the activity contract.
    add("6", "List and search requirements", "All", "list", "Quick search uses the primary reference, title, name, code, and relevant actor or entity.", "Missing", "MOD-057", "SUB-0081", "", "", "Later research did not specify list search behavior.")
    add("6", "List and search requirements", "All", "list", "Advanced filters include status, site, department, team, assignee, date range, and activity-specific filters.", "Missing", "MOD-057", "SUB-0081", "", "", "Filter dimensions are not specified in later research.")
    add("6", "List and search requirements", "All", "list", "Default sort is urgent, overdue, or SLA first for operational work, and newest first for requests and audit.", "Missing", "MOD-056", "SUB-0080", "", "", "Sort rules are not specified.")
    add("6", "List and search requirements", "All", "list", "Row and card actions are permission and state aware. Impossible actions are hidden. The backend still revalidates.", "Partially covered", "MOD-049", "SUB-0073", "FEAT-00013", "", "Server revalidation is a later research rule. List action behavior is not specified.")
    add("6", "List and search requirements", "All", "list", "Detail shows overview, activity, attachments or evidence, and module-specific related records.", "Missing", "MOD-057", "SUB-0081", "", "", "Standard detail composition is not specified in later research.")
    add("6", "List and search requirements", "All", "list", "After a committed mutation, invalidate the activity list, detail, and affected dashboard widgets.", "Missing", "MOD-057", "SUB-0081", "", "", "Cache invalidation is a PDF requirement and was not specified later.")
    add("6", "Backend and API contract", "All", "api", "Resolve tenant from the authenticated session or API client. Never trust a client-submitted com_id as authorization.", "Partially covered", "MOD-050", "SUB-0074", "", "", "Tenant isolation is a research rule. The com_id convention and session resolution rule are not specified as an API contract.")
    add("6", "Backend and API contract", "All", "api", "Check the activity permission and the target data scope before processing.", "Partially covered", "MOD-049", "SUB-0073", "FEAT-00013", "", "Permission is a fifth control in later research. Named permission codes and scope checks are not specified.")
    add("6", "Backend and API contract", "All", "api", "Validate that reference identifiers belong to the same tenant and the allowed site or scope.", "Partially covered", "MOD-050", "SUB-0074", "", "", "Business isolation is specified. Reference validation rules are not.")
    add("6", "Backend and API contract", "All", "api", "Workflow changes use explicit action endpoints and validate the allowed current state.", "Partially covered", "MOD-051", "SUB-0075", "", "", "Workflow instances stay on a started version. Explicit action endpoints are not specified.")
    add("6", "Backend and API contract", "All", "api", "Write audit and activity after a successful transaction and publish the domain event after commit.", "Partially covered", "MOD-053", "SUB-0077", "", "", "Audit is retained. The after-commit event rule is not specified.")
    add("6", "Backend and API contract", "All", "api", "Return 422 for field validation, 403 for permission or scope, and 409 for state, concurrency, or idempotency conflict.", "Missing", "MOD-054", "SUB-0078", "", "", "Error categories are not specified in later research.")
    add("6", "Backend and API contract", "All", "api", "Use idempotency keys for retryable mobile and integration operational actions.", "Previously deferred", "MOD-054", "SUB-0078", "", "", "Idempotency was not specified. Data and integration research was not started.")
    for state, meaning in [
        ("Loading", "Skeleton or loader without layout jump."),
        ("Empty", "Explain that there are no records and show the permitted next action."),
        ("Validation", "Inline field error and summary. Keep entered values."),
        ("Forbidden", "Show an access message and safe navigation. Do not create a destructive redirect loop."),
        ("Conflict", "Tell the user the record changed. Refresh authoritative server state before retry."),
        ("Offline Mobile", "Queue only supported actions, mark Pending Sync, and preserve the idempotency key."),
        ("Success", "Show the server-returned status or reference and refresh dependent interface."),
    ]:
        add("6", "UX states", "All", "interface state", f"{state}: {meaning}", "Previously deferred" if state == "Offline Mobile" else "Missing", "MOD-059", "SUB-0083", "", "", "Interface-pattern research was deferred. These states remain original requirements.")

    add("8", "Page 8", "All", "document note", "PDF page 8 contains no extractable text.", "Retained", "", "", "", "", "Confirmed blank by extraction. No requirement was dropped.", more_detail="No")

    # Site manager and team leader
    for item in ["Site dashboard", "Workforce overview", "Attendance exceptions", "Task oversight", "Housekeeping readiness", "Facility SLA", "Meetings", "Approvals", "Reports"]:
        cls = "Missing" if item in {"Facility SLA", "Meetings"} else "Partially covered"
        add("9", "Property / Site Manager sidebar", "Property / Site Manager", "navigation", item, cls, "MOD-056" if item == "Reports" else "MOD-006", "SUB-0012", "", "", "The actor is named in hotel research. This sidebar activity is not specified to PDF operational detail.", scope="SITE")
    for item in ["Pending work", "Overdue/exceptions", "Items requiring decision", "Completed today", "Relevant team/site workload"]:
        add("9", "Property / Site Manager dashboard", "Property / Site Manager", "dashboard", item, "Missing", "MOD-056", "SUB-0080", "", "", "Dashboard metric definitions are absent.", scope="SITE")

    for item in ["Employees", "Departments", "Teams", "Shifts and rosters", "Attendance policies", "Attendance corrections", "Leave", "Workforce reports"]:
        cls = "Partially covered"
        add("10", "HR / Workforce Admin sidebar", "HR / Workforce Admin", "navigation", item, cls, "MOD-031" if "Attendance" in item or item == "Workforce reports" else "MOD-029", "SUB-0047" if "correction" in item else "SUB-0043", "", "", "The workforce area exists. This sidebar item is not specified with the PDF fields, except where a later scenario names the lifecycle.", scope="COMPANY/SITE")
    for item in ["Active headcount", "Present/absent", "Late", "On leave", "Missing checkout", "Pending corrections", "Upcoming shifts"]:
        add("10", "HR / Workforce Admin dashboard", "HR / Workforce Admin", "dashboard", item, "Partially covered" if item in {"Present/absent", "Missing checkout", "Pending corrections"} else "Missing", "MOD-031", "SUB-0046", "FEAT-00023", "WFM-SCN-004", "Workforce research names incomplete attendance and leave. The dashboard metric definition is not specified.", scope="COMPANY/SITE")

    add("10-11", "HR / Workforce Admin.1 Create / Update Employee", "HR / Workforce Admin", "activity", "Create or update an employee. Permission workforce.employee.create/update.", "Partially covered", "MOD-029", "SUB-0043", "", "WF-EMPLOYEE", "Employee records are retained. WFM-DEC-002 leaves the minimum employee record unconfirmed. The PDF field list is more detailed than the draft minimum.", "workforce.employee.create/update", "COMPANY/SITE")
    employee_fields = [
        ("employee_no", "text", "Yes", "Tenant-unique workforce identifier. Uppercase or normalize if policy requires."),
        ("first_name", "text", "Yes", "Maximum 100."),
        ("last_name", "text", "No", "Maximum 100."),
        ("work_email", "email", "No", "Valid email. Uniqueness follows policy."),
        ("work_phone", "phone", "No", "Normalize."),
        ("employment_type", "select", "Yes", "FULL_TIME, PART_TIME, CONTRACT, CASUAL, INTERN, VENDOR."),
        ("employment_status", "select/workflow", "Yes", "PENDING, ACTIVE, ON_LEAVE, SUSPENDED, TERMINATED. Status changes may require an action."),
        ("job_title", "text", "No", "Current role or title."),
        ("primary_site_id", "remote select", "No", "Scoped primary work site."),
        ("department_id", "remote select", "No", "Must belong to the tenant or site."),
        ("team_id", "remote select", "No", "Must belong to the department if configured."),
        ("manager_employee_id", "remote select", "No", "No self-reference or cycle."),
        ("hire_date", "date", "No", "Employment start date."),
        ("termination_date", "date", "Conditional", "Cannot precede hire date."),
        ("attendance_required", "switch", "No", "Default true. Whether attendance rules apply."),
    ]
    for field, ftype, required, rule in employee_fields:
        add("10-11", "HR employee fields", "HR / Workforce Admin", "field", f"{field}: {rule}", "Missing", "MOD-029", "SUB-0043", "", "WF-EMPLOYEE", "The draft minimum employee record is identifier, display name, business membership, and active or inactive state. This PDF field is not in that draft and remains an original requirement pending WFM-DEC-002.", "workforce.employee.update", "COMPANY/SITE", field, ftype, required)
    add("11", "HR employee workflow", "HR / Workforce Admin", "workflow", "Workforce, Employees, Add, sections, validate, save, assign shift or role if needed.", "Partially covered", "MOD-029", "SUB-0043", "", "WF-EMPLOYEE", "Employee creation is assumed. Sectioned validation and shift assignment handoff are not specified to this path.")

    add("12", "HR / Workforce Admin.2 Attendance Correction Review", "HR / Workforce Admin", "activity", "Review an employee correction request. Permission attendance.correction.approve.", "Partially covered", "MOD-031", "SUB-0047", "FEAT-00105", "WFM-SCN-004", "WFM-SCN-004 requires a correction request, a reason, and approval before time becomes payable. The PDF permission, decision fields, and approved value are not specified. Timesheet approval FEAT-00105 is related and is not the same activity.", "attendance.correction.approve", "COMPANY/SITE")
    for field, ftype, required, rule in [
        ("correction_id", "reference", "Yes", "Employee-submitted correction request."),
        ("decision", "segmented", "Yes", "APPROVE or REJECT."),
        ("comment", "textarea", "Conditional", "Required on rejection."),
        ("approved_value", "datetime/action", "Conditional", "Final corrected timestamp or event where policy permits. Audit before and after."),
    ]:
        add("12", "Attendance correction fields", "HR / Workforce Admin", "field", f"{field}: {rule}", "Missing", "MOD-031", "SUB-0047", "", "WFM-SCN-004", "Correction approval is described as a scenario. These fields are not specified.", "attendance.correction.approve", "COMPANY/SITE", field, ftype, required)
    add("12", "Attendance correction workflow", "HR / Workforce Admin", "workflow", "Correction queue, compare original and requested, approve or reject, recalculate attendance, audit.", "Enhanced through research", "MOD-031", "SUB-0047", "", "WFM-SCN-004", "Workforce research adds that correction is a controlled state change and that payable time stays blocked until approval. The PDF comparison and recalculation steps remain required.", "attendance.correction.approve", more_detail="No")

    for item in ["My Day", "Clock in/out", "My attendance", "My schedule", "My tasks", "Meetings", "Requests", "Inbox", "Profile"]:
        cls = "Missing" if item in {"Meetings", "Inbox", "My Day", "Profile"} else "Partially covered"
        add("14", "Employee sidebar", "Employee", "navigation", item, cls, "MOD-031", "SUB-0046", "", "", "Employee own-record rules exist for attendance and assigned tasks. This navigation item is not fully specified.", scope="OWN")
    for item in ["Clock status / shift", "Open tasks", "Next meeting", "Requests", "Unread notifications"]:
        add("14", "Employee dashboard", "Employee", "dashboard", item, "Missing", "MOD-056", "SUB-0080", "", "", "Employee dashboard metrics are not defined.", scope="OWN")

    add("14-15", "Employee.1 Clock In / Out", "Employee", "activity", "Record clock and break events. Permission attendance.clock.execute. Channels mobile and web.", "Partially covered", "MOD-031", "SUB-0046", "FEAT-00023", "WFM-SCN-003", "FEAT-00023 clocks in and out. FEAT-00024 applies location controls. Break events, capture source, device, drift, and offline timestamp rules are not specified to the PDF.", "attendance.clock.execute", "OWN")
    clock_fields = [
        ("event_type", "enum", "Yes", "CLOCK_IN, CLOCK_OUT, BREAK_START, BREAK_END. The action button determines the event. Do not expose an arbitrary final sequence."),
        ("occurred_at", "datetime", "Yes", "Prefer server time. Offline may send device time plus sync metadata. Server validates policy and drift."),
        ("source", "enum", "Yes", "MOBILE, QR, BIOMETRIC, NFC, KIOSK, MANUAL, API. Set by a trusted client or integration."),
        ("site_id", "select", "Conditional", "Must be a permitted site."),
        ("latitude", "decimal", "Conditional", "Captured only where geofence or location policy is enabled. Range -90 to 90."),
        ("longitude", "decimal", "Conditional", "Captured only where geofence or location policy is enabled. Range -180 to 180."),
        ("device_id", "string", "Conditional", "Registered mobile, kiosk, or device reference. Never trust as sole identity."),
    ]
    for field, ftype, required, rule in clock_fields:
        cls = "Partially covered" if field in {"site_id", "latitude", "longitude"} else "Missing"
        add("14-15", "Clock fields", "Employee", "field", f"{field}: {rule}", cls, "MOD-031", "SUB-0046", "FEAT-00024" if field in {"site_id", "latitude", "longitude"} else "FEAT-00023", "WFM-SCN-003", "Location controls are a retained feature. This field rule is not specified.", "attendance.clock.execute", "OWN", field, ftype, required)
    add("15", "Clock workflow", "Employee", "workflow", "Home, Clock In, permission and location check, server validation, success status, My Day updates.", "Partially covered", "MOD-031", "SUB-0046", "FEAT-00023", "WFM-SCN-003", "The attendance cycle is specified. My Day update and the exact validation sequence are not.", "attendance.clock.execute")

    add("15-16", "Employee.2 Create / Execute Task", "Employee", "activity", "Create or execute a task. Permission tasks.task.create / execute.", "Partially covered", "MOD-023", "SUB-0032", "FEAT-00156", "WF-TASK", "Task assignment and checklists are retained. The PDF field rules, verification flag, and permission code are not specified.", "tasks.task.create / execute", "OWN")
    task_fields = [
        ("title", "text", "Yes", "Maximum 220."),
        ("description", "textarea", "No", "Sanitize rich or plain text."),
        ("site_id", "remote select", "Conditional", "Scoped operational site."),
        ("department_id", "remote select", "No", "Must belong to the selected site or tenant."),
        ("priority", "select", "Yes", "LOW, MEDIUM, HIGH, CRITICAL. Default MEDIUM."),
        ("assignee_employee_ids", "multi-select", "Conditional", "Active and in scope."),
        ("starts_at", "datetime", "No", "UTC storage."),
        ("due_at", "datetime", "No", "Must be greater than or equal to starts_at."),
        ("requires_verification", "switch", "No", "Default false."),
        ("checklist", "dynamic checklist", "Conditional", "Required items must pass before completion."),
        ("attachments", "upload", "Conditional", "File policy applies."),
    ]
    for field, ftype, required, rule in task_fields:
        cls = "Partially covered" if field in {"assignee_employee_ids", "checklist"} else "Missing"
        add("16", "Task fields", "Employee", "field", f"{field}: {rule}", cls, "MOD-023", "SUB-0032", "FEAT-00156" if field == "checklist" else "", "WF-TASK", "Task features exist. This field rule is not specified.", "tasks.task.execute", "OWN", field, ftype, required)
    add("16", "Task workflow", "Employee", "workflow", "My Work, Task, Start, checklist, comments, and evidence, Complete, verification if required, Done.", "Partially covered", "MOD-023", "SUB-0032", "FEAT-00156", "WF-TASK", "Task completion is a Stage 7 scenario. Verification as a required state is not specified to the PDF.", "tasks.task.execute")

    add("17", "Employee.3 Create Service Request", "Employee", "activity", "Create a facility service request. Permission facility.request.create.", "Partially covered", "MOD-027", "SUB-0040", "FEAT-00019", "WF-REQUEST", "FEAT-00019 creates a maintenance request from housekeeping. Hotel service requests are MOD-026. The PDF facility request is a staff request with its own fields and is not fully covered by either module name.", "facility.request.create", "OWN")
    request_fields = [
        ("category_id", "remote select", "Yes", "Active category such as electrical, plumbing, HVAC, cleaning, or general."),
        ("title", "text", "Yes", "Maximum 220."),
        ("description", "textarea", "Yes", "Observed issue and useful context."),
        ("site_id", "remote select", "Yes", "Scoped affected site."),
        ("location_id", "tree select", "Yes", "Must belong to the site."),
        ("asset_id", "remote select", "No", "Must be at a compatible site or location."),
        ("priority", "select", "Yes", "Requested urgency. Triage may recalculate it."),
        ("attachments", "upload", "No", "Photos or documents."),
        ("preferred_contact", "text", "No", "Avoid unnecessary personal information."),
    ]
    for field, ftype, required, rule in request_fields:
        add("17", "Service request fields", "Employee", "field", f"{field}: {rule}", "Missing", "MOD-027", "SUB-0040", "FEAT-00019", "WF-REQUEST", "Request creation is named in places. This field rule is not specified.", "facility.request.create", "OWN", field, ftype, required)
    add("18", "Service request workflow", "Employee", "workflow", "Quick action, report issue, submit, triage, linked work order, notifications, resolution.", "Partially covered", "MOD-027", "SUB-0040", "FEAT-00330", "WF-REQUEST", "FEAT-00330 refers a hotel service request to maintenance. The PDF staff request triage path is not specified.", "facility.request.create")

    for item in ["Team dashboard", "Team attendance", "Task assignment", "Task verification", "Approvals", "Meetings", "Workload", "Reports"]:
        add("19", "Team Leader sidebar", "Team Leader / Department Manager", "navigation", item, "Missing" if item in {"Meetings", "Task verification", "Workload"} else "Partially covered", "MOD-023", "SUB-0032", "", "", "Manager work exists at scenario level. This team-leader activity is not specified to PDF detail.", scope="TEAM/DEPARTMENT")
    for item in ["Pending work", "Overdue/exceptions", "Items requiring decision", "Completed today", "Relevant team/site workload"]:
        add("19", "Team Leader dashboard", "Team Leader / Department Manager", "dashboard", item, "Missing", "MOD-056", "SUB-0080", "", "", "Team dashboard metrics are not defined.", scope="TEAM/DEPARTMENT")

    for item in ["Today's rooms", "Accept assignment", "Start cleaning", "Checklist", "Amenities/linen", "Report issue", "Lost and found", "Submit for inspection", "Shift handover"]:
        if item == "Amenities/linen":
            cls = "Previously deferred"
            note = "FEAT-00321 defers linen and laundry. Amenity usage is not separately specified."
        elif item in {"Lost and found", "Shift handover"}:
            cls = "Partially covered"
            note = "Lost and found is FEAT-00322. Shift handover is FEAT-00071 under hotel service requests. The housekeeping lifecycle in the PDF is not specified."
        else:
            cls = "Partially covered"
            note = "Housekeeping assignment and inspection features exist. This staff step is not field-specified."
        add("20", "Housekeeping Staff sidebar", "Housekeeping Staff", "navigation", item, cls, "MOD-006", "SUB-0012", "FEAT-00322" if "Lost" in item else "FEAT-00017", "", note, scope="OWN/ASSIGNED")

    add("20-21", "Housekeeping Staff.1 Execute Room Cleaning", "Housekeeping Staff", "activity", "Accept, start, and submit a room cleaning assignment. Permission housekeeping.cleaning.execute. Mobile primary.", "Partially covered", "MOD-006", "SUB-0012", "FEAT-00018", "HRS cleaning cycle", "Checklists and inspections are FEAT-00018. The PDF action set, usage rows, and issue handoff are not specified.", "housekeeping.cleaning.execute", "OWN/ASSIGNED")
    hk_fields = [
        ("assignment_id", "hidden/reference", "Yes", "Must be assigned to the user or team."),
        ("action", "action", "Yes", "ACCEPT, START, SUBMIT_INSPECTION. Backend validates the transition."),
        ("checklist_responses", "dynamic checklist", "Yes", "Required items are mandatory."),
        ("linen_usage", "repeatable rows", "No", "Linen item and quantity used or changed. Quantity greater than or equal to zero."),
        ("amenity_usage", "repeatable rows", "No", "Amenity or consumable item and quantity. Quantity greater than or equal to zero."),
        ("minibar_notes", "textarea/repeatable", "No", "Depends on hotel setup."),
        ("issue_found", "switch", "No", "If true, issue details are required."),
        ("issue_category", "select", "Conditional", "Required when issue_found."),
        ("issue_description", "textarea", "Conditional", "Required when issue_found."),
        ("evidence", "camera/upload", "Conditional", "Configured by checklist or policy."),
        ("notes", "textarea", "No", "Operational notes for the supervisor."),
    ]
    for field, ftype, required, rule in hk_fields:
        if field == "linen_usage":
            cls, feat, note = "Previously deferred", "FEAT-00321", "Linen remains unresolved scope. The PDF quantity rule is more detailed than the deferred feature name."
        elif field == "amenity_usage":
            cls, feat, note = "Missing", "", "Amenity consumption is not a named canonical feature."
        elif field == "checklist_responses":
            cls, feat, note = "Partially covered", "FEAT-00018", "Checklist feature exists. Required-response enforcement is not specified."
        elif field in {"issue_found", "issue_category", "issue_description"}:
            cls, feat, note = "Partially covered", "FEAT-00320", "Escalation to maintenance is retained. Conditional issue fields are not specified."
        else:
            cls, feat, note = "Missing", "FEAT-00017", "Cleaning assignment exists. This field is not specified."
        add("20-21", "Room cleaning fields", "Housekeeping Staff", "field", f"{field}: {rule}", cls, "MOD-006", "SUB-0012" if field != "checklist_responses" else "SUB-0013", feat, "", note, "housekeeping.cleaning.execute", "OWN/ASSIGNED", field, ftype, required)

    add("22", "Housekeeping Staff.2 Lost and Found", "Housekeeping Staff", "activity", "Record a found item. Permission housekeeping.lost_found.create.", "Partially covered", "MOD-006", "SUB-0013", "FEAT-00322", "WF-LOST", "FEAT-00322 records a housekeeping lost-and-found item. FEAT-00072 tracks lost items under hotel service requests. Custody states and fields are not specified. Ownership between the two features needs clarification and is not superseded.", "housekeeping.lost_found.create", "OWN/ASSIGNED")
    for field, ftype, required, rule in [
        ("room_id", "select", "Yes", "Site scoped."),
        ("found_at", "datetime", "Yes", "Date and time the item was found."),
        ("item_category", "select", "Yes", "Item category."),
        ("description", "textarea", "Yes", "Identifying description without unnecessary sensitive details."),
        ("found_by", "readonly", "Yes", "Server derives the employee when possible."),
        ("storage_location", "select/text", "Yes", "Secure handover or storage point."),
        ("photo", "camera/upload", "No", "Optional item photo."),
        ("status", "workflow", "System", "FOUND, STORED, CLAIMED, RETURNED, DISPOSED. Changed by actions."),
    ]:
        add("22", "Lost and found fields", "Housekeeping Staff", "field", f"{field}: {rule}", "Missing", "MOD-006", "SUB-0013", "FEAT-00322", "WF-LOST", "The feature is retained. This field and status rule are not specified.", "housekeeping.lost_found.create", "OWN/ASSIGNED", field, ftype, required)
    add("22", "Lost and found workflow", "Housekeeping Staff", "workflow", "Quick action, lost and found, record, supervisor custody, claim or return workflow.", "Partially covered", "MOD-006", "SUB-0013", "FEAT-00322", "WF-LOST", "Recording is retained. Supervisor custody, claim, return, and disposal are not specified.", "housekeeping.lost_found.create")

    for item in ["Room board", "Assign rooms", "Workload", "Inspection queue", "Inspect room", "Rework", "Consumables/linen", "Lost and found", "Handover", "Reports"]:
        cls = "Previously deferred" if item == "Consumables/linen" else "Partially covered"
        add("24", "Housekeeping Supervisor sidebar", "Housekeeping Supervisor", "navigation", item, cls, "MOD-006", "SUB-0013", "FEAT-00180", "", "Supervisor work is partly represented by the housekeeping board and inspection features. This item is not specified to PDF detail.", scope="DEPARTMENT/SITE")
    for item in ["Dirty", "Assigned", "Cleaning", "Pending Inspection", "Rework", "Ready", "DND/OOO", "Staff workload", "Average turnaround"]:
        add("24", "Housekeeping Supervisor dashboard", "Housekeeping Supervisor", "dashboard", item, "Partially covered" if item in {"Dirty", "Cleaning", "Pending Inspection", "Ready"} else "Missing", "MOD-006", "SUB-0012", "FEAT-00180", "", "Room status research covers some states. The supervisor metric definitions, including turnaround, are not specified.", scope="DEPARTMENT/SITE")

    add("24-25", "Housekeeping Supervisor.1 Assign Rooms", "Housekeeping Supervisor", "activity", "Assign rooms to a housekeeper or team. Permission housekeeping.assignment.assign.", "Partially covered", "MOD-006", "SUB-0012", "FEAT-00017", "WF-HK-ASSIGN", "Assignment features exist. The PDF board fields and eligibility rules are not specified. HRS-DEC-010 remains open on whether housekeeping uses MOD-023.", "housekeeping.assignment.assign", "DEPARTMENT/SITE")
    for field, ftype, required, rule in [
        ("service_date", "date", "Yes", "Operational cleaning date."),
        ("room_ids", "multi-select", "Yes", "Only eligible rooms from the current queue."),
        ("service_type", "select", "Yes", "CHECKOUT_CLEAN, STAYOVER, DEEP_CLEAN, TURNDOWN, and similar."),
        ("employee_id", "remote select", "Conditional", "Active, available, and in scope."),
        ("team_id", "remote select", "Conditional", "Employee or team required."),
        ("priority", "select", "Yes", "LOW, MEDIUM, HIGH, CRITICAL."),
        ("expected_start_at", "datetime", "No", "Planning time."),
        ("notes", "textarea", "No", "Special operational notes."),
    ]:
        add("24-25", "Assign room fields", "Housekeeping Supervisor", "field", f"{field}: {rule}", "Partially covered" if field in {"room_ids", "priority"} else "Missing", "MOD-006", "SUB-0012", "FEAT-00316" if field == "priority" else "FEAT-00017", "WF-HK-ASSIGN", "Assignment is retained. This field rule is not specified.", "housekeeping.assignment.assign", "DEPARTMENT/SITE", field, ftype, required)

    add("25-26", "Housekeeping Supervisor.2 Inspect Room", "Housekeeping Supervisor", "activity", "Inspect a submitted cleaning job. Permission housekeeping.inspection.verify.", "Conflicting", "MOD-006", "SUB-0013", "FEAT-00317", "HRS-DEC-003", "The PDF says PASS sets Ready. Later research says cleaning completion is not room release unless the property ready-state rule is met, and HRS-DEC-003 leaves inspection-before-release open. The original rule stays valid until a stakeholder decision.", "housekeeping.inspection.verify", "DEPARTMENT/SITE")
    for field, ftype, required, rule in [
        ("assignment_id", "reference", "Yes", "Must be pending inspection."),
        ("result", "segmented/select", "Yes", "PASS, FAIL, or REWORK."),
        ("score", "number", "No", "0 to 100."),
        ("checklist_results", "dynamic checklist", "Conditional", "Configured required items."),
        ("notes", "textarea", "Conditional", "Required for fail or rework."),
        ("evidence", "camera/upload", "No", "Inspection photos."),
    ]:
        add("26", "Inspection fields", "Housekeeping Supervisor", "field", f"{field}: {rule}", "Partially covered" if field == "result" else "Missing", "MOD-006", "SUB-0013", "FEAT-00018", "", "Inspection result is retained. This field rule is not specified.", "housekeeping.inspection.verify", "DEPARTMENT/SITE", field, ftype, required)
    add("26", "Inspection workflow", "Housekeeping Supervisor", "workflow", "Inspection queue, room, inspect. PASS sets Ready. FAIL or REWORK returns to staff. Notify.", "Conflicting", "MOD-006", "SUB-0013", "FEAT-00319", "HRS-DEC-003", "Rework return is FEAT-00319. PASS setting Ready conflicts with the later distinction between inspection and room release. Not superseded.", "housekeeping.inspection.verify")

    for item in ["My work orders", "Accept/arrive/start", "Checklist", "Time log", "Parts", "Photos", "Asset scan", "Hold/pending parts", "Complete work"]:
        cls = "Previously deferred" if item == "Asset scan" else "Partially covered"
        add("27", "Facility Technician sidebar", "Facility Technician", "navigation", item, cls, "MOD-028" if item == "Asset scan" else "MOD-027", "SUB-0042" if item == "Asset scan" else "SUB-0040", "FEAT-00052" if item == "Asset scan" else "FEAT-00120", "", "Work orders are retained. Asset scanning is deferred with MOD-028. Execution steps are not field-specified.", scope="OWN/ASSIGNED")
    for item in ["Assigned today", "Current work", "SLA due soon", "Pending parts", "Completed today"]:
        add("27", "Facility Technician dashboard", "Facility Technician", "dashboard", item, "Missing", "MOD-027", "SUB-0040", "", "", "Technician dashboard metrics, including SLA due soon, are not defined.", scope="OWN/ASSIGNED")

    add("27-28", "Facility Technician.1 Execute Work Order", "Facility Technician", "activity", "Execute an assigned work order. Permission facility.work_order.execute.", "Partially covered", "MOD-027", "SUB-0040", "FEAT-00120", "WF-WO", "FEAT-00120 creates, starts, and completes a work order. Accept, arrive, hold, resume, parts, time, and meter reading are not specified. MaintainX completion was not examined (PX-LIM-009).", "facility.work_order.execute", "OWN/ASSIGNED")
    wo_fields = [
        ("work_order_id", "reference", "Yes", "Assigned work order."),
        ("action", "action", "Yes", "ACCEPT, ARRIVE, START, HOLD, RESUME, SUBMIT_COMPLETE. State validated."),
        ("checklist_responses", "dynamic checklist", "Conditional", "Required items enforced."),
        ("time_log", "timer/action", "Conditional", "Work, break, or travel time where configured. No overlapping invalid logs."),
        ("parts", "repeatable rows", "No", "Item, quantity, unit, optional cost reference. Quantity greater than zero."),
        ("resolution", "textarea", "Conditional", "Required on completion."),
        ("hold_reason", "select/textarea", "Conditional", "Required for HOLD."),
        ("photos", "camera/upload", "Conditional", "Policy dependent."),
        ("meter_reading", "number", "No", "Optional asset meter reading. Monotonic rules if applicable."),
    ]
    for field, ftype, required, rule in wo_fields:
        cls = "Previously deferred" if field == "meter_reading" else ("Partially covered" if field in {"work_order_id", "action"} else "Missing")
        module = "MOD-028" if field == "meter_reading" else "MOD-027"
        add("27-28", "Work order execution fields", "Facility Technician", "field", f"{field}: {rule}", cls, module, "SUB-0042" if field == "meter_reading" else "SUB-0040", "FEAT-00337" if field == "meter_reading" else "FEAT-00120", "WF-WO", "Asset lifecycle was deferred. Other execution fields are absent from later research.", "facility.work_order.execute", "OWN/ASSIGNED", field, ftype, required)

    add("28-29", "Facility Technician.2 Scan Asset", "Facility Technician", "activity", "Scan a QR or barcode and resolve the asset. Permission assets.asset.view.", "Previously deferred", "MOD-028", "SUB-0042", "FEAT-00052", "WF-SCAN", "MOD-028 and the asset register are deferred. Asset lifecycle was not researched. The PDF scan activity remains an original requirement.", "assets.asset.view", "OWN/ASSIGNED")
    for field, ftype, required, rule in [
        ("scan_value", "scanner", "Yes", "Resolve the public asset code on the server."),
        ("site_context", "hidden", "Yes", "Current site narrows and validates the scan."),
        ("manual_code", "text", "No", "Fallback if the scanner is unavailable."),
    ]:
        add("29", "Scan asset fields", "Facility Technician", "field", f"{field}: {rule}", "Previously deferred", "MOD-028", "SUB-0042", "FEAT-00052", "WF-SCAN", "Deferred with the asset register. Field rules remain original requirements.", "assets.asset.view", "OWN/ASSIGNED", field, ftype, required)

    for item in ["Service request triage", "Dispatch board", "Work order assignment", "SLA monitor", "Verification", "Assets", "Preventive maintenance", "Technician workload", "Reports"]:
        cls = "Previously deferred" if item in {"SLA monitor", "Assets"} else "Partially covered"
        add("30", "Facility Supervisor sidebar", "Facility Supervisor / Manager", "navigation", item, cls, "MOD-028" if item == "Assets" else "MOD-027", "SUB-0042" if item == "Assets" else "SUB-0041" if item == "Preventive maintenance" else "SUB-0040", "", "", "Supervisor maintenance oversight is only partly represented. SLA procedure was not verified. Assets are deferred.", scope="DEPARTMENT/SITE")
    for item in ["New requests", "Open work orders", "Critical", "SLA risk", "Pending verification", "Technician workload", "PM due", "Assets out of service"]:
        add("30", "Facility Supervisor dashboard", "Facility Supervisor / Manager", "dashboard", item, "Missing", "MOD-027", "SUB-0040", "", "", "Facility dashboard metrics are not defined.", scope="DEPARTMENT/SITE")

    add("30-31", "Facility Supervisor.1 Triage Service Request", "Facility Supervisor / Manager", "activity", "Triage a service request. Permission facility.request.manage. Decisions APPROVE, REJECT, CONVERT.", "Partially covered", "MOD-027", "SUB-0040", "FEAT-00323", "WF-TRIAGE", "Hotel request classification and assignment features exist under MOD-026. The PDF facility triage fields, SLA policy, and convert decision are not specified.", "facility.request.manage", "DEPARTMENT/SITE")
    for field, ftype, required, rule in [
        ("request_id", "reference", "Yes", "Incoming service request."),
        ("category_id", "select", "Yes", "Final service classification."),
        ("priority", "select", "Yes", "Operational priority."),
        ("sla_policy_id", "select", "Conditional", "Derived if configured. Applicable response and resolution policy."),
        ("team_id", "select", "No", "Responsible facility team."),
        ("decision", "action", "Yes", "APPROVE, REJECT, or CONVERT."),
        ("reason", "textarea", "Conditional", "Required for rejection."),
    ]:
        cls = "Previously deferred" if field == "sla_policy_id" else "Missing"
        add("30-31", "Triage fields", "Facility Supervisor / Manager", "field", f"{field}: {rule}", cls, "MOD-027", "SUB-0040", "", "WF-TRIAGE", "SLA remains without a verified procedure. Other triage fields are not specified.", "facility.request.manage", "DEPARTMENT/SITE", field, ftype, required)

    add("31-32", "Facility Supervisor.2 Assign / Verify Work Order", "Facility Supervisor / Manager", "activity", "Assign and verify a work order. Permission facility.work_order.assign / verify.", "Partially covered", "MOD-027", "SUB-0040", "FEAT-00120", "WF-WO", "Work-order completion is retained. Assignment fields and PASS or REWORK verification are not specified. Completion does not restore hotel room sellability.", "facility.work_order.assign / verify", "DEPARTMENT/SITE")
    for field, ftype, required, rule in [
        ("employee_id", "select", "Conditional", "Active and available technician."),
        ("team_id", "select", "Conditional", "Employee or team."),
        ("planned_start_at", "datetime", "No", "Scheduled work start."),
        ("planned_end_at", "datetime", "No", "Must be greater than or equal to start."),
        ("verification_result", "segmented", "Conditional", "PASS or REWORK. Only after completion submission."),
        ("verification_notes", "textarea", "Conditional", "Required for rework."),
    ]:
        add("32", "Work order assign and verify fields", "Facility Supervisor / Manager", "field", f"{field}: {rule}", "Missing", "MOD-027", "SUB-0040", "FEAT-00120", "WF-WO", "Verification and dispatch fields are not specified.", "facility.work_order.verify", "DEPARTMENT/SITE", field, ftype, required)

    for item in ["Calendar", "Create meeting", "Participants", "Resource booking", "Agenda", "Minutes", "Action items", "Convert to task"]:
        add("33", "Meeting Organizer sidebar", "Meeting Organizer / Manager", "navigation", item, "Missing", "MOD-022", "SUB-0031", "FEAT-00140", "", "Internal meeting collaboration is absent. FEAT-00140 is a deferred sales-opportunity feature and does not cover this activity.", scope="OWN/TEAM")
    add("33-34", "Meeting Organizer.1 Create Meeting", "Meeting Organizer / Manager", "activity", "Create a meeting with conflict-checked room booking. Permission meetings.meeting.create.", "Missing", "", "", "", "WF-MEETING", "No canonical module owns internal meetings. A proposed owner is recorded later and is not a new canonical identifier.", "meetings.meeting.create", "OWN/TEAM")
    for field, ftype, required, rule in [
        ("title", "text", "Yes", "Purpose or name."),
        ("description", "textarea", "No", "Context or agenda summary."),
        ("starts_at", "datetime", "Yes", "Meeting start."),
        ("ends_at", "datetime", "Yes", "Must be after start."),
        ("timezone", "select/text", "Yes", "Display and interpretation timezone."),
        ("participants", "multi-select", "Yes", "Employees, users, or approved external participants."),
        ("location_id", "select", "No", "Physical resource. Conflict checked."),
        ("virtual_meeting_url", "url", "No", "Online meeting link."),
        ("agenda_items", "repeatable", "No", "Ordered agenda entries."),
        ("attachments", "upload", "No", "Meeting files."),
    ]:
        add("33-34", "Meeting fields", "Meeting Organizer / Manager", "field", f"{field}: {rule}", "Missing", "", "", "", "WF-MEETING", "Internal meeting fields are absent from the canonical catalog.", "meetings.meeting.create", "OWN/TEAM", field, ftype, required)
    add("34", "Meeting workflow", "Meeting Organizer / Manager", "workflow", "Calendar, create, conflict check, invite, meeting, minutes, action items, tasks.", "Missing", "MOD-023", "SUB-0032", "", "WF-MEETING", "Conversion of an action item to a task can hand off to MOD-023. Minutes and action-item fields are implied by the workflow and are not given as a separate PDF field table. They remain required and unspecified.", "meetings.meeting.create")
    add("34", "Meeting workflow implied records", "Meeting Organizer / Manager", "implied requirement", "Minutes and action items are required by the meeting workflow and sidebar. The PDF does not give a separate field table for minutes text, action owner, due date, or conversion.", "Requires stakeholder clarification", "", "", "", "WF-MEETING", "The lifecycle is required. Field-level minutes and action-item definitions need stakeholder confirmation because the PDF implies them without a field table.", "meetings.meeting.create")

    add("35", "Approver / Verifier.1 Approval Decision", "Approver / Verifier", "activity", "Approve or reject a workflow request. Permission *.approve.", "Partially covered", "MOD-051", "SUB-0075", "", "WF-APPROVE", "Approval authority is separate from execution. The wildcard approve permission, decision fields, and inbox are not specified.", "*.approve", "CONFIGURED")
    for field, ftype, required, rule in [
        ("request_id", "reference", "Yes", "Workflow request."),
        ("decision", "segmented", "Yes", "APPROVE or REJECT."),
        ("comment", "textarea", "Conditional", "Required for rejection or configured approvals."),
        ("attachments", "upload", "No", "Optional decision evidence."),
    ]:
        add("35", "Approval fields", "Approver / Verifier", "field", f"{field}: {rule}", "Missing", "MOD-051", "SUB-0075", "", "WF-APPROVE", "Approval fields are not specified.", "*.approve", "CONFIGURED", field, ftype, required)

    for item in ["Connected apps", "API clients", "Scopes", "Webhooks", "Mappings", "Sync rules", "Test connection", "Event logs", "Retry/dead-letter", "API usage"]:
        add("37", "Integration Admin sidebar", "Integration Admin / Developer", "navigation", item, "Previously deferred", "MOD-054", "SUB-0078", "FEAT-00014", "", "External exchange is retained as FEAT-00014. These integration operations were not specified.", scope="COMPANY")
    for item in ["Connected systems", "Healthy/warning/error", "Events today", "Failures", "Retrying", "Last sync", "API usage"]:
        add("37", "Integration Admin dashboard", "Integration Admin / Developer", "dashboard", item, "Previously deferred", "MOD-054", "SUB-0078", "", "", "Integration health metrics were not specified.", scope="COMPANY")

    add("37-38", "Integration Admin.1 Configure Integration", "Integration Admin / Developer", "activity", "Configure a connected system. Permission connect.integration.configure. Enable only after a successful test.", "Previously deferred", "MOD-054", "SUB-0078", "FEAT-00014", "WF-CONNECT", "The gateway module exists. Connector fields, SSRF protection, and test-before-enable are not specified.", "connect.integration.configure", "COMPANY")
    for field, ftype, required, rule in [
        ("name", "text", "Yes", "Friendly tenant-specific name."),
        ("integration_type", "select", "Yes", "PMS, HRMS, PAYROLL, ERP, BIOMETRIC, BMS_IOT, CUSTOM."),
        ("connection_method", "select", "Yes", "PLUGIN, REST_API, WEBHOOK, SFTP, OAUTH."),
        ("base_url", "url", "Conditional", "Allowlist and SSRF protection on the server."),
        ("auth_type", "select", "Yes", "OAuth2, API key, basic, or custom supported type."),
        ("credentials", "sensitive fields", "Conditional", "Encrypt and store on the server. Never return plaintext."),
        ("scopes", "multi-select", "Yes", "Least-privilege workzenX API scopes."),
        ("enabled", "switch", "Yes", "Only after test success."),
    ]:
        add("37-38", "Integration fields", "Integration Admin / Developer", "field", f"{field}: {rule}", "Previously deferred", "MOD-054", "SUB-0078", "FEAT-00014", "WF-CONNECT", "Integration field contracts were not started.", "connect.integration.configure", "COMPANY", field, ftype, required)

    add("38-39", "Integration Admin.2 Webhook Endpoint", "Integration Admin / Developer", "activity", "Manage a webhook endpoint. Permission connect.webhook.manage.", "Previously deferred", "MOD-054", "SUB-0078", "", "WF-WEBHOOK", "Webhook subscription, signing, retry, and dead-letter handling were not specified. The PDF requirement remains valid.", "connect.webhook.manage", "COMPANY")
    for field, ftype, required, rule in [
        ("url", "url", "Yes", "HTTPS callback. SSRF and domain validation."),
        ("events", "multi-select", "Yes", "Allowed outbound event names."),
        ("signing_secret", "secret", "System", "Generated and rotatable. Show once. Hash or encrypt on the server."),
        ("is_active", "switch", "Yes", "Delivery enabled."),
        ("retry_policy", "select", "No", "Configured retry and backoff policy."),
    ]:
        add("39", "Webhook fields", "Integration Admin / Developer", "field", f"{field}: {rule}", "Previously deferred", "MOD-054", "SUB-0078", "", "WF-WEBHOOK", "Webhook field contracts were not started.", "connect.webhook.manage", "COMPANY", field, ftype, required)
    add("39", "Webhook workflow", "Integration Admin / Developer", "workflow", "Create endpoint, verify or configure, subscribe events, sign deliveries, retry, dead-letter if exhausted.", "Previously deferred", "MOD-054", "SUB-0078", "", "WF-WEBHOOK", "Retry and dead-letter handling were not specified.", "connect.webhook.manage")

    add("40", "Page 40", "All", "document note", "PDF page 40 contains no extractable text.", "Retained", "", "", "", "", "Confirmed blank by extraction. No requirement was dropped.", more_detail="No")

    for item in ["Audit trail", "Sessions", "Devices", "Denied actions", "Mobile sync conflicts", "Security events", "Export audit"]:
        cls = "Partially covered" if item in {"Audit trail", "Export audit"} else "Missing"
        add("41", "Security / Audit Admin sidebar", "Security / Audit Admin", "navigation", item, cls, "MOD-053", "SUB-0077", "", "", "Audit is retained. Sessions, devices, denied actions, sync conflicts, and security events are not specified.", scope="COMPANY/SYSTEM")
    for item in ["Active sessions", "Registered devices", "Denied actions", "Recent privileged changes", "Sync conflicts", "Security events"]:
        add("41", "Security / Audit Admin dashboard", "Security / Audit Admin", "dashboard", item, "Missing", "MOD-053", "SUB-0077", "", "", "Security dashboard metrics are not defined.", scope="COMPANY/SYSTEM")

    add("41", "Security / Audit Admin.1 Audit Review", "Security / Audit Admin", "activity", "Search immutable audit events and export if permitted. Permission audit.view. Read-only.", "Partially covered", "MOD-053", "SUB-0077", "", "WF-AUDIT", "Audit history is retained. Search fields, request trace, and export permission are not specified.", "audit.view", "COMPANY/SYSTEM")
    for field, ftype, required, rule in [
        ("date_range", "date range", "No", "Audit time window."),
        ("actor", "search/select", "No", "User, API client, or integration."),
        ("action", "select", "No", "Audited action type."),
        ("module", "select", "No", "Source module."),
        ("target", "text", "No", "Entity type, identifier, or reference."),
        ("site_id", "select", "No", "Scoped site."),
        ("request_id", "text", "No", "Trace identifier from the API request."),
    ]:
        add("41-42", "Audit review fields", "Security / Audit Admin", "field", f"{field}: {rule}", "Missing", "MOD-053", "SUB-0077", "", "WF-AUDIT", "Audit search fields are not specified.", "audit.view", "COMPANY/SYSTEM", field, ftype, required)

    screens = [
        ("Workforce", "Dashboard, Employees, Employee Details, Departments, Teams, Shifts/Rosters, Leave, Reports.", "MOD-029", "SUB-0043", "Partially covered"),
        ("Attendance", "Today, Records, Corrections, Policies, Sources/Devices, Reports. Forms: clock action, correction request and decision, policy.", "MOD-031", "SUB-0046", "Partially covered"),
        ("Tasks", "My Tasks, Team Tasks, All Tasks, Overdue, Verification, Templates, Reports.", "MOD-023", "SUB-0032", "Partially covered"),
        ("Housekeeping", "Board, Room Queue, Assignments, Inspections, Lost and Found, Linen/Consumables, Handover, Reports.", "MOD-006", "SUB-0012", "Partially covered"),
        ("Facility", "Requests, Triage, Work Orders, Dispatch, SLA, PM, Reports.", "MOD-027", "SUB-0040", "Partially covered"),
        ("Assets", "Register, Categories, QR/Barcode, Meters, History, Documents, Reports. Forms: asset, meter reading, document, retirement.", "MOD-028", "SUB-0042", "Previously deferred"),
        ("Meetings", "My Calendar, Team Calendar, Meetings, Resources, Action Items, Reports.", "", "", "Missing"),
        ("Communications", "Inbox, Announcements, Templates, Delivery Logs, Preferences.", "MOD-052", "SUB-0076", "Partially covered"),
        ("Connect", "Connected Apps, Connectors, API Access, Webhooks, Mapping, Sync Rules, Event Logs, Failed/Retry, Usage.", "MOD-054", "SUB-0078", "Previously deferred"),
        ("Administration", "Organization, Sites/Locations, Users, Roles/Permissions, Approval Rules, Checklists, Security/Audit.", "MOD-050", "SUB-0074", "Partially covered"),
    ]
    for name, structure, module, submodule, cls in screens:
        add("43", "Screen structure by module", "All", "screen structure", f"{name}: {structure}", cls, module, submodule, "", "", "Module screen maps in the PDF are more detailed than later research module descriptions.")

    for section, content in [
        ("Header", "Reference or name, status, site or context, owner or assignee, key SLA or date, and state-aware primary actions."),
        ("Overview", "Main business fields grouped into readable sections. Do not show raw identifiers when labels exist."),
        ("Activity", "Chronological business and audit timeline with actor, action, time, and safe delta or comment."),
        ("Attachments / Evidence", "Preview or download subject to permission and scan status."),
        ("Related", "Linked task, request, work order, asset, meeting, or employee records."),
        ("Workflow History", "State changes, approvals, verification, rework, and cancel reasons."),
        ("Technical Metadata", "Only for admin or developer roles: external identifiers, integration source, and request trace where useful."),
    ]:
        add("43", "Standard detail page structure", "All", "detail page", f"{section}: {content}", "Missing", "MOD-057", "SUB-0081", "", "", "The standard detail page is an original interface requirement and was not specified later.")

    add("43-44", "Form JSON contract", "All", "metadata contract", "Metadata-generated forms carry key, title, endpoint, permission, sections, field name, label, type, description, and rules for React and Flutter.", "Requires stakeholder clarification", "MOD-057", "SUB-0081", "", "", "Historical implementation convention. Preserved. Not an approved architecture decision.")
    add("44", "Form JSON contract", "All", "metadata contract", "Every non-obvious field has a description. Remote fields declare apiOptions and dependencies such as site, department, team.", "Missing", "MOD-057", "SUB-0081", "", "", "Field description and dependent reference rules are original requirements.")
    add("44", "Form JSON contract", "All", "metadata contract", "visibleWhen and requiredWhen express conditional fields. The backend repeats the same business condition.", "Missing", "MOD-049", "SUB-0073", "", "", "Conditional-field rules are original requirements.")
    add("44", "Form JSON contract", "All", "metadata contract", "Mark a field sensitive only when the server contract supports protected handling. Do not invent client-side secrets.", "Partially covered", "MOD-053", "SUB-0077", "", "", "Later research rejects secret leakage in principle for integrations. The form contract rule was not specified.")
    add("44", "Form JSON contract", "All", "metadata contract", "Keep workflow actions outside ordinary edit forms.", "Partially covered", "MOD-051", "SUB-0075", "", "", "Workflow state is server-controlled in later research. The form separation rule is not specified.")
    add("44", "List JSON contract", "All", "metadata contract", "List metadata carries key, endpoint, permission, quickSearch, columns, and filters. Example permission facility.work_order.view.", "Requires stakeholder clarification", "MOD-027", "SUB-0040", "", "", "Historical list convention. The example permission code is an original requirement and is preserved.", "facility.work_order.view")

    done = [
        "Actor and permission documented.",
        "Data scope enforced and tested.",
        "Entry point and navigation implemented.",
        "Every input has label, description, type, required rule, and backend validation.",
        "Create or edit form, or dedicated workflow screen, implemented.",
        "List, search, filter, sort, and pagination implemented.",
        "Detail page and activity history implemented where applicable.",
        "Dashboard widget and drill-down implemented if the activity contributes to a dashboard.",
        "Workflow transitions and invalid transition tests implemented.",
        "Audit and notifications implemented.",
        "Cache invalidation implemented.",
        "Responsive web and mobile behavior tested.",
        "Offline and idempotency implemented for supported mobile actions.",
        "Loading, empty, validation, forbidden, conflict, and error states implemented.",
        "No secret or sensitive data leaked to logs or client bundles.",
        "API tests cover success, validation, forbidden, cross-tenant access, and state conflict.",
    ]
    for item in done:
        add("44", "Developer definition of done", "All", "acceptance", item, "Partially covered", "MOD-053", "SUB-0077", "", "", "Stage 7 acceptance criteria cover prototype demonstration paths. They do not replace this per-activity definition of done.", more_detail="Yes")

    # Permission code register rows so codes are explicit even when attached to activities.
    codes = [
        ("core.user.create", "Company Admin", "MOD-048"),
        ("core.role.manage", "Company Admin", "MOD-049"),
        ("core.tenant.configure", "Company Admin", "MOD-050"),
        ("workforce.employee.create", "HR / Workforce Admin", "MOD-029"),
        ("workforce.employee.update", "HR / Workforce Admin", "MOD-029"),
        ("attendance.correction.approve", "HR / Workforce Admin", "MOD-031"),
        ("attendance.clock.execute", "Employee", "MOD-031"),
        ("tasks.task.create", "Employee", "MOD-023"),
        ("tasks.task.execute", "Employee", "MOD-023"),
        ("facility.request.create", "Employee", "MOD-027"),
        ("housekeeping.cleaning.execute", "Housekeeping Staff", "MOD-006"),
        ("housekeeping.lost_found.create", "Housekeeping Staff", "MOD-006"),
        ("housekeeping.assignment.assign", "Housekeeping Supervisor", "MOD-006"),
        ("housekeeping.inspection.verify", "Housekeeping Supervisor", "MOD-006"),
        ("facility.work_order.execute", "Facility Technician", "MOD-027"),
        ("assets.asset.view", "Facility Technician", "MOD-028"),
        ("facility.request.manage", "Facility Supervisor / Manager", "MOD-027"),
        ("facility.work_order.assign", "Facility Supervisor / Manager", "MOD-027"),
        ("facility.work_order.verify", "Facility Supervisor / Manager", "MOD-027"),
        ("facility.work_order.view", "Facility Supervisor / Manager", "MOD-027"),
        ("meetings.meeting.create", "Meeting Organizer / Manager", ""),
        ("*.approve", "Approver / Verifier", "MOD-051"),
        ("connect.integration.configure", "Integration Admin / Developer", "MOD-054"),
        ("connect.webhook.manage", "Integration Admin / Developer", "MOD-054"),
        ("audit.view", "Security / Audit Admin", "MOD-053"),
    ]
    for code, actor, module in codes:
        add("3-44", "Permission codes", actor, "permission code", f"Preserve permission code {code}.", "Missing", module, "", "", "", "Later research uses role names. The dotted permission codes are not present in the product-strategy baseline.", code)

    for scope in ["SYSTEM", "COMPANY", "SITE", "OWN", "TEAM/DEPARTMENT", "OWN/ASSIGNED", "CONFIGURED", "COMPANY/SITE", "COMPANY/SYSTEM", "OWN/TEAM"]:
        add("2-3", "Data scopes", "All", "data scope", f"Preserve data scope {scope} and its actor meaning.", "Partially covered", "MOD-049", "SUB-0073", "FEAT-00013", "", "Later research scopes access by tenant, business, and own or assigned records. The PDF scope names are not adopted as a specified model.", scope=scope)

    register = ROOT / "02_ORIGINAL_REQUIREMENT_REGISTER.csv"
    crosswalk = ROOT / "03_ORIGINAL_TO_RESEARCH_CROSSWALK.csv"
    trace = ROOT / "19_REQUIREMENT_TRACEABILITY_MATRIX.csv"

    with register.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow([
            "requirement_id", "pdf_page", "pdf_section", "actor", "requirement_type", "original_requirement",
            "permission_code", "data_scope", "field_name", "field_type", "required_rule",
            "canonical_module", "canonical_submodule", "canonical_feature", "workflow_id",
            "classification", "original_more_detailed_than_research", "coverage_evidence",
        ])
        for index, row in enumerate(ROWS, start=1):
            rid = f"ORG-{index:04d}"
            row["id"] = rid
            writer.writerow([
                rid, row["page"], row["section"], row["actor"], row["kind"], row["text"],
                row["permission"], row["scope"], row["field"], row["field_type"], row["required"],
                row["module"], row["submodule"], row["feature"], row["workflow"],
                row["classification"], row["more_detail"], row["evidence"],
            ])

    with crosswalk.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow([
            "requirement_id", "pdf_page", "pdf_section", "original_requirement", "classification",
            "canonical_module", "canonical_submodule", "canonical_feature", "workflow_id",
            "research_baseline", "coverage_is_not_module_presence_alone", "gap_or_enhancement",
        ])
        for row in ROWS:
            writer.writerow([
                row["id"], row["page"], row["section"], row["text"], row["classification"],
                row["module"], row["submodule"], row["feature"], row["workflow"],
                "workzenX-research Phase 0-5 and workzenX-product-strategy Stages 3-7",
                "Yes", row["evidence"],
            ])

    with trace.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow([
            "requirement_id", "pdf_page", "pdf_section", "actor", "original_requirement",
            "canonical_module", "canonical_submodule", "canonical_feature", "workflow_id",
            "permission_code", "data_scope", "screen_or_activity", "api_contract",
            "acceptance_source", "classification", "preserved", "superseded",
        ])
        for row in ROWS:
            writer.writerow([
                row["id"], row["page"], row["section"], row["actor"], row["text"],
                row["module"], row["submodule"], row["feature"], row["workflow"],
                row["permission"], row["scope"], row["section"],
                "08_API_FUNCTIONAL_CONTRACTS" if row["kind"] in {"api", "activity", "field"} else "",
                "PDF page 44 definition of done",
                row["classification"], "Yes", "No",
            ])

    counts: dict[str, int] = {}
    for row in ROWS:
        counts[row["classification"]] = counts.get(row["classification"], 0) + 1
    print(f"requirements {len(ROWS)}")
    for key in sorted(counts):
        print(f"{key}: {counts[key]}")


if __name__ == "__main__":
    main()
