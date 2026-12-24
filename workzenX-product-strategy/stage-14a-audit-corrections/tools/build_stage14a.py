#!/usr/bin/env python3
"""Build Stage 14A registers from contracts, the canonical catalog, and Stage 14 history.

Stage 14 files are read only. This script does not rewrite them.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from backlog_behaviors import BACKLOG_BEHAVIOR_EXTRA

ROOT = Path(__file__).resolve().parents[3]
STAGE14 = ROOT / "workzenX-product-strategy" / "stage-14-production-specifications"
OUT = ROOT / "workzenX-product-strategy" / "stage-14a-audit-corrections"
CONTRACTS = OUT / "PRIORITY_OPERATIONAL_CONTRACTS"
CANONICAL = ROOT / "prototype" / "lib" / "sim" / "canonical.json"
ORIGINAL = ROOT / "workzenX-product-strategy" / "advanced-research" / "02_ORIGINAL_REQUIREMENT_REGISTER.csv"

PRIORITY_GROUPS = {
    "MOD-048": "Shared foundation",
    "MOD-049": "Shared foundation",
    "MOD-050": "Shared foundation",
    "MOD-051": "Shared foundation",
    "MOD-052": "Shared foundation",
    "MOD-053": "Shared foundation",
    "MOD-057": "Shared foundation",
    "MOD-025": "Shared foundation",
    "MOD-029": "Workforce and attendance",
    "MOD-031": "Workforce and attendance",
    "MOD-032": "Workforce and attendance",
    "MOD-033": "Workforce and attendance",
    "MOD-001": "Hotel reservation through room release",
    "MOD-002": "Hotel reservation through room release",
    "MOD-003": "Hotel reservation through room release",
    "MOD-004": "Hotel reservation through room release",
    "MOD-005": "Hotel reservation through room release",
    "MOD-006": "Hotel reservation through room release",
    "MOD-017": "Restaurant order through daily close",
    "MOD-018": "Restaurant order through daily close",
    "MOD-019": "Restaurant order through daily close",
    "MOD-023": "Project and task execution",
    "MOD-024": "Project and task execution",
    "MOD-041": "Procurement and inventory",
    "MOD-042": "Procurement and inventory",
    "MOD-027": "Facility and maintenance",
    "MOD-026": "Facility and maintenance",
}

MODULE_CONSTRAINT = {
    "MOD-001": "A property action cannot invent a missing reservation, room, or housekeeping record.",
    "MOD-002": "Room occupancy, housekeeping condition, and sellable availability remain separate.",
    "MOD-003": "A reservation change rechecks sellable availability and does not check the guest in.",
    "MOD-004": "Front-desk stay commands do not release a room. Night audit remains future coverage.",
    "MOD-005": "A folio requires a stay. Tax calculation is not invented.",
    "MOD-006": "Cleaning and inspection do not set Ready while HRS-DEC-003 is open.",
    "MOD-007": "Channel management is optional and is not required for a direct reservation.",
    "MOD-008": "Direct booking cannot confirm a stay without sellable availability.",
    "MOD-009": "Central reservations cannot read another business's inventory.",
    "MOD-010": "A rate recommendation is not an approved price change.",
    "MOD-011": "Hotel content does not change room inventory.",
    "MOD-012": "Rate parity review does not rewrite a reservation.",
    "MOD-013": "A customer record stays inside the owning business.",
    "MOD-014": "A loyalty posting does not settle a folio by itself.",
    "MOD-015": "A guest message does not change stay state.",
    "MOD-016": "Feedback review does not close a stay.",
    "MOD-017": "Restaurant service does not settle a hotel folio.",
    "MOD-018": "A check command does not reduce stock while HRS-DEC-006 is open.",
    "MOD-019": "A dining reservation does not open a paid check.",
    "MOD-020": "Spa booking is outside the hotel room-release journey.",
    "MOD-021": "Recreation booking does not change room availability.",
    "MOD-022": "An event booking does not create a guest stay by itself.",
    "MOD-023": "Task management does not require hotel, attendance, or configurable workflow.",
    "MOD-024": "Project catalog coverage remains future. Closing a project does not complete its tasks.",
    "MOD-025": "A draft workflow cannot be executed. A published version is immutable.",
    "MOD-026": "A hotel service request is not a MOD-027 facility work order.",
    "MOD-027": "Facility work uses MOD-027. SLA calculation remains PX-LIM-006.",
    "MOD-028": "Asset implementation remains research backlog. A work order may reference an asset only when the asset exists.",
    "MOD-029": "An employee record is not a user account. Multi-business assignment remains MBD-004.",
    "MOD-030": "Recruitment does not create an active employee by itself.",
    "MOD-031": "Attendance can operate without payroll. Statutory time rules are not invented.",
    "MOD-032": "Leave can operate without payroll. Statutory accrual is not invented.",
    "MOD-033": "A draft schedule is not a published assignment.",
    "MOD-034": "Payroll calculation remains jurisdiction-dependent and is not specified as a formula.",
    "MOD-035": "Learning completion does not change attendance.",
    "MOD-036": "Accounting period close does not invent jurisdiction posting rules.",
    "MOD-037": "An expense claim does not post to accounting until accounting rules are specified.",
    "MOD-038": "A budget figure does not change an operational transaction.",
    "MOD-039": "Payment management does not store card data. GAP-0003 remains open.",
    "MOD-040": "A business-intelligence read does not change source records.",
    "MOD-041": "Approving a procurement document does not receive stock.",
    "MOD-042": "On-hand quantity changes only through an accepted stock movement.",
    "MOD-043": "Club membership does not grant a staff role.",
    "MOD-044": "Parking activity does not change a hotel stay state.",
    "MOD-045": "Guest access credentials do not replace front-desk check-in.",
    "MOD-046": "An energy reading does not change room availability.",
    "MOD-047": "Casino integration does not redefine the hotel stay lifecycle.",
    "MOD-048": "Account activation is separate from entitlement, membership, and permission.",
    "MOD-049": "Approval permission does not grant execution permission.",
    "MOD-050": "Tenant, business, legal entity, and workspace remain separate while MBD decisions are open.",
    "MOD-051": "The runtime executes a published version and does not own the business record.",
    "MOD-052": "Notification failure does not reverse a committed transaction.",
    "MOD-053": "Audit review does not edit the operational record.",
    "MOD-054": "An integration delivery does not change the source business record on failure.",
    "MOD-055": "Import rejects invalid rows and does not create partial records.",
    "MOD-056": "A report reads committed records and cannot widen scope.",
    "MOD-057": "Entitlement, activation, and configuration remain separate controls.",
    "MOD-058": "Payment integration does not approve card-data handling.",
    "MOD-059": "Localization does not approve the historical mobile stack.",
}

# Feature-specific backlog behavior for journey modules that were not given a full developer contract.
BACKLOG_BEHAVIOR = {
    "FEAT-00035": "Recurring work would create later task instances from a recurrence rule. Catalog coverage is future. A recurrence cannot assign an inactive person. No recurrence engine is specified in Stage 14A.",
    "FEAT-00060": "A task template would copy a stored task shape into a new work item. Catalog coverage is future. Applying a template must not copy another business's assignees. No template contract is closed in Stage 14A.",
    "FEAT-00082": "An HR announcement is a notice to a workforce audience. It does not change employee status, attendance, or leave. Developer contract remains backlog.",
    "FEAT-00104": "An HR approval process would route an HR request to an approver. It must not reuse task approval as if the records were the same. The HR request states and approver role are not specified in Stage 14A.",
    "FEAT-00183": "HR workflow automation would start an HR process from a trigger. It cannot run while the employee lifecycle contract is the only closed HR behavior. Trigger, states, and refusal remain unspecified.",
    "FEAT-00027": "Labor forecast is future coverage. A forecast is a planning read and must not publish shifts. No forecast formula is specified.",
    "FEAT-00028": "A draft or recommended schedule is not a published schedule. Recommendation rules are not specified. Publishing remains FEAT-00025.",
    "FEAT-00189": "A recommended weekly schedule is future planning support. It cannot overwrite a published shift. The recommendation method is unspecified.",
    "FEAT-00192": "Property stay coordination reads activated lodging modules and cannot invent a missing module's state. MOD-001 remains future coverage.",
    "FEAT-00253": "Multiple properties in one tenant must remain inside tenant and business access. Property count rules are not a completed MOD-001 contract.",
    "FEAT-00255": "The property business date advances only through a close path. Night audit and date close remain HRS-DEC-004 and future coverage.",
    "FEAT-00256": "Accommodation types are property configuration. They are not physical rooms and do not create availability by themselves.",
    "FEAT-00257": "A property dashboard is a scoped read. It cannot mark a room Ready.",
    "FEAT-00258": "Coordinating activated lodging modules refuses an action that needs an inactive lodging module.",
    "FEAT-00259": "Multi-property access follows business membership. Cross-business property access remains refused while MBD-004 is open.",
    "FEAT-00260": "Property operational reports read activated lodging modules and do not change stay state.",
    "FEAT-00261": "Stay-status synchronization must not let one module overwrite another module's owning record.",
    "FEAT-00262": "A property configuration exception records a failed configuration check and leaves the previous property settings in place.",
    "FEAT-00066": "Availability restrictions and sell limits change what can be sold. They do not change physical room count. Detailed restriction rules are backlog.",
    "FEAT-00164": "A room hold temporarily withholds a room from assignment. Hold expiry and release rules are not closed in Stage 14A.",
    "FEAT-00165": "Swapping assigned rooms exchanges two assignments only when both rooms are eligible. The swap rules are backlog.",
    "FEAT-00166": "Moving an in-house guest changes the assigned room and must not check the guest out. The move contract is backlog.",
    "FEAT-00167": "Batch room assignment applies the single-assignment refusal to each arrival and reports each failure. The batch contract is backlog.",
    "FEAT-00177": "Property availability review is a read of sellable and physical counts. It does not assign a room.",
    "FEAT-00190": "Sell limits cap what can be sold for a date and room type. The limit rules are backlog and do not change physical inventory.",
    "FEAT-00191": "A temporary room condition records a short-lived condition without changing occupancy. Release of that condition is backlog.",
    "FEAT-00265": "Room amenities describe a room. They do not change availability.",
    "FEAT-00266": "Occupancy capacity limits guests on a room type. A reservation above capacity must be refused once the capacity contract is closed.",
    "FEAT-00267": "Occupancy reconciliation compares assigned stays with room occupancy and reports differences. It does not silently rewrite stays.",
    "FEAT-00272": "Changing an assigned room before or during stay must keep one current assignment. The detailed change-room contract is backlog.",
    "FEAT-00273": "Room availability reporting is a scoped read and does not change sell limits.",
    "FEAT-00004": "A group block holds inventory for a group. Pickup, release, and unused-block rules are not specified in Stage 14A.",
    "FEAT-00037": "A member rate or multi-leg stay needs rate and itinerary rules that are not closed here. It cannot bypass availability.",
    "FEAT-00091": "A split stay uses more than one room assignment across the stay. Split rules are backlog.",
    "FEAT-00092": "A rate plan stores sellable rates. Rate creation does not reserve a room. The rate contract is backlog.",
    "FEAT-00176": "A multi-leg stay records consecutive stay segments. Segment rules are backlog.",
    "FEAT-00275": "A corporate reservation records a company account on the stay. Corporate billing handoff is not closed here.",
    "FEAT-00279": "A waiting list records demand when availability is absent. Promotion from the waiting list is backlog.",
    "FEAT-00283": "Group overbooking and sell-limit policy can oversell only under an approved policy. No overbooking policy is approved here.",
    "FEAT-00284": "A package attached to a rate plan adds package items to the rate. Package posting is backlog.",
    "FEAT-00285": "Reservation reports are scoped reads and do not change reservation state.",
    "FEAT-00011": "Business-date close is future coverage and remains HRS-DEC-004. It is not part of room release.",
    "FEAT-00045": "Cashier shift close is future coverage and HRS-DEC-004.",
    "FEAT-00087": "Checkout from a departure list must use the same checkout rules as FEAT-00043. The list contract is backlog.",
    "FEAT-00094": "An accompanying guest is added to an existing stay and does not create a second reservation.",
    "FEAT-00110": "Mobile or self check-in must apply the same readiness refusal as front-desk check-in. The self-service contract is backlog.",
    "FEAT-00160": "Advance check-in flag marks an arrival for earlier processing and does not check the guest in.",
    "FEAT-00161": "Multiple arrival check-in must apply check-in refusal per arrival. The batch contract is backlog.",
    "FEAT-00163": "Reinstating a checked-out reservation is refused after room release conditions change, and the reinstatement contract is backlog.",
    "FEAT-00288": "Early check-in is still a check-in and remains subject to HRS-DEC-001.",
    "FEAT-00290": "Operating an in-house stay covers stay services after check-in and before checkout. The in-house contract is backlog.",
    "FEAT-00291": "Late checkout changes departure handling and does not release the room.",
    "FEAT-00292": "Express checkout still requires the checkout preconditions. It does not skip an unsettled required folio.",
    "FEAT-00294": "Changing a room during the stay moves occupancy and leaves the vacated room unclean.",
    "FEAT-00295": "Opening a cashier shift is future night-audit coverage.",
    "FEAT-00296": "Front-desk shift handover is future coverage.",
    "FEAT-00297": "Reservation and occupancy reconciliation is future night-audit coverage.",
    "FEAT-00298": "Night audit checks are future coverage and HRS-DEC-004.",
    "FEAT-00299": "Business-date advance is future coverage and HRS-DEC-004.",
    "FEAT-00300": "A night-audit exception records a blocking close item. Future coverage.",
    "FEAT-00301": "Front-desk operational reports are scoped reads. Future coverage where the catalog marks them future.",
    "FEAT-00038": "Posting a reservation charge requires an open folio. Charge posting rules beyond folio open and settlement are backlog.",
    "FEAT-00039": "Adjusting a reservation charge keeps the original posting visible. Adjustment authority is backlog.",
    "FEAT-00040": "Transferring reservation charges moves a posting between folio windows. Transfer rules are backlog.",
    "FEAT-00041": "Posting a folio payment records tender against the folio. Card data remains GAP-0003.",
    "FEAT-00042": "Generating a folio or invoice reads posted lines. Fiscal document rules are jurisdiction-dependent.",
    "FEAT-00064": "Keeping a folio open after departure is a property settlement policy and is not closed here.",
    "FEAT-00074": "Exporting folio or fiscal documents is jurisdiction-dependent.",
    "FEAT-00089": "Splitting a bill changes folio line ownership and does not delete the original charge history.",
    "FEAT-00090": "Refunding a folio payment is distinct from void and remains subject to payment rules.",
    "FEAT-00179": "Fiscal supporting documents are jurisdiction-dependent.",
    "FEAT-00302": "Multiple folio windows separate charge groups on one stay. Window rules are backlog.",
    "FEAT-00303": "Charge types configure what can be posted. Configuration does not post a charge.",
    "FEAT-00304": "Posting a room charge requires an in-house stay and an open folio. The posting contract is backlog.",
    "FEAT-00305": "An ancillary charge posts a non-room item to a folio. The posting contract is backlog.",
    "FEAT-00306": "A folio discount reduces a charge under an authorized discount rule. The rule is backlog.",
    "FEAT-00307": "Posting a deposit to a folio references a recorded guarantee. The posting contract is backlog.",
    "FEAT-00308": "Routing charges to corporate billing cannot cross businesses while HRS-DEC-008 is open.",
    "FEAT-00309": "A refund request and approval are separate from posting the refund.",
    "FEAT-00311": "Tax and service-charge display is jurisdiction-dependent.",
    "FEAT-00312": "Folio reconciliation compares postings and payments and does not silently settle the folio.",
    "FEAT-00313": "Folio history remains visible after settlement. Retention set remains PX-DEC-007.",
    "FEAT-00017": "The housekeeping timeline shows assignment progress. It does not release a room.",
    "FEAT-00020": "Housekeeping synchronization reads property room state and does not become the room owner.",
    "FEAT-00046": "Cleaning duration may be recorded. A predicted duration is not a release condition.",
    "FEAT-00047": "Housekeeping work above one property remains refused while cross-business access is open.",
    "FEAT-00078": "A housekeeping exception records a blocked cleaning path and does not mark the room Ready.",
    "FEAT-00095": "Housekeeping status codes and cleaning schedules configure work generation. They do not release rooms.",
    "FEAT-00180": "The housekeeping board is a scoped operational view of assignments and room conditions.",
    "FEAT-00181": "Attendant progress tracks assignment progress and does not complete inspection.",
    "FEAT-00314": "Housekeeping personnel assignment records who may receive cleaning work.",
    "FEAT-00316": "Cleaning priority orders assignments. It does not change room release.",
    "FEAT-00318": "Housekeeping productivity is a report. A metric without a formula stays unavailable.",
    "FEAT-00321": "Linen and laundry remain unresolved scope. Linen quantities on the cleaning checklist are still required.",
    "FEAT-00322": "Lost-and-found recording is specified as a housekeeping record. Ownership versus hotel requests remains AR-DEC-002.",
    "FEAT-00149": "Restaurant management beyond the register covers service operations. It does not replace POS settlement.",
    "FEAT-00407": "A recipe reference is future coverage and does not deplete stock by itself.",
    "FEAT-00408": "Intended food cost is future coverage and is not a posted inventory value.",
    "FEAT-00409": "Outlet waste must be recorded once. Waste owner remains HRS-DEC-007.",
    "FEAT-00410": "Room service is future coverage and is not the standalone restaurant order path.",
    "FEAT-00411": "Minibar posting is future coverage and is not part of outlet check settlement.",
    "FEAT-00415": "Modifying a dining reservation changes visit time or party size and does not seat the party.",
    "FEAT-00416": "Cancelling a dining reservation releases the booking and does not void a check.",
    "FEAT-00032": "List, board, and timeline views are future project coverage and do not change task state.",
    "FEAT-00057": "Project task dependencies are future coverage. Task dependencies inside MOD-023 are specified separately.",
    "FEAT-00084": "Project documents and dashboards are future coverage.",
    "FEAT-00101": "Project status configuration is future coverage and is not the MOD-025 workflow publisher.",
    "FEAT-00150": "Software delivery statuses are future coverage.",
    "FEAT-00175": "A project dashboard is a future scoped read.",
    "FEAT-00021": "Preventive maintenance planning is future coverage.",
    "FEAT-00050": "Preventive-maintenance cycle control is future coverage.",
    "FEAT-00335": "Generating due preventive work is future coverage.",
    "FEAT-00336": "Deferring preventive maintenance is future coverage and must keep the due work visible.",
    "FEAT-00048": "Hotel service job tracking belongs to MOD-026 and does not create a facility work order.",
    "FEAT-00069": "A guest request, complaint, or incident is a hotel service record.",
    "FEAT-00071": "Hotel shift handover records unfinished hotel service work.",
    "FEAT-00072": "Parcels, valet, baggage, and lost items in hotel requests remain distinct from housekeeping lost-and-found while AR-DEC-002 is open.",
    "FEAT-00136": "A staff safety alert notifies responsible staff and does not close a hotel request.",
    "FEAT-00182": "A hotel request ticket is created, assigned, and completed inside MOD-026.",
    "FEAT-00188": "Hotel service orders group hotel service work and do not replace facility work orders.",
    "FEAT-00323": "Classifying a hotel service request sets its service class before assignment.",
    "FEAT-00324": "Assigning a hotel service request gives the request an owner in the hotel service module.",
    "FEAT-00325": "Hotel request priority and deadline drive hotel escalation, not facility SLA calculation.",
    "FEAT-00326": "An overdue hotel service request escalates without being completed.",
    "FEAT-00327": "Transferring a hotel request between departments keeps the request in MOD-026.",
    "FEAT-00328": "Completing a hotel service request records the result and does not verify a facility work order.",
    "FEAT-00329": "Guest feedback on a hotel request is recorded after completion.",
    "FEAT-00330": "Referring a hotel service request to maintenance creates a maintenance handoff and keeps the hotel request visible.",
    "FEAT-00331": "Hotel service request reports are scoped reads.",
}
BACKLOG_BEHAVIOR.update(BACKLOG_BEHAVIOR_EXTRA)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, str]], fieldnames: list[str]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def parse_contracts() -> dict[str, dict[str, str]]:
    contracts: dict[str, dict[str, str]] = {}
    for path in sorted(CONTRACTS.glob("*.md")):
        text = path.read_text()
        parts = re.split(r"^## ", text, flags=re.M)
        for part in parts[1:]:
            header, _, body = part.partition("\n")
            match = re.match(r"(FEAT-\d+|S14A-CAP-\d+)\s+(.*)", header.strip())
            if not match or "Classification:" not in body:
                continue
            ident, title = match.group(1), match.group(2).strip()
            classification = ""
            operation = ""
            for line in body.splitlines():
                if line.startswith("- Classification:"):
                    classification = line.split(":", 1)[1].strip()
                elif line.startswith("- Operation class:"):
                    operation = line.split(":", 1)[1].strip()
            objective = ""
            state = ""
            rules = ""
            failure = ""
            unresolved = ""
            for line in body.splitlines():
                if line.startswith("1. Business objective:"):
                    objective = line.split(":", 1)[1].strip()
                elif line.startswith("7. Business rules:"):
                    rules = line.split(":", 1)[1].strip()
                elif line.startswith("10. State change:"):
                    state = line.split(":", 1)[1].strip()
                elif line.startswith("15. Failure:"):
                    failure = line.split(":", 1)[1].strip()
                elif line.startswith("19. Unresolved:"):
                    unresolved = line.split(":", 1)[1].strip()
            contracts[ident] = {
                "title": title,
                "classification": classification,
                "operation_class": operation,
                "objective": objective,
                "rules": rules,
                "state": state,
                "failure": failure,
                "unresolved": unresolved,
                "file": f"PRIORITY_OPERATIONAL_CONTRACTS/{path.name}",
                "section": f"{ident} {title}",
                "body": body,
            }
    return contracts


def stripped_rule(feature_id: str, feature_name: str, rule: str) -> str:
    pattern = r"^" + re.escape(feature_id) + r"\s+" + re.escape(feature_name) + r"\.\s*"
    return re.sub(pattern, "", rule).strip()


def stage14_shared_bodies(features: list[dict[str, str]]) -> dict[str, str]:
    rows = read_csv(STAGE14 / "03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS" / "FEATURE_BEHAVIOR_REGISTER.csv")
    by_id = {row["feature_id"]: row for row in rows}
    bodies = {}
    counts: Counter[str] = Counter()
    stripped = {}
    for feature in features:
        row = by_id[feature["id"]]
        body = stripped_rule(feature["id"], feature["name"], row["operating_rule"])
        stripped[feature["id"]] = body
        counts[body] += 1
    for feature in features:
        bodies[feature["id"]] = "yes" if counts[stripped[feature["id"]]] > 1 else "no"
    return bodies


def operation_guess(name: str, coverage: str) -> str:
    lower = name.lower()
    if coverage == "future":
        return "Backlog. Catalog coverage is future."
    if any(word in lower for word in ("report", "dashboard", "review", "view", "search")):
        return "Read-only query or reporting operation. No fabricated state change."
    if any(word in lower for word in ("configure", "define", "maintain", "classify", "set ")):
        return "Configuration change."
    if any(word in lower for word in ("import", "export", "recalculate", "generate", "forecast", "escalate")):
        return "Background job or import/export operation."
    return "Operational command. Developer contract not written in Stage 14A."


def backlog_behavior(feature: dict, module_name: str) -> str:
    if feature["id"] in BACKLOG_BEHAVIOR:
        return BACKLOG_BEHAVIOR[feature["id"]]
    constraint = MODULE_CONSTRAINT[feature["moduleId"]]
    return (
        f"{feature['name']} remains a distinct {module_name} operation. {constraint} "
        f"Stage 14A records the feature and does not inherit a module-level success rule. "
        f"Missing developer contract: actor, inputs, refusal, persisted record, and acceptance for this operation. "
        f"Catalog coverage: {feature['coverage']}."
    )


def build_feature_register(catalog: dict, contracts: dict[str, dict[str, str]]) -> list[dict[str, str]]:
    modules = {item["id"]: item for item in catalog["modules"]}
    stage14 = {
        row["feature_id"]: row
        for row in read_csv(STAGE14 / "03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS" / "FEATURE_BEHAVIOR_REGISTER.csv")
    }
    shared = stage14_shared_bodies(catalog["features"])
    rows = []
    for feature in catalog["features"]:
        module = modules[feature["moduleId"]]
        contract = contracts.get(feature["id"])
        if contract:
            behavior = (
                f"{contract['objective']} Rule: {contract['rules']} "
                f"State: {contract['state']} Failure: {contract['failure']}"
            )
            classification = contract["classification"]
            operation = contract["operation_class"]
            contract_file = contract["file"]
            section = contract["section"]
            note = "Developer-level contract written. Shared access rules are cited, not used as the feature behavior."
        else:
            behavior = backlog_behavior(feature, module["name"])
            classification = "Backlog. Feature behavior recorded. Developer contract not written."
            if feature["coverage"] == "future":
                classification = "Deferred. Future catalog coverage. Distinct behavior recorded."
            operation = operation_guess(feature["name"], feature["coverage"])
            contract_file = ""
            section = ""
            note = "Not classified as specified for review. Module inheritance is not completion."
        rows.append(
            {
                "feature_id": feature["id"],
                "module_id": feature["moduleId"],
                "submodule_id": feature["submoduleId"],
                "feature_name": feature["name"],
                "catalog_coverage": feature["coverage"],
                "priority_group": PRIORITY_GROUPS.get(feature["moduleId"], "Broader catalog backlog"),
                "stage14_status": stage14[feature["id"]]["specification_status"],
                "stage14_shared_operating_rule": shared[feature["id"]],
                "stage14a_classification": classification,
                "operation_class": operation,
                "feature_specific_behavior": behavior,
                "contract_file": contract_file,
                "contract_section": section,
                "correction_note": note,
            }
        )
    return rows


def requirement_class(original: dict[str, str]) -> str:
    kind = original["requirement_type"]
    if kind == "document note":
        return "Document observation"
    if kind in {"audience", "structure"}:
        return "Document structure"
    if kind == "reading model":
        return "Reading model"
    if kind in {"technical convention", "metadata contract", "field convention"}:
        return "Engineering convention"
    if kind == "api":
        return "Proposed technical contract"
    return "Operational requirement"


CITATION_CORRECTIONS = {
    "ORG-0001": (
        "Document structure",
        "The stakeholder guide audience is backend, React web, Flutter mobile, QA, UI/UX, and solution architects.",
        "workzenX-product-strategy/advanced-research/02_ORIGINAL_REQUIREMENT_REGISTER.csv",
        "ORG-0001",
        "Not an operational module rule. Stage 14 mapped this row to module activation and MOD-057.",
    ),
    "ORG-0002": (
        "Document structure",
        "Developers read Actor, Workspace, Activity, Screen, Fields, Validation, List, Dashboard, Workflow, Journey, and API.",
        "workzenX-product-strategy/stage-14a-audit-corrections/PRIORITY_OPERATIONAL_CONTRACTS/00_SHARED_RULES.md",
        "S14A-SHR-ACCESS",
        "Reading structure only. Stage 14 mapped this row to module activation.",
    ),
    "ORG-0006": (
        "Reading model",
        "Specification reading starts from the actor and the activities required for the job.",
        "workzenX-product-strategy/stage-14-production-specifications/04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md",
        "Actor specifications",
        "Reading model. Not closed as an operational permission rule.",
    ),
    "ORG-0156": (
        "Operational requirement",
        "Correction rejection requires a comment.",
        "workzenX-product-strategy/stage-14a-audit-corrections/PRIORITY_OPERATIONAL_CONTRACTS/03_WORKFORCE_AND_ATTENDANCE.md",
        "FEAT-00201 Correct attendance with approval",
        "Stage 14 cited the facility request screen. The field belongs to attendance correction review.",
    ),
    "ORG-0197": (
        "Operational requirement",
        "Facility request title maximum is 220.",
        "workzenX-product-strategy/stage-14a-audit-corrections/PRIORITY_OPERATIONAL_CONTRACTS/08_FACILITY_AND_MAINTENANCE.md",
        "S14A-CAP-006 Create a facility service request",
        "Stage 14 cited Create or execute task. The field belongs to the facility request.",
    ),
    "ORG-0202": (
        "Operational requirement",
        "Facility request priority is the requested urgency. Triage may recalculate it. SLA calculation remains undefined.",
        "workzenX-product-strategy/stage-14a-audit-corrections/PRIORITY_OPERATIONAL_CONTRACTS/08_FACILITY_AND_MAINTENANCE.md",
        "S14A-CAP-007 Triage a facility service request",
        "Stage 14 cited Create or execute task. The field belongs to the facility request.",
    ),
    "ORG-0340": (
        "Operational requirement",
        "Work-order assignment requires an active and available technician.",
        "workzenX-product-strategy/stage-14a-audit-corrections/PRIORITY_OPERATIONAL_CONTRACTS/08_FACILITY_AND_MAINTENANCE.md",
        "FEAT-00332 Assign a work order to a technician",
        "Stage 14 cited Create user and access. The field belongs to work-order assignment.",
    ),
    "ORG-0341": (
        "Operational requirement",
        "Work-order assignment may name an employee or a team.",
        "workzenX-product-strategy/stage-14a-audit-corrections/PRIORITY_OPERATIONAL_CONTRACTS/08_FACILITY_AND_MAINTENANCE.md",
        "FEAT-00332 Assign a work order to a technician",
        "Stage 14 cited Create or update employee. The field belongs to work-order assignment.",
    ),
}


def build_requirement_traceability() -> list[dict[str, str]]:
    original = {row["requirement_id"]: row for row in read_csv(ORIGINAL)}
    stage14 = read_csv(STAGE14 / "02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv")
    rows = []
    for row in stage14:
        source = original[row["requirement_id"]]
        klass = requirement_class(source)
        correction = CITATION_CORRECTIONS.get(row["requirement_id"])
        if correction:
            status, behavior, file_ref, section, note = correction
            mapped_module = source["canonical_module"]
        else:
            status = "Not re-closed in Stage 14A"
            behavior = (
                "The original obligation is preserved. Stage 14 cited a file and section. "
                "That citation is not treated as completion. Stage 14A does not copy Functionally specified for review forward."
            )
            file_ref = row["specification_file"]
            section = row["specification_section"]
            note = "Citation retained for history. Semantic re-closure was not claimed."
            mapped_module = source["canonical_module"] or row["canonical_module"]
            if row["specification_section"] == "Specified counts" and source["requirement_type"] == "dashboard":
                note = (
                    "Stage 14 cited the combined Specified counts section. "
                    "A combined count row does not by itself specify this named dashboard metric. Not re-closed."
                )
            if source["requirement_type"] in {"audience", "structure", "reading model", "technical convention", "document note"}:
                status = klass
                note = "Reclassified away from operational completion."
        if source["requirement_id"] in {"ORG-0106", "ORG-0405"}:
            status = "Document observation"
            klass = "Document observation"
            note = "Document observation. Not a functional requirement."
        if source["requirement_type"] == "technical convention":
            status = "Architecture-dependent"
            note = "Historical stack convention. AR-DEC-004 remains open. Not an operational module rule."
        rows.append(
            {
                "requirement_id": row["requirement_id"],
                "requirement_class": klass,
                "original_requirement": source["original_requirement"],
                "original_type": source["requirement_type"],
                "original_module": source["canonical_module"],
                "stage14_status": row["stage14_status"],
                "stage14_file": row["specification_file"],
                "stage14_section": row["specification_section"],
                "stage14a_status": status,
                "corrected_behavior": behavior,
                "corrected_file": file_ref,
                "corrected_section": section,
                "mapped_module": mapped_module,
                "correction_note": note,
            }
        )
    return rows


def build_transitions(contracts: dict[str, dict[str, str]]) -> list[dict[str, str]]:
    rows = []
    index = 1
    for ident, contract in contracts.items():
        operation = contract["operation_class"]
        state = contract["state"] or "No state change recorded."
        is_query = operation.lower().startswith("read-only") or "query" in operation.lower() and "state-changing" not in operation.lower()
        rows.append(
            {
                "transition_id": f"S14A-TR-{index:04d}",
                "contract_id": ident,
                "operation_class": operation,
                "current_state": "See contract state rule" if not is_query else "Not a state transition",
                "trigger": contract["title"],
                "actor_and_permission": "Named in the contract permission section",
                "validation": contract["failure"],
                "resulting_state": state,
                "side_effects": "Audit after commit when the contract changes state. Notification failure does not reverse the transaction.",
                "failure_response": contract["failure"],
                "recovery": "Prior state remains. Retry uses the contract recovery rule.",
                "contract_file": contract["file"],
                "note": "Read-only, configuration, reporting, job, and event classes are labeled in operation_class. Generic Stage 14 rows are not reused.",
            }
        )
        index += 1
    rows.append(
        {
            "transition_id": f"S14A-TR-{index:04d}",
            "contract_id": "STAGE14-GENERIC",
            "operation_class": "Historical finding",
            "current_state": "Current allowed state",
            "trigger": "Primary action for the module",
            "actor_and_permission": "Not an operating transition",
            "validation": "Not applicable",
            "resulting_state": "Next allowed state",
            "side_effects": "None",
            "failure_response": "Not applicable",
            "recovery": "Not applicable",
            "contract_file": "workzenX-product-strategy/stage-14-production-specifications/07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/",
            "note": "All 59 Stage 14 workflow files used this generic transition. Stage 14A does not treat those rows as operating transitions.",
        }
    )
    return rows


def build_deferrals(feature_rows: list[dict[str, str]], contracts: dict[str, dict[str, str]]) -> list[dict[str, str]]:
    rows = []
    for row in feature_rows:
        classification = row["stage14a_classification"]
        if classification == "Developer contract for review":
            continue
        missing = "Developer-level contract fields that remain unwritten for this feature."
        reason = "The feature is outside the closed contract set, or the written contract still names an open limitation."
        stakeholder = "No"
        architecture = "No"
        jurisdiction = "No"
        independent = "Yes. A parent-module decision does not by itself defer this feature."
        if "Decision-dependent" in classification:
            missing = "The named stakeholder decision in the feature contract or backlog behavior."
            reason = "The operating path is refused or left open because the decision is unresolved."
            stakeholder = "Yes"
            independent = "No. This feature's own behavior depends on the named decision."
        elif "Jurisdiction-dependent" in classification:
            missing = "An approved jurisdiction rule. No statutory formula is invented."
            reason = "Jurisdiction rule is absent."
            jurisdiction = "Yes"
            independent = "Independent non-statutory behavior is recorded. The statutory portion stays open."
        elif classification.startswith("Deferred"):
            missing = "Future catalog coverage. A minimum refusal is recorded. Implementation remains deferred."
            reason = "Canonical coverage is future or research backlog."
        elif row["feature_id"] in contracts:
            missing = contracts[row["feature_id"]]["unresolved"] or "The open limitation named in the feature contract."
            reason = (
                f"{contracts[row['feature_id']]['classification']}. "
                f"Open item: {missing}"
            )
            if "HRS-DEC" in contracts[row["feature_id"]]["body"] or "MBD-" in contracts[row["feature_id"]]["body"] or "WFM-DEC" in contracts[row["feature_id"]]["body"] or "AR-DEC" in contracts[row["feature_id"]]["body"] or "PX-" in contracts[row["feature_id"]]["body"]:
                stakeholder = "Yes"
        elif row["priority_group"] != "Broader catalog backlog":
            missing = "A developer contract for this journey-module feature. The journey path may already specify neighboring features."
            reason = "The feature is in a priority module and was not on the minimum journey path closed in Stage 14A."
        rows.append(
            {
                "record_type": "feature",
                "record_id": row["feature_id"],
                "name": row["feature_name"],
                "module_id": row["module_id"],
                "stage14a_classification": classification,
                "exact_missing_component": missing,
                "precise_reason": reason,
                "independent_behavior_specified": independent,
                "stakeholder_input_required": stakeholder,
                "architecture_approval_required": architecture,
                "jurisdiction_research_required": jurisdiction,
                "contract_file": row["contract_file"],
            }
        )
    for ident, contract in contracts.items():
        if not ident.startswith("S14A-CAP"):
            continue
        if contract["classification"] == "Developer contract for review":
            continue
        rows.append(
            {
                "record_type": "capability",
                "record_id": ident,
                "name": contract["title"],
                "module_id": "",
                "stage14a_classification": contract["classification"],
                "exact_missing_component": contract["unresolved"] or contract["state"],
                "precise_reason": f"{contract['classification']}. Open item: {contract['unresolved'] or contract['state']}",
                "independent_behavior_specified": "Yes. The capability contract records the current refusal or provisional rule.",
                "stakeholder_input_required": "Yes",
                "architecture_approval_required": "No",
                "jurisdiction_research_required": "No",
                "contract_file": contract["file"],
            }
        )
    return rows


def main() -> None:
    catalog = json.loads(CANONICAL.read_text())
    contracts = parse_contracts()
    feature_rows = build_feature_register(catalog, contracts)
    write_csv(
        OUT / "02_CORRECTED_FEATURE_CONTRACT_REGISTER.csv",
        feature_rows,
        list(feature_rows[0].keys()),
    )
    requirement_rows = build_requirement_traceability()
    write_csv(
        OUT / "03_CORRECTED_REQUIREMENT_TRACEABILITY.csv",
        requirement_rows,
        list(requirement_rows[0].keys()),
    )
    transition_rows = build_transitions(contracts)
    write_csv(
        OUT / "05_DETAILED_WORKFLOW_TRANSITION_REGISTER.csv",
        transition_rows,
        list(transition_rows[0].keys()),
    )
    deferral_rows = build_deferrals(feature_rows, contracts)
    write_csv(
        OUT / "06_REVISED_DEFERRAL_JUSTIFICATION_REGISTER.csv",
        deferral_rows,
        list(deferral_rows[0].keys()),
    )
    summary = {
        "features": len(feature_rows),
        "contracts": len([key for key in contracts if key.startswith("FEAT-")]),
        "capabilities": len([key for key in contracts if key.startswith("S14A-CAP")]),
        "feature_classifications": Counter(row["stage14a_classification"] for row in feature_rows),
        "requirements": len(requirement_rows),
        "requirement_status": Counter(row["stage14a_status"] for row in requirement_rows),
        "transitions": len(transition_rows),
        "deferrals": len(deferral_rows),
    }
    (OUT / "checkpoints" / "REGISTER_BUILD.json").write_text(json.dumps(summary, indent=2, default=dict) + "\n")
    print(json.dumps(summary, indent=2, default=dict))


if __name__ == "__main__":
    main()
