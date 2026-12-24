#!/usr/bin/env python3
"""Build proposed specification registers for the Stage 15 refinement.

Proposed values are recommendations. They do not update the Stage 14A
authoritative feature records and they are not approved.
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from blocking_solutions import SOLUTIONS

ROOT = Path(__file__).resolve().parents[4]
ROLLOUT = ROOT / "workzenX-product-strategy" / "stage-14a-full-rollout"
OUT = Path(__file__).resolve().parents[1]
ENH = OUT / "PROPOSED_FEATURE_SPECIFICATION_ENHANCEMENTS"

MODULE_PREFIX = {
    "MOD-001": "property",
    "MOD-002": "rooms",
    "MOD-003": "reservations",
    "MOD-004": "frontdesk",
    "MOD-005": "folio",
    "MOD-006": "housekeeping",
    "MOD-007": "channel",
    "MOD-008": "booking",
    "MOD-009": "crs",
    "MOD-010": "revenue",
    "MOD-011": "content",
    "MOD-012": "parity",
    "MOD-013": "crm",
    "MOD-014": "loyalty",
    "MOD-015": "guestcomm",
    "MOD-016": "reputation",
    "MOD-017": "restaurant",
    "MOD-018": "pos",
    "MOD-019": "dining",
    "MOD-020": "spa",
    "MOD-021": "golf",
    "MOD-022": "events",
    "MOD-023": "tasks",
    "MOD-024": "projects",
    "MOD-025": "workflow",
    "MOD-026": "hotelrequest",
    "MOD-027": "facility",
    "MOD-028": "assets",
    "MOD-029": "workforce",
    "MOD-030": "recruitment",
    "MOD-031": "attendance",
    "MOD-032": "leave",
    "MOD-033": "scheduling",
    "MOD-034": "payroll",
    "MOD-035": "learning",
    "MOD-036": "accounting",
    "MOD-037": "expense",
    "MOD-038": "budget",
    "MOD-039": "payments",
    "MOD-040": "intelligence",
    "MOD-041": "procurement",
    "MOD-042": "inventory",
    "MOD-043": "membership",
    "MOD-044": "parking",
    "MOD-045": "guestaccess",
    "MOD-046": "sustainability",
    "MOD-047": "casino",
    "MOD-048": "core",
    "MOD-049": "core",
    "MOD-050": "core",
    "MOD-051": "workflow",
    "MOD-052": "notify",
    "MOD-053": "audit",
    "MOD-054": "connect",
    "MOD-055": "data",
    "MOD-056": "reports",
    "MOD-057": "config",
    "MOD-058": "payments",
    "MOD-059": "localization",
}

CORE_MODULES = {
    "MOD-002", "MOD-003", "MOD-004", "MOD-005", "MOD-006", "MOD-017", "MOD-018",
    "MOD-023", "MOD-024", "MOD-026", "MOD-027", "MOD-029", "MOD-031", "MOD-041",
    "MOD-042", "MOD-054", "MOD-055", "MOD-056", "MOD-058", "MOD-059",
}

LIFECYCLES = {
    "FEAT-00042": "draft, issued, voided",
    "FEAT-00071": "open, handed over, acknowledged",
    "FEAT-00074": "requested, completed, failed",
    "FEAT-00161": "pending, checked in, partially refused",
    "FEAT-00176": "draft, confirmed, cancelled",
    "FEAT-00179": "draft, retained, superseded",
    "FEAT-00182": "open, assigned, in progress, completed, cancelled",
    "FEAT-00188": "open, in progress, completed, cancelled",
    "FEAT-00267": "open, reconciled, exception",
    "FEAT-00292": "requested, completed, blocked",
    "FEAT-00294": "requested, completed, refused",
    "FEAT-00311": "draft, active",
    "FEAT-00312": "open, reconciled, exception",
    "FEAT-00313": "retained",
    "FEAT-00324": "unassigned, assigned",
    "FEAT-00330": "referred, accepted, failed",
    "FEAT-00331": "report run completed",
}

FIELD_LISTS = {
    "FEAT-00004": "group_name text; arrival date; departure date; room_type reference; blocked_rooms integer; status select",
    "FEAT-00011": "business_date date; unresolved_exception_count integer; confirmation boolean",
    "FEAT-00020": "room reference; housekeeping_status select; property_status select; sync_time datetime",
    "FEAT-00037": "guest reference; rate_plan reference; legs list; member_reference text optional",
    "FEAT-00038": "folio reference; charge_type select; amount decimal; reason text",
    "FEAT-00039": "folio_line reference; adjusted_amount decimal; reason text",
    "FEAT-00040": "source_folio reference; target_folio reference; folio_line reference; reason text",
    "FEAT-00041": "folio reference; amount decimal; payment_method select; payment_reference text",
    "FEAT-00042": "folio reference; document_type select; issue_date date",
    "FEAT-00045": "cashier_shift reference; counted_amount decimal; expected_amount decimal; variance_reason text optional",
    "FEAT-00046": "room reference; cleaning_type select; duration_minutes integer; recorded_by reference",
    "FEAT-00047": "property_scope list; date date; status select optional",
    "FEAT-00048": "request reference; status select; department reference; due_at datetime optional",
    "FEAT-00066": "room_type reference; date date; sell_limit integer; restriction select optional",
    "FEAT-00069": "guest reference; request_type select; description textarea; priority select",
    "FEAT-00071": "shift reference; outgoing_user reference; incoming_user reference; notes textarea",
    "FEAT-00072": "item_type select; description text; location text; guest reference optional; status select",
    "FEAT-00074": "folio reference; document_type select; format select",
    "FEAT-00078": "room reference; exception_type select; description textarea; severity select",
    "FEAT-00089": "folio reference; line_ids list; split_target reference optional; adjustment_amount decimal optional",
    "FEAT-00090": "folio_payment reference; amount decimal; reason text",
    "FEAT-00092": "rate_plan_name text; room_type reference; amount decimal; currency select; start_date date; end_date date",
    "FEAT-00095": "status_code text; display_name text; sellable boolean; cleaning_schedule select optional",
    "FEAT-00136": "location reference; alert_text textarea; raised_by reference",
    "FEAT-00164": "room reference; hold_until datetime; reason text",
    "FEAT-00176": "guest reference; legs list; rate_plan reference",
    "FEAT-00177": "property reference; start_date date; end_date date; room_type reference optional",
    "FEAT-00179": "folio reference; document_type select; document_reference text; retained boolean",
    "FEAT-00180": "property reference; date date; status_filter select optional",
    "FEAT-00181": "attendant reference; date date; assigned_rooms integer; completed_rooms integer",
    "FEAT-00188": "service_order reference; guest reference; service_type select; status select",
    "FEAT-00190": "room_type reference; date date; sell_limit integer",
    "FEAT-00191": "room reference; condition select; start_at datetime; end_at datetime optional; reason text",
    "FEAT-00253": "tenant reference; property_ids list; access_grant reference",
    "FEAT-00255": "property reference; business_date date",
    "FEAT-00256": "accommodation_type text; capacity integer; description textarea optional",
    "FEAT-00257": "property reference; business_date date",
    "FEAT-00258": "property reference; active_module_ids list",
    "FEAT-00259": "user reference; business reference; grant_type select",
    "FEAT-00260": "property reference; report_id reference; business_date date",
    "FEAT-00262": "property reference; exception_type select; description textarea",
    "FEAT-00265": "room_type reference; amenity_code text; amenity_name text",
    "FEAT-00266": "room reference; max_adults integer; max_children integer",
    "FEAT-00267": "room reference; recorded_occupancy select; observed_occupancy select; reason text",
    "FEAT-00273": "property reference; start_date date; end_date date; room_type reference optional",
    "FEAT-00279": "guest reference; arrival date; departure date; room_type reference; waitlist_reason text",
    "FEAT-00283": "group_block reference; overbooking_limit integer; sell_limit integer",
    "FEAT-00284": "rate_plan reference; package reference; included boolean",
    "FEAT-00285": "property reference; period_start date; period_end date; status select optional",
    "FEAT-00295": "cashier reference; opening_float decimal; opened_at datetime",
    "FEAT-00298": "business_date date; check_type select",
    "FEAT-00299": "business_date date; confirmation boolean",
    "FEAT-00300": "business_date date; exception_type select; description textarea; blocking boolean",
    "FEAT-00301": "property reference; business_date date; report_id reference",
    "FEAT-00302": "folio reference; window_name text; payer reference optional",
    "FEAT-00303": "charge_type_code text; charge_type_name text; taxable boolean",
    "FEAT-00305": "folio reference; charge_type reference; amount decimal; service_reference text optional",
    "FEAT-00306": "folio_line reference; discount_amount decimal; reason text",
    "FEAT-00309": "folio_payment reference; amount decimal; reason text; approver reference optional",
    "FEAT-00311": "charge_type reference; tax_display select; service_charge_display select",
    "FEAT-00312": "folio reference; posting_reference text; reconciliation_status select",
    "FEAT-00313": "folio reference; retention_class select",
    "FEAT-00314": "attendant reference; room reference; shift_date date",
    "FEAT-00318": "property reference; period_start date; period_end date; attendant reference optional",
    "FEAT-00323": "request reference; category select; department reference",
    "FEAT-00324": "request reference; assignee reference; assigned_at datetime",
    "FEAT-00325": "request reference; priority select; deadline datetime",
    "FEAT-00326": "request reference; escalation_reason text; escalated_to reference",
    "FEAT-00327": "request reference; from_department reference; to_department reference; reason text",
    "FEAT-00328": "request reference; completion_note textarea; completed_at datetime",
    "FEAT-00329": "request reference; rating integer; comment textarea optional",
    "FEAT-00330": "request reference; maintenance_category select; referral_note textarea",
    "FEAT-00331": "property reference; period_start date; period_end date; status select optional",
}


def action_for(name: str) -> str:
    text = name.lower()
    if any(word in text for word in ("report", "view", "monitor", "review", "dashboard", "list", "track")):
        return "view"
    if any(word in text for word in ("approve", "approval")):
        return "approve"
    if any(word in text for word in ("create", "add", "raise", "book", "open", "record", "post", "submit")):
        return "create"
    if any(word in text for word in ("configure", "config", "define")) or text.startswith("set "):
        return "configure"
    if any(word in text for word in ("maintain", "update", "adjust", "change", "edit")):
        return "update"
    if any(word in text for word in ("export", "import", "schedule")):
        return "execute"
    return "execute"


def resource_for(name: str) -> str:
    words = re.findall(r"[a-z0-9]+", name.lower())
    stop = {"a", "an", "the", "and", "or", "to", "of", "for", "with", "on", "in", "by"}
    kept = [word for word in words if word not in stop][:4]
    return "_".join(kept) or "record"


def proposed_type(field_id: str, label: str) -> str:
    text = f"{field_id} {label}".lower()
    if field_id.startswith("and_") or field_id.startswith("inputs_"):
        return "structuring artifact; replace with the named business field"
    if any(token in text for token in ("secret", "credential", "password")):
        return "secret"
    if any(token in text for token in ("amount", "price", "rate", "charge", "decimal", "quantity", "percent")):
        return "decimal"
    if any(token in text for token in ("count", "limit", "capacity", "minutes", "rooms")):
        return "integer"
    if any(token in text for token in ("datetime", "timestamp", "opened_at", "completed_at")):
        return "datetime"
    if text.endswith(" date") or " date" in text or field_id.endswith("_date") or field_id in {"arrival", "departure", "start", "end", "period"}:
        return "date"
    if any(token in text for token in ("enabled", "active", "boolean", "flag")):
        return "boolean"
    if any(token in text for token in ("status", "type", "method", "state", "select")):
        return "select"
    if any(token in text for token in ("reason", "note", "description", "comment", "textarea")):
        return "textarea"
    if "email" in text:
        return "email"
    if "url" in text:
        return "url"
    if any(token in text for token in ("identifier", "reference", "room", "business", "property", "employee", "task", "folio", "guest")):
        return "reference"
    if "lines" in text or text.endswith(" list"):
        return "list"
    return "text"


def write_blocking() -> None:
    register = OUT / "ARCHITECTURE_BLOCKING_FEATURE_SOLUTION_REGISTER.csv"
    fields = [
        "feature_id", "feature_name", "module_id", "actor", "permission_code", "data_scope",
        "required_fields", "business_rules", "workflow", "api_operation", "api_request",
        "api_response", "errors", "ownership", "audit", "cross_module", "failure_recovery",
        "acceptance", "evidence", "remaining_decision", "approval_status",
    ]
    with register.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for item in SOLUTIONS:
            writer.writerow({
                "feature_id": item["feature_id"],
                "feature_name": item["feature_name"],
                "module_id": item["module_id"],
                "actor": item["actor"],
                "permission_code": item["permission_code"],
                "data_scope": item["data_scope"],
                "required_fields": item["fields"],
                "business_rules": item["rules"],
                "workflow": item["workflow"],
                "api_operation": item["api_operation"],
                "api_request": item["api_request"],
                "api_response": item["api_response"],
                "errors": item["errors"],
                "ownership": item["ownership"],
                "audit": item["audit"],
                "cross_module": item["cross_module"],
                "failure_recovery": item["failure_recovery"],
                "acceptance": item["acceptance"],
                "evidence": item["evidence"],
                "remaining_decision": item["remaining_decision"],
                "approval_status": "proposed; not approved",
            })
            path = ENH / "blocking" / f"{item['feature_id']}.md"
            path.write_text(
                f"# {item['feature_id']} {item['feature_name']}\n\n"
                f"Status: Proposed solution. Not approved. Not implemented.\n\n"
                f"- Module: {item['module_id']}\n"
                f"- Actor: {item['actor']}\n"
                f"- Permission: `{item['permission_code']}`. {item['permission_basis']}\n"
                f"- Data scope: {item['data_scope']}\n"
                f"- Fields and logical types: {item['fields']}\n"
                f"- Business rules: {item['rules']}\n"
                f"- Workflow: {item['workflow']}\n"
                f"- API operation: `{item['api_operation']}`\n"
                f"- Request: {item['api_request']}\n"
                f"- Response: {item['api_response']}\n"
                f"- Validation and errors: {item['errors']}\n"
                f"- Ownership: {item['ownership']}\n"
                f"- Audit: {item['audit']}\n"
                f"- Cross-module effects: {item['cross_module']}\n"
                f"- Failure and recovery: {item['failure_recovery']}\n"
                f"- Acceptance: {item['acceptance']}\n"
                f"- Evidence: {item['evidence']}\n"
                f"- Remaining decision: {item['remaining_decision']}\n"
            )


def write_backlog() -> dict[str, int]:
    records = json.loads((ROLLOUT / "AUTHORITATIVE_FEATURE_RECORDS.json").read_text())
    disposition = {
        row["feature_id"]: row
        for row in csv.DictReader((ROLLOUT / "FEATURE_DISPOSITION_REGISTER.csv").open())
    }
    canonical = [row for row in records if row["record_kind"] == "canonical feature"]
    blocking = {item["feature_id"] for item in SOLUTIONS}
    rows = []
    type_rows = []
    for record in canonical:
        feature_id = record["record_id"]
        disp = disposition[feature_id]
        prefix = MODULE_PREFIX[record["module_id"]]
        action = action_for(record["feature_name"])
        resource = resource_for(record["feature_name"])
        proposed_permission = ""
        proposed_api = ""
        if "permission not named" in disp["permission_disposition"]:
            if feature_id in blocking:
                solution = next(item for item in SOLUTIONS if item["feature_id"] == feature_id)
                proposed_permission = solution["permission_code"]
                proposed_api = solution["api_operation"]
            else:
                proposed_permission = f"{prefix}.{resource}.{action}"
                proposed_api = f"{prefix}.{resource}.{action}.{feature_id[-5:]}"
        elif "functional API operation not named" in disp["api_disposition"]:
            proposed_api = f"{prefix}.{resource}.{action}.{feature_id[-5:]}"
        proposed_fields = FIELD_LISTS.get(feature_id, "")
        proposed_lifecycle = LIFECYCLES.get(feature_id, "")
        scope = record.get("data_scope") or "business"
        if scope in {"tenant", "not named in reviewed sources", ""}:
            proposed_scope = "business"
        else:
            proposed_scope = scope
        if feature_id in blocking:
            proposed_scope = next(item["data_scope"] for item in SOLUTIONS if item["feature_id"] == feature_id)
        unnamed_types = []
        for field in record.get("fields") or []:
            if field.get("data_type") == "type not named in the reviewed source":
                proposed = proposed_type(field.get("field_id", ""), field.get("display_label", ""))
                unnamed_types.append(field.get("field_id", ""))
                type_rows.append({
                    "feature_id": feature_id,
                    "module_id": record["module_id"],
                    "field_id": field.get("field_id", ""),
                    "display_label": field.get("display_label", ""),
                    "recorded_type": field.get("data_type", ""),
                    "proposed_logical_type": proposed,
                    "approval_status": "proposed; not approved",
                })
        if not any([
            proposed_permission,
            proposed_api,
            proposed_fields,
            proposed_lifecycle,
            unnamed_types,
        ]):
            continue
        rows.append({
            "feature_id": feature_id,
            "feature_name": record["feature_name"],
            "module_id": record["module_id"],
            "priority": "platform or core" if record["module_id"] in CORE_MODULES or feature_id in blocking else "remaining canonical",
            "architecture_blocking": disp["architecture_blocking"],
            "recorded_permission": record.get("permission_code", ""),
            "proposed_permission": proposed_permission,
            "proposed_scope": proposed_scope if proposed_permission else "",
            "proposed_api_operation": proposed_api,
            "proposed_field_list": proposed_fields,
            "proposed_lifecycle": proposed_lifecycle,
            "unnamed_type_count": str(len(unnamed_types)),
            "approval_status": "proposed; not approved",
        })

    seen: dict[str, str] = {}
    blocking_codes = {item["permission_code"] for item in SOLUTIONS}
    for row in rows:
        code = row["proposed_permission"]
        if not code or code in blocking_codes:
            continue
        if code in seen:
            row["proposed_permission"] = f"{code}.{row['feature_id'][-5:]}"
        else:
            seen[code] = row["feature_id"]

    backlog_path = OUT / "PROPOSED_SPECIFICATION_BACKLOG.csv"
    with backlog_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    type_path = OUT / "PROPOSED_FIELD_TYPE_REGISTER.csv"
    with type_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(type_rows[0].keys()))
        writer.writeheader()
        writer.writerows(type_rows)

    by_module: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        by_module.setdefault(row["module_id"], []).append(row)
    index_lines = [
        "# Proposed feature specification enhancements",
        "",
        "Date: 2026-12-24",
        "Status: Proposed. Not approved. The Stage 14A authoritative records are unchanged.",
        "",
        "Blocking feature solutions are in `blocking/`. Module backlog proposals are in `backlog/`.",
        "",
    ]
    for module_id, module_rows in sorted(by_module.items()):
        lines = [
            f"# {module_id} proposed specification enhancements",
            "",
            "Status: Proposed. Not approved.",
            "",
            "| Feature | Permission | API operation | Field list | Lifecycle | Unnamed types |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
        for row in module_rows:
            lines.append(
                f"| {row['feature_id']} {row['feature_name']} | {row['proposed_permission'] or 'recorded or not required'} | "
                f"{row['proposed_api_operation'] or 'recorded or not required'} | "
                f"{'proposed' if row['proposed_field_list'] else 'recorded'} | "
                f"{row['proposed_lifecycle'] or 'recorded'} | {row['unnamed_type_count']} |"
            )
        lines.append("")
        lines.append("Each proposed permission uses the module prefix and the feature action. Original permission codes on other features stay unchanged. A generated code is a recommendation for review, not an approved authorization rule.")
        lines.append("")
        (ENH / "backlog" / f"{module_id}.md").write_text("\n".join(lines))
        index_lines.append(f"- [{module_id}](backlog/{module_id}.md)")
    index_lines.append("")
    index_lines.append("Blocking solutions:")
    index_lines.append("")
    for item in SOLUTIONS:
        index_lines.append(f"- [{item['feature_id']}](blocking/{item['feature_id']}.md)")
    index_lines.append("")
    (ENH / "README.md").write_text("\n".join(index_lines))
    return {
        "backlog_rows": len(rows),
        "type_rows": len(type_rows),
        "permission_proposals": sum(1 for row in rows if row["proposed_permission"]),
        "api_proposals": sum(1 for row in rows if row["proposed_api_operation"]),
        "field_list_proposals": sum(1 for row in rows if row["proposed_field_list"]),
        "lifecycle_proposals": sum(1 for row in rows if row["proposed_lifecycle"]),
    }


def main() -> None:
    write_blocking()
    counts = write_backlog()
    print(json.dumps(counts, indent=2))


if __name__ == "__main__":
    main()
