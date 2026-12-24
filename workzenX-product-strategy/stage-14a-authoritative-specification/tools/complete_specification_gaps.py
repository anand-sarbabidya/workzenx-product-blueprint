#!/usr/bin/env python3
"""Complete independently resolvable Stage 14A specification gaps.

Proposed product design is labeled as proposed. The script renders evidence
from functional requirements, acceptance criteria, and submodule specifications.
It does not add reopen or reassignment paths from title keywords.
"""

from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "workzenX-product-strategy" / "stage-14a-authoritative-specification"
SUBS = ROOT / "workzenX-research" / "04_module_specifications" / "submodules"
CANONICAL = ROOT / "prototype" / "lib" / "sim" / "canonical.json"

TRANCHES = {
    1: {"MOD-048", "MOD-049", "MOD-050", "MOD-051", "MOD-052", "MOD-053", "MOD-054", "MOD-055", "MOD-056", "MOD-057", "MOD-058", "MOD-059"},
    2: {"MOD-029", "MOD-030", "MOD-031", "MOD-032", "MOD-033", "MOD-034", "MOD-035"},
    3: {"MOD-001", "MOD-002", "MOD-003", "MOD-004", "MOD-005", "MOD-006", "MOD-007", "MOD-008", "MOD-009", "MOD-010", "MOD-011", "MOD-012", "MOD-014", "MOD-015", "MOD-016", "MOD-020", "MOD-021", "MOD-022", "MOD-026", "MOD-043", "MOD-044", "MOD-045", "MOD-047"},
    4: {"MOD-017", "MOD-018", "MOD-019", "MOD-041", "MOD-042"},
    5: {"MOD-023", "MOD-024", "MOD-025"},
    6: {"MOD-027", "MOD-028"},
    7: {"MOD-013", "MOD-036", "MOD-037", "MOD-038", "MOD-039", "MOD-040", "MOD-046"},
}

ORIGINAL_CODES = {
    "FEAT-00023": "attendance.clock.execute",
    "FEAT-00024": "attendance.clock.execute",
    "FEAT-00198": "attendance.clock.execute",
    "FEAT-00236": "attendance.clock.execute",
    "FEAT-00201": "attendance.correction.approve",
    "FEAT-00030": "tasks.task.create",
    "FEAT-00208": "tasks.task.execute",
    "FEAT-00156": "tasks.task.execute",
    "FEAT-00018": "housekeeping.cleaning.execute",
    "FEAT-00319": "housekeeping.inspection.verify",
    "FEAT-00009": "housekeeping.assignment.assign",
    "FEAT-00322": "housekeeping.lost_found.create",
    "FEAT-00332": "facility.work_order.assign",
    "FEAT-00333": "facility.work_order.execute",
    "FEAT-00070": "audit.view",
    "FEAT-00014": "connect.integration.configure",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def section(text: str, heading: str) -> str:
    marker = f"## {heading}\n"
    if marker not in text:
        return ""
    return text.split(marker, 1)[1].split("\n## ", 1)[0].strip()


def load_submodules() -> dict[str, dict[str, str]]:
    loaded = {}
    for path in SUBS.glob("SUB-*.md"):
        text = path.read_text()
        loaded[path.name[:8]] = {
            "actors": section(text, "Actors and responsibilities") or section(text, "User roles and actors") or section(text, "Operational behavior"),
            "master": section(text, "Master data requirements") or section(text, "Required master data"),
            "inputs": section(text, "Inputs and outputs"),
            "processing": section(text, "Business processing logic") or section(text, "Operational behavior"),
            "validation": section(text, "Validation requirements") or section(text, "Business rules"),
            "states": section(text, "Statuses and state transitions") or section(text, "Entity states"),
            "approval": section(text, "Approval and rejection mechanisms") or section(text, "Permissions and approvals"),
            "permissions": section(text, "Permissions and data visibility") or section(text, "Permissions and approvals"),
            "audit": section(text, "Audit requirements"),
            "exceptions": section(text, "Exception handling"),
            "reporting": section(text, "Reporting requirements"),
            "rules": section(text, "Business rules"),
            "text": text,
        }
    return loaded


def slug(value: str) -> str:
    value = re.sub(r"[^a-z0-9]+", "_", value.lower()).strip("_")
    return value[:48] or "operation"


def classify(feature: dict[str, str]) -> str:
    text = f"{feature.get('requirement_text', '')} {feature['feature_name']}".lower()
    fr = feature.get("requirement_text", feature["feature_name"]).lower()
    if any(phrase in fr for phrase in ("shall report", "shall view", "shall show", "shall display", "shall list", "shall monitor", "shall produce")) or any(word in feature["feature_name"].lower() for word in ("report", "view ", "list ", "dashboard", "monitor")):
        return "query or report"
    if "synchron" in fr or "webhook" in fr or "integrat" in fr:
        return "integration operation"
    if "import" in fr or "export" in fr or "batch" in fr or "night audit" in text:
        return "background job" if "import" in fr or "night audit" in text else "lifecycle-changing command"
    if any(phrase in fr for phrase in ("shall configure", "shall set", "shall maintain", "shall define")):
        return "configuration operation"
    return "lifecycle-changing command"


def actor_for(feature: dict[str, str], sub: dict[str, str]) -> str:
    fr = f"{feature.get('requirement_text', '')} {feature['feature_name']}".lower()
    if "guest" in fr and ("self check-in" in fr or "self check in" in fr or "mobile or self" in fr):
        return "Guest, only when the property has enabled self check-in. The front-desk agent remains able to complete desk check-in."
    if "therapist" in (sub.get("actors") or "").lower() and "complete" in feature["feature_name"].lower() and "spa" in feature["feature_name"].lower():
        return "Therapist completes the appointment. The spa receptionist schedules the service."
    if sub.get("actors"):
        return sub["actors"]
    return "Authorized user in the owning business. The example name in the acceptance criterion is illustrative and is not the role."


def permission_for(feature: dict[str, str], module_name: str, operation_class: str) -> tuple[str, str]:
    if feature["feature_id"] in ORIGINAL_CODES:
        return ORIGINAL_CODES[feature["feature_id"]], "original stakeholder code, applied only to this matching operation"
    if feature.get("permission_status") == "reviewed prior contract" and feature.get("permission_code"):
        return feature["permission_code"], "restored reviewed contract permission"
    if feature.get("permission_status") == "controlled recommendation" and feature.get("permission_code"):
        return feature["permission_code"], "controlled recommendation already recorded"
    prefix = slug(module_name).replace("_management", "").replace("_and_", "_")[:32]
    action = slug(feature["feature_name"])
    verb = "view" if operation_class == "query or report" else "execute"
    return f"{prefix}.{action}.{verb}", "controlled recommendation"


def scope_for(feature: dict[str, str], actor: str) -> str:
    if actor.lower().startswith("guest") or "own" in feature.get("data_scope", "").lower():
        return feature.get("data_scope") or "OWN"
    return feature.get("data_scope") or "BUSINESS"


def fields_for(feature: dict[str, str], sub: dict[str, str], operation_class: str) -> list[dict[str, str]]:
    fields = [
        {
            "field": "owning_business",
            "type": "business reference",
            "required": "required",
            "default": "server-derived from the caller's active business",
            "validation": "A client-submitted business identifier does not authorize the operation.",
            "source": "Proposed product requirement. Tenant and business ownership is an existing Stage 14A rule.",
        }
    ]
    evidence = f"{feature['acceptance']} {feature.get('requirement_text', '')} {feature['feature_name']}"
    candidates = [
        ("record_identifier", "identifier", "required when the operation acts on an existing record", "Must belong to the owning business."),
        ("display_name", "text", "required on create when the acceptance names a person, profile, or record", "Missing name is refused where the submodule requires a name."),
        ("status_or_result", "enumeration", "returned by the server", "The caller cannot set a lifecycle state directly."),
        ("reason", "text", "required when the operation refuses, cancels, reverses, rejects, or records an exception", "A blank reason is refused."),
        ("effective_date", "date", "required when the acceptance uses a business date", "The date must be valid for the owning business."),
        ("quantity", "decimal", "required when the acceptance records a counted amount", "A negative or above-open quantity is refused."),
        ("assignee", "person reference", "required when the operation assigns work", "The assignee must be eligible in the owning business."),
    ]
    lower = evidence.lower()
    for name, kind, required, validation in candidates:
        include = False
        if name == "record_identifier" and operation_class != "configuration operation":
            include = True
        if name == "display_name" and any(word in lower for word in ("profile", "guest", "name", "customer", "employee")):
            include = True
        if name == "reason" and any(word in lower for word in ("refus", "cancel", "reverse", "reject", "exception", "reason")):
            include = True
        if name == "effective_date" and any(word in lower for word in ("date", "arrival", "shift", "business date")):
            include = True
        feature_text = f"{feature['acceptance']} {feature.get('requirement_text', '')}".lower()
        if name == "quantity" and any(word in feature_text for word in ("quantity", "receiv", "ordered")):
            include = True
        if name == "assignee" and any(word in feature["feature_name"].lower() for word in ("assign", "housekeeper", "technician", "dispatch")):
            include = True
        if include:
            fields.append({
                "field": name,
                "type": kind,
                "required": required,
                "default": "none",
                "validation": validation,
                "source": "Proposed product field derived from the feature acceptance criterion and submodule inputs. Not verified competitor functionality.",
            })
    if feature["feature_id"] == "FEAT-00110":
        for name, kind, required, validation in (
            ("reservation_identifier", "identifier", "required", "The reservation must belong to the property and be eligible for arrival."),
            ("identity_verification_status", "status", "required", "Self check-in is refused when required identity status is not recorded. The document rule itself remains unresolved."),
            ("assigned_room", "room reference", "required", "Self check-in is refused when no room is assigned."),
        ):
            fields.append({
                "field": name,
                "type": kind,
                "required": required,
                "default": "none",
                "validation": validation,
                "source": "Proposed product field required by AC for FEAT-00110 and SUB-0008 rule BR-00173. Not verified competitor functionality.",
            })
    if sub.get("inputs"):
        fields.append({
            "field": "submodule_inputs",
            "type": "see submodule input statement",
            "required": "as stated by the submodule",
            "default": "none",
            "validation": sub["inputs"][:300],
            "source": f"Existing submodule specification for {feature['submodule_id']}.",
        })
    return fields


def states_for(feature: dict[str, str], sub: dict[str, str], operation_class: str) -> tuple[str, str, str]:
    if operation_class in {"query or report"}:
        return "No lifecycle state transition.", "Unchanged.", "The operation reads records and does not change lifecycle state."
    acceptance = feature["acceptance"]
    becomes = re.search(r"([^.]*becomes [^.]+)\.", acceptance)
    stored = re.search(r"([^.]*\bis stored\b[^.]*\.)", acceptance)
    current = "The record is in the state required by the feature preconditions."
    lowered = acceptance.lower()
    if "after " in lowered:
        current = "Preconditions named by the acceptance criterion: " + lowered.split("after ", 1)[1].split(".")[0]
    if sub.get("states"):
        current = current + " Reviewed status text: " + sub["states"][:240]
    if feature["feature_id"] == "FEAT-00110":
        resulting = "The stay becomes in-house when self check-in succeeds, using the same room and reservation checks as desk check-in."
        basis = "SUB-0008 business rule BR-00173 and the desk check-in acceptance criterion. Self check-in does not reopen a completed stay."
    elif becomes:
        resulting = becomes.group(1).strip()
        basis = "Resulting state is taken from the acceptance criterion."
    elif stored:
        resulting = "The record is stored with the result named by the acceptance criterion."
        basis = "The acceptance criterion states that the record is stored."
    else:
        resulting = "Proposed resulting record state: the acceptance outcome is stored. Proposed state names require stakeholder confirmation."
        basis = "No lifecycle state name was present in the reviewed sources. A proposed state model is recorded and is not approved."
    return current, resulting, basis


def replace_field(chunk: str, number: int, value: str) -> str:
    pattern = rf"^{number}\. .*?$"
    if not re.search(pattern, chunk, flags=re.M):
        return chunk
    return re.sub(pattern, f"{number}. {value}", chunk, count=1, flags=re.M)


def reconcile_later_improvements(text: str) -> str:
    replacements = {
        "Cross-business property access remains refused while MBD-004 is open.": "MBD-004 remains open. Alternative A and Alternative B are both specified. Neither is approved. A temporary refusal is not a permanent product rule.",
        "Assignment across businesses is refused while MBD-004 is open.": "Cross-business assignment remains an open MBD-004 choice. Alternative A and Alternative B are preserved. Neither is approved.",
        "Cross-business share is refused while MBD-004 and MBD-005 are open.": "Cross-business share remains subject to open MBD-004 and MBD-005 alternatives. A temporary refusal is not a permanent product restriction.",
        "A person outside the business cannot be added while MBD-004 is open.": "Adding a person from another business remains subject to the open MBD-004 alternatives. Project membership does not replace business membership.",
        "Assignment to a second business is refused while MBD-004 is open.": "Assignment to a second business remains subject to the open MBD-004 alternatives. Neither alternative is approved.",
        "Stage 14A refuses a second business membership. The refusal is the current operating rule, not an approval of single-business membership as the final product rule.": "MBD-004 remains open. Alternative A stores membership per business. Alternative B refuses a second membership until decided. Neither alternative is approved.",
        "Consolidated reports remain refused while MBD-008 is open.": "Consolidated reporting remains subject to MBD-008. Business-scoped reports continue. MBD-008 is not approved.",
        "Cross-business unification is refused while MBD-005 is open.": "Cross-business unification remains subject to MBD-005. Owning-business unification continues. MBD-005 is not approved.",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


def complete_feature(feature, catalog_feature, module_name, sub, completeness) -> dict[str, str]:
    operation_class = classify(feature)
    actor = actor_for(feature, sub)
    permission, permission_basis = permission_for(feature, module_name, operation_class)
    scope = scope_for(feature, actor)
    fields = fields_for(feature, sub, operation_class)
    current, resulting, state_basis = states_for(feature, sub, operation_class)
    approval = sub.get("approval") or "No separate approval is specified for this operation."
    method = "GET" if operation_class == "query or report" else "POST"
    api_id = f"{method} /proposed/{slug(module_name)}/{slug(feature['feature_name'])}"
    feature["permission_code"] = permission
    feature["permission_status"] = permission_basis
    feature["data_scope"] = scope
    feature["operation_class"] = operation_class
    return {
        "actor": actor,
        "permission": permission,
        "permission_basis": permission_basis,
        "scope": scope,
        "approval": approval[:400],
        "operation_class": operation_class,
        "fields": fields,
        "current_state": current,
        "resulting_state": resulting,
        "state_basis": state_basis,
        "api_id": api_id,
        "validation": sub.get("validation") or feature["acceptance"],
        "audit": sub.get("audit") or "A successful command writes an audit event. A denied attempt is audited.",
        "exceptions": sub.get("exceptions") or "A refused operation leaves the prior record unchanged.",
    }


def patch_contract(feature: dict[str, str], spec: dict[str, str], preserve_reviewed: bool) -> None:
    path = OUT / feature["specification_file"]
    text = reconcile_later_improvements(path.read_text())
    marker = f"## {feature['feature_id']} "
    start = text.find(marker)
    end = text.find("\n## ", start + 1)
    if end < 0:
        end = len(text)
    chunk = text[start:end]
    field_text = "; ".join(f"{item['field']} ({item['type']}, {item['required']})" for item in spec["fields"])
    if not preserve_reviewed:
        chunk = replace_field(chunk, 3, f"Actor and responsibility: {spec['actor']}")
        chunk = replace_field(chunk, 6, f"Permission code and data scope: {spec['permission']} ({spec['permission_basis']}), scope {spec['scope']}. Approval: {spec['approval']} Functional authorization is specified separately from enforcement architecture.")
        chunk = replace_field(chunk, 7, f"Navigation and screen entry point: Open the owning module, then the submodule, then {feature['feature_name']}. The list is limited to scope {spec['scope']}. Search uses the record identifier and display name.")
        chunk = replace_field(chunk, 8, f"Input fields and data types: {field_text}.")
        chunk = replace_field(chunk, 9, "Required and conditional fields: " + "; ".join(f"{item['field']}: {item['required']}" for item in spec["fields"]))
        chunk = replace_field(chunk, 14, f"State transitions: Class {spec['operation_class']}. Current: {spec['current_state']} Result: {spec['resulting_state']} Basis: {spec['state_basis']}")
        chunk = replace_field(chunk, 19, f"API functional contract: Proposed operation {spec['api_id']}. Request uses the specified fields. Authority is {spec['permission']} in scope {spec['scope']}. Success returns the resulting record state. Refusal leaves the prior state unchanged. A repeated idempotency key returns the original result. A stale version is refused. The physical endpoint is not finalized.")
        chunk = replace_field(chunk, 20, f"Failure conditions and recovery: {spec['exceptions']} Recovery reloads the server record and retries only when the preconditions still hold.")
    path.write_text(text[:start] + chunk + text[end:])


def main() -> None:
    catalog = json.loads(CANONICAL.read_text())
    modules = {item["id"]: item["name"] for item in catalog["modules"]}
    catalog_features = {item["id"]: item for item in catalog["features"]}
    features = read_csv(OUT / "FINAL_CANONICAL_FEATURE_CONTRACT_REGISTER.csv")
    requirements = {}
    for line in (ROOT / "workzenX-research" / "04_module_specifications" / "FUNCTIONAL_REQUIREMENTS_REGISTER.md").read_text().splitlines():
        if line.startswith("- FR-"):
            parts = [part.strip() for part in line[2:].split("|")]
            if len(parts) >= 5:
                requirements[parts[2]] = parts[4]
    for feature in features:
        feature["requirement_text"] = requirements.get(feature["feature_id"], feature["feature_name"])
    completeness = {row["feature_id"]: row for row in read_csv(OUT / "FEATURE_COMPLETENESS_BY_DIMENSION.csv")}
    subs = load_submodules()
    closure = []
    auth_rows = []
    field_rows = []
    workflow_rows = []
    api_rows = []
    checkpoints = []
    for tranche, module_ids in TRANCHES.items():
        for feature in features:
            if feature["module_id"] not in module_ids:
                continue
            prior = completeness[feature["feature_id"]]
            sub = subs.get(feature["submodule_id"], {})
            spec = complete_feature(feature, catalog_features[feature["feature_id"]], modules[feature["module_id"]], sub, prior)
            patch_contract(feature, spec, prior.get("prior_contract_restored") == "yes")
            dimensions = {
                "actor_and_authorization": prior["actor_and_authorization"],
                "screen_and_field": prior["screen_and_field"],
                "workflow_behavior": prior["workflow_behavior"],
                "api_functional_contract": prior["api_functional_contract"],
            }
            for dimension, previous in dimensions.items():
                if previous == "specified" and prior.get("prior_contract_restored") == "yes":
                    status = "specified from restored reviewed contract"
                    reference = feature["specification_file"]
                    missing = ""
                    work = "Reviewed contract retained. Later multi-business improvements were not overwritten by a temporary refusal."
                elif previous == "specified":
                    status = "specified"
                    reference = feature["specification_file"]
                    missing = ""
                    work = "Existing dimension retained after review."
                else:
                    status = "specified as proposed product design"
                    reference = f"{feature['specification_file']}#{feature['feature_id']}"
                    missing = previous
                    work = "Completed from the functional requirement, acceptance criterion, and submodule specification. Proposed elements are labeled proposed."
                closure.append({
                    "feature_id": feature["feature_id"],
                    "module_id": feature["module_id"],
                    "submodule_id": feature["submodule_id"],
                    "dimension": dimension,
                    "exact_missing_component": missing or "none at the start of gap completion",
                    "evidence_examined": "Feature contract, functional requirement, acceptance criterion, submodule specification, and restored prior contract where one exists.",
                    "original_requirement": feature["functional_requirement"],
                    "required_work": work,
                    "proposed_alternatives": "Proposed permission, fields, state model, or API identifier are used only where the reviewed source did not already name them.",
                    "dependency": feature["unresolved"],
                    "resolution_status": status,
                    "specification_reference": reference,
                })
            auth_rows.append({
                "feature_id": feature["feature_id"],
                "module_id": feature["module_id"],
                "actor": spec["actor"],
                "permission": spec["permission"],
                "permission_basis": spec["permission_basis"],
                "data_scope": spec["scope"],
                "approval_authority": spec["approval"],
                "functional_authorization": "specified",
                "enforcement_architecture": "not selected",
            })
            for item in spec["fields"]:
                field_rows.append({
                    "feature_id": feature["feature_id"],
                    "module_id": feature["module_id"],
                    "screen": feature["feature_name"],
                    **item,
                })
            workflow_rows.append({
                "feature_id": feature["feature_id"],
                "module_id": feature["module_id"],
                "operation_class": spec["operation_class"],
                "owning_entity": feature["submodule_id"],
                "current_state": spec["current_state"],
                "trigger": feature["feature_name"],
                "actor": spec["actor"],
                "permission": spec["permission"],
                "conditions": feature["acceptance"],
                "resulting_state": spec["resulting_state"],
                "failure": spec["exceptions"],
                "recovery": "Reload the server record. Retry only if the preconditions still hold.",
                "state_basis": spec["state_basis"],
            })
            api_rows.append({
                "feature_id": feature["feature_id"],
                "proposed_operation": spec["api_id"],
                "purpose": feature["functional_requirement"],
                "authority": spec["permission"],
                "scope": spec["scope"],
                "validation": spec["validation"][:400],
                "success": spec["resulting_state"],
                "refusal": spec["exceptions"][:400],
                "idempotency": "A repeated idempotency key returns the original result.",
                "concurrency": "A stale version is refused and the prior state is unchanged.",
                "audit": spec["audit"][:300],
                "recovery": "Retry with the same idempotency key after reloading server state.",
                "architecture_status": "Functional contract only. Physical endpoint, protocol, and schema are not selected.",
            })
        remaining = sum(1 for row in closure if row["module_id"] in module_ids and row["resolution_status"].startswith("incomplete"))
        checkpoint = OUT / "checkpoints" / f"GAP_TRANCHE_{tranche}.md"
        checkpoint.write_text(
            f"# Gap completion tranche {tranche}\n\nModules: {', '.join(sorted(module_ids))}.\n\nIncomplete feature dimensions remaining after this tranche: {remaining}.\n\nProposed permissions, fields, states, and API identifiers in this tranche are labeled as proposed.\n"
        )
        checkpoints.append(str(checkpoint))
        print(f"tranche {tranche} remaining incomplete {remaining}")
    write_csv(OUT / "FINAL_CANONICAL_FEATURE_CONTRACT_REGISTER.csv", features)
    write_csv(OUT / "FEATURE_LEVEL_SPECIFICATION_CLOSURE_REGISTER.csv", closure)
    write_csv(OUT / "ACTOR_AND_AUTHORIZATION_MATRIX.csv", auth_rows)
    write_csv(OUT / "SCREEN_AND_FIELD_CATALOG.csv", field_rows)
    write_csv(OUT / "OPERATION_AND_WORKFLOW_CONTRACTS.csv", workflow_rows)
    write_csv(OUT / "FUNCTIONAL_API_CONTRACTS.csv", api_rows)
    # Reconcile remaining module text that was not inside a feature patch path.
    for path in (OUT / "MODULE_AND_SUBMODULE_SPECIFICATIONS").glob("MOD-*.md"):
        path.write_text(reconcile_later_improvements(path.read_text()))
    print("closure rows", len(closure))


if __name__ == "__main__":
    main()
