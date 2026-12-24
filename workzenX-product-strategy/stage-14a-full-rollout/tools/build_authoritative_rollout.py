#!/usr/bin/env python3
"""Build authoritative feature records and render derived catalogs.

Reviewed contract and research text is copied or structured. The script does
not invent workflow transitions, permission codes, or field sets from feature
titles.
"""

from __future__ import annotations

import csv
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / "prototype" / "lib" / "sim" / "canonical.json"
PRIOR = ROOT / "workzenX-product-strategy" / "stage-14a-audit-corrections" / "PRIORITY_OPERATIONAL_CONTRACTS"
FOUNDATION = ROOT / "workzenX-product-strategy" / "stage-14a-foundation-quality-control" / "REVIEWED_FOUNDATION_FEATURE_RECORDS.json"
SUBS = ROOT / "workzenX-research" / "04_module_specifications" / "submodules"
ASSESSMENT = ROOT / "workzenX-product-strategy" / "stage-14a-final-semantic-correction" / "CORRECTED_PERMISSION_ASSESSMENT.csv"
ORIGINAL = ROOT / "workzenX-product-strategy" / "advanced-research" / "02_ORIGINAL_REQUIREMENT_REGISTER.csv"
CROSSWALK = ROOT / "workzenX-product-strategy" / "stage-14a-foundation-quality-control" / "CORRECTED_ORIGINAL_REQUIREMENT_CROSSWALK.csv"
PERMISSIONS = ROOT / "workzenX-product-strategy" / "stage-14a-foundation-quality-control" / "CORRECTED_PERMISSION_CODE_REGISTER.csv"
DOMAINS = ROOT / "workzenX-research" / "data" / "domains.csv"
PROVISIONAL = ROOT / "workzenX-research" / "03_product_taxonomy" / "datasets" / "provisional_modules.csv"
DEPENDENCIES = ROOT / "workzenX-research" / "data" / "module_dependencies.csv"
CAPABILITY = ROOT / "workzenX-product-strategy" / "stage-14a-authoritative-specification" / "API_AND_INTEGRATION_CONTRACTS" / "CAPABILITY_AND_MULTI_BUSINESS_CONTRACTS.md"
DECISIONS = ROOT / "workzenX-product-strategy" / "stage-14a-authoritative-specification" / "CONSOLIDATED_REMAINING_DECISION_REGISTER.md"

ALLOWED_SCOPES = {
    "platform",
    "tenant",
    "business",
    "site",
    "team",
    "assigned record",
    "own record",
    "own record or assigned record",
    "caller scope",
    "configured scope",
    "tenant or site",
}

TRANCHE_MODULES = {
    1: {f"MOD-{n:03d}" for n in range(48, 60)},
    2: {f"MOD-{n:03d}" for n in range(29, 36)},
    3: {"MOD-001", "MOD-002", "MOD-003", "MOD-004", "MOD-005", "MOD-006", "MOD-026"},
    4: {"MOD-017", "MOD-018", "MOD-019", "MOD-041", "MOD-042"},
    5: {"MOD-023", "MOD-024", "MOD-025"},
    6: {"MOD-027", "MOD-028"},
}

PRIOR_LABELS = {
    "Business objective": "business_objective",
    "Actor": "actor",
    "Permission and scope": "permission_text",
    "Entry point": "navigation",
    "Inputs": "input_text",
    "Preconditions": "preconditions",
    "Business rules": "business_rules",
    "Validation": "validation",
    "Success": "outputs",
    "State change": "lifecycle_states",
    "Records": "data_ownership",
    "Cross-module effects": "cross_module_dependencies",
    "Notification and audit": "audit",
    "API": "api_request",
    "Failure": "failure",
    "Recovery": "recovery",
    "Acceptance": "acceptance",
    "Sources": "evidence",
    "Unresolved": "limitations",
    "Dependencies": "dependencies",
}

MBD_TEXT = (
    "MBD-004 remains open. Alternative A stores membership in each business and assigns roles separately. "
    "Alternative B refuses a second membership until the stakeholder decides. Neither alternative is approved. "
    "Temporary demonstration behavior may refuse a second membership while the decision is open. "
    "That refusal is not proposed production behavior."
)


def write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        raise SystemExit(f"refusing to write empty CSV {path}")
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()), quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows(rows)


def section(text: str, *headings: str) -> str:
    for heading in headings:
        marker = f"## {heading}\n"
        if marker in text:
            return text.split(marker, 1)[1].split("\n## ", 1)[0].strip()
    return ""


def parse_prior() -> dict[str, dict[str, str]]:
    found: dict[str, dict[str, str]] = {}
    for path in sorted(PRIOR.glob("*.md")):
        for part in re.split(r"^## ", path.read_text(), flags=re.M)[1:]:
            match = re.match(r"(FEAT-\d+)\s+(.*)", part)
            if not match or "Classification:" not in part:
                continue
            record = {"feature_name": match.group(2).splitlines()[0].strip(), "source": path.name}
            operation = re.search(r"Operation class: (.+)", part)
            record["operation_class"] = operation.group(1).strip() if operation else "operation class not separately named"
            for line in part.splitlines():
                item = re.match(r"\d+\. ([^:]+): (.+)", line)
                if item and item.group(1) in PRIOR_LABELS:
                    record[PRIOR_LABELS[item.group(1)]] = item.group(2).strip()
            found[match.group(1)] = record
    return found


def load_submodules() -> dict[str, dict[str, str]]:
    loaded = {}
    for path in SUBS.glob("SUB-*.md"):
        text = path.read_text()
        features = {}
        for line in text.splitlines():
            inventory = re.search(r"(FEAT-\d+).*\(([^)]+)\)\.\s*(FR-\d+):\s*(.+)$", line)
            if inventory:
                features[inventory.group(1)] = {
                    "evidence_status": inventory.group(2),
                    "requirement_id": inventory.group(3),
                    "requirement": inventory.group(4).strip(),
                    "acceptance": "",
                }
            acceptance = re.search(r"(FR-\d+)\s*/\s*(FEAT-\d+):\s*(.+)$", line)
            if acceptance and line.strip().startswith("- AC-"):
                features.setdefault(acceptance.group(2), {"evidence_status": "", "requirement_id": acceptance.group(1), "requirement": "", "acceptance": ""})
                features[acceptance.group(2)]["acceptance"] = acceptance.group(3).strip()
        loaded[path.name[:8]] = {
            "path": path.name,
            "actors": section(text, "Actors and responsibilities", "User roles and actors", "Operational behavior"),
            "inputs": section(text, "Inputs and outputs"),
            "master_data": section(text, "Required master data", "Master data requirements"),
            "validation": section(text, "Validation requirements", "Business rules"),
            "states": section(text, "Statuses and state transitions", "Statuses and transitions", "Entity states"),
            "permissions": section(text, "Permissions and data visibility", "Permissions and approvals", "Permissions"),
            "audit": section(text, "Audit requirements"),
            "rules": section(text, "Business rules", "Business processing logic", "Processing rules"),
            "standalone": section(text, "Integration dependencies and standalone operation", "Standalone and multi-business notes"),
            "unresolved": section(text, "Unresolved decisions"),
            "exceptions": section(text, "Exception handling", "Exceptions and error scenarios"),
            "features": features,
        }
    return loaded


def map_scope(raw: str) -> str:
    text = (raw or "").strip()
    upper = text.upper()
    lowered = text.lower()
    if "property scope" in lowered or re.search(r"\bSITE\b", upper):
        if "COMPANY" in upper and "SITE" in upper:
            return "tenant or site"
        return "site"
    if "OWN/ASSIGNED" in upper or ("OWN" in upper and "ASSIGNED" in upper):
        return "own record or assigned record"
    if re.search(r"\bASSIGNED\b", upper):
        return "assigned record"
    if re.search(r"\bOWN\b", upper):
        return "own record"
    if re.search(r"\bSYSTEM\b", upper) or "platform" in lowered:
        return "platform"
    if re.search(r"\bCOMPANY\b", upper) or "tenant" in lowered:
        return "tenant"
    if re.search(r"\bTEAM\b", upper) or re.search(r"\bDEPARTMENT\b", upper):
        return "team"
    if "SCOPE OF CALLER" in upper or "caller" in lowered:
        return "caller scope"
    if re.search(r"\bCONFIGURED\b", upper):
        return "configured scope"
    if re.search(r"\bBUSINESS\b", upper) or "business" in lowered:
        return "business"
    return "business"


def codes_in(text: str) -> list[str]:
    return re.findall(r"`([^`]+)`", text or "")


def permission_from_text(text: str, feature_id: str) -> tuple[str, str]:
    codes = codes_in(text)
    if feature_id == "FEAT-00237":
        return "tasks.report.view", "controlled recommendation; reporting is a read and tasks.task.execute is not the reporting permission; not approved"
    if codes:
        status = "reviewed prior contract permission; not approved unless it is an original stakeholder code"
        if "Controlled recommendation" in text or "controlled recommendation" in text:
            status = "controlled recommendation from the reviewed contract; not approved"
        return ", ".join(codes), status
    cleaned = (text or "").strip()
    if cleaned:
        return cleaned, "reviewed authority statement; no separate permission code is named"
    return "not named in reviewed sources", "permission code not named in the reviewed sources"


def split_labels(input_text: str) -> list[str]:
    text = (input_text or "").strip()
    if not text:
        return []
    lines = [line.strip(" -") for line in text.splitlines() if line.strip()]
    text = lines[0]
    text = re.sub(r"^Inputs are\s+", "", text, flags=re.I)
    text = re.split(r"\.\s+Outputs\b", text, maxsplit=1, flags=re.I)[0]
    text = text.split(". ")[0].rstrip(".")
    if len(text) > 280:
        return []
    parts = []
    for chunk in text.split(","):
        label = chunk.strip(" .")
        if not label or label.lower().startswith("the secret"):
            continue
        enum_continuation = label.upper() in {"PASS", "FAIL", "REWORK"} or label.lower().startswith("or ")
        if parts and enum_continuation and any(token in parts[-1].upper() for token in ("PASS", "FAIL", "REWORK")):
            parts[-1] = parts[-1] + ", " + label
        elif label.lower().startswith("or ") and parts:
            parts[-1] = parts[-1] + ", " + label
        else:
            parts.append(label)
    return parts


def field_type(label: str, original_type: str = "") -> str:
    if original_type:
        return original_type
    lowered = label.lower()
    if "secret" in lowered or "password" in lowered:
        return "secret"
    if any(word in lowered for word in ("date", "arrival", "departure")):
        return "date, proposed where the source names the value and does not name the type"
    if any(word in lowered for word in ("quantity", "amount", "count")):
        return "decimal, proposed where the source names the value and does not name the type"
    return "type not named in the reviewed source"


def make_field(label: str, source_status: str, validation: str, original: dict | None = None) -> dict[str, str]:
    original = original or {}
    field_id = original.get("field_name") or re.sub(r"[^a-z0-9]+", "_", label.lower()).strip("_") or "unnamed"
    required = original.get("required_rule") or "required when the reviewed input list names it for this operation"
    constraint = original.get("original_requirement") or "Constraint follows the feature validation. A field-specific rule is recorded when the reviewed source names one."
    return {
        "field_id": field_id,
        "display_label": label,
        "data_type": field_type(label, original.get("field_type", "")),
        "required_or_optional": required,
        "validation": constraint,
        "default": "none stated in the reviewed source",
        "conditional_visibility": "shown when the operation requires this input",
        "source_or_proposal_status": source_status,
    }


def limitation_field(reason: str) -> dict[str, str]:
    return {
        "field_id": "inputs_not_named",
        "display_label": "Inputs not named",
        "data_type": "not named",
        "required_or_optional": "unresolved",
        "validation": reason,
        "default": "none",
        "conditional_visibility": "not applicable",
        "source_or_proposal_status": "limitation: field names are not present in the reviewed source",
    }


def fields_for(input_text: str, source_status: str, validation: str, originals: list[dict]) -> list[dict[str, str]]:
    fields = []
    seen = set()
    for original in originals:
        label = original.get("field_name", "").replace("_", " ")
        if not label:
            continue
        fields.append(make_field(label, "original requirement field constraint", validation, original))
        seen.add(original["field_name"])
    for label in split_labels(input_text):
        key = re.sub(r"[^a-z0-9]+", "_", label.lower()).strip("_")
        if key in seen or label.lower() in seen:
            continue
        field = make_field(label, source_status, validation)
        if "secret" in label.lower():
            field["validation"] = "The secret is never returned."
            field["data_type"] = "secret"
        fields.append(field)
        seen.add(key)
    return fields or [limitation_field("No field list is present in the reviewed source for this feature.")]


def acceptance_state(acceptance: str, fallback: str) -> str:
    if not acceptance:
        return fallback
    match = re.search(r"((?:The |A )?[^.]*\b(?:becomes|returns to|remains|is marked|is stored|is created|is refused)\b[^.]*\.)", acceptance)
    if match:
        return match.group(1).strip()
    return fallback


def reconcile_mbd(record: dict) -> None:
    blob = " ".join(str(record.get(key, "")) for key in record if isinstance(record.get(key), str))
    if "MBD-004" not in blob:
        return
    if record["record_id"] == "FEAT-00230":
        record["business_rules"] = MBD_TEXT + " Same-business operation continues under either alternative."
        record["validation"] = "A second-membership request is answered with the open MBD-004 decision and the two unapproved alternatives."
        record["outputs"] = "The first membership remains. Whether a second membership is stored depends on the unapproved MBD-004 alternative."
        record["lifecycle_states"] = "Decision-dependent. Alternative A can store the second membership. Alternative B stores none until decided."
        record["data_ownership"] = "The first membership remains with its owning business. A second membership is stored only if Alternative A is later approved."
        record["api_request"] = "Membership command for an additional business. The response states the open MBD-004 alternatives."
        record["api_response"] = MBD_TEXT
        record["failure"] = "The response names MBD-004. A temporary demonstration refusal is not the final production rule."
        record["recovery"] = "Continue with the existing authorized membership. A second membership follows the later stakeholder decision."
        record["cross_module_dependencies"] = "Cross-business assignment, including FEAT-00209, follows the same open MBD-004 decision and is not finally refused or finally allowed here."
        record["acceptance"] = "The first membership remains. A second membership is not treated as finally refused or finally allowed."
        record["operation_class"] = "Decision-dependent membership rule"
    else:
        record["business_rules"] = (record.get("business_rules") or "") + " " + MBD_TEXT
        record["api_response"] = (record.get("api_response") or record.get("outputs") or "") + " " + MBD_TEXT
        if "409" in (record.get("api_request") or "") and "MBD-004" in (record.get("api_request") or ""):
            record["api_request"] = "The request is evaluated against the open MBD-004 alternatives. A temporary demonstration refusal is not proposed production behavior."
        if record.get("data_ownership") == "No second membership is stored.":
            record["data_ownership"] = "The first membership remains. A second membership follows the unapproved MBD-004 alternative."
    record["limitations"] = ((record.get("limitations") or "") + " MBD-004 alternatives remain unapproved.").strip()
    record["proposed_decisions"] = "MBD-004 Alternative A and Alternative B. Temporary demonstration refusal is not proposed production behavior."


def domain_for(module_id: str, module_name: str, provisional: dict[str, dict[str, str]]) -> str:
    number = int(module_id.split("-")[1])
    if number >= 48:
        return "DOM-10"
    row = provisional.get(module_name)
    if not row:
        return "DOM-10"
    return row["domain_id"].replace("R3D-", "DOM-")


def refine_foundation(raw_records: list[dict], features: dict[str, dict], assessment: dict[str, dict], originals: dict[str, list[dict]]) -> list[dict]:
    refined = []
    for raw in raw_records:
        feature = features.get(raw["record_id"])
        assessed = assessment.get(raw["record_id"], {})
        permission, status = permission_from_text(raw.get("permission", ""), raw["record_id"])
        scope_source = raw.get("permission", "") + " " + assessed.get("data_scope", "")
        scope = map_scope(scope_source)
        if raw["record_id"] in {"FEAT-00115", "FEAT-00216", "FEAT-00219", "FEAT-00229"} or str(raw["record_id"]).startswith("S14A-CAP-"):
            if "SYSTEM" in raw.get("permission", "").upper() or "Platform" in raw.get("permission", ""):
                scope = "platform"
        if raw["record_id"] == "FEAT-00096":
            scope = "own record"
        record = {
            "record_id": raw["record_id"],
            "record_kind": raw.get("record_kind", "canonical feature"),
            "feature_name": raw["feature_name"],
            "module_id": raw.get("module_id") or (feature["moduleId"] if feature else "MOD-057"),
            "submodule_id": feature["submoduleId"] if feature else "CAPABILITY",
            "business_objective": raw.get("business_objective", ""),
            "actor": raw.get("actor", ""),
            "permission_code": permission,
            "permission_status": status,
            "data_scope": scope,
            "navigation": raw.get("navigation", ""),
            "input_text": raw.get("inputs", ""),
            "fields": fields_for(raw.get("inputs", ""), "reviewed foundation contract", raw.get("validation", ""), originals.get(raw["record_id"], [])),
            "preconditions": raw.get("preconditions", ""),
            "business_rules": raw.get("business_rules", ""),
            "validation": raw.get("validation", ""),
            "outputs": raw.get("outputs", ""),
            "lifecycle_states": raw.get("lifecycle_states", ""),
            "operation_class": raw.get("operation_class", ""),
            "api_request": raw.get("api_request", ""),
            "api_response": raw.get("api_response", ""),
            "failure": raw.get("failure", ""),
            "recovery": raw.get("recovery", ""),
            "audit": raw.get("audit", ""),
            "acceptance": raw.get("acceptance", ""),
            "evidence": raw.get("evidence", ""),
            "limitations": raw.get("limitations", ""),
            "dependencies": raw.get("dependencies", ""),
            "data_ownership": raw.get("records", ""),
            "cross_module_dependencies": raw.get("cross_module_effects", ""),
            "standalone_operation": "Foundation operation. Shared platform services are not optional business modules.",
            "approval_status": "unapproved",
            "proposed_decisions": raw.get("proposed_decisions", status),
            "source_class": "reviewed foundation record",
            "semantic_completeness": "reviewed foundation record; population is not stakeholder approval",
        }
        if not record["api_response"]:
            record["api_response"] = f"{record['outputs']} Failure: {record['failure']}"
        reconcile_mbd(record)
        refined.append(record)
    return refined


def build_feature(feature: dict, prior: dict | None, sub: dict, assessed: dict, originals: list[dict], deps: list[dict]) -> dict:
    feature_research = sub.get("features", {}).get(feature["id"], {})
    requirement = feature_research.get("requirement") or feature["name"]
    acceptance = feature_research.get("acceptance") or ""
    dep_text = "; ".join(
        f"{row['dependency_id']} depends on {row['depends_on_id']} ({row['dependency_type']}): {row['fallback_if_absent']}"
        for row in deps
    )
    if prior:
        permission, permission_status = permission_from_text(prior.get("permission_text", ""), feature["id"])
        scope = map_scope(prior.get("permission_text", "") + " " + assessed.get("data_scope", ""))
        input_text = prior.get("input_text", "")
        source_status = f"reviewed prior contract {prior.get('source')}"
        states = prior.get("lifecycle_states") or acceptance_state(acceptance, "No lifecycle state name is recorded in the reviewed sources.")
        record = {
            "business_objective": prior.get("business_objective", requirement),
            "actor": prior.get("actor", ""),
            "permission_code": permission,
            "permission_status": permission_status,
            "data_scope": scope,
            "navigation": prior.get("navigation", ""),
            "input_text": input_text,
            "preconditions": prior.get("preconditions", ""),
            "business_rules": prior.get("business_rules", requirement),
            "validation": prior.get("validation", ""),
            "outputs": prior.get("outputs", acceptance),
            "lifecycle_states": states,
            "operation_class": prior.get("operation_class", ""),
            "api_request": prior.get("api_request", ""),
            "failure": prior.get("failure", ""),
            "recovery": prior.get("recovery", ""),
            "audit": prior.get("audit", ""),
            "acceptance": prior.get("acceptance", acceptance),
            "evidence": prior.get("evidence", prior.get("source", "")),
            "limitations": prior.get("limitations", ""),
            "dependencies": prior.get("dependencies", feature["submoduleId"]),
            "data_ownership": prior.get("data_ownership", f"Record owned by {feature['moduleId']}."),
            "cross_module_dependencies": prior.get("cross_module_dependencies", dep_text),
            "source_class": "reviewed prior operational contract",
            "semantic_completeness": "prior contract detail preserved; not stakeholder approval",
        }
    else:
        permission = assessed.get("assessed_permission") or "not named in reviewed sources"
        permission_status = assessed.get("permission_status") or "not named in reviewed sources"
        if feature["id"] == "FEAT-00237":
            permission, permission_status = permission_from_text("", feature["id"])
        scope = map_scope(assessed.get("data_scope", "BUSINESS"))
        input_text = sub.get("inputs", "")
        source_status = f"submodule specification {feature['submoduleId']}; inputs are submodule-level unless the acceptance criterion names a value"
        state_fallback = (
            f"Submodule statuses, not a feature-only transition: {sub.get('states')}"
            if sub.get("states")
            else "No lifecycle state name is recorded in the reviewed sources. The acceptance outcome is the required result."
        )
        actor = sub.get("actors") or "Actor is not named separately for this feature in the reviewed submodule specification."
        if "shall allow a guest" in requirement.lower():
            actor = requirement
        elif feature_research.get("acceptance") and feature_research["acceptance"].lower().startswith("guest "):
            actor = "Guest, as named by the acceptance criterion. " + feature_research["acceptance"]
        record = {
            "business_objective": requirement,
            "actor": actor,
            "permission_code": permission if permission else "not named in reviewed sources",
            "permission_status": permission_status,
            "data_scope": scope,
            "navigation": f"Open {feature['moduleId']}, then {feature['submoduleId']}, then {feature['name']}. Screen layout is not separately named in the reviewed source.",
            "input_text": input_text,
            "preconditions": sub.get("permissions", ""),
            "business_rules": f"Functional requirement: {requirement} Submodule rules: {sub.get('rules', '')}",
            "validation": sub.get("validation") or acceptance or "Validation is limited to the acceptance criterion and submodule rules.",
            "outputs": acceptance or requirement,
            "lifecycle_states": acceptance_state(acceptance, state_fallback),
            "operation_class": "classified from the functional requirement and acceptance criterion; no additional transition is inferred from the feature name",
            "api_request": "Functional API operation identifier is not named in the reviewed source. Request fields are the structured fields on this record.",
            "failure": sub.get("exceptions") or "A refused operation leaves the prior record unchanged. S14A-SHR-REFUSAL.",
            "recovery": "Reload the server record. Retry only when the reviewed preconditions still hold.",
            "audit": sub.get("audit") or "A successful command is audited under S14A-SHR-AUDIT. A denied attempt is audited.",
            "acceptance": acceptance or requirement,
            "evidence": f"{sub.get('path', feature['submoduleId'])}; {feature_research.get('requirement_id', '')}; evidence status {feature_research.get('evidence_status', 'not stated')}.",
            "limitations": sub.get("unresolved") or "No feature-specific decision is named beyond the submodule unresolved list.",
            "dependencies": dep_text or feature["submoduleId"],
            "data_ownership": f"{feature['moduleId']} owns the operational record for {feature['id']}. Master data named by the submodule: {sub.get('master_data') or 'not separately named'}. A related module may read the committed result and does not take ownership.",
            "cross_module_dependencies": dep_text or "No additional cross-module handoff is named in the reviewed source.",
            "source_class": "submodule research and acceptance criterion",
            "semantic_completeness": "record populated from research; missing permission, field, API, or state detail is recorded as a limitation",
        }
    record.update({
        "record_id": feature["id"],
        "record_kind": "canonical feature",
        "feature_name": feature["name"],
        "module_id": feature["moduleId"],
        "submodule_id": feature["submoduleId"],
        "standalone_operation": sub.get("standalone") or f"{feature['moduleId']} performs this feature when the module is entitled and active.",
        "approval_status": "unapproved",
        "proposed_decisions": record["permission_status"],
    })
    record["fields"] = fields_for(record.get("input_text", ""), source_status if prior else source_status, record.get("validation", ""), originals)
    if not prior and record["fields"][0]["field_id"] == "inputs_not_named":
        named = []
        acceptance_text = record.get("acceptance", "")
        if "identity status" in acceptance_text:
            named.append(make_field("identity verification status", "named by the acceptance criterion; not a complete field table", record.get("validation", "")))
        if "room" in acceptance_text and "assigned" in acceptance_text:
            named.append(make_field("assigned room", "named by the acceptance criterion; example room numbers are illustrative", record.get("validation", "")))
        if re.search(r"\bR-\d+\b", acceptance_text):
            named.append(make_field("reservation identifier", "named by the acceptance criterion; the example identifier is illustrative", record.get("validation", "")))
        if named:
            record["fields"] = named
            record["input_text"] = ", ".join(field["display_label"] for field in named)
    if prior:
        record["api_response"] = f"{record['outputs']} Failure: {record['failure']} Recovery: {record['recovery']}"
    else:
        record["api_response"] = (
            f"{record['outputs']} Failure: {record['failure']} "
            "The physical endpoint is not selected. Stage 15 is not authorized."
        )
    if record["permission_code"] == record["data_scope"]:
        record["data_scope"] = map_scope(assessed.get("data_scope", "BUSINESS"))
    reconcile_mbd(record)
    return record


def capability_from_foundation_or_contract(existing: list[dict]) -> list[dict]:
    present = {item["record_id"] for item in existing}
    text = CAPABILITY.read_text()
    extras = {
        "S14A-CAP-005": {
            "actor": "Restaurant manager.",
            "permission_code": "permission not named in the capability contract",
            "data_scope": "business",
            "inputs": "restaurant business day, open check status",
            "module_id": "MOD-017",
            "validation": "Open checks block the close unless an authorized override is later approved. HRS-DEC-005 remains open, so override is not specified as allowed.",
        },
        "S14A-CAP-006": {
            "actor": "Employee.",
            "permission_code": "facility.request.create",
            "data_scope": "site",
            "inputs": "category, title, description, site, location",
            "module_id": "MOD-027",
            "validation": "Title maximum 220. Creating the request does not create a work order. The request is not a hotel service request.",
        },
        "S14A-CAP-007": {
            "actor": "Supervisor.",
            "permission_code": "facility.request.manage",
            "data_scope": "site",
            "inputs": "request, decision, rejection reason when rejecting",
            "module_id": "MOD-027",
            "validation": "Rejection requires a reason. Conversion creates one work order. SLA calculation remains PX-LIM-006.",
        },
        "S14A-CAP-008": {
            "actor": "Supervisor. Technician execution cannot verify.",
            "permission_code": "facility.work_order.verify",
            "data_scope": "assigned record",
            "inputs": "work order, PASS or REWORK, notes when REWORK",
            "module_id": "MOD-027",
            "validation": "PASS or REWORK is recorded only after completion submission. REWORK requires notes. Technician execution uses facility.work_order.execute and cannot verify.",
        },
        "S14A-CAP-009": {
            "actor": "Meeting creator.",
            "permission_code": "meetings.meeting.create",
            "data_scope": "business",
            "inputs": "location, minutes, action items",
            "module_id": "MOD-057",
            "validation": "Location is conflict-checked. Minutes field details remain AR-DEC-001. Canonical owner remains AR-DEC-005.",
        },
    }
    records = []
    for part in re.split(r"^## ", text, flags=re.M)[1:]:
        match = re.match(r"(S14A-CAP-\d+)\s+(.*)", part)
        if not match or match.group(1) in present:
            continue
        body = part.split("\n", 1)[1].strip().split("\n## ")[0].strip()
        meta = extras[match.group(1)]
        record = {
            "record_id": match.group(1),
            "record_kind": "capability contract",
            "feature_name": match.group(2).strip(),
            "module_id": meta["module_id"],
            "submodule_id": "CAPABILITY",
            "business_objective": body,
            "actor": meta["actor"],
            "permission_code": meta["permission_code"],
            "permission_status": "capability contract; original code preserved where the contract names one; not a new canonical feature",
            "data_scope": meta["data_scope"],
            "navigation": match.group(2).strip(),
            "input_text": meta["inputs"],
            "fields": fields_for(meta["inputs"], "capability contract", meta["validation"], []),
            "preconditions": "Related module is active when the capability names that module.",
            "business_rules": body,
            "validation": meta["validation"],
            "outputs": body,
            "lifecycle_states": "No additional state is named beyond the capability contract.",
            "operation_class": "capability",
            "api_request": f"Proposed functional operation for {match.group(1)}. Physical endpoint is not selected.",
            "api_response": body,
            "failure": "A refused capability action leaves the prior record unchanged.",
            "recovery": "Correct the refusal and retry.",
            "audit": "Capability action audited.",
            "acceptance": body,
            "evidence": "CAPABILITY_AND_MULTI_BUSINESS_CONTRACTS.md",
            "limitations": meta["validation"],
            "dependencies": "",
            "data_ownership": f"Owning module {meta['module_id']} where the capability names one. Meetings remain unassigned while AR-DEC-005 is open.",
            "cross_module_dependencies": body,
            "standalone_operation": "Capability contract. It does not add a canonical feature identifier.",
            "approval_status": "unapproved",
            "proposed_decisions": "Capability contract, not a new canonical feature.",
            "source_class": "capability contract",
            "semantic_completeness": "capability text preserved; open decisions remain open",
        }
        if match.group(1) == "S14A-CAP-006":
            for field in record["fields"]:
                if field["field_id"] == "title":
                    field["validation"] = "Title maximum 220."
                    field["required_or_optional"] = "required by the capability contract"
        records.append(record)
    return records


def render(records: list[dict], modules: list[dict], submodules: list[dict]) -> None:
    auth, fields, workflows, apis, acceptance, dimensions, dependencies = [], [], [], [], [], [], []
    module_blocks: dict[str, list[str]] = {item["id"]: [] for item in modules}
    submodule_blocks: dict[str, list[str]] = {item["id"]: [] for item in submodules}
    for record in records:
        auth.append({
            "record_id": record["record_id"],
            "module_id": record["module_id"],
            "submodule_id": record["submodule_id"],
            "actor": record["actor"],
            "permission_code": record["permission_code"],
            "permission_status": record["permission_status"],
            "data_scope": record["data_scope"],
            "approval_status": record["approval_status"],
        })
        for field in record["fields"]:
            fields.append({"record_id": record["record_id"], "module_id": record["module_id"], "submodule_id": record["submodule_id"], **field})
        workflows.append({
            "record_id": record["record_id"],
            "operation_class": record["operation_class"],
            "lifecycle_states": record["lifecycle_states"],
            "actor": record["actor"],
            "permission_code": record["permission_code"],
            "data_scope": record["data_scope"],
            "failure": record["failure"],
            "recovery": record["recovery"],
            "acceptance": record["acceptance"],
        })
        apis.append({
            "record_id": record["record_id"],
            "api_request": record["api_request"],
            "request_fields": "; ".join(field["field_id"] for field in record["fields"]),
            "permission_code": record["permission_code"],
            "data_scope": record["data_scope"],
            "api_response": record["api_response"],
            "failure": record["failure"],
            "recovery": record["recovery"],
        })
        acceptance.append({
            "record_id": record["record_id"],
            "acceptance": record["acceptance"],
            "approval_status": record["approval_status"],
            "source_class": record["source_class"],
        })
        dimensions.append({
            "record_id": record["record_id"],
            "functional_behavior": "recorded",
            "actor": "recorded" if record["actor"] else "limitation",
            "permission_and_scope": "recorded" if record["permission_code"] != "not named in reviewed sources" else "limitation",
            "fields": "limitation" if record["fields"][0]["field_id"] == "inputs_not_named" else "recorded",
            "lifecycle": "limitation" if record["lifecycle_states"].startswith("No lifecycle") else "recorded",
            "api": "limitation" if record["api_request"].startswith("Functional API operation identifier is not named") else "recorded",
            "source_class": record["source_class"],
            "semantic_completeness": record["semantic_completeness"],
        })
        dependencies.append({
            "record_id": record["record_id"],
            "module_id": record["module_id"],
            "data_ownership": record["data_ownership"],
            "cross_module_dependencies": record["cross_module_dependencies"],
            "standalone_operation": record["standalone_operation"],
        })
        field_lines = "; ".join(
            f"{field['display_label']} [{field['field_id']}; {field['data_type']}; {field['required_or_optional']}]"
            for field in record["fields"]
        )
        block = [
            f"## {record['record_id']} {record['feature_name']}",
            "",
            f"- Module and submodule: {record['module_id']} / {record['submodule_id']}",
            f"- Source class: {record['source_class']}",
            f"- Approval status: {record['approval_status']}",
            f"- Semantic note: {record['semantic_completeness']}",
            "",
            f"1. Actor: {record['actor']}",
            f"2. Permission: {record['permission_code']} ({record['permission_status']})",
            f"3. Data scope: {record['data_scope']}",
            f"4. Navigation: {record['navigation']}",
            f"5. Fields: {field_lines}",
            f"6. Business rules: {record['business_rules']}",
            f"7. Validation: {record['validation']}",
            f"8. Lifecycle states: {record['lifecycle_states']}",
            f"9. API request: {record['api_request']}",
            f"10. API response: {record['api_response']}",
            f"11. Failure and recovery: {record['failure']} Recovery: {record['recovery']}",
            f"12. Audit: {record['audit']}",
            f"13. Acceptance: {record['acceptance']}",
            f"14. Evidence: {record['evidence']}",
            f"15. Limitations: {record['limitations']}",
            "",
        ]
        module_blocks.setdefault(record["module_id"], []).extend(block)
        if record["submodule_id"] in submodule_blocks:
            submodule_blocks[record["submodule_id"]].extend(block)
    module_dir = OUT / "MODULE_AND_SUBMODULE_SPECIFICATIONS"
    submodule_dir = OUT / "SUBMODULE_SPECIFICATIONS"
    if module_dir.exists():
        shutil.rmtree(module_dir)
    if submodule_dir.exists():
        shutil.rmtree(submodule_dir)
    module_dir.mkdir()
    submodule_dir.mkdir()
    module_names = {item["id"]: item["name"] for item in modules}
    submodule_names = {item["id"]: item for item in submodules}
    for module_id, lines in sorted(module_blocks.items()):
        (module_dir / f"{module_id}.md").write_text(
            f"# {module_id} {module_names.get(module_id, '')}\n\n"
            "Derived from AUTHORITATIVE_FEATURE_RECORDS.json. Not approved. "
            "A populated record is not semantic completeness.\n\n" + "\n".join(lines)
        )
    for submodule_id, lines in sorted(submodule_blocks.items()):
        meta = submodule_names[submodule_id]
        (submodule_dir / f"{submodule_id}.md").write_text(
            f"# {submodule_id} {meta['name']}\n\n"
            f"Parent module: {meta['moduleId']}. Derived from AUTHORITATIVE_FEATURE_RECORDS.json. Not approved.\n\n"
            + "\n".join(lines)
        )
    write_csv(OUT / "ACTOR_AND_AUTHORIZATION_MATRIX.csv", auth)
    write_csv(OUT / "STRUCTURED_SCREEN_AND_FIELD_CATALOG.csv", fields)
    write_csv(OUT / "WORKFLOW_AND_TRANSITION_REGISTER.csv", workflows)
    write_csv(OUT / "FUNCTIONAL_API_CONTRACTS.csv", apis)
    write_csv(OUT / "ACCEPTANCE_CRITERIA.csv", acceptance)
    write_csv(OUT / "FEATURE_QUALITY_DIMENSION_REGISTER.csv", dimensions)
    write_csv(OUT / "CROSS_MODULE_DEPENDENCY_CONTRACTS.csv", dependencies)


def write_inventories(canonical: dict, provisional: dict[str, dict[str, str]]) -> None:
    domains = list(csv.DictReader(DOMAINS.open()))
    write_csv(OUT / "RETAINED_DOMAIN_INVENTORY.csv", domains)
    module_rows = []
    for module in canonical["modules"]:
        module_rows.append({
            "module_id": module["id"],
            "module_name": module["name"],
            "domain_id": domain_for(module["id"], module["name"], provisional),
            "placement": module["placement"],
            "coverage": module["coverage"],
        })
    write_csv(OUT / "RETAINED_MODULE_INVENTORY.csv", module_rows)
    write_csv(OUT / "RETAINED_SUBMODULE_INVENTORY.csv", [
        {"submodule_id": item["id"], "module_id": item["moduleId"], "submodule_name": item["name"], "coverage": item["coverage"]}
        for item in canonical["submodules"]
    ])
    write_csv(OUT / "RETAINED_FEATURE_INVENTORY.csv", [
        {"feature_id": item["id"], "module_id": item["moduleId"], "submodule_id": item["submoduleId"], "feature_name": item["name"], "coverage": item["coverage"]}
        for item in canonical["features"]
    ])
    shutil.copyfile(DEPENDENCIES, OUT / "RETAINED_MODULE_DEPENDENCY_BASELINE.csv")


def write_crosswalk(records: list[dict]) -> None:
    by_id = {record["record_id"]: record for record in records}
    rows = []
    with CROSSWALK.open(newline="") as handle:
        for row in csv.DictReader(handle):
            feature_id = ""
            section_text = row.get("specification_section", "")
            match = re.search(r"FEAT-\d+", section_text + " " + row.get("evidence", ""))
            # Keep the corrected classification. Retarget only the live specification pointer
            # when the requirement already names a canonical feature in the original register.
            rows.append(row)
    originals = {item["requirement_id"]: item for item in csv.DictReader(ORIGINAL.open())}
    updated = []
    for row in rows:
        original = originals[row["requirement_id"]]
        feature_id = original.get("canonical_feature", "")
        live = dict(row)
        if feature_id in by_id:
            live["specification_file"] = "AUTHORITATIVE_FEATURE_RECORDS.json"
            live["specification_section"] = feature_id
            live["evidence"] = (
                row.get("evidence", "")
                + f" Live authoritative record {feature_id} in the Stage 14A full rollout. Previous citation retained in previous_citation."
            ).strip()
        elif row["specification_file"].startswith("MODULE_AND_SUBMODULE_SPECIFICATIONS/"):
            live["specification_file"] = "MODULE_AND_SUBMODULE_SPECIFICATIONS/" + Path(row["specification_file"]).name
            live["restatement_only"] = row.get("restatement_only", "no")
        if live["specification_file"] in {"ORIGINAL_REQUIREMENT_COMPLETION.md", "WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V4.md"} or live["specification_file"].startswith(("SCREEN_AND_FIELD_SPECIFICATIONS/", "ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/", "API_AND_INTEGRATION_CONTRACTS/")):
            live["previous_citation"] = live.get("previous_citation") or live["specification_file"]
            live["specification_file"] = "MASTER_FUNCTIONAL_SPECIFICATION.md"
            live["evidence"] = (live.get("evidence", "") + " Live rollout citation is the master functional specification. The earlier file remains historical evidence.").strip()
        if "PERMISSION_AND_DATA_SCOPE_MATRIX.csv" in live.get("specification_file", ""):
            live["specification_file"] = "CORRECTED_PERMISSION_CODE_REGISTER.csv"
        cited = live.get("specification_file", "")
        if cited and not (OUT / cited).exists() and cited not in {
            "MASTER_FUNCTIONAL_SPECIFICATION.md",
            "CORRECTED_PERMISSION_CODE_REGISTER.csv",
            "AUTHORITATIVE_FEATURE_RECORDS.json",
            "REMAINING_DECISION_AND_LIMITATION_REGISTER.md",
        }:
            live["evidence"] = (live.get("evidence", "") + f" Earlier live citation {cited} is retained as historical evidence.").strip()
            live["specification_file"] = "MASTER_FUNCTIONAL_SPECIFICATION.md"
        updated.append(live)
    write_csv(OUT / "ORIGINAL_REQUIREMENT_CROSSWALK.csv", updated)


def write_checkpoints(records: list[dict]) -> None:
    checkpoint_dir = OUT / "checkpoints"
    checkpoint_dir.mkdir(exist_ok=True)
    assigned = set()
    names = {
        1: "Remaining shared platform capabilities",
        2: "HR, employees, attendance, scheduling, leave, payroll and recruitment",
        3: "Hospitality, reservations, room management, front desk, housekeeping and hotel operations",
        4: "Restaurant, POS, inventory and procurement",
        5: "Project, task and configurable workflow management",
        6: "Facility, maintenance and asset management",
        7: "Accounting, finance, CRM, reporting, integrations and remaining specialist modules",
    }
    for tranche, modules in TRANCHE_MODULES.items():
        ids = [record["record_id"] for record in records if record["module_id"] in modules]
        assigned.update(item for item in ids if item.startswith("FEAT-"))
        (checkpoint_dir / f"TRANCHE_{tranche}.md").write_text(
            f"# Rollout tranche {tranche}: {names[tranche]}\n\n"
            f"Authoritative records in this tranche: {len(ids)}.\n\n"
            "Derived catalogs are rendered from AUTHORITATIVE_FEATURE_RECORDS.json. "
            "Open decisions remain open. This checkpoint is not Stage 15 authorization.\n"
        )
    remaining = [record["record_id"] for record in records if record["record_id"].startswith("FEAT-") and record["record_id"] not in assigned]
    assigned.update(remaining)
    (checkpoint_dir / "TRANCHE_7.md").write_text(
        f"# Rollout tranche 7: {names[7]}\n\n"
        f"Authoritative canonical records in this tranche: {len(remaining)}.\n\n"
        "Derived catalogs are rendered from AUTHORITATIVE_FEATURE_RECORDS.json.\n"
    )
    canonical_count = sum(1 for record in records if record["record_id"].startswith("FEAT-"))
    (checkpoint_dir / "TRANCHE_8.md").write_text(
        "# Rollout tranche 8: consolidated cross-module and original requirement reconciliation\n\n"
        f"Canonical features with authoritative records: {canonical_count}.\n"
        f"Capability contracts: {sum(1 for record in records if record['record_id'].startswith('S14A-CAP-'))}.\n"
        "Original requirement crosswalk rows: 500.\n"
    )


def main() -> None:
    canonical = json.loads(CANONICAL.read_text())
    features = {item["id"]: item for item in canonical["features"]}
    prior = parse_prior()
    subs = load_submodules()
    assessment = {row["feature_id"]: row for row in csv.DictReader(ASSESSMENT.open())}
    originals: dict[str, list[dict]] = {}
    for row in csv.DictReader(ORIGINAL.open()):
        if row.get("canonical_feature") and row.get("field_name"):
            originals.setdefault(row["canonical_feature"], []).append(row)
    provisional = {row["module_name"]: row for row in csv.DictReader(PROVISIONAL.open())}
    deps_by_module: dict[str, list[dict]] = {}
    for row in csv.DictReader(DEPENDENCIES.open()):
        deps_by_module.setdefault(row["module_id"], []).append(row)

    foundation_raw = json.loads(FOUNDATION.read_text())
    foundation_ids = {item["record_id"] for item in foundation_raw if item["record_id"].startswith("FEAT-")}
    records = refine_foundation(foundation_raw, features, assessment, originals)
    for feature in canonical["features"]:
        if feature["id"] in foundation_ids:
            continue
        sub = subs.get(feature["submoduleId"], {})
        records.append(build_feature(
            feature,
            prior.get(feature["id"]),
            sub,
            assessment.get(feature["id"], {}),
            originals.get(feature["id"], []),
            deps_by_module.get(feature["moduleId"], []),
        ))
    records.extend(capability_from_foundation_or_contract(records))
    # Foundation capability scopes
    for record in records:
        if record["record_id"].startswith("S14A-CAP-00") and record["data_scope"] not in ALLOWED_SCOPES:
            record["data_scope"] = map_scope(record.get("permission_code", "") + " SYSTEM")
        if record["submodule_id"] == "" and record["record_id"].startswith("FEAT-"):
            record["submodule_id"] = features[record["record_id"]]["submoduleId"]
        if not record.get("submodule_id"):
            record["submodule_id"] = "CAPABILITY"
    records.sort(key=lambda item: item["record_id"])
    (OUT / "AUTHORITATIVE_FEATURE_RECORDS.json").write_text(json.dumps(records, indent=2) + "\n")
    render(records, canonical["modules"], canonical["submodules"])
    write_inventories(canonical, provisional)
    write_crosswalk(records)
    write_checkpoints(records)
    if DECISIONS.exists():
        shutil.copyfile(DECISIONS, OUT / "REMAINING_DECISION_AND_LIMITATION_REGISTER.md")
    shutil.copyfile(PERMISSIONS, OUT / "CORRECTED_PERMISSION_CODE_REGISTER.csv")
    print(json.dumps({
        "records": len(records),
        "canonical": sum(1 for item in records if item["record_id"].startswith("FEAT-")),
        "capabilities": sum(1 for item in records if item["record_id"].startswith("S14A-CAP-")),
        "prior_contracts": len(prior),
    }, indent=2))


if __name__ == "__main__":
    main()
