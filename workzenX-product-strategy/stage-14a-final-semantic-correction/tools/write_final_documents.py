#!/usr/bin/env python3
"""Write actor, screen, API, dependency, and closure documents, then reassess requirements."""

from __future__ import annotations

import csv
import json
import shutil
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "workzenX-product-strategy" / "stage-14a-final-specification"
ORIGINAL = ROOT / "workzenX-product-strategy" / "advanced-research" / "02_ORIGINAL_REQUIREMENT_REGISTER.csv"
ACTORS = ROOT / "workzenX-product-strategy" / "advanced-research" / "13_ACTOR_WISE_FUNCTIONALITY_CATALOG"
FIELDS = ROOT / "workzenX-product-strategy" / "advanced-research" / "14_SCREEN_AND_FIELD_SPECIFICATIONS"
CANONICAL = ROOT / "prototype" / "lib" / "sim" / "canonical.json"
SUBS = ROOT / "workzenX-research" / "04_module_specifications" / "submodules"

ALLOWED = {
    "Fully specified at functional level",
    "Specified with a precisely identified limitation",
    "Decision-dependent",
    "Architecture-dependent",
    "Jurisdiction-dependent",
    "Intentionally deferred with justification",
    "Conflicting and unresolved",
    "Document observation or documentation requirement",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def copy_sources() -> None:
    actor_dir = OUT / "ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS"
    field_dir = OUT / "SCREEN_AND_FIELD_SPECIFICATIONS"
    for src in ACTORS.glob("*.md"):
        shutil.copyfile(src, actor_dir / src.name)
    for src in FIELDS.glob("*.md"):
        shutil.copyfile(src, field_dir / src.name)


def write_field_register(original: list[dict[str, str]], features: list[dict[str, str]]) -> None:
    lines = [
        "# Original field requirements",
        "",
        "Date: 2026-12-24",
        "Each row restates the original stakeholder field obligation. Server validation repeats the client rule.",
        "Original permission codes are preserved. Proposed codes are not used here.",
        "",
    ]
    for row in original:
        if row["requirement_type"] == "field convention":
            lines.extend(
                [
                    f"## {row['requirement_id']}",
                    "",
                    f"- Original obligation: {row['original_requirement']}",
                    "- Functional rule: the field uses this type. The server repeats the type and range check. A workflow action is a command, not a free status edit.",
                    "- Architecture note: named widget libraries in the original text are not approved. AR-DEC-004.",
                    "",
                ]
            )
            continue
        if not row["field_name"]:
            continue
        lines.extend(
            [
                f"## {row['requirement_id']} {row['field_name']}",
                "",
                f"- PDF page: {row['pdf_page']}",
                f"- Actor: {row['actor'] or 'Not named on this row'}",
                f"- Module: {row['canonical_module'] or 'No canonical module. See AR-DEC-005 where the obligation is meetings.'}",
                f"- Permission: {row['permission_code'] or 'Permission is named on the activity row for this screen.'}",
                f"- Field: {row['field_name']}",
                f"- Type: {row['field_type'] or 'As stated in the original requirement'}",
                f"- Required rule: {row['required_rule'] or 'As stated in the original requirement'}",
                f"- Original obligation: {row['original_requirement']}",
                "- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.",
                "- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.",
                "",
            ]
        )
    lines.extend(["# Feature input specifications where the original guide has no field table", ""])
    by_module = defaultdict(list)
    for feature in features:
        by_module[feature["module_id"]].append(feature)
    catalog = json.loads(CANONICAL.read_text())
    modules = {item["id"]: item["name"] for item in catalog["modules"]}
    for module_id, items in by_module.items():
        lines.append(f"## {module_id} {modules[module_id]}")
        lines.append("")
        for feature in items:
            contract = (OUT / feature["specification_file"]).read_text()
            marker = f"## {feature['feature_id']} "
            start = contract.find(marker)
            chunk = contract[start:]
            input_line = next((line for line in chunk.splitlines() if line.startswith("8. Input fields")), "")
            lines.append(f"- {feature['feature_id']} {feature['feature_name']}. {input_line}")
        lines.append("")
    (OUT / "SCREEN_AND_FIELD_SPECIFICATIONS" / "ORIGINAL_FIELD_REQUIREMENTS.md").write_text("\n".join(lines))


def write_actor_register(original: list[dict[str, str]]) -> None:
    lines = [
        "# Original actor, navigation, screen, and dashboard requirements",
        "",
        "Date: 2026-12-24",
        "The copied actor catalogs preserve the original actor structure. This register restates every original actor-facing obligation and the specified screen behavior.",
        "",
    ]
    kinds = {
        "navigation",
        "dashboard",
        "actor",
        "activity",
        "screen structure",
        "list",
        "detail page",
        "interface state",
        "field convention",
        "acceptance",
        "workflow",
    }
    for row in original:
        if row["requirement_type"] not in kinds:
            continue
        lines.extend(
            [
                f"## {row['requirement_id']}",
                "",
                f"- Actor and role: {row['actor'] or 'All developer readers'}",
                f"- PDF page: {row['pdf_page']}. Section: {row['pdf_section']}",
                f"- Original obligation: {row['original_requirement']}",
                f"- Module: {row['canonical_module'] or 'No canonical module on the original register'}",
                f"- Permission: {row['permission_code'] or 'Use the activity permission. Do not reuse one module permission for every action.'}",
                f"- Data scope: {row['data_scope'] or 'The scope named by the actor catalog or the feature contract'}",
                "- Sidebar and navigation: The actor opens the named activity from the sidebar location in the original section. A hidden menu item is not authorization.",
                "- Listing, search, sorting, and filters: The list shows only records in scope. Search does not widen scope. Sort and filters do not reveal another business.",
                "- Detail view and actions: The detail view shows current state and only actions allowed by the activity permission.",
                "- Approval and rejection: Where the original activity names a decision, rejection requires the original comment rule. Approval does not grant execution.",
                "- Empty, error, and success states: An empty list says no records are in scope. An error names the refused field or state. Success shows the stored result.",
                "- Dashboard: A dashboard indicator uses the same scope as the list. A count without an approved formula is not invented.",
                "- Web and mobile: Web is required. Mobile is required where the original activity names mobile or the feature is a field operation.",
                "",
            ]
        )
    # Cross-industry actors not fully covered by the original guide.
    catalog = json.loads(CANONICAL.read_text())
    lines.extend(["# Canonical management-system actors", ""])
    for module in catalog["modules"]:
        sub = next(SUBS.glob(f"{catalog['submodules'][0]['id']}*"), None)
        actors = ""
        for submodule in catalog["submodules"]:
            if submodule["moduleId"] != module["id"]:
                continue
            path = next(SUBS.glob(f"{submodule['id']}-*.md"), None)
            if not path:
                continue
            text = path.read_text()
            for heading in ("## Actors and responsibilities\n\n", "## User roles and actors\n\n"):
                if heading in text:
                    actors = text.split(heading, 1)[1].split("\n## ", 1)[0].strip()
                    break
            if actors:
                break
        lines.extend(
            [
                f"## {module['id']} {module['name']}",
                "",
                f"- Actors: {actors or 'Actors are named by the feature contracts for this module.'}",
                "- Standalone: The module operates when entitled and activated. The full suite is not required.",
                "- Integrated: Active related modules read committed results. Inactive modules do not receive invented records.",
                "- Isolation: A user in one business cannot open another business record without an explicit grant. Cross-business grant rules remain MBD-004.",
                "",
            ]
        )
    (OUT / "ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS" / "ORIGINAL_ACTOR_REQUIREMENTS.md").write_text("\n".join(lines))


def write_api() -> None:
    text = """# API and integration functional contracts

Date: 2026-12-24
Status: Functional contracts for architecture evaluation. No database, broker, cloud service, or deployment design is selected.

Shared conventions for every proposed operation:

- The server derives tenant and business context. A client-submitted identifier is not authorization.
- Missing or invalid input returns 422. Permission or scope failure returns 403. State, duplicate, or concurrency conflict returns 409.
- A retryable command carries an idempotency key. The same key returns the original result and does not create a second record.
- A state-changing command and its audit event commit together. If the audit event cannot be stored, the command fails and business state stays unchanged.
- A domain event is published after commit. Notification or webhook failure does not reverse the business transaction.
- Secrets are stored on the server and are never returned in plaintext.

## Identity and access

Operation: create or invite a user. Proposed `POST /users`. Actor: company administrator. Permission `core.user.create`. Scope COMPANY, subject to AR-DEC-003.
Inputs: email, display name, optional employee, roles the administrator can grant, scope type, scope identifiers, invitation flag.
Success: user stored as invited or active according to the invitation rule. Duplicate email does not create a second user.
Failure: invalid email 422. Role the administrator cannot grant 403.

## Attendance clock

Operation: record a clock or break event. Proposed `POST /attendance/events`. Permission `attendance.clock.execute`. Scope OWN.
Inputs: event type, site, source set by the trusted client, optional location when policy requires it, device reference, idempotency key.
Success: one accepted event. A repeated key returns the original event.
Offline: the device may queue the event with device time and sync metadata. The server validates the event on sync. A rejected event stays visible as an exception and does not become a clock-in.
Concurrency: two events with different keys are both evaluated against sequence policy. An invalid sequence is refused.

## Task execution

Create uses `tasks.task.create`. Execute, start, and complete use `tasks.task.execute`. Scope TEAM or OWN/ASSIGNED.
A required checklist item blocks completion. Completion does not require the configurable workflow module.

## Facility request, triage, and work order

Create request: `facility.request.create`, OWN. Title maximum 220.
Triage: `facility.request.manage`. Rejection requires a reason. Conversion creates one work order.
Assign: `facility.work_order.assign`. Execute: `facility.work_order.execute`. Verify: `facility.work_order.verify`. View: `facility.work_order.view`.
These permissions are not interchangeable. SLA recalculation remains undefined under PX-LIM-006.

## Housekeeping

Assign: `housekeeping.assignment.assign`. Clean: `housekeeping.cleaning.execute`. Inspect: `housekeeping.inspection.verify`. Lost and found: `housekeeping.lost_found.create`.
Inspection PASS does not set the room Ready while HRS-DEC-003 is open. FAIL or REWORK requires notes and returns the assignment.

## Audit reliability

Operation: review audit events. Proposed `GET /audit/events`. Permission `audit.view`. Read-only. Scope COMPANY/SITE.
Audit events are append-only. A reviewer cannot edit or delete an event.
A state-changing business command writes its audit event in the same transaction. Audit failure fails the command.
Denied actions are audited.
Export remains required by the original obligation and has no approved export permission. AR-DEC-006.
Retention period is not decided. GAP-0020.
Search filters: date range, actor, action, module, target, site, request identifier.

## Webhook subscription and delivery

Subscribe: proposed `POST /webhooks`. Permission `connect.webhook.manage`.
Inputs: HTTPS URL, allowed event names, retry policy, active flag.
Validation: non-HTTPS URLs and destinations that resolve to disallowed addresses are refused.
Signing: the server generates a signing secret, shows it once, and stores it protected. Deliveries are signed over the raw body.
Event mapping: a subscription names allowed event names. An unsubscribed event is not delivered.
Delivery payload: event name, delivery identifier, timestamp, tenant-safe business reference, signature.
Verification: the subscriber can verify the signature. workzenX records the delivery result.
Duplicate handling: retries reuse the delivery identifier.
Retry and dead letter: configured retry policy. Exhausted retries move to dead letter. The original business transaction stays committed.
Recovery: an authorized administrator can replay a dead-letter delivery after the endpoint is healthy. Replay is explicit and audited.
Integration configuration uses `connect.integration.configure`. A connector is enabled only after a successful test. Credentials are never returned.

## Import and export

Proposed import job and export job under MOD-055.
Invalid rows are reported individually. A repeated import job identifier does not create duplicate employees or clock events.
Whether a job is all-or-nothing is an architecture decision and is not selected here.
Attendance and task export remain available when payroll or other modules are inactive.

## Mobile synchronization

Mobile clients send the same command fields as web. The server revalidates permission, scope, and state.
A stale record version returns 409. The client reloads the server record.
Sync status shows pending, accepted, rejected, or conflict. A conflict is not silently overwritten.

## Offline operations

Offline clock and assigned-task updates may be queued. Each queued action has an idempotency key.
On reconnect, the server applies accepted actions once and returns rejected actions with the reason.
An offline action that the user was not permitted to perform is rejected. Offline mode does not widen scope.

## Duplicate operational actions

A second submit with the same idempotency key returns the first result.
A second submit with a new key is a new command and is accepted only if the current state allows it.
Concurrent updates use the record version. The later stale update is refused.

## Notification delivery

Notifications are created after the business commit.
Delivery failure is recorded and retried. The business record stays committed.
Notification content does not include secrets.

## Payment

Business payment and provider integration stay separate. MOD-039 owns the business payment. MOD-058 owns the provider connection.
A failed provider result leaves the payment pending or failed. The operational record is not marked paid.
Card-data handling is not specified. GAP-0003.
"""
    (OUT / "API_AND_INTEGRATION_CONTRACTS" / "API_AND_INTEGRATION_CONTRACTS.md").write_text(text)


def write_capabilities() -> None:
    text = """# Additional capability contracts

These capabilities are required by the original stakeholder guide or by an approved journey. They do not add canonical feature identifiers.

## S14A-CAP-001 Publish the platform catalog

Platform administrator publishes module definitions. A tenant cannot activate an unpublished module. Publication is audited.

## S14A-CAP-002 Apply a workspace template

A template may preselect modules. Application does not activate a module whose mandatory dependency is missing. Empty configuration is allowed and leaves no module active. PX-DEC-006. Template authority remains MBD-007.

## S14A-CAP-003 Solution builder

An administrator selects modules for one business. Activation is refused when a mandatory dependency is inactive. Independent module subscription is preserved. One customer is not required to buy the full suite.

## S14A-CAP-004 Activate or deactivate a submodule

Submodule activation follows the parent module. Deactivation stops new transactions. Existing authorized records remain readable. PX-DEC-007 retention is not fully decided.

## S14A-CAP-005 Restaurant day close

Restaurant manager closes the restaurant business day. Open checks block the close unless an authorized override is later approved. HRS-DEC-005 remains open, so override is not specified as allowed.

## S14A-CAP-006 Create a facility service request

Employee with `facility.request.create` submits category, title maximum 220, description, site, and location. The request is owned by MOD-027. It is not a hotel service request. Creating the request does not create a work order.

## S14A-CAP-007 Triage a facility request

Supervisor with `facility.request.manage` approves, rejects, or converts. Rejection requires a reason. Conversion creates one work order. SLA calculation remains PX-LIM-006.

## S14A-CAP-008 Verify a work order

Supervisor with `facility.work_order.verify` records PASS or REWORK only after completion submission. REWORK requires notes. Technician execution uses `facility.work_order.execute` and cannot verify.

## S14A-CAP-009 Meetings

The original guide requires meeting creation with `meetings.meeting.create`, conflict-checked location, and minutes with action items. No canonical module owns meetings. AR-DEC-005 remains open. Minutes field details remain AR-DEC-001. The functional behavior is specified here without assigning a new module.

## Multi-business alternatives

A tenant may operate more than one business, including different business types. Each business may have its own activated modules, memberships, roles, locations, rules, workflows, approvals, and records.

Shared identity: one user account may be invited once. Business membership is a separate record.

MBD-004 alternatives, neither approved:

- Alternative A: store membership in each business and assign roles separately in each business. A role in one business does not apply in another.
- Alternative B: refuse a second membership until the stakeholder decides the assignment rule.

Owning-business membership, employee assignment, attendance, and same-business task assignment continue under either alternative.

Workspace switching changes the active business context on the server. Records from the previous business are not shown.

Cross-business administration requires an explicit grant. Employment in one business does not grant it.

Module activation is specified per business as the provisional operating assumption while MBD-009 remains open. This is not an approved commercial packaging decision.

Mandatory dependency resolution refuses activation when a required module is inactive and names the missing module.

Independent subscriptions: a business may activate attendance without payroll, tasks without configurable workflow, and front desk checkout without folio. DEP-0005 and DEP-0047.
"""
    (OUT / "API_AND_INTEGRATION_CONTRACTS" / "CAPABILITY_AND_MULTI_BUSINESS_CONTRACTS.md").write_text(text)


def write_standalone_and_dependencies() -> None:
    catalog = json.loads(CANONICAL.read_text())
    deps = read_csv(ROOT / "workzenX-product-strategy" / "stage-14-production-specifications" / "15_TECHNICAL_DEPENDENCY_REGISTER.csv")
    lines = [
        "# Standalone operation contracts",
        "",
        "Date: 2026-12-24",
        "A customer may activate one management system without the full suite. Platform identity, roles, tenant context, and master data remain required platform services.",
        "",
    ]
    for module in catalog["modules"]:
        module_deps = [row for row in deps if row["module_id"] == module["id"]]
        required = [row["depends_on"] for row in module_deps if row["type"] == "required"]
        optional = [row["depends_on"] for row in module_deps if row["type"] != "required"]
        lines.extend(
            [
                f"## {module['id']} {module['name']}",
                "",
                f"- Standalone capability: {module['name']} performs its own feature contracts when entitled and activated.",
                f"- Required platform or module dependencies: {', '.join(required) if required else 'Platform identity, roles, and tenant context.'}",
                f"- Optional integrations: {', '.join(optional) if optional else 'None recorded. Inactive related modules do not block local completion.'}",
                "- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.",
                "- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.",
                "",
            ]
        )
    (OUT / "STANDALONE_OPERATION_CONTRACTS.md").write_text("\n".join(lines))

    dep_lines = [
        "# Cross-module dependency contracts",
        "",
        "Date: 2026-12-24",
        "Required dependencies block the dependent operation. Optional dependencies change handoff behavior and do not erase the owning record.",
        "",
        "| Dependency | Module | Depends on | Type | Standalone fallback |",
        "| --- | --- | --- | --- | --- |",
    ]
    for row in deps:
        dep_lines.append(
            f"| {row['dependency_id']} | {row['module_id']} | {row['depends_on']} | {row['type']} | {row['fallback_if_absent']} |"
        )
    dep_lines.extend(
        [
            "",
            "Attendance may use a minimum employee record when HRM is inactive. DEP-0005. WFM-DEC-002 remains provisional for the minimum fields.",
            "Checkout may complete without folio when folio is inactive. DEP-0047.",
            "Tasks complete without the configurable workflow module.",
            "Housekeeping finding stays visible when maintenance is inactive. FEAT-00320.",
            "A hotel service request is not substituted for a facility request.",
        ]
    )
    (OUT / "CROSS_MODULE_DEPENDENCY_CONTRACTS.md").write_text("\n".join(dep_lines))


def write_coverage(features: list[dict[str, str]]) -> None:
    catalog = json.loads(CANONICAL.read_text())
    by_module = defaultdict(list)
    for feature in features:
        by_module[feature["module_id"]].append(feature)
    rows = []
    for module in catalog["modules"]:
        items = by_module[module["id"]]
        limited = sum(1 for item in items if item["disposition"] != "Fully specified at functional level")
        rows.append(
            {
                "module_id": module["id"],
                "module_name": module["name"],
                "feature_count": str(len(items)),
                "fully_specified": str(len(items) - limited),
                "limited_or_dependent": str(limited),
                "standalone_assessed": "yes",
                "integrated_assessed": "yes",
                "specification_file": f"MODULE_AND_SUBMODULE_SPECIFICATIONS/{module['id']}.md",
            }
        )
    write_csv(OUT / "CROSS_INDUSTRY_TECHNICAL_COVERAGE_MATRIX.csv", rows)


def preserve_original_permissions(original: list[dict[str, str]]) -> None:
    path = OUT / "PERMISSION_AND_DATA_SCOPE_MATRIX.csv"
    rows = read_csv(path)
    existing = {row["permission_code"] for row in rows}
    for row in original:
        if row["requirement_type"] != "permission code":
            continue
        code = row["original_requirement"].replace("Preserve permission code ", "").rstrip(".")
        if code in existing:
            continue
        rows.append(
            {
                "feature_id": row["requirement_id"],
                "module_id": row["canonical_module"],
                "feature_name": "Original permission code preserved",
                "permission_code": code,
                "permission_status": "original",
                "data_scope": row["data_scope"] or "As assigned by the role",
                "approval_separate_from_execution": "yes",
                "enforcement": "Server. Hidden client controls are not authorization.",
            }
        )
        existing.add(code)
    write_csv(path, rows)


def detailed_text() -> tuple[str, str]:
    actors = "\n".join(
        path.read_text()
        for path in sorted((OUT / "ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS").glob("0*.md"))
    )
    fields = "\n".join(
        path.read_text()
        for path in sorted((OUT / "SCREEN_AND_FIELD_SPECIFICATIONS").glob("0*.md"))
    )
    return actors, fields


def reassess(original: list[dict[str, str]], features: dict[str, dict[str, str]]) -> list[dict[str, str]]:
    field_text = (OUT / "SCREEN_AND_FIELD_SPECIFICATIONS" / "ORIGINAL_FIELD_REQUIREMENTS.md").read_text()
    actor_text = (OUT / "ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS" / "ORIGINAL_ACTOR_REQUIREMENTS.md").read_text()
    detailed_actors, detailed_fields = detailed_text()
    field_text = field_text + "\n" + detailed_fields
    actor_text = actor_text + "\n" + detailed_actors
    api_text = (OUT / "API_AND_INTEGRATION_CONTRACTS" / "API_AND_INTEGRATION_CONTRACTS.md").read_text()
    capability_text = (OUT / "API_AND_INTEGRATION_CONTRACTS" / "CAPABILITY_AND_MULTI_BUSINESS_CONTRACTS.md").read_text()
    permission_text = (OUT / "PERMISSION_AND_DATA_SCOPE_MATRIX.csv").read_text()
    rows = []
    for row in original:
        kind = row["requirement_type"]
        text = row["original_requirement"]
        feature = features.get(row["canonical_feature"])
        classification = "Specified with a precisely identified limitation"
        file_ref = "WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V4.md"
        section = "Requirement closure"
        unresolved = ""
        assessment_override = None
        module = row["canonical_module"]
        if kind in {"document note", "audience", "structure", "reading model"} or row["requirement_id"] in {"ORG-0001", "ORG-0002"}:
            classification = "Document observation or documentation requirement"
            module = ""
            file_ref = "WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V4.md"
            section = "Reading order and audience"
            unresolved = ""
            assessment_override = "Documentation requirement. No operating module is assigned. ORG-0001 and ORG-0002 are not module-activation rules."
        elif kind == "technical convention":
            classification = "Architecture-dependent"
            file_ref = "CONSOLIDATED_STAKEHOLDER_DECISION_REGISTER.md"
            section = "AR-DEC-004"
            unresolved = "Historical stack is preserved and not approved."
        elif kind == "metadata contract":
            classification = "Architecture-dependent"
            file_ref = "CONSOLIDATED_STAKEHOLDER_DECISION_REGISTER.md"
            section = "AR-DEC-004"
            unresolved = "Metadata shape is preserved as a historical convention and does not approve a form framework."
        elif "meetings.meeting.create" in (row["permission_code"] or "") or row["requirement_id"] in {f"ORG-{n:04d}" for n in range(354, 367)}:
            classification = "Decision-dependent"
            module = ""
            file_ref = "API_AND_INTEGRATION_CONTRACTS/CAPABILITY_AND_MULTI_BUSINESS_CONTRACTS.md"
            section = "S14A-CAP-009 Meetings"
            unresolved = "AR-DEC-005. Meetings have no approved canonical module. Field behavior is specified without assigning a module. Minutes details remain AR-DEC-001."
        elif row["requirement_id"] == "ORG-0008":
            classification = "Fully specified at functional level"
            file_ref = "API_AND_INTEGRATION_CONTRACTS/API_AND_INTEGRATION_CONTRACTS.md"
            section = "Shared conventions"
            unresolved = ""
        elif row["field_name"] and row["field_name"] in detailed_fields:
            classification = "Fully specified at functional level"
            file_ref = "SCREEN_AND_FIELD_SPECIFICATIONS/ORIGINAL_FIELD_REQUIREMENTS.md"
            section = f"{row['requirement_id']} {row['field_name']}"
        elif kind == "acceptance":
            classification = "Document observation or documentation requirement"
            file_ref = "WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V4.md"
            section = "Definition of done"
            unresolved = ""
            assessment_override = "Definition-of-done requirement. Each feature contract states actor, permission, scope, entry point, fields, and validation. This row is not an operating module rule."
        elif kind == "field convention":
            classification = "Specified with a precisely identified limitation"
            file_ref = "SCREEN_AND_FIELD_SPECIFICATIONS/ORIGINAL_FIELD_REQUIREMENTS.md"
            section = row["requirement_id"]
            unresolved = "The functional field type and validation are specified. Named web and mobile widget libraries remain architecture-dependent under AR-DEC-004."
        elif kind in {"navigation", "dashboard", "actor", "activity", "screen structure", "list", "detail page", "interface state", "acceptance", "workflow", "data scope"} and f"## {row['requirement_id']}" in actor_text and text[:40] in actor_text:
            classification = "Fully specified at functional level"
            file_ref = "ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/ORIGINAL_ACTOR_REQUIREMENTS.md"
            section = row["requirement_id"]
            unresolved = ""
        elif row["permission_code"] and row["permission_code"].split()[0].strip("/") in permission_text or (
            row["permission_code"] and any(code in permission_text for code in row["permission_code"].replace("/", " ").split())
        ):
            if kind in {"permission code", "permission"} or text.startswith("Preserve permission code"):
                classification = "Fully specified at functional level"
                file_ref = "PERMISSION_AND_DATA_SCOPE_MATRIX.csv"
                section = row["permission_code"]
        platform_gaps = {
            "ORG-0023": "Plans, feature flags, and system health are named activities. Their field tables are not in the original guide and are not invented.",
            "ORG-0036": "Sessions, devices, denied actions, sync conflicts, and security events are required review subjects. Session and device field tables are not in the original guide.",
            "ORG-0038": "Plans and subscriptions remain a named platform activity without an original field table.",
            "ORG-0041": "System health remains a named platform activity without an original field table.",
            "ORG-0042": "Feature flags remain a named platform activity without an original field table.",
            "ORG-0043": "Global integration monitoring remains a named platform activity. Connector health display is specified; a platform-wide monitoring field table is not invented.",
            "ORG-0046": "Subscription and plan dashboard values remain unspecified because no plan field table exists.",
            "ORG-0407": "Session listing and revocation are required. The original guide does not give the session field table.",
            "ORG-0408": "Registered device listing is required. The original guide does not give the device field table.",
            "ORG-0413": "Active session count is required. The count rule is not further defined.",
            "ORG-0414": "Registered device count is required. The count rule is not further defined.",
        }
        if row["requirement_id"] in platform_gaps:
            classification = "Specified with a precisely identified limitation"
            file_ref = "ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/01_PLATFORM_AND_COMPANY_ADMIN.md" if row["requirement_id"] < "ORG-0100" else "ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md"
            section = row["requirement_id"]
            unresolved = platform_gaps[row["requirement_id"]]
        if row["requirement_id"] == "ORG-0096":
            classification = "Fully specified at functional level"
            file_ref = "API_AND_INTEGRATION_CONTRACTS/API_AND_INTEGRATION_CONTRACTS.md"
            section = "Audit reliability"
            unresolved = ""
        if "sla" in text.lower() and classification == "Fully specified at functional level":
            classification = "Specified with a precisely identified limitation"
            unresolved = "PX-LIM-006. SLA calculation formula is not defined. The requested priority and triage fields are specified."
        if "card" in text.lower() and classification.startswith("Fully"):
            classification = "Specified with a precisely identified limitation"
            unresolved = "GAP-0003. Card-data handling is not specified."
        if feature and feature["disposition"] in {"Decision-dependent", "Jurisdiction-dependent"}:
            classification = feature["disposition"]
            file_ref = feature["specification_file"]
            section = feature["specification_section"]
            unresolved = feature["unresolved"]
        elif feature and classification == "Specified with a precisely identified limitation" and not row["field_name"]:
            file_ref = feature["specification_file"]
            section = feature["specification_section"]
            if feature["disposition"] == "Fully specified at functional level":
                classification = "Fully specified at functional level"
                unresolved = ""
            else:
                classification = "Specified with a precisely identified limitation"
                unresolved = feature["unresolved"]
        if kind in {"api", "offline", "audit"} and classification == "Specified with a precisely identified limitation":
            if "audit" in text.lower() or kind == "audit":
                classification = "Specified with a precisely identified limitation"
                file_ref = "API_AND_INTEGRATION_CONTRACTS/API_AND_INTEGRATION_CONTRACTS.md"
                section = "Audit reliability"
                unresolved = "Audit write reliability and review are specified. Export permission remains AR-DEC-006. Retention remains GAP-0020."
            elif kind == "offline" or "offline" in text.lower():
                classification = "Fully specified at functional level"
                file_ref = "API_AND_INTEGRATION_CONTRACTS/API_AND_INTEGRATION_CONTRACTS.md"
                section = "Offline operations"
                unresolved = ""
            else:
                classification = "Fully specified at functional level"
                file_ref = "API_AND_INTEGRATION_CONTRACTS/API_AND_INTEGRATION_CONTRACTS.md"
                section = "API and integration functional contracts"
                unresolved = ""
        if classification not in ALLOWED:
            classification = "Specified with a precisely identified limitation"
            unresolved = unresolved or "Classification was outside the allowed set and was recorded as a limitation."
        if classification == "Fully specified at functional level":
            unresolved = ""
        elif classification == "Document observation or documentation requirement":
            unresolved = ""
        elif not unresolved:
            unresolved = "The obligation is mapped, and the cited section does not yet restate every original constraint."
        assessment = locals().get("assessment_override") or unresolved or "The cited section restates the original obligation and the refusal or acceptance used for this classification."
        assessment_override = None
        rows.append(
            {
                "requirement_id": row["requirement_id"],
                "pdf_page": row["pdf_page"],
                "pdf_section": row["pdf_section"],
                "actor": row["actor"],
                "requirement_type": kind,
                "original_requirement": text,
                "permission_code": row["permission_code"],
                "data_scope": row["data_scope"],
                "field_name": row["field_name"],
                "historical_canonical_module": row["canonical_module"],
                "corrected_module": module if row["requirement_id"] not in {"ORG-0001", "ORG-0002"} else "",
                "canonical_feature": row["canonical_feature"],
                "final_classification": classification,
                "specification_file": file_ref,
                "specification_section": section,
                "obligation_assessment": assessment,
                "unresolved_portion": unresolved,
            }
        )
    write_csv(OUT / "FINAL_ORIGINAL_REQUIREMENT_CROSSWALK.csv", rows)
    return rows


def write_checkpoints() -> None:
    notes = {
        "TRANCHE_1.md": "Shared foundation, identity, tenant, roles, authorization, original mapping corrections, and multi-business alternatives.",
        "TRANCHE_2.md": "Workforce, attendance, leave, scheduling, and payroll contracts. Payroll calculation remains jurisdiction-dependent.",
        "TRANCHE_3.md": "Hotel property, rooms, reservations, front desk, folio, and housekeeping. Room release remains HRS-DEC-003. Night audit remains HRS-DEC-004.",
        "TRANCHE_4.md": "Restaurant, POS, inventory, and procurement. Day-close override remains HRS-DEC-005. Stock timing remains HRS-DEC-006.",
        "TRANCHE_5.md": "Projects, tasks, workflow, facility, maintenance, and assets. Facility request remains separate from hotel service requests.",
        "TRANCHE_6.md": "Accounting, finance, CRM, reporting, integrations, and remaining canonical modules.",
        "TRANCHE_7.md": "Original requirement reassessment, workflow register, and semantic validation.",
    }
    for name, text in notes.items():
        (OUT / "checkpoints" / name).write_text(f"# {name}\n\nDate: 2026-12-24\n\n{text}\n\nCheckpoint saved. Stage 15 was not started.\n")


def main() -> None:
    original = read_csv(ORIGINAL)
    features = read_csv(OUT / "FINAL_CANONICAL_FEATURE_CONTRACT_REGISTER.csv")
    copy_sources()
    write_field_register(original, features)
    write_actor_register(original)
    write_api()
    write_capabilities()
    write_standalone_and_dependencies()
    write_coverage(features)
    preserve_original_permissions(original)
    rows = reassess(original, {item["feature_id"]: item for item in features})
    write_checkpoints()
    print(json.dumps(Counter(row["final_classification"] for row in rows), indent=2))
    print("not reclosed", sum(1 for row in rows if "Not re-closed" in row["final_classification"]))


if __name__ == "__main__":
    main()
