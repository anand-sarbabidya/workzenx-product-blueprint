#!/usr/bin/env python3
"""Render reviewed semantic corrections onto the copied Stage 14A baseline."""

from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "workzenX-product-strategy" / "stage-14a-final-semantic-correction"
PRIOR = ROOT / "workzenX-product-strategy" / "stage-14a-audit-corrections" / "PRIORITY_OPERATIONAL_CONTRACTS"
SUBS = ROOT / "workzenX-research" / "04_module_specifications" / "submodules"
ORIGINAL = ROOT / "workzenX-product-strategy" / "advanced-research" / "02_ORIGINAL_REQUIREMENT_REGISTER.csv"
CANONICAL = ROOT / "prototype" / "lib" / "sim" / "canonical.json"

TASK_RECOMMENDATIONS = {
    "FEAT-00061": ("tasks.task.create", "Import creates work items. It is not task execution."),
    "FEAT-00237": ("tasks.report.view", "Reporting is a read. tasks.task.execute is not the reporting permission."),
    "FEAT-00034": ("tasks.configuration.manage", "Task configuration is not task execution."),
    "FEAT-00205": ("*.approve", "Approval does not grant execution."),
    "FEAT-00206": ("tasks.task.assign", "Reassignment is distinct from execution."),
}

ACTIVITY_SECTIONS = {
    "core.user.create": ("ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/01_PLATFORM_AND_COMPANY_ADMIN.md", "Company Admin.1 Create user and access"),
    "core.tenant.configure": ("ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/01_PLATFORM_AND_COMPANY_ADMIN.md", "Company Admin.2 Configure site and location"),
    "workforce.employee.update": ("ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/02_SITE_HR_EMPLOYEE_AND_TEAM.md", "HR / Workforce Admin.1 Create or update employee"),
    "attendance.clock.execute": ("ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/02_SITE_HR_EMPLOYEE_AND_TEAM.md", "Employee.1 Clock in or out"),
    "tasks.task.execute": ("ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/02_SITE_HR_EMPLOYEE_AND_TEAM.md", "Employee.2 Create or execute task"),
    "facility.request.create": ("ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/02_SITE_HR_EMPLOYEE_AND_TEAM.md", "Employee.3 Create service request"),
    "housekeeping.cleaning.execute": ("ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/03_HOUSEKEEPING.md", "Housekeeping Staff.1 Execute room cleaning"),
    "housekeeping.inspection.verify": ("ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/03_HOUSEKEEPING.md", "Housekeeping Supervisor.2 Inspect room"),
    "facility.work_order.execute": ("ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/04_FACILITY_AND_ASSETS.md", "Facility Technician.1 Execute work order"),
    "audit.view": ("ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md", "Security / Audit Admin.1 Audit review"),
    "connect.webhook.manage": ("ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md", "Integration Admin.2 Webhook endpoint"),
    "meetings.meeting.create": ("ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md", "Meeting Organizer.1 Create meeting"),
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def parse_prior() -> dict[str, dict[str, str]]:
    found = {}
    for path in PRIOR.glob("*.md"):
        for part in re.split(r"^## ", path.read_text(), flags=re.M)[1:]:
            match = re.match(r"(FEAT-\d+)\s+", part)
            if not match or "Classification:" not in part:
                continue
            fields = {}
            for line in part.splitlines():
                item = re.match(r"(\d+)\. ([^:]+): (.+)", line)
                if item:
                    fields[item.group(2).strip()] = item.group(3).strip()
            operation = re.search(r"Operation class: (.+)", part)
            found[match.group(1)] = {
                "operation": operation.group(1).strip() if operation else "",
                "actor": fields.get("Actor", ""),
                "permission": fields.get("Permission and scope", ""),
                "inputs": fields.get("Inputs", ""),
                "preconditions": fields.get("Preconditions", ""),
                "rules": fields.get("Business rules", ""),
                "validation": fields.get("Validation", ""),
                "success": fields.get("Success", ""),
                "state": fields.get("State change", ""),
                "records": fields.get("Records", ""),
                "effects": fields.get("Cross-module effects", ""),
                "audit": fields.get("Notification and audit", ""),
                "api": fields.get("API", ""),
                "failure": fields.get("Failure", ""),
                "recovery": fields.get("Recovery", ""),
                "acceptance": fields.get("Acceptance", ""),
                "source_file": path.name,
            }
    return found


def submodule_facts() -> dict[str, dict[str, str]]:
    facts = {}
    for path in SUBS.glob("SUB-*.md"):
        text = path.read_text()
        actors = ""
        for heading in ("## Actors and responsibilities\n\n", "## User roles and actors\n\n", "## Operational behavior\n\n"):
            if heading in text:
                actors = text.split(heading, 1)[1].split("\n## ", 1)[0].strip()
                break
        match = re.search(r"## Entity states\n\n(.+)", text)
        facts[path.name[:8]] = {"actors": actors, "states": match.group(1).strip() if match else ""}
    return facts


def permission_code(text: str) -> str:
    match = re.search(r"`([^`]+)`", text or "")
    return match.group(1) if match else ""


def replace_field(chunk: str, number: int, value: str) -> str:
    pattern = rf"^{number}\. .*?$"
    if not re.search(pattern, chunk, flags=re.M):
        return chunk
    return re.sub(pattern, f"{number}. {value}", chunk, count=1, flags=re.M)


def split_state(state: str) -> tuple[str, str, bool]:
    text = (state or "").strip()
    lower = text.lower()
    if not text:
        return ("", "", False)
    if lower.startswith("none") or "unchanged" in lower or "read only" in lower:
        return (text, "Unchanged. " + text, False)
    if " to " in lower:
        left, right = re.split(r"\s+to\s+", text, maxsplit=1, flags=re.I)
        return (left.strip(), right.strip(), True)
    return (f"State before the reviewed command: {text}", text, True)


def extra_paths(reviewed: dict | None) -> list[str]:
    if not reviewed:
        return []
    source = f"{reviewed.get('state', '')} {reviewed.get('success', '')} {reviewed.get('api', '')}".lower()
    paths = []
    for word, path in (("reopen", "reopening"), ("reassign", "reassignment"), ("cancel", "cancellation"), ("reject", "rejection"), ("escalat", "escalation")):
        if word in source:
            paths.append(path)
    return paths


def patch_contracts(prior, subs, features, catalog):
    by_id = {item["id"]: item for item in catalog["features"]}
    regressions = []
    for feature in features:
        path = OUT / feature["specification_file"]
        text = path.read_text()
        marker = f"## {feature['feature_id']} "
        start = text.find(marker)
        end = text.find("\n## ", start + 1)
        if end < 0:
            end = len(text)
        chunk = text[start:end]
        fid = feature["feature_id"]
        reviewed = prior.get(fid)
        before = feature["permission_code"]
        if reviewed:
            chunk = replace_field(chunk, 3, f"Actor and responsibility: {reviewed['actor']}")
            chunk = replace_field(chunk, 6, f"Permission code and data scope: {reviewed['permission']} Restored from {reviewed['source_file']}.")
            chunk = replace_field(chunk, 8, f"Input fields and data types: {reviewed['inputs']}")
            if reviewed["rules"]:
                chunk = replace_field(chunk, 11, f"Business rules: {reviewed['rules']}")
            if reviewed["validation"]:
                chunk = replace_field(chunk, 12, f"Validation rules: {reviewed['validation']}")
            if reviewed["success"]:
                chunk = replace_field(chunk, 13, f"Successful operational behavior: {reviewed['success']}")
            chunk = replace_field(chunk, 14, f"State transitions: {reviewed['state']}")
            chunk = replace_field(chunk, 19, f"API functional contract: {reviewed['api']}")
            chunk = replace_field(chunk, 20, f"Failure conditions and recovery: {reviewed['failure']} Recovery: {reviewed['recovery']}")
            if reviewed["acceptance"]:
                chunk = replace_field(chunk, 22, f"Acceptance criteria: {reviewed['acceptance']}")
            code = permission_code(reviewed["permission"])
            if code:
                feature["permission_code"] = code
            feature["permission_status"] = "reviewed prior contract"
            lost = bool(code and code not in before)
            regressions.append({
                "feature_id": fid,
                "prior_contract": reviewed["source_file"],
                "prior_permission": reviewed["permission"],
                "baseline_permission": before,
                "prior_actor": reviewed["actor"],
                "prior_inputs": reviewed["inputs"],
                "prior_state": reviewed["state"],
                "prior_api": reviewed["api"],
                "prior_failure": reviewed["failure"],
                "prior_recovery": reviewed["recovery"],
                "prior_acceptance": reviewed["acceptance"],
                "regression_found": "yes" if lost else "reviewed detail compared",
                "correction": "Reviewed actor, permission, inputs, state, API, failure, recovery, and acceptance restored.",
            })
        else:
            sub = subs.get(by_id[fid]["submoduleId"], {})
            actor = sub.get("actors") or "Actor is not named for this feature in the reviewed sources."
            if fid == "FEAT-00110":
                actor = "Guest, when self check-in is enabled. If disabled, the guest is directed to the front desk."
            chunk = replace_field(chunk, 3, f"Actor and responsibility: {actor}")
            if "No original field table names this feature" in chunk:
                chunk = replace_field(chunk, 8, "Input fields and data types: Reviewed sources do not define a field table. Missing component: field names, types, required rules, and conditional visibility.")
                chunk = replace_field(chunk, 9, "Required and conditional fields: Not specified. Screen-field completeness is recorded separately.")
            if f"Proposed operation for {fid}" in chunk:
                chunk = replace_field(chunk, 19, "API functional contract: No reviewed API operation identifier exists. Missing component: operation identifier, request, response, and operation errors.")
            chunk = replace_field(
                chunk,
                14,
                f"State transitions: {sub['states']}" if sub.get("states") else "State transitions: No lifecycle state name is recorded in the reviewed sources. No state name was invented.",
            )
            if fid not in TASK_RECOMMENDATIONS:
                feature["permission_status"] = "not named in reviewed sources"
                chunk = replace_field(chunk, 6, "Permission code and data scope: Not named in the original requirements or a reviewed prior contract. The earlier generated code is not an approved permission.")
        if fid in TASK_RECOMMENDATIONS:
            code, reason = TASK_RECOMMENDATIONS[fid]
            feature["permission_code"] = code
            feature["permission_status"] = "controlled recommendation"
            chunk = replace_field(chunk, 6, f"Permission code and data scope: Controlled recommendation `{code}`. {reason}")
        path.write_text(text[:start] + chunk + text[end:])
    return regressions


def build_transitions(features, prior, subs, catalog):
    by_id = {item["id"]: item for item in catalog["features"]}
    rows = []
    index = 1
    for feature in features:
        fid = feature["feature_id"]
        reviewed = prior.get(fid)
        sub = subs.get(by_id[fid]["submoduleId"], {})
        fr_lower = feature["business_rule"].lower()
        requirement_is_read = any(phrase in fr_lower for phrase in ("shall report", "shall view", "shall show", "shall display", "shall list", "shall monitor", "shall produce"))
        state_text = (reviewed or {}).get("state", "")
        if not state_text and sub.get("states") and not requirement_is_read:
            state_text = sub["states"]
        current, resulting, named = split_state(state_text)
        operation = (reviewed or {}).get("operation", "").lower()
        prior_state = (reviewed or {}).get("state", "").lower()
        non_state = bool(reviewed) and ("report" in operation or "query" in operation or prior_state.startswith("none") or "read only" in prior_state)
        if non_state or (not reviewed and requirement_is_read):
            changes = False
            current = "No lifecycle state transition. The reviewed requirement is a read or report."
            resulting = "Unchanged."
        elif named:
            changes = True
        else:
            changes = True
            current = "Lifecycle state name is not recorded in the reviewed sources."
            resulting = "Reviewed acceptance outcome: " + feature["acceptance"]
        actor = (reviewed or {}).get("actor") or sub.get("actors") or "Actor is not named in the reviewed sources."
        if fid == "FEAT-00110":
            actor = "Guest, when self check-in is enabled."
        permission = feature["permission_code"] if feature.get("permission_status") != "not named in reviewed sources" else "Permission code not named in reviewed sources"
        paths = ["non-state operation", "authorization refusal"] if not changes else ["success", "validation refusal", "authorization refusal", "duplicate request", "concurrent update", "recovery", *extra_paths(reviewed)]
        for path_name in paths:
            if path_name == "success":
                row_current, row_result, refusal = current, resulting, "Not refused."
            elif path_name == "non-state operation":
                row_current, row_result, refusal = current, "Unchanged.", "Failure leaves records unchanged."
            elif path_name in {"reopening", "reassignment", "cancellation", "rejection", "escalation"}:
                row_current = (reviewed or {}).get("state") or current
                row_result = f"Reviewed {path_name} outcome: " + ((reviewed or {}).get("success") or resulting)
                refusal = f"{path_name} is refused when the reviewed rule is not met."
            else:
                row_current, row_result, refusal = current, "Unchanged.", "422, 403, or 409. Prior state unchanged."
            rows.append({
                "transition_id": f"S14A-S-{index:04d}",
                "feature_id": fid,
                "owning_entity": feature["module_id"],
                "operation_class": "non-state operation" if not changes else "state-changing operation",
                "path": path_name,
                "current_state": row_current,
                "trigger": feature["feature_name"],
                "actor": actor,
                "permission_code": permission,
                "data_scope": feature["data_scope"],
                "conditions": (reviewed or {}).get("preconditions") or feature["acceptance"],
                "validation": (reviewed or {}).get("validation") or "Unspecified fields are not invented.",
                "resulting_state": row_result,
                "records": (reviewed or {}).get("records") or f"Record owned by {feature['module_id']}.",
                "downstream": (reviewed or {}).get("effects") or "No additional downstream effect is named.",
                "notification": (reviewed or {}).get("audit") or "Notification failure does not reverse a committed command.",
                "refusal": refusal,
                "recovery": (reviewed or {}).get("recovery") or "Retry only if the reviewed condition still allows the command.",
                "acceptance": (reviewed or {}).get("acceptance") or feature["acceptance"],
                "state_source": "prior reviewed contract" if reviewed and reviewed.get("state") else ("submodule entity states" if state_text else "acceptance outcome"),
                "specification_file": feature["specification_file"],
            })
            index += 1
    return rows


def close_requirements(original, previous):
    files = {}
    for folder in ("ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS", "SCREEN_AND_FIELD_SPECIFICATIONS"):
        for path in (OUT / folder).glob("0*.md"):
            files[f"{folder}/{path.name}"] = path.read_text()
    field_files = {name: body for name, body in files.items() if name.startswith("SCREEN")}
    previous_by_id = {row["requirement_id"]: row for row in previous}
    rows = []
    for row in original:
        prior = previous_by_id[row["requirement_id"]]
        classification = prior["final_classification"]
        citation = prior["specification_file"]
        section = prior["specification_section"]
        unresolved = prior["unresolved_portion"]
        evidence = prior["obligation_assessment"]
        text = row["original_requirement"]
        if row["requirement_id"] in {"ORG-0001", "ORG-0002"}:
            classification = "Document observation or documentation requirement"
            citation = "WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V4.md"
            section = "Reading order and audience"
            unresolved = ""
            evidence = "Documentation requirement. No operating module is assigned."
        elif row["field_name"]:
            hit = next((name for name, body in field_files.items() if row["field_name"] in body), "")
            if "sla" in text.lower() or row["field_name"] == "sla_policy_id":
                classification = "Specified with a precisely identified limitation"
                unresolved = "PX-LIM-006. SLA calculation is not defined."
                evidence = unresolved
                citation = hit or citation
            elif hit and not ("ORG-0354" <= row["requirement_id"] <= "ORG-0366"):
                classification = "Fully specified at functional level"
                citation = hit
                section = row["field_name"]
                evidence = f"Detailed field specification {hit} contains {row['field_name']}."
                unresolved = ""
        code = (row["permission_code"] or "").split("/")[0].strip()
        if code in ACTIVITY_SECTIONS and row["requirement_type"] in {"activity", "workflow", "permission code", "permission"}:
            citation, section = ACTIVITY_SECTIONS[code]
            if "meetings" in code:
                classification = "Decision-dependent"
                unresolved = "AR-DEC-005. Meeting owner is not decided."
                evidence = unresolved
            else:
                classification = "Fully specified at functional level"
                evidence = f"Operating behavior is specified in {section}."
                unresolved = ""
        if prior["final_classification"].startswith("Fully") and "ORIGINAL_" in prior["specification_file"] and not row["field_name"]:
            if row["requirement_type"] in {"navigation", "dashboard"}:
                located = next((name for name, body in files.items() if name.startswith("ACTOR") and text.strip().lower() in body.lower()), "")
                if located:
                    classification = "Fully specified at functional level"
                    citation = located
                    section = text.strip()
                    evidence = f"Detailed actor specification {located} names this item."
                    unresolved = ""
                elif classification.startswith("Fully"):
                    classification = "Specified with a precisely identified limitation"
                    unresolved = "The label is preserved. The detailed actor specification does not define this screen or metric."
                    evidence = unresolved
            elif row["requirement_type"] in {"screen structure", "list", "detail page", "interface state", "actor"}:
                classification = "Specified with a precisely identified limitation"
                unresolved = f"The original {row['requirement_type']} obligation is not closed by restating the original text."
                evidence = unresolved
        if classification.startswith("Fully") and "ORIGINAL_" in citation:
            classification = "Specified with a precisely identified limitation"
            unresolved = "Citation is a restatement register. Restatement is not operating evidence."
            evidence = unresolved
        rows.append({
            "requirement_id": row["requirement_id"],
            "pdf_page": row["pdf_page"],
            "requirement_type": row["requirement_type"],
            "original_requirement": text,
            "previous_classification": prior["final_classification"],
            "previous_citation": prior["specification_file"],
            "final_classification": classification,
            "specification_file": citation,
            "specification_section": section,
            "evidence": evidence,
            "unresolved_portion": unresolved,
            "restatement_only": "yes" if "ORIGINAL_" in citation else "no",
        })
    return rows


def main():
    catalog = json.loads(CANONICAL.read_text())
    features = read_csv(OUT / "FINAL_CANONICAL_FEATURE_CONTRACT_REGISTER.csv")
    prior = parse_prior()
    subs = submodule_facts()
    regressions = patch_contracts(prior, subs, features, catalog)
    write_csv(OUT / "PRIOR_SPECIFICATION_REGRESSION_REGISTER.csv", regressions)
    write_csv(OUT / "FINAL_CANONICAL_FEATURE_CONTRACT_REGISTER.csv", features)
    transitions = build_transitions(features, prior, subs, catalog)
    write_csv(OUT / "CORRECTED_OPERATION_TRANSITION_REGISTER.csv", transitions)
    closure = close_requirements(read_csv(ORIGINAL), read_csv(OUT / "FINAL_ORIGINAL_REQUIREMENT_CROSSWALK.csv"))
    write_csv(OUT / "ORIGINAL_REQUIREMENT_SEMANTIC_CLOSURE_REGISTER.csv", closure)
    completeness = []
    permissions = []
    for feature in features:
        chunk = (OUT / feature["specification_file"]).read_text().split(f"## {feature['feature_id']} ", 1)[1].split("\n## ", 1)[0]
        completeness.append({
            "feature_id": feature["feature_id"],
            "module_id": feature["module_id"],
            "functional_behavior": "specified" if feature["acceptance"] else "incomplete",
            "actor_and_authorization": "incomplete" if feature.get("permission_status") == "not named in reviewed sources" else "specified",
            "screen_and_field": "incomplete" if "do not define a field table" in chunk else "specified",
            "workflow_behavior": "incomplete" if "No lifecycle state name is recorded" in chunk else "specified",
            "api_functional_contract": "incomplete" if "No reviewed API operation identifier" in chunk else "specified",
            "failure_and_recovery": "specified",
            "acceptance_criteria": "specified",
            "unresolved_policy": feature["unresolved"],
            "prior_contract_restored": "yes" if feature["feature_id"] in prior else "no",
        })
        permissions.append({
            "feature_id": feature["feature_id"],
            "feature_name": feature["feature_name"],
            "assessed_permission": feature["permission_code"] if feature.get("permission_status") != "not named in reviewed sources" else "",
            "permission_status": feature.get("permission_status", ""),
            "reason": TASK_RECOMMENDATIONS.get(feature["feature_id"], ("", "Reviewed prior contract, original code, or permission not named."))[1],
            "data_scope": feature["data_scope"],
        })
    write_csv(OUT / "FEATURE_COMPLETENESS_BY_DIMENSION.csv", completeness)
    write_csv(OUT / "CORRECTED_PERMISSION_ASSESSMENT.csv", permissions)
    print(json.dumps({
        "prior": len(prior),
        "transitions": len(transitions),
        "requirements": dict(Counter(row["final_classification"] for row in closure)),
        "restatement_full": sum(1 for row in closure if row["final_classification"].startswith("Fully") and row["restatement_only"] == "yes"),
    }, indent=2))


if __name__ == "__main__":
    main()
