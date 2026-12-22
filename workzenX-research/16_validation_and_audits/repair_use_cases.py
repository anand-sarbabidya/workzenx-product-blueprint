#!/usr/bin/env python3
"""Repair thin, mechanical, and unlinked Phase 5 use cases."""

from __future__ import annotations

import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UC_ROOT = ROOT / "06_use_cases"


def traces() -> dict[str, set[str]]:
    linked: dict[str, set[str]] = defaultdict(set)
    with (ROOT / "data" / "requirements_traceability.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["use_case_id"] and row["workflow_id"]:
                linked[row["use_case_id"]].add(row["workflow_id"])
    return linked


HAND = {
    "UC-00092": """# UC-00092 Operate standalone restaurant service

Status: Draft Phase 5 use case. Not implementation approval.

- Primary actor: Outlet manager
- Supporting actors: Server and kitchen staff
- Business objective: Open restaurant service, seat a table, and send a kitchen ticket without Hotel PMS.
- Trigger: The outlet manager opens a service period for the authorized restaurant business.
- Preconditions: Restaurant management is active. Outlet, table, and menu item reference exist. Hotel PMS is not required.
- Normal flow: Open the service period. Confirm the table is available. Seat the party. Send ordered items as a kitchen ticket. Mark the ticket prepared when kitchen work is done.
- Alternative flows: Settlement stays in point of sale when that module is active. Recipe, food cost, waste, room service, and minibar start their own workflows.
- Exception flows: A closed service period, a missing item, or the wrong outlet is refused. A server cannot void a sent ticket.
- Decision points: Whether the service period is open and the table is available, decided before seating.
- Approvals: Approval is not applicable to ordinary seating and ticket send. Voiding a sent ticket requires manager authority.
- Postconditions: The table is seated and the ticket is prepared, or the action is refused.
- Related functional requirements: FR-000399 FR-000403 FR-000404
- Expected outcome: Restaurant service completes inside the authorized business.
- Acceptance scenarios: Harbor opens dinner service and seats table 4. A closed period refuses seating. A Quay-only user cannot change the Harbor ticket.
- Module: MOD-017
- Submodule: SUB-0025
- Features: FEAT-00149 FEAT-00403 FEAT-00404
- Workflow: WF-00126 WF-00149

## Unresolved assumptions

Commercial standalone viability is not proven. FSEED-082, FSEED-085, FSEED-087, FSEED-088, FSEED-090, and FSEED-091 remain unresolved.
""",
    "UC-00093": """# UC-00093 Operate standalone accounting invoices

Status: Draft Phase 5 use case. Not implementation approval.

- Primary actor: Billing clerk
- Supporting actors: Cash clerk
- Business objective: Maintain a billing account, issue an invoice, and allocate a receipt without Hotel PMS.
- Trigger: The billing clerk opens the billing account for an authorized business.
- Preconditions: Accounting is active. The billed party exists. Hotel PMS is not required.
- Normal flow: Maintain the billing account. Create a draft invoice with at least one line. Issue the invoice. Allocate a receipt that does not exceed the outstanding balance.
- Alternative flows: A credit note may later reduce the receivable after it is issued. Journal and period close are a separate process.
- Exception flows: A missing billed party, an over-allocation, or the wrong business is refused.
- Decision points: Whether the receipt exceeds the outstanding balance, decided after the receipt amount is known.
- Approvals: Approval is not applicable to ordinary invoice issue. A credit note may require credit-controller authority.
- Postconditions: The invoice is issued and the outstanding balance is reduced, or the action is refused.
- Related functional requirements: FR-000301 FR-000302 FR-000310
- Expected outcome: The business receivable reflects the issued invoice and allocated receipt.
- Acceptance scenarios: Harbor issues an invoice and allocates a valid receipt. An over-allocation is refused.
- Module: MOD-036
- Submodule: SUB-0055
- Features: FEAT-00076 FEAT-00112 FEAT-00350
- Workflow: WF-00135 WF-00150

## Unresolved assumptions

Jurisdiction tax formulas are not invented and remain unresolved.
""",
    "UC-00094": """# UC-00094 Run hotel and restaurant workflows in one tenant

Status: Draft Phase 5 use case. Not implementation approval.

- Primary actor: Tenant administrator
- Supporting actors: Hotel business administrator, restaurant business administrator, hotel user, and restaurant user
- Business objective: Operate a hotel business and a restaurant business in one tenant with separate configuration, activation, and authorization.
- Trigger: The tenant administrator opens the tenant that will operate both business types.
- Preconditions: The tenant is active. MBD-001 through MBD-010 remain proposed.
- Normal flow: Create the hotel business and the restaurant business. Configure each business separately. Record tenant entitlement. Activate only the modules chosen for each business. Require the user to select one business context. Check the user's role in that business before the action.
- Alternative flows: The hotel may activate maintenance while the restaurant activates restaurant service. Each business keeps its own workflow definitions and instances.
- Exception flows: Activation without entitlement is refused. A restaurant-only user cannot change a hotel record. An action with no selected business context is refused.
- Decision points: Tenant active, business belongs to the tenant, module entitled, module activated for the selected business, and role authorized in that business. These are separate decisions.
- Approvals: Approval is not applicable to creating the second business. Each business may later configure its own approval policy.
- Postconditions: Hotel and restaurant records remain separate inside the same tenant.
- Related functional requirements: FR-000034 FR-000031
- Expected outcome: Each business runs only its activated modules under the role held in the selected business.
- Acceptance scenarios: Harbor hotel runs maintenance. Harbor restaurant runs restaurant service. A restaurant-only user cannot update the hotel work order.
- Module: MOD-050
- Submodule: SUB-0074
- Features: FEAT-00152 FEAT-00119
- Workflow: WF-00152

## Unresolved assumptions

MBD-001 through MBD-010 remain proposed stakeholder decisions.
""",
    "UC-00095": """# UC-00095 Refuse unauthorized consolidated reporting

Status: Draft Phase 5 use case. Not implementation approval.

- Primary actor: Business report analyst
- Supporting actors: Parent-level manager and tenant administrator
- Business objective: Return permitted report results and refuse unauthorized consolidated reporting.
- Trigger: A user requests a Harbor report or a Harbor and Quay consolidated report.
- Preconditions: Harbor and Quay exist. The requester is signed in. MBD-008 remains proposed.
- Normal flow: Identify the requested business scope. Check the requester's grant. Return Harbor results to the Harbor analyst.
- Alternative flows: A parent-level manager with an explicit consolidated grant receives the permitted consolidated results. That grant model is a proposed reading of MBD-008.
- Exception flows: A consolidated request without the grant is refused and audited. A business user requesting another business is refused.
- Decision points: Whether the requested scope is permitted, decided after the requested businesses are known.
- Approvals: Approval is not applicable to running a report. The consolidated grant is an authorization decision, not an approval of report contents.
- Postconditions: The requester receives permitted results or a refusal. No unauthorized business rows are returned.
- Related functional requirements: FR-000334
- Expected outcome: Authorized reporting succeeds. Unauthorized consolidation is refused.
- Acceptance scenarios: The Harbor manager sees Harbor only. An ungranted consolidated request is refused.
- Module: MOD-040
- Submodule: SUB-0061
- Features: FEAT-00374
- Workflow: WF-00153

## Unresolved assumptions

MBD-008 remains proposed. Consolidated access is not treated as an approved automatic parent-company right.
""",
    "UC-00096": """# UC-00096 Complete occupied-room hotel maintenance

Status: Draft Phase 5 use case. Not implementation approval.

- Primary actor: Maintenance supervisor
- Supporting actors: Housekeeping attendant and technician
- Business objective: Raise and complete maintenance for an occupied room and keep a room restriction until authorized release.
- Trigger: Housekeeping records a maintenance finding for an occupied Harbor room.
- Preconditions: Maintenance is active. The room and technician records exist.
- Normal flow: Create the work order from the finding. Prioritize it because the room is occupied. Assign an eligible technician. Start the work. Record labor and parts. Complete the work only after it was started. Release the room restriction only when authorized.
- Alternative flows: Inventory parts are reduced only when inventory is active.
- Exception flows: Completion before start is refused. Release while the restriction remains active is refused.
- Decision points: Whether the work order was started, decided before completion. Whether a room restriction remains, decided before release.
- Approvals: Ordinary completion does not require a separate approval. A room-release override requires supervisor authority.
- Postconditions: The work order is completed and the restriction is released, or the room remains restricted.
- Related functional requirements: FR-000270 FR-000273 FR-000284
- Expected outcome: Occupied-room maintenance is completed without releasing a restricted room early.
- Acceptance scenarios: Harbor completes the started work order. Completion before start is refused.
- Module: MOD-027
- Submodule: SUB-0040
- Features: FEAT-00019 FEAT-00051 FEAT-00334
- Workflow: WF-00154 WF-00132

## Unresolved assumptions

Commercial standalone viability is not proven by this draft.
""",
    "UC-00097": """# UC-00097 Book and check in a golf tee time

Status: Draft Phase 5 use case. Not implementation approval.

- Primary actor: Golf starter
- Supporting actors: Course manager
- Business objective: Book an open tee time and check the players in.
- Trigger: The starter selects a course and an open tee time.
- Preconditions: Golf and recreation is active. The course tee sheet exists.
- Normal flow: Select the course and tee time. Confirm the tee time is open and the player count is allowed. Book the tee time. Check the players in on arrival.
- Alternative flows: An authorized starter may move a booked group. Each course keeps its own tee sheet.
- Exception flows: A closed time, excess players, or the wrong course is refused.
- Decision points: Whether the tee time is open, decided after the course and time are selected and before the booking is confirmed.
- Approvals: Approval is not applicable to an ordinary booking. Moving a booked group may require starter authority.
- Postconditions: The tee time is booked and the players are checked in, or the booking is refused.
- Related functional requirements: FR-000421 FR-000422
- Expected outcome: The players hold the booked tee time on the selected course.
- Acceptance scenarios: Harbor books an open time on course 1 and checks the players in. A closed time is refused.
- Module: MOD-021
- Submodule: SUB-0029
- Features: FEAT-00421 FEAT-00422
- Workflow: WF-00155 WF-00130

## Unresolved assumptions

Commercial standalone viability is not proven by this draft.
""",
    "UC-00098": """# UC-00098 Suspend club membership and refuse access

Status: Draft Phase 5 use case. Not implementation approval.

- Primary actor: Membership manager
- Supporting actors: Membership clerk and access staff
- Business objective: Suspend a membership and refuse access while it remains suspended.
- Trigger: The manager suspends an active membership.
- Preconditions: Membership management is active. The member and membership type exist.
- Normal flow: Open the active membership. Record the suspension. Check the membership at the access point. Refuse access while the membership is suspended.
- Alternative flows: The manager may later reinstate the membership, after which access may be allowed.
- Exception flows: Access for an expired, suspended, or cancelled membership is refused. The wrong business is refused.
- Decision points: Whether the membership is active, decided at the access check after membership status is known.
- Approvals: Suspension and reinstatement require manager authority. Ordinary access check does not require a separate approval.
- Postconditions: The membership is suspended and access is refused, or reinstatement restores eligibility.
- Related functional requirements: FR-000433 FR-000434
- Expected outcome: A suspended member is refused access.
- Acceptance scenarios: Harbor suspends a membership and the access point refuses entry.
- Module: MOD-043
- Submodule: SUB-0065
- Features: FEAT-00433 FEAT-00434
- Workflow: WF-00156 WF-00142

## Unresolved assumptions

Commercial standalone viability is not proven by this draft.
""",
    "UC-00099": """# UC-00099 Capture payment through provider integration

Status: Draft Phase 5 use case. Not implementation approval.

- Primary actor: Cashier
- Supporting actors: Payment integration service and payment reviewer
- Business objective: Record a business payment request and capture it only after the provider succeeds.
- Trigger: The cashier creates a payment request for an authorized business.
- Preconditions: Payment management is active. Provider integration is active when a provider exchange is required.
- Normal flow: Create the payment request. Submit the provider authorization when integration is active. Record the provider result. Mark the business payment captured only after the provider succeeds.
- Alternative flows: If provider integration is inactive, the business payment remains pending and is not marked captured.
- Exception flows: A decline or failure is stored without marking the payment captured. A void applies only before capture.
- Decision points: Whether the provider captured the payment, decided after the provider result exists.
- Approvals: A refund may require supervisor authority. Ordinary capture does not require a second approval.
- Postconditions: The payment is captured, declined, or left pending. The business record and the provider result remain distinguishable.
- Related functional requirements: FR-000303 FR-000308 FR-000336
- Expected outcome: Capture follows the provider result and does not precede it.
- Acceptance scenarios: Harbor captures a payment after provider success. A decline leaves the payment uncaptured.
- Module: MOD-039
- Submodule: SUB-0059
- Features: FEAT-00116 FEAT-00154 FEAT-00376
- Workflow: WF-00138 WF-00148

## Unresolved assumptions

Provider selection and commercial packaging are not approved by this draft.
""",
}

GENERIC = {
    "UC-00017": ("Attendance administrator", "The attendance administrator opens attendance policy for Hotel-A.", "Configure the Hotel-A attendance policy. Identify overtime only when that business policy requires it.", "A business without overtime identification stores the policy and does not calculate overtime.", "WF-00012 WF-00014"),
    "UC-00018": ("Tenant administrator", "The tenant administrator suspends an active tenant.", "Suspend the tenant. Attempt to create a new business. Confirm the creation is refused.", "An authorized administrator may later reactivate the tenant if that action is permitted.", "WF-00001"),
    "UC-00019": ("HR administrator", "The HR administrator classifies an employee record for one business.", "Mark the employee record as belonging to Harbor. Confirm Quay cannot see that Harbor record.", "A person who belongs to both businesses uses the membership for the selected business.", "WF-00009"),
    "UC-00020": ("Workflow approver", "A published workflow instance reaches an approval step.", "Approve the current step. On a different overdue step, escalate that step.", "Rejection returns the step with a reason and is not performed after approval.", "WF-00017 XWF-0003"),
    "UC-00021": ("Task manager", "A task passes its deadline without completion.", "Escalate the overdue task. Reassign it to another eligible employee in the same business.", "Cross-business reassignment is refused without a grant.", "WF-00018"),
    "UC-00022": ("HR administrator", "The HR administrator opens HR configuration for the authorized business.", "Send a business announcement. Configure approval for one HR request type. Configure the automated path for that request type.", "An announcement and an approval configuration are separate actions. Either may be done without the other.", "WF-00011"),
    "UC-00023": ("Workforce scheduler", "The scheduler assigns the shift task list for a published shift.", "Assign the shift task list to covered employees. Record time against the work item when time capture is used.", "If attendance is not active, the shift assignment still stands and time is not invented.", "WF-00033"),
    "UC-00024": ("Task participant", "A permitted participant opens a shared work item.", "Share the work item with a permitted participant. Follow the item. Send an internal message.", "A participant outside the business is refused without a grant.", "WF-00018"),
    "UC-00025": ("Business user", "The business user submits the event that a published workflow uses as its trigger.", "Submit the triggering business event. Start the published workflow instance for that business.", "An unpublished definition does not start an instance.", "WF-00016 XWF-0003"),
}


def replace_field(text: str, label: str, value: str) -> str:
    pattern = rf"^- {re.escape(label)}:.*$"
    if re.search(pattern, text, re.M):
        return re.sub(pattern, f"- {label}: {value}", text, count=1, flags=re.M)
    return text


def repair_mechanical(path: Path, workflow_ids: set[str]) -> None:
    text = path.read_text()
    match = re.search(r"^- Normal flow: (.*)$", text, re.M)
    if not match or match.group(1).count(";") < 2:
        return
    parts = [part.strip().rstrip(".") for part in match.group(1).split(";") if part.strip()]
    primary = parts[0]
    alternatives = "; ".join(parts[1:])
    text = replace_field(text, "Normal flow", f"{primary}. This is the primary journey. The other operations named for this use case are separate starts, not later steps of this journey.")
    text = replace_field(text, "Alternative flows", f"Separate operations: {alternatives}. Stopping before save leaves the record unchanged.")
    text = replace_field(text, "Decision points", "The decision for the primary journey is made after the inputs required for that decision exist.")
    if workflow_ids and "Workflow:" not in text:
        text = text.replace("\n## Unresolved assumptions", "\n- Workflow: " + " ".join(sorted(workflow_ids)) + "\n\n## Unresolved assumptions")
    path.write_text(text)


def repair_generic(path: Path, spec: tuple[str, str, str, str, str]) -> None:
    actor, trigger, normal, alternative, workflows = spec
    text = path.read_text()
    text = replace_field(text, "Primary actor", actor)
    text = replace_field(text, "Supporting actors", "The supporting actor named by the related workflow, when that step applies")
    text = replace_field(text, "Trigger", trigger)
    text = replace_field(text, "Normal flow", normal)
    text = replace_field(text, "Alternative flows", alternative)
    text = replace_field(text, "Exception flows", "Wrong business, missing permission, inactive module, or failed validation is refused and audited.")
    text = replace_field(text, "Decision points", "Authorization and the business decision named in the related workflow, each after its inputs exist.")
    text = replace_field(text, "Approvals", "Approval applies only where the related workflow names an approval decision. Approval and rejection are alternative outcomes.")
    text = replace_field(text, "Postconditions", "The permitted result and audit entry exist, or the action is refused.")
    if "Workflow:" not in text:
        text = text.replace("\n## Unresolved assumptions", f"\n- Workflow: {workflows}\n\n## Unresolved assumptions")
    path.write_text(text)


def add_workflow_links(linked: dict[str, set[str]]) -> None:
    extra = {
        "UC-00011": {"WF-00018", "WF-00152"},
        "UC-00012": {"WF-00012", "XWF-0002"},
        "UC-00013": {"WF-00012"},
        "UC-00014": {"WF-00015", "XWF-0003"},
        "UC-00015": {"WF-00153"},
        "UC-00091": {"WF-00115", "WF-00167", "WF-00168", "WF-00169", "WF-00170"},
    }
    for path in UC_ROOT.rglob("UC-*.md"):
        text = path.read_text()
        use_case_id = path.name.split(".")[0]
        ids = set(linked.get(use_case_id, set())) | extra.get(use_case_id, set())
        if "Workflow:" in text or not ids:
            continue
        text = text.replace("\n## Unresolved assumptions", "\n- Related workflows: " + " ".join(sorted(ids)) + "\n\n## Unresolved assumptions")
        path.write_text(text)


def main() -> None:
    linked = traces()
    for use_case_id, body in HAND.items():
        path = next(UC_ROOT.rglob(f"{use_case_id}.md"))
        path.write_text(body)
    for use_case_id, spec in GENERIC.items():
        path = next(UC_ROOT.rglob(f"{use_case_id}.md"))
        repair_generic(path, spec)
    for path in UC_ROOT.rglob("UC-*.md"):
        repair_mechanical(path, linked.get(path.name.split(".")[0], set()))
    # UC-00091 is mechanical and needs the split made explicit.
    recipe = next(UC_ROOT.rglob("UC-00091.md"))
    text = recipe.read_text()
    text = replace_field(text, "Normal flow", "Maintain a recipe reference for a menu item in the authorized business.")
    text = replace_field(text, "Alternative flows", "Food-cost recording is WF-00167. Waste recording is WF-00168. Room-service orders are WF-00169. Minibar postings are WF-00170. These are separate journeys.")
    if "WF-00167" not in text:
        text = text.replace("- Workflow: WF-00115", "- Workflow: WF-00115 WF-00167 WF-00168 WF-00169 WF-00170")
    recipe.write_text(text)
    add_workflow_links(linked)
    print("use case repair complete")


if __name__ == "__main__":
    main()
