#!/usr/bin/env python3
"""Build the Stage 14A final specification registers and module contracts.

Historical Stage 14 and the audited Stage 14A correction package are read only.
"""

from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "workzenX-product-strategy" / "stage-14a-final-specification"
PRIOR = ROOT / "workzenX-product-strategy" / "stage-14a-audit-corrections"
CANONICAL = ROOT / "prototype" / "lib" / "sim" / "canonical.json"
ORIGINAL = ROOT / "workzenX-product-strategy" / "advanced-research" / "02_ORIGINAL_REQUIREMENT_REGISTER.csv"
SUBS = ROOT / "workzenX-research" / "04_module_specifications" / "submodules"
FR_REGISTER = ROOT / "workzenX-research" / "04_module_specifications" / "FUNCTIONAL_REQUIREMENTS_REGISTER.md"
DEPS = ROOT / "workzenX-product-strategy" / "stage-14-production-specifications" / "15_TECHNICAL_DEPENDENCY_REGISTER.csv"

ORIGINAL_CODES = {
    "core.user.create",
    "core.role.manage",
    "core.tenant.configure",
    "workforce.employee.create",
    "workforce.employee.update",
    "attendance.clock.execute",
    "attendance.correction.approve",
    "tasks.task.create",
    "tasks.task.execute",
    "facility.request.create",
    "facility.request.manage",
    "facility.work_order.assign",
    "facility.work_order.verify",
    "facility.work_order.execute",
    "facility.work_order.view",
    "housekeeping.cleaning.execute",
    "housekeeping.lost_found.create",
    "housekeeping.assignment.assign",
    "housekeeping.inspection.verify",
    "assets.asset.view",
    "meetings.meeting.create",
    "connect.integration.configure",
    "connect.webhook.manage",
    "audit.view",
}

# Feature-specific authority. Original codes are marked original. Others are proposed.
AUTHORITY = {
    "FEAT-00023": ("attendance.clock.execute", "OWN", "original"),
    "FEAT-00198": ("attendance.clock.execute", "OWN", "original"),
    "FEAT-00236": ("attendance.clock.execute", "OWN", "original"),
    "FEAT-00024": ("attendance.clock.execute", "OWN", "original"),
    "FEAT-00201": ("attendance.correction.approve", "COMPANY/SITE", "original"),
    "FEAT-00221": ("core.user.create", "COMPANY", "original"),
    "FEAT-00218": ("core.user.create", "COMPANY", "original"),
    "FEAT-00013": ("core.role.manage", "COMPANY", "original"),
    "FEAT-00222": ("core.role.manage", "COMPANY", "original"),
    "FEAT-00217": ("core.tenant.configure", "COMPANY", "original"),
    "FEAT-00231": ("core.tenant.configure", "COMPANY", "original"),
    "FEAT-00220": ("core.tenant.configure", "COMPANY", "original"),
    "FEAT-00224": ("workforce.employee.create", "COMPANY/SITE", "original"),
    "FEAT-00226": ("workforce.employee.update", "COMPANY/SITE", "original"),
    "FEAT-00030": ("tasks.task.create", "TEAM", "original"),
    "FEAT-00185": ("tasks.task.create", "TEAM", "original"),
    "FEAT-00208": ("tasks.task.execute", "OWN/ASSIGNED", "original"),
    "FEAT-00009": ("housekeeping.assignment.assign", "SITE", "original"),
    "FEAT-00315": ("housekeeping.assignment.assign", "SITE", "original"),
    "FEAT-00018": ("housekeeping.cleaning.execute", "OWN/ASSIGNED", "original"),
    "FEAT-00319": ("housekeeping.inspection.verify", "SITE", "original"),
    "FEAT-00322": ("housekeeping.lost_found.create", "SITE", "original"),
    "FEAT-00120": ("facility.work_order.execute", "OWN/ASSIGNED", "original"),
    "FEAT-00332": ("facility.work_order.assign", "SITE", "original"),
    "FEAT-00333": ("facility.work_order.execute", "ASSIGNED", "original"),
    "FEAT-00070": ("audit.view", "COMPANY/SITE", "original"),
    "FEAT-00347": ("connect.integration.configure", "COMPANY", "original"),
    "FEAT-00014": ("connect.integration.configure", "COMPANY", "original"),
}

MODULE_AUTHORITY = {
    "MOD-048": ("identity.account.manage", "COMPANY", "proposed"),
    "MOD-049": ("core.role.manage", "COMPANY", "original"),
    "MOD-050": ("core.tenant.configure", "COMPANY", "original"),
    "MOD-057": ("core.tenant.configure", "COMPANY", "original"),
    "MOD-025": ("workflow.design", "BUSINESS", "proposed"),
    "MOD-051": ("workflow.execute", "ASSIGNED", "proposed"),
    "MOD-052": ("notification.receive", "OWN", "proposed"),
    "MOD-053": ("audit.view", "COMPANY/SITE", "original"),
    "MOD-023": ("tasks.task.execute", "OWN/ASSIGNED", "original"),
    "MOD-029": ("workforce.employee.update", "COMPANY/SITE", "original"),
    "MOD-031": ("attendance.clock.execute", "OWN", "original"),
    "MOD-032": ("leave.request", "OWN", "proposed"),
    "MOD-033": ("schedule.publish", "SITE", "proposed"),
    "MOD-003": ("reservations.manage", "SITE", "proposed"),
    "MOD-004": ("frontdesk.checkin", "SITE", "proposed"),
    "MOD-002": ("rooms.status.manage", "SITE", "proposed"),
    "MOD-006": ("housekeeping.cleaning.execute", "OWN/ASSIGNED", "original"),
    "MOD-018": ("pos.check.manage", "SITE", "proposed"),
    "MOD-027": ("facility.work_order.view", "SITE", "original"),
    "MOD-041": ("procurement.document.create", "BUSINESS", "proposed"),
    "MOD-042": ("inventory.stock.manage", "SITE", "proposed"),
    "MOD-054": ("connect.integration.configure", "COMPANY", "original"),
    "MOD-053": ("audit.view", "COMPANY/SITE", "original"),
}

QUERY_WORDS = ("report", "dashboard", "review", "view", "search", "monitor", "check membership", "compare", "identify", "forecast")
CONFIG_WORDS = ("configure", "define", "maintain", "classify", "set ", "map ", "publish channel", "restrict")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def load_submodules() -> dict[str, str]:
    texts = {}
    for path in SUBS.glob("SUB-*.md"):
        texts[path.name[:8]] = path.read_text()
    return texts


def feature_source(feature: dict, text: str) -> dict[str, str]:
    fid = feature["id"]
    fr_id = ""
    fr_text = ""
    evidence = ""
    match = re.search(rf"{fid} .*\(([^)]+)\)\. (FR-\d+): ([^\n]+)", text)
    if match:
        evidence, fr_id, fr_text = match.group(1), match.group(2), match.group(3).strip()
    acceptance = ""
    ac = re.search(rf"AC-\d+:[^\n]*{fid}: ([^\n]+)", text)
    if ac:
        acceptance = ac.group(1).strip()
    rules = []
    for line in text.splitlines():
        if line.startswith("- BR-") and (fid in line or fr_id and fr_id in line):
            rules.append(line[2:].strip())
    if not rules:
        # Keep submodule rules that name the feature's object words, otherwise the operational behavior paragraph.
        behavior = re.search(r"## Operational behavior\n\n(.+)", text)
        if behavior:
            rules.append(behavior.group(1).strip())
    states = ""
    state_match = re.search(r"## Entity states\n\n(.+)", text)
    if state_match:
        states = state_match.group(1).strip()
    unresolved = ""
    unresolved_match = re.search(r"## Unresolved decisions\n\n(.+)", text)
    if unresolved_match:
        unresolved = unresolved_match.group(1).strip()
    standalone = ""
    standalone_match = re.search(r"## Standalone and multi-business notes\n\n(.+)", text)
    if standalone_match:
        standalone = standalone_match.group(1).strip()
    actors = ""
    actors_match = re.search(r"## Actors and responsibilities\n\n(.+)", text) or re.search(r"## User roles and actors\n\n(.+)", text)
    if actors_match:
        actors = actors_match.group(1).strip()
    return {
        "fr_id": fr_id,
        "fr_text": fr_text,
        "evidence": evidence,
        "acceptance": acceptance,
        "rules": " ".join(rules),
        "states": states,
        "unresolved": unresolved,
        "standalone": standalone,
        "actors": actors,
    }


def operation_class(name: str) -> str:
    lower = name.lower()
    action_words = (
        "check in",
        "check out",
        "check a guest",
        "close",
        "create",
        "assign",
        "approve",
        "submit",
        "record",
        "cancel",
        "reverse",
        "release",
        "maintain",
        "update",
    )
    if any(word in lower for word in action_words):
        return "state-changing command"
    if any(word in lower for word in QUERY_WORDS):
        return "query or report"
    if any(word in lower for word in CONFIG_WORDS):
        return "configuration"
    if any(word in lower for word in ("import", "export", "schedule a data", "recalculate", "retry", "escalate")):
        return "background or exchange operation"
    return "state-changing command"


MODULE_VIEW = {
    "MOD-006": ("housekeeping.assignment.assign", "SITE", "original"),
    "MOD-027": ("facility.work_order.view", "SITE", "original"),
    "MOD-028": ("assets.asset.view", "SITE", "original"),
    "MOD-053": ("audit.view", "COMPANY/SITE", "original"),
    "MOD-023": ("tasks.task.execute", "OWN/ASSIGNED", "original"),
    "MOD-031": ("attendance.clock.execute", "OWN", "original"),
}


def authority_for(feature: dict) -> tuple[str, str, str]:
    if feature["id"] in AUTHORITY:
        return AUTHORITY[feature["id"]]
    name = feature["name"].lower()
    module = feature["moduleId"]
    if operation_class(feature["name"]) == "query or report":
        if module in MODULE_VIEW:
            return MODULE_VIEW[module]
        if module in MODULE_AUTHORITY:
            permission, scope, kind = MODULE_AUTHORITY[module]
            if kind == "original":
                return (permission, scope, kind)
        return (module.lower().replace("mod-", "mod") + ".record.view", "SCOPE OF CALLER", "proposed")
    if any(word in name for word in ("approve", "reject", "verify", "inspect")):
        if module == "MOD-031":
            return ("attendance.correction.approve", "COMPANY/SITE", "original")
        if module == "MOD-006":
            return ("housekeeping.inspection.verify", "SITE", "original")
        if module == "MOD-027":
            return ("facility.work_order.verify", "SITE", "original")
        return ("*.approve", "CONFIGURED", "original")
    if any(word in name for word in ("create", "add ", "record ", "submit", "open ")):
        if module == "MOD-023":
            return ("tasks.task.create", "TEAM", "original")
        if module == "MOD-027":
            return ("facility.request.create", "OWN", "original")
        if module == "MOD-029":
            return ("workforce.employee.create", "COMPANY/SITE", "original")
        if module == "MOD-048":
            return ("core.user.create", "COMPANY", "original")
        if module in MODULE_AUTHORITY:
            return MODULE_AUTHORITY[module]
    action = "operate"
    if any(word in name for word in ("create", "add ", "record ", "submit", "open ")):
        action = "create"
    elif any(word in name for word in ("update", "edit", "change", "assign", "maintain")):
        action = "update"
    elif any(word in name for word in ("cancel", "void", "close", "complete")):
        action = "close"
    scope = "BUSINESS"
    if module in MODULE_AUTHORITY and MODULE_AUTHORITY[module][2] == "original" and action == "operate":
        return MODULE_AUTHORITY[module]
    if module in MODULE_AUTHORITY:
        scope = MODULE_AUTHORITY[module][1]
    return (module.lower().replace("mod-", "mod") + f".record.{action}", scope, "proposed")


def prior_contracts() -> dict[str, str]:
    found = {}
    folder = PRIOR / "PRIORITY_OPERATIONAL_CONTRACTS"
    for path in folder.glob("*.md"):
        text = path.read_text()
        parts = re.split(r"^## ", text, flags=re.M)
        for part in parts[1:]:
            header = part.splitlines()[0]
            match = re.match(r"(FEAT-\d+)\s+", header)
            if match and "Classification:" in part:
                found[match.group(1)] = part.strip()
    return found


def prior_behavior() -> dict[str, str]:
    rows = read_csv(PRIOR / "CORRECTED_FEATURE_CONTRACT_REGISTER.csv")
    return {row["feature_id"]: row["feature_specific_behavior"] for row in rows}


FEATURE_LIMITS = {
    "FEAT-00029": ("Jurisdiction-dependent", "WFM-DEC-008. Multi-location payroll calculation is not invented."),
    "FEAT-00080": ("Jurisdiction-dependent", "WFM-DEC-008. Regular payroll calculation waits for jurisdiction rules. Time inputs and refusal are specified."),
    "FEAT-00081": ("Jurisdiction-dependent", "WFM-DEC-008. Off-cycle payroll calculation is not invented."),
    "FEAT-00249": ("Jurisdiction-dependent", "WFM-DEC-008. Calculation inputs may be recorded. Formulas are not invented."),
    "FEAT-00250": ("Jurisdiction-dependent", "WFM-DEC-008. Unresolved jurisdiction obligations are recorded and block calculation."),
    "FEAT-00251": ("Jurisdiction-dependent", "WFM-DEC-008. Payroll from imported time does not invent a formula. Leave management is not required."),
    "FEAT-00203": ("Specified with a precisely identified limitation", "Export of approved time is specified. Payroll calculation remains outside this feature and WFM-DEC-008."),
    "FEAT-00311": ("Jurisdiction-dependent", "Tax display may show an entered amount. Tax calculation rules are not invented."),
    "FEAT-00255": ("Decision-dependent", "HRS-DEC-004. Business-date advance is specified only as a requested close, and hard stops are not approved."),
    "FEAT-00011": ("Decision-dependent", "HRS-DEC-004. Business-date close is specified. Hard stops are not approved, and the date does not advance while a required check remains failed and no exception is recorded."),
    "FEAT-00006": ("Decision-dependent", "HRS-DEC-001. Not-ready arrival handling is not decided. Alternative A refuses check-in to a not-ready room. Alternative B allows authorized continuation. Neither alternative is approved."),
    "FEAT-00298": ("Decision-dependent", "HRS-DEC-004. Night-audit checks are listed. Hard stops are not approved, so the date does not advance on an unresolved exception."),
    "FEAT-00300": ("Decision-dependent", "HRS-DEC-004. A night-audit exception can be recorded. Whether it blocks the close is not decided."),
    "FEAT-00317": ("Decision-dependent", "HRS-DEC-003. Inspection PASS is recorded. Room release is a separate action and is not implied by PASS."),
    "FEAT-00269": ("Decision-dependent", "HRS-DEC-003. Ready is not set by inspection PASS while the release decision is open."),
    "FEAT-00230": ("Decision-dependent", "MBD-004. Alternatives are specified. A temporary refusal is not the permanent product rule."),
    "FEAT-00225": ("Decision-dependent", "MBD-004. Owning-business assignment is specified. Multi-business assignment waits for the decision."),
    "FEAT-00209": ("Decision-dependent", "MBD-004. Same-business assignment is specified. Cross-business assignment waits for the grant model."),
    "FEAT-00186": ("Decision-dependent", "MBD-005. Records stay with the owning business until a sharing model is decided."),
    "FEAT-00259": ("Decision-dependent", "MBD-003 and MBD-004. Multi-property access is specified as an explicit grant. Hierarchy is not approved."),
    "FEAT-00135": ("Specified with a precisely identified limitation", "GAP-0003. Card-data handling and fraud-score rules are not specified. The payment remains pending or held and is not marked captured."),
    "FEAT-00370": ("Specified with a precisely identified limitation", "GAP-0003. A payment may be held for review. Card-data rules are not specified."),
    "FEAT-00070": ("Specified with a precisely identified limitation", "Audit review is specified. Export permission remains AR-DEC-006. Retention remains GAP-0020."),
}


def decision_note(feature: dict, source: dict[str, str]) -> tuple[str, str]:
    if feature["id"] in FEATURE_LIMITS:
        return FEATURE_LIMITS[feature["id"]]
    name = feature["name"].lower()
    if feature["moduleId"] == "MOD-034":
        return (
            "Jurisdiction-dependent",
            "WFM-DEC-008 remains open. Inputs, refusal, and handoff are specified. No pay formula is invented.",
        )
    if "tax" in name and "calculate" in name:
        return ("Jurisdiction-dependent", "Tax calculation is not invented. An entered amount may be stored.")
    evidence = source.get("evidence", "")
    if evidence in {"PROPOSED", "PARTIALLY VERIFIED"} and feature["coverage"] in {"research backlog", "future"}:
        return (
            "Specified with a precisely identified limitation",
            f"Evidence status is {evidence} and catalog coverage is {feature['coverage']}. "
            f"The functional requirement {source.get('fr_id')} and its acceptance criterion are specified. "
            "Competitor verification is not claimed. No separate missing field was found beyond that evidence status.",
        )
    return (
        "Fully specified at functional level",
        "No feature-specific decision blocks this functional contract. Module-level open decisions are not applied unless this feature depends on them.",
    )


def fields_for(feature: dict, permission: str, original_rows: list[dict[str, str]]) -> str:
    matched = []
    for row in original_rows:
        if not row.get("field_name"):
            continue
        codes = row.get("permission_code", "")
        if row.get("canonical_feature") == feature["id"] or (codes and permission in codes and row.get("canonical_module") == feature["moduleId"]):
            matched.append(
                f"{row['field_name']} ({row['field_type'] or 'text'}; required {row['required_rule'] or 'as stated'}): {row['original_requirement']}"
            )
    if matched:
        return " ".join(matched)
    return (
        f"Inputs for {feature['id']} are the values required to perform this requirement: {feature.get('fr_text') or feature['name']}. "
        "No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion."
    )


def render_contract(feature: dict, module: dict, submodule: dict, source: dict, prior: str, behavior: str, original_rows: list[dict[str, str]]) -> tuple[str, dict]:
    permission, scope, code_kind = authority_for(feature)
    op = operation_class(feature["name"])
    classification, unresolved = decision_note(feature, source)
    states = source["states"]
    if op == "query or report":
        transition = (
            f"{feature['id']} is a query or report. It reads or presents {feature['name']} and does not change the operational state. "
            "A failed read returns an authorization or validation error and leaves records unchanged."
        )
    elif states:
        transition = f"{feature['id']} follows these {submodule['id']} states: {states}"
    else:
        transition = (
            f"Success of {feature['name']} produces the result stated in the acceptance criterion. "
            f"Refusal leaves the prior state of the {submodule['name']} record unchanged."
        )
    prior_rules = ""
    prior_inputs = ""
    prior_failure = ""
    prior_api = ""
    if prior:
        rule_line = re.search(r"7\. Business rules: (.+)", prior)
        if rule_line:
            prior_rules = rule_line.group(1).strip()
        input_line = re.search(r"5\. Inputs: (.+)", prior)
        if input_line:
            prior_inputs = input_line.group(1).strip()
        fail_line = re.search(r"15\. Failure: (.+)", prior)
        if fail_line:
            prior_failure = fail_line.group(1).strip()
        api_line = re.search(r"14\. API: (.+)", prior)
        if api_line:
            prior_api = api_line.group(1).strip()
    rules = prior_rules or source["rules"] or source["fr_text"]
    behavior_sentence = behavior or source["fr_text"]
    if feature["id"] in {"FEAT-00230", "FEAT-00225", "FEAT-00209", "FEAT-00186"}:
        behavior_sentence = "The cross-business grant is specified as an open decision with two alternatives."
        rules = (
            "MBD-004 or MBD-005 remains open. Alternative A stores the requested membership or assignment "
            "and requires a separate business-specific role; membership does not copy a role from another business. "
            "Alternative B refuses the cross-business grant until the stakeholder decides. "
            "Neither alternative is approved. A temporary prototype refusal is not a permanent product restriction. "
            "The owning-business path continues to operate."
        )
        acceptance = (
            "The specification records both alternatives and the decision required. "
            "It does not approve second-business membership, cross-business assignment, or record sharing. "
            "The first business membership and same-business operation remain available."
        )
        unresolved = FEATURE_LIMITS[feature["id"]][1] + " Decision required: choose Alternative A or Alternative B, and state whether roles are assigned separately in each business."
    if feature["id"] == "FEAT-00006":
        behavior_sentence = "Check-in requires an assigned room and does not release any other room."
        rules = (
            "HRS-DEC-001 remains open. Alternative A refuses check-in when the assigned room is not ready. "
            "Alternative B allows an authorized continuation and records the exception. Neither alternative is approved. "
            "A temporary refusal is not the permanent property rule."
        )
        acceptance = (
            "The specification records both not-ready alternatives. It does not approve refusal or continuation. "
            "A ready assigned room can be checked in. Check-in does not release another room."
        )
    if feature["id"] == "FEAT-00019":
        rules = (
            "A housekeeping finding creates a maintenance request owned by MOD-027. "
            "The request is not a hotel service request. Creating the request does not by itself complete triage. "
            "A work order is created only by the authorized triage or conversion action. "
            "If MOD-027 is inactive, the housekeeping finding stays visible and no maintenance request is invented. "
            "The draft acceptance example that names a work order is treated as the later conversion result, not as an automatic create."
        )
    objective = source["fr_text"] or feature["name"]
    acceptance = source["acceptance"] or (
        f"An authorized actor completes {feature['name']}. An unauthorized actor is refused and the stored record is unchanged."
    )
    inputs = prior_inputs or fields_for({**feature, "fr_text": source["fr_text"]}, permission, original_rows)
    failure = prior_failure or (
        f"If {feature['name']} is refused, the {submodule['name']} record stays in its prior state. "
        "The caller can correct validation errors or reload the current state and retry only when the state still allows the action."
    )
    api = prior_api or f"Proposed operation for {feature['id']} {feature['name']}. Not an approved production endpoint."
    body = f"""## {feature['id']} {feature['name']}

- Disposition: {classification}
- Operation class: {op}
- Canonical feature: {feature['id']}
- Module and submodule: {module['id']} {module['name']} / {submodule['id']} {submodule['name']}

1. Business objective: {objective}
2. Business context: The operation runs inside one business of the current tenant. A tenant may operate other businesses. This feature does not read or change another business's records.
3. Actor and responsibility: {source['actors'] or 'The authorized business actor named by the module draft.'} The actor is responsible only for the action this feature names.
4. Module and submodule ownership: {module['id']} owns the operational record. {submodule['id']} owns this feature. A related module may read the result and does not take ownership.
5. Canonical feature identifier: {feature['id']}. Catalog coverage remains {feature['coverage']}. Coverage is not a completion claim.
6. Permission code and data scope: `{permission}` with scope {scope}. Code status: {code_kind}. Original dotted codes are preserved where the stakeholder guide named them. A proposed code is not an approved permission decision. Approval permission does not grant execution permission.
7. Navigation and screen entry point: Open {module['name']}, then {submodule['name']}, then {feature['name']}. The list is limited to the caller's scope. Search uses the record identifier and display name. The detail view shows the current result of {feature['name']} and only the actions allowed by `{permission}`.
8. Input fields and data types: {inputs}
9. Required and conditional fields: For {feature['id']}, required inputs are those listed above that the original rule or the functional requirement marks as required. Conditional inputs for {feature['name']} are required only when their stated condition is true. If {feature['name']} rejects, cancels, voids, holds, or restricts a record, the reason is required.
10. Preconditions: Active account, membership in the business that owns the record, commercial entitlement where {module['id']} is sold separately, {module['name']} activated for that business, `{permission}`, scope {scope}, and the state required by the acceptance criterion for {feature['id']}.
11. Business rules: {behavior_sentence} {rules} Functional requirement: {objective}
12. Validation rules: {feature['id']} returns 422 when a required value for {feature['name']} is missing or outside its stated constraint. A record outside the business or outside scope {scope} returns 403. A state that does not allow {feature['name']} returns 409. The prior record is unchanged.
13. Successful operational behavior: {acceptance}
14. State transitions: {transition}
15. Persisted records and data ownership: {module['id']} stores the record created or updated by {feature['id']}. The record carries tenant and business ownership. A client-submitted business identifier does not authorize the command.
16. Related module effects: After {feature['name']} commits, an active related module may read the result. If that module is inactive, {module['id']} keeps the committed record and the handoff remains pending or unavailable.
17. Standalone operation: {source['standalone'] or f'{module["name"]} performs {feature["name"]} when the module is entitled and active. Unrelated industry modules are not required.'}
18. Notifications and audit events: A successful state change by {feature['id']} writes an audit event in the same transaction. If that audit event cannot be stored, the command fails and the business state stays unchanged. Notification is queued after commit. Notification failure does not reverse {feature['name']}. A denied attempt is audited. A query does not change state.
19. API functional contract: {api} The server derives tenant and business context. A retryable command sends an idempotency key and the same key returns the original result. A stale version returns 409.
20. Failure conditions and recovery: {failure} Duplicate retry, concurrent update, and partial handoff failure follow the workflow register rows for {feature['id']}.
21. Reporting requirements: Lists and reports for {feature['name']} use the same scope as the operational screen. A metric without a formula is shown as unavailable. Consolidated cross-business reporting remains MBD-008.
22. Acceptance criteria: {acceptance} A refused attempt leaves the prior state unchanged and is visible to an authorized audit reviewer.
23. Supporting evidence or stakeholder source: {source['fr_id']} ({source['evidence']}). Submodule draft {submodule['id']}. Prior Stage 14A behavior is reused where it was feature-specific. Demonstration workspace names are not product scope.
24. Unresolved decisions and dependencies: {unresolved}
"""
    meta = {
        "feature_id": feature["id"],
        "module_id": module["id"],
        "submodule_id": submodule["id"],
        "feature_name": feature["name"],
        "catalog_coverage": feature["coverage"],
        "disposition": classification,
        "operation_class": op,
        "permission_code": permission,
        "permission_status": code_kind,
        "data_scope": scope,
        "functional_requirement": source["fr_id"],
        "evidence_status": source["evidence"],
        "business_rule": (behavior_sentence + " " + rules).strip(),
        "acceptance": acceptance,
        "state_rule": transition,
        "unresolved": unresolved,
        "specification_file": f"MODULE_AND_SUBMODULE_SPECIFICATIONS/{module['id']}.md",
        "specification_section": f"{feature['id']} {feature['name']}",
    }
    return body, meta


def build_contracts() -> list[dict]:
    catalog = json.loads(CANONICAL.read_text())
    modules = {item["id"]: item for item in catalog["modules"]}
    submodules = {item["id"]: item for item in catalog["submodules"]}
    texts = load_submodules()
    prior = prior_contracts()
    behaviors = prior_behavior()
    original_rows = read_csv(ORIGINAL)
    metas = []
    by_module = defaultdict(list)
    for feature in catalog["features"]:
        source = feature_source(feature, texts[feature["submoduleId"]])
        body, meta = render_contract(
            feature,
            modules[feature["moduleId"]],
            submodules[feature["submoduleId"]],
            source,
            prior.get(feature["id"], ""),
            behaviors.get(feature["id"], ""),
            original_rows,
        )
        metas.append(meta)
        by_module[feature["moduleId"]].append(body)
    out_dir = OUT / "MODULE_AND_SUBMODULE_SPECIFICATIONS"
    out_dir.mkdir(parents=True, exist_ok=True)
    for module in catalog["modules"]:
        features = [item for item in catalog["features"] if item["moduleId"] == module["id"]]
        subs = [item for item in catalog["submodules"] if item["moduleId"] == module["id"]]
        header = [
            f"# {module['id']} {module['name']}",
            "",
            "Date: 2026-12-24",
            "Status: Functional specification for review. Not implementation. Not architecture approval.",
            f"Catalog coverage: {module['coverage']}.",
            "",
            "## Submodules",
            "",
        ]
        for submodule in subs:
            header.append(f"- {submodule['id']} {submodule['name']} ({submodule['coverage']})")
        header.append("")
        header.append("## Feature contracts")
        header.append("")
        (out_dir / f"{module['id']}.md").write_text("\n".join(header) + "\n" + "\n".join(by_module[module["id"]]))
    write_csv(OUT / "FINAL_CANONICAL_FEATURE_CONTRACT_REGISTER.csv", metas)
    return metas


def classify_requirement(row: dict, feature_meta: dict[str, dict]) -> dict:
    kind = row["requirement_type"]
    text = row["original_requirement"]
    module = row["canonical_module"]
    feature = row["canonical_feature"]
    section = ""
    file_ref = ""
    missing = ""
    classification = "Specified with a precisely identified limitation"
    if kind == "document note":
        classification = "Document observation or documentation requirement"
        section = row["requirement_id"]
        file_ref = "FINAL_ORIGINAL_REQUIREMENT_CROSSWALK.csv"
        missing = "None. The page contains no extractable requirement."
        module = ""
    elif kind in {"audience", "structure", "reading model"}:
        classification = "Document observation or documentation requirement"
        section = "Reading order and audience"
        file_ref = "WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V4.md"
        missing = "None for the documentation obligation. This record is not an operating module rule."
        module = ""
    elif kind == "technical convention":
        classification = "Architecture-dependent"
        section = "AR-DEC-004"
        file_ref = "CONSOLIDATED_STAKEHOLDER_DECISION_REGISTER.md"
        missing = "The historical stack is preserved and not approved. Server authority is specified separately."
    elif kind == "metadata contract":
        classification = "Specified with a precisely identified limitation"
        section = "Metadata conventions"
        file_ref = "SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md"
        missing = "The metadata shape is specified as a historical convention. It does not approve a form framework. AR-DEC-004."
    elif "tax" in text.lower() or "payroll" in text.lower() and "jurisdiction" in text.lower():
        classification = "Jurisdiction-dependent"
        missing = "Jurisdiction rule is not invented."
    elif row["requirement_id"] in {"ORG-0001", "ORG-0002"}:
        classification = "Document observation or documentation requirement"
        module = ""
    if feature and feature in feature_meta:
        meta = feature_meta[feature]
        file_ref = meta["specification_file"]
        section = meta["specification_section"]
        if meta["disposition"] == "Fully specified at functional level":
            classification = "Specified with a precisely identified limitation"
            missing = (
                f"Mapped to {meta['specification_section']}. "
                "The feature contract states the functional requirement and acceptance criterion. "
                "Field, screen, and permission details are assessed again after the screen and actor specifications are written."
            )
        else:
            classification = meta["disposition"] if meta["disposition"] in {
                "Decision-dependent",
                "Jurisdiction-dependent",
                "Intentionally deferred with justification",
            } else "Specified with a precisely identified limitation"
            missing = meta["unresolved"]
    elif module and not feature:
        file_ref = f"MODULE_AND_SUBMODULE_SPECIFICATIONS/{module}.md" if module.startswith("MOD-") else "WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V4.md"
        section = module
        if classification == "Specified with a precisely identified limitation":
            # Module file exists, but existence alone is not satisfaction.
            missing = missing or "The obligation is mapped to the owning module specification. Satisfaction requires the cited feature or field rule, which is recorded where the original register names a feature."
            if row["field_name"]:
                section = f"Field {row['field_name']}"
                file_ref = "SCREEN_AND_FIELD_SPECIFICATIONS/ORIGINAL_FIELD_REQUIREMENTS.md"
                classification = "Specified with a precisely identified limitation"
                missing = f"Original field {row['field_name']} is preserved. Final classification waits for the screen specification to restate the constraint."
            elif row["permission_code"]:
                section = row["permission_code"]
                file_ref = "PERMISSION_AND_DATA_SCOPE_MATRIX.csv"
                classification = "Specified with a precisely identified limitation"
                missing = f"Permission {row['permission_code']} is preserved. Final classification waits for the permission matrix reassessment."
            elif kind in {"navigation", "dashboard", "actor", "activity", "screen structure", "list", "detail page", "interface state"}:
                section = row["actor"] or row["pdf_section"]
                file_ref = "ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/ORIGINAL_ACTOR_REQUIREMENTS.md"
                classification = "Specified with a precisely identified limitation"
                missing = "The actor obligation is preserved. Final classification waits for the actor specification to restate the activity, screen, and states."
            elif kind in {"api", "workflow", "acceptance", "permission", "data scope", "validation", "audit", "offline"}:
                section = kind
                file_ref = "API_AND_INTEGRATION_CONTRACTS/API_AND_INTEGRATION_CONTRACTS.md" if kind in {"api", "offline"} else "FINAL_WORKFLOW_STATE_TRANSITION_REGISTER.csv"
                classification = "Specified with a precisely identified limitation"
                missing = f"The {kind} obligation is mapped. Final classification waits for the cited specification to restate the original obligation."
    if row["requirement_id"] in {"ORG-0156", "ORG-0197", "ORG-0202", "ORG-0340", "ORG-0341"}:
        corrections = {
            "ORG-0156": ("SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md", "Attendance correction review", "Fully specified at functional level", "Rejection comment is required on the attendance correction decision."),
            "ORG-0197": ("SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md", "Facility request", "Fully specified at functional level", "Facility request title maximum is 220."),
            "ORG-0202": ("SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md", "Facility request", "Specified with a precisely identified limitation", "Requested priority is specified. SLA recalculation remains PX-LIM-006."),
            "ORG-0340": ("SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md", "Work order assignment", "Fully specified at functional level", "Assignment requires an active available technician."),
            "ORG-0341": ("SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md", "Work order assignment", "Fully specified at functional level", "Assignment may name an employee or a team."),
        }
        file_ref, section, classification, note = corrections[row["requirement_id"]]
        missing = "" if classification.startswith("Fully") else note
    if not file_ref:
        file_ref = "WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V4.md"
        section = "Requirement closure"
        missing = missing or "No canonical feature was named. The obligation is assessed against the master specification and remains limited where the original text needs a field or decision that is still open."
    if classification == "Not re-closed in Stage 14A":
        classification = "Specified with a precisely identified limitation"
    return {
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
        "corrected_module": module,
        "canonical_feature": feature,
        "final_classification": classification,
        "specification_file": file_ref,
        "specification_section": section,
        "obligation_assessment": missing or "The cited section states the obligation, refusal, and acceptance used for this classification.",
        "unresolved_portion": missing,
    }


def build_requirements(metas: list[dict]) -> list[dict]:
    feature_meta = {item["feature_id"]: item for item in metas}
    rows = [classify_requirement(row, feature_meta) for row in read_csv(ORIGINAL)]
    write_csv(OUT / "FINAL_ORIGINAL_REQUIREMENT_CROSSWALK.csv", rows)
    return rows


def build_transitions(metas: list[dict]) -> list[dict]:
    rows = []
    index = 1
    for meta in metas:
        base = {
            "feature_id": meta["feature_id"],
            "owning_entity": meta["module_id"],
            "operation_class": meta["operation_class"],
            "permission_code": meta["permission_code"],
            "data_scope": meta["data_scope"],
            "specification_file": meta["specification_file"],
        }
        if meta["operation_class"] == "query or report":
            rows.append({
                "transition_id": f"S14A-F-{index:04d}",
                **base,
                "path": "non-state operation",
                "current_state": "Not applicable",
                "trigger": meta["feature_name"],
                "actor": "Authorized caller named by the permission",
                "conditions": "Caller is authorized for the record scope",
                "validation": "Filters and references cannot widen scope",
                "resulting_state": "Unchanged",
                "records": "No operational state change",
                "downstream": "None",
                "notification": "None",
                "refusal": "403 or 422. No state change.",
                "recovery": "Correct the request and read again",
                "acceptance": meta["acceptance"],
            })
            index += 1
            continue
        paths = [
            ("success", "State allowed by the acceptance criterion", meta["feature_name"], "Resulting state named by the feature contract", "Owning record updated", "Committed event after success"),
            ("validation refusal", "State allowed by the acceptance criterion", meta["feature_name"], "Unchanged", "No record change", "None"),
            ("authorization refusal", "Any", meta["feature_name"], "Unchanged", "No record change", "Denied action audited"),
            ("duplicate request", "Already accepted", "Retry with the same idempotency key", "Original resulting state", "No second record", "Original result returned"),
            ("concurrent update", "Stale version", meta["feature_name"], "Unchanged", "No record change", "Caller reloads current state"),
            ("recovery", "Unchanged after refusal", "Retry after correction", "Resulting state only if the retry succeeds", "Owning record updated only on success", "Retry audited"),
        ]
        name = meta["feature_name"].lower()
        if any(word in name for word in ("approve", "reject", "decision")):
            paths.append(("rejection", "Pending decision", "Reject with required reason", "Rejected", "Decision record", "Requester notified"))
        if "cancel" in name:
            paths.append(("cancellation", "Cancellable state", "Cancel with reason", "Cancelled", "Cancellation record", "Affected assignee or guest notified"))
        if "reopen" in name or "complete" in name:
            paths.append(("reopening", "Completed", "Reopen with reason", "In progress", "Reopen record", "Assignee notified"))
        if "reassign" in name or "assign" in name:
            paths.append(("reassignment", "Assigned", "Reassign", "Assigned to the new actor", "Assignment history", "Previous and new assignee notified"))
        if "escalat" in name:
            paths.append(("escalation", "Open and overdue", "Deadline passes", "Escalated and still open", "Escalation record", "Escalation recipient notified"))
        for path, current, trigger, resulting, records, downstream in paths:
            rows.append({
                "transition_id": f"S14A-F-{index:04d}",
                **base,
                "path": path,
                "current_state": current,
                "trigger": trigger,
                "actor": f"Caller holding {meta['permission_code']}",
                "conditions": meta["state_rule"],
                "validation": f"{meta['feature_id']} validates the values required by {meta['feature_name']}. References stay in the business and in scope {meta['data_scope']}.",
                "resulting_state": f"{resulting}. {meta['acceptance']}",
                "records": records,
                "downstream": downstream,
                "notification": "Queued after commit when the path changes state. Delivery failure does not reverse the transaction.",
                "refusal": "422, 403, or 409. Prior state unchanged.",
                "recovery": "Reload server state. Retry only if the state still allows the action.",
                "acceptance": meta["acceptance"],
            })
            index += 1
    write_csv(OUT / "FINAL_WORKFLOW_STATE_TRANSITION_REGISTER.csv", rows)
    return rows


def build_permissions(metas: list[dict]) -> None:
    rows = []
    for meta in metas:
        rows.append({
            "feature_id": meta["feature_id"],
            "module_id": meta["module_id"],
            "feature_name": meta["feature_name"],
            "permission_code": meta["permission_code"],
            "permission_status": meta["permission_status"],
            "data_scope": meta["data_scope"],
            "approval_separate_from_execution": "yes",
            "enforcement": "Server. Hidden client controls are not authorization.",
        })
    write_csv(OUT / "PERMISSION_AND_DATA_SCOPE_MATRIX.csv", rows)


def build_acceptance(metas: list[dict]) -> None:
    rows = []
    for meta in metas:
        rows.append({
            "feature_id": meta["feature_id"],
            "module_id": meta["module_id"],
            "acceptance_criterion": meta["acceptance"],
            "refusal_acceptance": "A refused action leaves the prior state unchanged.",
            "disposition": meta["disposition"],
        })
    write_csv(OUT / "ACCEPTANCE_CRITERIA_REGISTER.csv", rows)


def build_gaps(metas: list[dict]) -> None:
    rows = []
    for meta in metas:
        if meta["disposition"] == "Fully specified at functional level":
            continue
        rows.append({
            "affected_requirement": meta["functional_requirement"],
            "affected_feature": meta["feature_id"],
            "affected_activity": meta["feature_name"],
            "missing_component": meta["unresolved"],
            "reason": meta["disposition"],
            "evidence_examined": meta["specification_file"],
            "stakeholder_input_required": "yes" if meta["disposition"] == "Decision-dependent" else "no",
            "architecture_approval_required": "no",
            "jurisdiction_required": "yes" if meta["disposition"] == "Jurisdiction-dependent" else "no",
            "alternatives": "Keep the known functional behavior and leave only the named decision or jurisdiction portion open.",
            "recommended_decision": "Do not invent the missing rule. Decide the named item before implementation of the blocked portion.",
            "dependent_functionality": meta["module_id"],
            "blocks_architecture_evaluation": "no",
            "blocks_operation_or_implementation": "Blocks only the unresolved portion of this feature.",
        })
    write_csv(OUT / "FINAL_GAP_AND_DEFERRAL_REGISTER.csv", rows)


def main() -> None:
    metas = build_contracts()
    requirements = build_requirements(metas)
    transitions = build_transitions(metas)
    build_permissions(metas)
    build_acceptance(metas)
    build_gaps(metas)
    summary = {
        "features": len(metas),
        "requirements": len(requirements),
        "transitions": len(transitions),
        "dispositions": {},
        "requirement_classifications": {},
    }
    from collections import Counter
    summary["dispositions"] = dict(Counter(item["disposition"] for item in metas))
    summary["requirement_classifications"] = dict(Counter(item["final_classification"] for item in requirements))
    (OUT / "checkpoints" / "REGISTER_BUILD.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
