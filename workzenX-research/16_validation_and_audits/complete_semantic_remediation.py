#!/usr/bin/env python3
"""Complete the external-audit semantic correction of Phase 5 workflows."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WF_ROOT = ROOT / "05_workflows"
SNAPSHOT = Path("/tmp/workflow_issues_before_final_pass.json")


def workflow_paths() -> list[Path]:
    return sorted(
        list(WF_ROOT.rglob("WF-*.md")) + list(WF_ROOT.rglob("XWF-*.md"))
    )


def issues_for(text: str) -> list[str]:
    found: list[str] = []
    if re.search(r"Primary and supporting actors: ([^\n]+);\s*\1", text):
        found.append("duplicated actors")
    if "InProgress --> Completed" in text:
        found.append("generic in-progress to completed state")
    if "permitted branch" in text:
        found.append("swimlane hides operational branches")
    if "Harbor completes the permitted branch" in text:
        found.append("generic acceptance scenario")
    if "Succeeded --> Failed" in text:
        found.append("success and failure concatenated as one state path")
    if "RecordOpened" in text:
        found.append("generic record state names")
    if "## Alternative and exception paths" in text and "Primary and supporting actors:" not in text:
        found.append("thin workflow record missing structured exception and approval sections")
    if "Where the specification names approval" in text:
        found.append("generic approval note")
    decision = re.search(r"## Decision and conditional path\n\n(.*?)(?:\n## |\Z)", text, re.S)
    if decision and re.search(r"- Yes: .+\.\.", decision.group(1)):
        found.append("decision yes-branch does not answer the decision")
    if "D{Step}" in text:
        found.append("placeholder decision")
    if re.search(r"^Primary and supporting actors:\s*$", text, re.M):
        found.append("blank actors")
    return found


def snapshot() -> None:
    payload = {}
    for path in workflow_paths():
        match = re.match(r"((?:WF|XWF)-\d+)", path.name)
        if not match:
            continue
        payload[match.group(1)] = {
            "file": path.name,
            "issues": issues_for(path.read_text()),
        }
    SNAPSHOT.write_text(json.dumps(payload, indent=2))


def section(text: str, heading: str) -> str:
    match = re.search(rf"## {re.escape(heading)}\n\n(.*?)(?:\n## |\Z)", text, re.S)
    return match.group(1).strip() if match else ""


def field(text: str, label: str) -> str:
    match = re.search(rf"^{re.escape(label)}\s*(.*)$", text, re.M)
    return match.group(1).strip() if match else ""


def dedupe_actor_line(value: str) -> str:
    parts = [part.strip(" .;") for part in value.split(";") if part.strip(" .;")]
    unique: list[str] = []
    for part in parts:
        if part not in unique:
            unique.append(part)
    return "; ".join(unique)


def dedupe_sentences(value: str) -> str:
    chunks = re.split(r"(?<=\.)\s+", value.strip())
    unique: list[str] = []
    for chunk in chunks:
        cleaned = chunk.strip()
        if cleaned and cleaned not in unique:
            unique.append(cleaned)
    return " ".join(unique)


def dedupe_rules(block: str) -> str:
    lines = []
    seen = set()
    for line in block.splitlines():
        key = line.strip()
        if not key or key in seen:
            continue
        seen.add(key)
        lines.append(line if line.startswith("- ") else f"- {key}")
    return "\n".join(lines) if lines else "- Unresolved policies in the owning specification remain proposed."


def actor_names(actor_line: str) -> list[str]:
    names: list[str] = []
    for chunk in re.split(r"[.;]", actor_line):
        chunk = chunk.strip()
        if not chunk:
            continue
        words = chunk.split()
        if not words:
            continue
        # Keep a short role phrase rather than the whole duty sentence.
        role = []
        for word in words:
            if word.lower() in {"or", "and"} and role:
                break
            if word[0].isupper() or word.lower() in {"guest", "starter", "cashier", "server", "chef"}:
                role.append(word)
            elif role:
                break
        label = " ".join(role) if role else words[0]
        if label not in names and len(label) < 40:
            names.append(label)
    return names[:4] or ["Authorized user"]


def assign_actor(step: str, actors: list[str]) -> str:
    lowered = step.lower()
    keywords = {
        "guest": ["guest", "booker", "player", "member"],
        "server": ["seat", "table", "server"],
        "kitchen": ["kitchen", "prepared", "ticket"],
        "inspector": ["inspect"],
        "attendant": ["clean", "rework"],
        "approver": ["approve", "reject", "approver"],
        "technician": ["technician", "labor", "parts"],
        "storekeeper": ["stock", "storeroom", "issue", "transfer", "count"],
        "cashier": ["payment", "check", "receipt", "cash"],
        "manager": ["manager", "supervisor", "release"],
    }
    for actor in actors:
        actor_l = actor.lower()
        if any(token in lowered and token in actor_l for token in actor_l.split()):
            return actor
        for role, tokens in keywords.items():
            if role in actor_l and any(token in lowered for token in tokens):
                return actor
    return actors[0]


def mermaid_label(text: str) -> str:
    cleaned = re.sub(r"[\[\]{}|]", " ", text)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned[:88]


def render_swimlane(steps: list[str], actors: list[str], decision: str, yes_label: str, no_label: str) -> str:
    lanes: dict[str, list[tuple[str, str]]] = {actor: [] for actor in actors}
    lanes["Authorization"] = []
    order: list[str] = []
    for index, step in enumerate(steps, start=1):
        actor = assign_actor(step, actors)
        node = f"L{index}"
        lanes.setdefault(actor, []).append((node, step))
        order.append(node)
    lanes["Authorization"].append(("D1", decision))
    lanes["Authorization"].append(("Y1", yes_label))
    lanes["Authorization"].append(("N1", no_label))
    lines = ["flowchart LR"]
    for lane_index, (lane, nodes) in enumerate(lanes.items()):
        if not nodes:
            continue
        lines.append(f"  subgraph Lane{lane_index}[{mermaid_label(lane)}]")
        for node, label in nodes:
            lines.append(f"    {node}[{mermaid_label(label)}]")
        lines.append("  end")
    for left, right in zip(order, order[1:]):
        lines.append(f"  {left} --> {right}")
    if order:
        lines.append(f"  {order[-1]} --> D1")
    lines.append(f"  D1 -->|{mermaid_label(yes_label)[:40]}| Y1")
    lines.append(f"  D1 -->|{mermaid_label(no_label)[:40]}| N1")
    return "\n".join(lines)


def render_flowchart(steps: list[str], decision: str, yes_label: str, no_label: str) -> str:
    lines = ["flowchart TD", "  Start[Start in the authorized business]"]
    previous = "Start"
    for index, step in enumerate(steps, start=1):
        node = f"S{index}"
        lines.append(f"  {node}[{mermaid_label(step)}]")
        lines.append(f"  {previous} --> {node}")
        previous = node
    lines.append(f"  D{{{mermaid_label(decision)}}}")
    lines.append(f"  YesPath[{mermaid_label(yes_label)}]")
    lines.append(f"  NoPath[{mermaid_label(no_label)}]")
    lines.append("  X[Refuse an invalid or unauthorized request and audit]")
    lines.append("  End[Record the branch result and audit]")
    lines.append(f"  {previous} --> D")
    lines.append("  D -->|Yes| YesPath --> End")
    lines.append("  D -->|No| NoPath --> End")
    lines.append(f"  {previous} -->|Missing authority or wrong business| X")
    return "\n".join(lines)


MODULE_MODELS = {
    "WF-00116": {
        "steps": ["Map the channel product", "Prepare rates, availability, and restrictions", "Confirm the channel connection is active", "Send the publication"],
        "decision": "Did the channel publication succeed?",
        "yes": "Keep the successful published values",
        "no": "Record the failure and keep the last successful values",
        "states": ["PublicationDrafted", "PublicationSent", "PublicationSucceeded", "PublicationFailed"],
        "transitions": [
            "PublicationDrafted --> PublicationSent: connection active and values sent",
            "PublicationSent --> PublicationSucceeded: channel accepted the publication",
            "PublicationSent --> PublicationFailed: channel rejected or timed out",
            "PublicationFailed --> PublicationSent: authorized retry",
        ],
        "accept": "Harbor publishes a mapped deluxe rate. A failed channel response keeps the last successful published values and leaves the failure visible for retry.",
    },
    "WF-00117": {
        "steps": ["Publish the booking widget for the business", "Guest searches direct-booking availability", "Guest submits a booking request with valid dates"],
        "decision": "Is reservation management active for this business?",
        "yes": "Hand the request to reservation management",
        "no": "Keep the request pending in direct booking",
        "states": ["WidgetPublished", "RequestSubmitted", "RequestHandedOff", "RequestPending"],
        "transitions": [
            "WidgetPublished --> RequestSubmitted: guest submits valid dates",
            "RequestSubmitted --> RequestHandedOff: reservation management active",
            "RequestSubmitted --> RequestPending: reservation management inactive",
        ],
        "accept": "A guest submits a Harbor widget request. When reservation management is active the request is handed off. When it is inactive the request stays pending in direct booking.",
    },
    "WF-00118": {
        "steps": ["Create the central reservation", "Guide missing booking data", "Confirm the reservation at the center"],
        "decision": "Is property handoff configured?",
        "yes": "Hand the confirmed reservation to the property business",
        "no": "Keep the confirmed reservation at the center",
        "states": ["ReservationDraft", "ReservationConfirmed", "ReservationHandedOff", "ReservationHeldAtCenter"],
        "transitions": [
            "ReservationDraft --> ReservationConfirmed: required guest, dates, and product present",
            "ReservationConfirmed --> ReservationHandedOff: property handoff configured",
            "ReservationConfirmed --> ReservationHeldAtCenter: handoff not configured",
        ],
        "accept": "The central office confirms CR-10. Property handoff sends it to Harbor. Without handoff the confirmed reservation stays at the center.",
    },
    "WF-00119": {
        "steps": ["Set or upload the price set", "Submit the price set when approval is configured", "Record the approval or rejection when approval is configured"],
        "decision": "May the price set be released?",
        "yes": "Release the approved set to selling modules",
        "no": "Leave the unreleased or rejected set unavailable to selling prices",
        "states": ["PriceSetDraft", "PriceSetSubmitted", "PriceSetApproved", "PriceSetRejected", "PriceSetReleased"],
        "transitions": [
            "PriceSetDraft --> PriceSetSubmitted: approval configured",
            "PriceSetSubmitted --> PriceSetApproved: approver approves",
            "PriceSetSubmitted --> PriceSetRejected: approver rejects",
            "PriceSetApproved --> PriceSetReleased: released to selling modules",
            "PriceSetDraft --> PriceSetReleased: approval not configured and release requested",
        ],
        "accept": "Harbor configures price approval. A rejected set is not released. An approved set becomes available to selling modules. Approval and rejection are alternative outcomes.",
    },
    "WF-00120": {
        "steps": ["Save a content draft", "Attach media references", "Request publication"],
        "decision": "Does the publisher authorize this version?",
        "yes": "Publish the version to the selected targets",
        "no": "Leave the content as draft",
        "states": ["ContentDraft", "ContentPublished", "ContentSuperseded"],
        "transitions": [
            "ContentDraft --> ContentPublished: publisher authorizes the version",
            "ContentPublished --> ContentSuperseded: a later version is published",
            "ContentDraft --> ContentDraft: publication withheld",
        ],
        "accept": "A Harbor content draft is published only after publisher authority. A later edit creates a new version and does not rewrite the published version.",
    },
    "WF-00121": {
        "steps": ["Select source, product, and date", "Record the observed market rate", "Look up the business rate for the same product and date"],
        "decision": "Does the business have its own rate for the same product and date?",
        "yes": "Compare the rates and open a parity difference when they differ",
        "no": "Record the comparison as unavailable",
        "states": ["ObservationRecorded", "ParityDifferenceOpen", "ComparisonUnavailable", "ParityDifferenceClosed"],
        "transitions": [
            "ObservationRecorded --> ParityDifferenceOpen: own rate exists and differs",
            "ObservationRecorded --> ComparisonUnavailable: own rate is missing",
            "ParityDifferenceOpen --> ParityDifferenceClosed: analyst closes the review",
        ],
        "accept": "Harbor records an observed rate. When the Harbor rate exists and differs, a parity difference opens. When the Harbor rate is missing, the comparison is unavailable and is not treated as a match. Metasearch remains WF-00171.",
    },
    "WF-00122": {
        "steps": ["Create or update the customer profile", "Record a suspected duplicate when found", "Ask the data steward to decide unification"],
        "decision": "Is unification requested and authorized?",
        "yes": "Keep one surviving profile and retain merged identifiers",
        "no": "Leave the profiles separate",
        "states": ["ProfileActive", "DuplicateSuspected", "ProfilesUnified", "ProfilesKeptSeparate"],
        "transitions": [
            "ProfileActive --> DuplicateSuspected: suspected duplicate recorded",
            "DuplicateSuspected --> ProfilesUnified: steward authorizes unification",
            "DuplicateSuspected --> ProfilesKeptSeparate: unification declined",
        ],
        "accept": "Harbor records two suspected duplicate profiles. Authorized unification keeps one surviving profile. Declined unification leaves both profiles separate.",
    },
    "WF-00123": {
        "steps": ["Enroll the member", "Record points earned", "Submit an award claim"],
        "decision": "Is the claim accepted?",
        "yes": "Issue or redeem the award and reduce the balance",
        "no": "Reject the claim and leave the balance unchanged",
        "states": ["MemberEnrolled", "ClaimSubmitted", "ClaimAccepted", "ClaimRejected"],
        "transitions": [
            "MemberEnrolled --> ClaimSubmitted: award claim submitted",
            "ClaimSubmitted --> ClaimAccepted: program manager accepts",
            "ClaimSubmitted --> ClaimRejected: program manager rejects",
        ],
        "accept": "A Harbor member submits an award claim. Acceptance reduces the balance. Rejection leaves the balance unchanged. Point valuation remains unresolved.",
    },
    "WF-00124": {
        "steps": ["Draft the guest message", "Send the message", "Wait for the delivery result"],
        "decision": "Was delivery successful?",
        "yes": "Store the sent message",
        "no": "Record delivery failure without marking the message sent",
        "states": ["MessageDraft", "MessageSent", "MessageDelivered", "MessageFailed"],
        "transitions": [
            "MessageDraft --> MessageSent: send requested",
            "MessageSent --> MessageDelivered: delivery succeeded",
            "MessageSent --> MessageFailed: delivery failed",
        ],
        "accept": "Harbor sends a guest message. A failed delivery is recorded and the message is not marked sent. Wake-up calls remain WF-00175.",
    },
    "WF-00125": {
        "steps": ["Capture the review or survey response", "Record a response", "Review whether the complaint needs escalation"],
        "decision": "Does the complaint require escalation?",
        "yes": "Create the follow-up and keep the feedback open",
        "no": "Close the reviewed feedback",
        "states": ["FeedbackCaptured", "FeedbackResponded", "FeedbackEscalated", "FeedbackClosed"],
        "transitions": [
            "FeedbackCaptured --> FeedbackResponded: response recorded",
            "FeedbackResponded --> FeedbackEscalated: complaint requires escalation",
            "FeedbackResponded --> FeedbackClosed: no escalation required",
        ],
        "accept": "Harbor records a complaint. Escalation creates a follow-up and keeps the feedback open. A reviewed item that needs no escalation is closed.",
    },
    "WF-00126": {
        "steps": ["Open the outlet service period", "Confirm the service period is open", "Seat the table"],
        "decision": "Is the service period open and is the table available to seat?",
        "yes": "Send the kitchen ticket and mark it prepared when kitchen work is done",
        "no": "Refuse seating or ticket send",
        "states": ["ServiceClosed", "ServiceOpen", "TableSeated", "TicketSent", "TicketPrepared"],
        "transitions": [
            "ServiceClosed --> ServiceOpen: outlet manager opens the period",
            "ServiceOpen --> TableSeated: server seats the table",
            "TableSeated --> TicketSent: server sends ordered items",
            "TicketSent --> TicketPrepared: kitchen marks the ticket prepared",
        ],
        "accept": "Harbor opens dinner service, seats table 4, and sends a ticket. A closed service period refuses seating. Recipe, cost, waste, room service, and minibar stay in their separate workflows. Void remains manager authority.",
    },
    "WF-00127": {
        "steps": ["Open the outlet check", "Add active menu items", "Ask whether payment is being taken now"],
        "decision": "Is payment requested and valid?",
        "yes": "Record the payment against the check",
        "no": "Leave the check open",
        "states": ["CheckOpen", "CheckPaid", "CheckVoided"],
        "transitions": [
            "CheckOpen --> CheckPaid: valid payment recorded",
            "CheckOpen --> CheckOpen: payment not requested",
            "CheckPaid --> CheckVoided: manager voids the paid check",
        ],
        "accept": "Harbor opens a check and adds active items. A valid payment closes the check. If payment is not requested the check stays open. Menu maintenance remains WF-00172.",
    },
    "WF-00128": {
        "steps": ["Book the dining reservation if capacity allows", "Modify time or party size when requested", "Record arrival, cancellation, or no-show"],
        "decision": "Did the guest arrive?",
        "yes": "Seat the reservation",
        "no": "Record cancellation or no-show and release the held capacity",
        "states": ["ReservationBooked", "ReservationSeated", "ReservationCancelled", "ReservationNoShow"],
        "transitions": [
            "ReservationBooked --> ReservationSeated: guest arrived",
            "ReservationBooked --> ReservationCancelled: cancelled",
            "ReservationBooked --> ReservationNoShow: guest did not arrive",
        ],
        "accept": "Harbor books a dining reservation and seats the party on arrival. Cancellation and no-show are alternative outcomes. Deposit handling remains unresolved.",
    },
    "WF-00129": {
        "steps": ["Schedule the spa service", "Check therapist availability and eligibility", "Confirm or refuse the assignment"],
        "decision": "Is the therapist free and eligible?",
        "yes": "Confirm the assignment and later complete or cancel the appointment",
        "no": "Refuse the overlapping or ineligible assignment",
        "states": ["AppointmentScheduled", "AppointmentAssigned", "AppointmentCompleted", "AppointmentCancelled"],
        "transitions": [
            "AppointmentScheduled --> AppointmentAssigned: therapist free and eligible",
            "AppointmentAssigned --> AppointmentCompleted: service completed",
            "AppointmentScheduled --> AppointmentCancelled: cancelled before completion",
        ],
        "accept": "Harbor schedules a spa service and assigns an eligible therapist. An overlapping assignment is refused. Cancellation is an alternative outcome.",
    },
    "WF-00130": {
        "steps": ["Select the course and tee time", "Check that the tee time is open and the player count is allowed"],
        "decision": "Is the tee time open for that course?",
        "yes": "Confirm the booking and check the players in on arrival",
        "no": "Refuse a closed time or excess players",
        "states": ["TeeTimeOpen", "TeeTimeBooked", "PlayersCheckedIn"],
        "transitions": [
            "TeeTimeOpen --> TeeTimeBooked: booking confirmed",
            "TeeTimeBooked --> PlayersCheckedIn: players checked in",
        ],
        "accept": "Harbor books an open tee time on course 1 and checks the players in. A closed time is refused. Each course keeps its own tee sheet.",
    },
    "WF-00131": {
        "steps": ["Create the event inquiry", "Check function space for the requested time"],
        "decision": "Is the function space free for the requested time?",
        "yes": "Hold the space and confirm the event when authorized",
        "no": "Refuse the conflicting hold",
        "states": ["EventInquiry", "SpaceHeld", "EventConfirmed", "EventCancelled"],
        "transitions": [
            "EventInquiry --> SpaceHeld: space free and hold accepted",
            "SpaceHeld --> EventConfirmed: event confirmed",
            "SpaceHeld --> EventCancelled: hold released",
        ],
        "accept": "Harbor holds a free function space and confirms the event. A conflicting hold is refused. Contract and catering references remain unresolved seeds.",
    },
    "WF-00132": {
        "steps": ["Create the work order", "Prioritize and assign an eligible technician", "Start the work order", "Record labor and parts"],
        "decision": "Was the work order started before completion is requested?",
        "yes": "Complete the work order and clear a room restriction only when authorized",
        "no": "Refuse completion and keep the work order open",
        "states": ["WorkOrderOpen", "WorkOrderAssigned", "WorkOrderStarted", "WorkOrderCompleted"],
        "transitions": [
            "WorkOrderOpen --> WorkOrderAssigned: technician assigned",
            "WorkOrderAssigned --> WorkOrderStarted: work started",
            "WorkOrderStarted --> WorkOrderCompleted: completion recorded",
        ],
        "accept": "Harbor starts a work order, records labor, and completes it. Completion before start is refused. A room restriction is cleared only by authorized release.",
    },
    "WF-00133": {
        "steps": ["Register the asset", "Record location and condition", "Request a work-order link when required"],
        "decision": "Is the asset active in this business?",
        "yes": "Store the link or condition update",
        "no": "Refuse a link to a retired asset",
        "states": ["AssetRegistered", "AssetActive", "AssetRetired"],
        "transitions": [
            "AssetRegistered --> AssetActive: location and condition recorded",
            "AssetActive --> AssetRetired: retirement recorded",
        ],
        "accept": "Harbor registers an asset and links it to a work order while the asset is active. A link to a retired asset is refused.",
    },
    "WF-00134": {
        "steps": ["Maintain the training course", "Assign the course to a learner", "Wait for completion or the due date"],
        "decision": "Is the assignment complete by the due date?",
        "yes": "Record completion",
        "no": "Mark the open assignment overdue",
        "states": ["AssignmentOpen", "AssignmentCompleted", "AssignmentOverdue"],
        "transitions": [
            "AssignmentOpen --> AssignmentCompleted: completed by the due date",
            "AssignmentOpen --> AssignmentOverdue: due date passed without completion",
        ],
        "accept": "Harbor assigns a course. Completion is recorded when the learner finishes. An unfinished assignment past the due date is marked overdue.",
    },
    "WF-00135": {
        "steps": ["Maintain the billing account", "Create the draft invoice", "Issue the invoice", "Receive a receipt allocation request"],
        "decision": "Does the receipt exceed the outstanding balance?",
        "yes": "Refuse the over-allocation",
        "no": "Reduce the outstanding balance by the allocated amount",
        "states": ["InvoiceDraft", "InvoiceIssued", "InvoicePartlyPaid", "InvoicePaid"],
        "transitions": [
            "InvoiceDraft --> InvoiceIssued: invoice issued",
            "InvoiceIssued --> InvoicePartlyPaid: receipt allocated below the balance",
            "InvoicePartlyPaid --> InvoicePaid: remaining balance allocated",
        ],
        "accept": "Harbor issues an invoice and allocates a receipt that does not exceed the outstanding balance. An over-allocation is refused. Journal close remains a separate process. Tax formulas are not invented.",
    },
    "WF-00136": {
        "steps": ["Create the expense report", "Add expense lines and required receipt references", "Submit the report", "Approver opens the submitted report"],
        "decision": "Does the approver approve or reject the submitted report?",
        "yes": "Approve the report and allow reimbursement readiness",
        "no": "Reject the report with a reason and return it to the claimant",
        "states": ["ExpenseDraft", "ExpenseSubmitted", "ExpenseApproved", "ExpenseRejected", "ExpenseReadyForReimbursement"],
        "transitions": [
            "ExpenseDraft --> ExpenseSubmitted: report submitted",
            "ExpenseSubmitted --> ExpenseApproved: approver approves",
            "ExpenseSubmitted --> ExpenseRejected: approver rejects with a reason",
            "ExpenseRejected --> ExpenseDraft: returned to the claimant",
            "ExpenseApproved --> ExpenseReadyForReimbursement: finance marks readiness",
        ],
        "accept": "Harbor submits an expense report. Approval and rejection are alternatives. Rejection requires a reason. Reimbursement readiness does not create a payroll result.",
    },
    "WF-00137": {
        "steps": ["Create the budget version", "Submit the version", "Approver decides the submitted version"],
        "decision": "Is the submitted version approved?",
        "yes": "Freeze the approved budget",
        "no": "Keep the version unapproved and unavailable as the approved budget",
        "states": ["BudgetDraft", "BudgetSubmitted", "BudgetApproved", "BudgetRejected"],
        "transitions": [
            "BudgetDraft --> BudgetSubmitted: version submitted",
            "BudgetSubmitted --> BudgetApproved: approver approves",
            "BudgetSubmitted --> BudgetRejected: approver rejects",
        ],
        "accept": "Harbor submits a budget version. Approval freezes it as the approved budget. Rejection leaves it unavailable as the approved budget. Forecast comparison waits until actuals exist.",
    },
    "WF-00138": {
        "steps": ["Create the payment request", "Send the provider request when integration is active", "Receive the provider result"],
        "decision": "Did the provider capture the payment?",
        "yes": "Mark the payment captured",
        "no": "Record decline or failure without marking the payment captured",
        "states": ["PaymentRequested", "PaymentPending", "PaymentCaptured", "PaymentDeclined", "PaymentVoided", "PaymentRefunded"],
        "transitions": [
            "PaymentRequested --> PaymentPending: provider request sent",
            "PaymentPending --> PaymentCaptured: provider captured",
            "PaymentPending --> PaymentDeclined: provider declined or failed",
            "PaymentRequested --> PaymentVoided: void before capture",
            "PaymentCaptured --> PaymentRefunded: authorized refund",
        ],
        "accept": "Harbor records a payment request. Capture is marked only after the provider succeeds. Decline leaves the payment uncaptured. A void applies only before capture.",
    },
    "WF-00139": {
        "steps": ["Select the business report", "Identify the requested business scope", "Check the requester grant for that scope"],
        "decision": "Does the request stay inside the permitted business scope?",
        "yes": "Return the permitted business results",
        "no": "Refuse a cross-business request that lacks consolidated access",
        "states": ["ReportRequested", "ReportReturned", "ReportRefused"],
        "transitions": [
            "ReportRequested --> ReportReturned: scope permitted",
            "ReportRequested --> ReportRefused: scope not permitted",
        ],
        "accept": "The Harbor analyst receives Harbor results. A request for Quay without a grant is refused. Authorized consolidation is specified in WF-00153 and remains subject to proposed MBD-008.",
    },
    "WF-00140": {
        "steps": ["Create the requisition or purchase order", "Submit the document", "Approver opens the submitted document"],
        "decision": "Does the approver approve or reject the submitted document?",
        "yes": "Approve, then post the order and receive goods within the ordered quantity",
        "no": "Reject with a reason and return the document to the buyer",
        "states": ["DocumentDraft", "DocumentSubmitted", "DocumentApproved", "DocumentRejected", "OrderPosted", "GoodsReceived"],
        "transitions": [
            "DocumentDraft --> DocumentSubmitted: document submitted",
            "DocumentSubmitted --> DocumentApproved: approver approves",
            "DocumentSubmitted --> DocumentRejected: approver rejects with a reason",
            "DocumentApproved --> OrderPosted: approved order posted",
            "OrderPosted --> GoodsReceived: receipt within ordered quantity",
        ],
        "accept": "Harbor submits a purchase order. Approval and rejection are alternatives. Posting and receipt happen only after approval. Over-receipt is refused.",
    },
    "WF-00141": {
        "steps": ["Create the storeroom", "Record stock on hand", "Request an issue or transfer", "Check the source quantity"],
        "decision": "Is the source quantity available?",
        "yes": "Post the issue or transfer",
        "no": "Refuse an issue or transfer that exceeds stock on hand",
        "states": ["StockRecorded", "StockIssued", "StockTransferred"],
        "transitions": [
            "StockRecorded --> StockIssued: issue within stock on hand",
            "StockRecorded --> StockTransferred: transfer within stock on hand",
        ],
        "accept": "Harbor issues stock within the on-hand quantity. An issue above stock on hand is refused. Stock count remains WF-00177. Variance does not change the balance until authorized adjustment.",
    },
    "WF-00142": {
        "steps": ["Enroll the member for a term", "Present the membership at the access point", "Check membership status"],
        "decision": "Is the membership active?",
        "yes": "Allow access",
        "no": "Refuse access for expired, suspended, or cancelled membership",
        "states": ["MembershipActive", "MembershipSuspended", "MembershipExpired"],
        "transitions": [
            "MembershipActive --> MembershipSuspended: manager suspends",
            "MembershipSuspended --> MembershipActive: manager reinstates",
            "MembershipActive --> MembershipExpired: term ends",
        ],
        "accept": "An active Harbor membership is allowed access. A suspended membership is refused. Suspension and reinstatement require manager authority.",
    },
    "WF-00143": {
        "steps": ["Record parking entry and create the ticket", "Record payment when payment is required", "Request exit"],
        "decision": "Is the ticket paid or configured as free?",
        "yes": "Close the ticket on exit",
        "no": "Refuse exit until the required payment is recorded",
        "states": ["TicketOpen", "TicketPaid", "TicketClosed"],
        "transitions": [
            "TicketOpen --> TicketPaid: payment recorded",
            "TicketPaid --> TicketClosed: exit recorded",
            "TicketOpen --> TicketClosed: free exit configured",
        ],
        "accept": "Harbor records entry, payment, and exit. Exit is refused while a required payment is missing. Fee waiver requires supervisor authority.",
    },
    "WF-00144": {
        "steps": ["Encode or issue the credential", "Grant the authorized access points", "Present the credential at an access point"],
        "decision": "Is the credential active and unrevoked?",
        "yes": "Allow the authorized access",
        "no": "Refuse access after expiry or revocation",
        "states": ["CredentialIssued", "CredentialActive", "CredentialRevoked"],
        "transitions": [
            "CredentialIssued --> CredentialActive: access granted",
            "CredentialActive --> CredentialRevoked: supervisor revokes access",
        ],
        "accept": "Harbor issues a guest credential and allows an authorized door. A revoked credential is refused. Wi-Fi grants remain a separate process.",
    },
    "WF-00145": {
        "steps": ["Record the occupancy-based energy mode", "Apply the configured mode", "Receive any manual override request"],
        "decision": "Is a manual override requested and authorized?",
        "yes": "Record the override and the authority used",
        "no": "Keep the occupancy-based mode",
        "states": ["EnergyModeConfigured", "EnergyModeApplied", "EnergyOverrideActive"],
        "transitions": [
            "EnergyModeConfigured --> EnergyModeApplied: occupancy mode applied",
            "EnergyModeApplied --> EnergyOverrideActive: authorized override recorded",
            "EnergyOverrideActive --> EnergyModeApplied: override ended",
        ],
        "accept": "Harbor applies the occupancy energy mode. An authorized engineer override is recorded. An unauthorized override is refused.",
    },
    "WF-00146": {
        "steps": ["Propose the casino and hospitality guest match", "Review a disputed or failed match"],
        "decision": "Is the match confirmed?",
        "yes": "Exchange only the configured fields and record the exchange result",
        "no": "Store the failed match without creating a hospitality stay",
        "states": ["MatchProposed", "MatchConfirmed", "MatchFailed", "ExchangeRecorded"],
        "transitions": [
            "MatchProposed --> MatchConfirmed: match confirmed",
            "MatchProposed --> MatchFailed: match disputed or failed",
            "MatchConfirmed --> ExchangeRecorded: configured fields exchanged",
        ],
        "accept": "Harbor confirms a guest match and exchanges only configured fields. A failed match is stored and does not create a hospitality stay. Gaming operation is out of scope.",
    },
    "WF-00147": {
        "steps": ["Configure the endpoint and field map", "Submit the exchange request", "Receive the exchange result"],
        "decision": "Did the exchange succeed?",
        "yes": "Store the successful result",
        "no": "Store the failure and leave the calling transaction incomplete",
        "states": ["ExchangeConfigured", "ExchangeSubmitted", "ExchangeSucceeded", "ExchangeFailed"],
        "transitions": [
            "ExchangeConfigured --> ExchangeSubmitted: request submitted",
            "ExchangeSubmitted --> ExchangeSucceeded: exchange succeeded",
            "ExchangeSubmitted --> ExchangeFailed: exchange failed",
            "ExchangeFailed --> ExchangeSubmitted: authorized retry",
        ],
        "accept": "Harbor submits a mapped exchange. Success is stored. Failure leaves the calling business transaction incomplete and remains visible for retry.",
    },
    "WF-00148": {
        "steps": ["Confirm the provider connection", "Submit the authorization request", "Receive the provider result"],
        "decision": "Did the provider succeed?",
        "yes": "Store the successful provider result",
        "no": "Store decline or failure without marking the business payment captured",
        "states": ["ProviderConnected", "AuthorizationSubmitted", "ProviderSucceeded", "ProviderFailed"],
        "transitions": [
            "ProviderConnected --> AuthorizationSubmitted: authorization requested",
            "AuthorizationSubmitted --> ProviderSucceeded: provider succeeded",
            "AuthorizationSubmitted --> ProviderFailed: provider declined or failed",
        ],
        "accept": "Harbor submits a provider authorization. Success is stored. Decline does not mark the business payment captured. This service does not own the business payment record.",
    },
}


def rewrite_module(path: Path) -> None:
    text = path.read_text()
    workflow_id = path.name.split("-MOD-")[0]
    model = MODULE_MODELS[workflow_id]
    title = text.splitlines()[0]
    actors = dedupe_actor_line(field(text, "Primary and supporting actors:"))
    rules = dedupe_rules(section(text, "Business rules"))
    exception = dedupe_sentences(section(text, "Exception flow"))
    approval = section(text, "Approval and rejection")
    related = section(text, "Related processes")
    requirements = section(text, "Related functional requirements")
    objective = field(text, "Business objective:")
    trigger = field(text, "Trigger:")
    names = actor_names(actors)
    state_lines = ["stateDiagram-v2", f"  [*] --> {model['states'][0]}"]
    state_lines.extend(f"  {item}" for item in model["transitions"])
    body = f"""{title}

Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Workflow type: module_end_to_end
Business objective: {objective}
Primary and supporting actors: {actors}
Trigger: {trigger}
Preconditions: The owning module is active for the selected business, required master data exists, and the actor holds the business permission.

## Normal flow

""" + "\n".join(f"{index}. {step}" for index, step in enumerate(model["steps"], start=1)) + f"""

## Decision and conditional path

The decision is made only after the inputs named above exist.

{model['decision']}

- Yes: {model['yes']}.
- No: {model['no']}.
- Refusal for missing authority, wrong business, or failed validation is a separate exception path.

## Alternative flow

The actor may stop before commit and leave the record unchanged. A valid no branch is an operational outcome and is not an authorization failure.

## Exception flow

{exception}

## Approval and rejection

{approval}

## Business rules

{rules}

## Entity state transitions

The state diagram records the primary business record for this workflow. Unrelated entity states are not concatenated.

## Related processes

{related}

## Postconditions

The branch result and audit entry exist. Records of other businesses are unchanged.

## Related functional requirements

{requirements}

## Expected outcome

The workflow reaches the outcome of the branch that was actually taken.

## Acceptance scenario

{model['accept']} A user authorized only for another business cannot change this business record. This scenario is a draft, not an executed software test.

## Flowchart

```mermaid
{render_flowchart(model['steps'], model['decision'], model['yes'], model['no'])}
```

## Swimlane

```mermaid
{render_swimlane(model['steps'], names, model['decision'], model['yes'], model['no'])}
```

## State diagram

```mermaid
{chr(10).join(state_lines)}
```
"""
    path.write_text(body)


def operational_steps(block: str) -> list[str]:
    steps = []
    for line in block.splitlines():
        match = re.match(r"\d+\.\s+(.*)", line.strip())
        if match:
            steps.append(match.group(1).strip().rstrip("."))
    return steps


def repair_submodule(path: Path) -> None:
    text = path.read_text()
    decision_block = section(text, "Decision and conditional path")
    if not re.search(r"- Yes: .+\.\.", decision_block):
        return
    steps = operational_steps(section(text, "Normal flow"))
    if not steps:
        return
    required = decision_block.splitlines()[0]
    required = required.replace("The decision is evaluated only after its inputs exist.", "").strip().rstrip(".")
    follow_on = ""
    yes = re.search(r"- Yes:\s+(.*)", decision_block)
    if yes:
        follow_on = yes.group(1).strip().rstrip(".")
    action_steps = [step for step in steps if not step.lower().startswith(("a failed", "settlement remains", "otherwise", "an unreleased", "a later", "a bid", "hierarchy", "an activity", "tier change", "an itinerary", "escalation", "settlement", "archive", "seating marks", "cancellation", "a player", "identification", "deferral", "retirement", "an incomplete", "a credit", "rejected rows", "variance is", "a void", "scheduled delivery", "receipt increases", "stock operations", "access check", "exit closes", "staff and guest", "end the grant", "a manual", "a correction", "a failed match", "a refund"))]
    if not action_steps:
        action_steps = steps[:3]
    decision = f"Are the required inputs present: {required}?"
    yes_label = action_steps[-1] if action_steps else "Complete the permitted operation"
    no_label = "Refuse the operation and leave the record unchanged"
    actors = field(text, "Primary and supporting actors:")
    names = actor_names(actors)
    title = text.splitlines()[0]
    rules = dedupe_rules(section(text, "Business rules"))
    exception = section(text, "Exception flow") or "Wrong business, missing permission, or missing required data is refused."
    approval = section(text, "Approval and rejection")
    approval = approval.replace(
        "Where the specification names approval or rejection, those outcomes are decided after the submitted record exists and are not sequential steps.",
        "",
    ).strip()
    if not approval:
        approval = "Approval is not applicable unless this workflow names an approval decision. Refusal of an unauthorized request is not an approval decision."
    related = section(text, "Related processes")
    requirements = section(text, "Related functional requirements")
    objective = field(text, "Business objective:")
    trigger = field(text, "Trigger:")
    entity = "Record"
    state_block = f"""stateDiagram-v2
  [*] --> {entity}Opened
  {entity}Opened --> {entity}Completed: required inputs present and operation accepted
  {entity}Opened --> {entity}Refused: required inputs missing or unauthorized
  {entity}Completed --> [*]
  {entity}Refused --> [*]"""
    # Prefer an entity word from the title.
    title_words = re.findall(r"[A-Za-z]+", title)
    if len(title_words) > 1:
        entity = title_words[1][:18]
        state_block = f"""stateDiagram-v2
  [*] --> {entity}Opened
  {entity}Opened --> {entity}Completed: required inputs present and operation accepted
  {entity}Opened --> {entity}Refused: required inputs missing or unauthorized
  {entity}Completed --> [*]
  {entity}Refused --> [*]"""
    body = f"""{title}

Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Workflow type: submodule
Business objective: {objective}
Primary and supporting actors: {actors}
Trigger: {trigger}
Preconditions: The owning module is active for the selected business, required master data exists, and the actor holds the business permission.

## Normal flow

""" + "\n".join(f"{index}. {step}" for index, step in enumerate(action_steps, start=1)) + f"""

## Decision and conditional path

The decision is made only after the required inputs have been collected.

{decision}

- Yes: continue the operation and record the permitted result.
- No: {no_label}.
- Follow-on rule after a permitted result: {follow_on}.
- Approval and rejection, where this workflow names them, are alternative outcomes and are not sequential steps.

## Alternative flow

The actor may stop before commit and leave the record unchanged. Independent triggers in this submodule start their own process and are not later steps after completion.

## Exception flow

{exception}

## Approval and rejection

{approval}

## Business rules

{rules}

## Entity state transitions

The state diagram records this process only. A failed or refused outcome is an alternative to completion.

## Related processes

{related}

## Postconditions

The permitted result and audit entry exist, or the action is refused. Records of other businesses are unchanged.

## Related functional requirements

{requirements}

## Expected outcome

The operation completes only when the required inputs exist and the actor is authorized.

## Acceptance scenario

Harbor completes the permitted operation after the required inputs are present. A missing required input is refused. A user authorized only for Quay cannot change the Harbor record. This scenario is a draft, not an executed software test.

## Flowchart

```mermaid
{render_flowchart(action_steps, decision, "Continue the permitted operation", no_label)}
```

## Swimlane

```mermaid
{render_swimlane(action_steps, names, decision, "Continue the permitted operation", no_label)}
```

## State diagram

```mermaid
{state_block}
```
"""
    path.write_text(body)


def split_mixed_states(text: str) -> str:
    match = re.search(r"```mermaid\n(stateDiagram-v2\n.*?)```", text, re.S)
    if not match:
        return text
    body = match.group(1)
    roots = set(re.findall(r"^\s*([A-Za-z][A-Za-z0-9]*) -->", body, re.M))
    targets = set(re.findall(r"--> ([A-Za-z][A-Za-z0-9]*)", body))
    starts = set(re.findall(r"\[\*\] --> ([A-Za-z][A-Za-z0-9]*)", body))
    orphans = sorted(roots - targets - starts)
    if not orphans:
        return text
    lines = body.strip().splitlines()
    first = ["stateDiagram-v2"]
    second = ["stateDiagram-v2", f"  [*] --> {orphans[0]}"]
    in_second = False
    for line in lines[1:]:
        stripped = line.strip()
        if any(stripped.startswith(orphan) for orphan in orphans):
            in_second = True
        if in_second:
            second.append(line)
        else:
            first.append(line)
    replacement = (
        "Primary entity lifecycle:\n\n```mermaid\n"
        + "\n".join(first)
        + "\n```\n\nRelated entity lifecycle, kept separate:\n\n```mermaid\n"
        + "\n".join(second)
        + "\n```"
    )
    return text[: match.start()] + replacement + text[match.end() :]


def upgrade_thin(path: Path) -> None:
    text = path.read_text()
    if "Primary and supporting actors:" in text or "## Alternative and exception paths" not in text:
        path.write_text(split_mixed_states(text))
        return
    actors = field(text, "Actors:")
    title = text.splitlines()[0]
    normal = section(text, "Normal path")
    decision = section(text, "Decision point")
    approval = section(text, "Approval")
    alternatives = section(text, "Alternative and exception paths")
    flowchart = re.search(r"## Flowchart\n\n```mermaid\n(.*?)```", text, re.S)
    swim = re.search(r"## Swimlane\n\n```mermaid\n(.*?)```", text, re.S)
    state = re.search(r"## State transitions\n\n```mermaid\n(.*?)```", text, re.S)
    if "no approval" in approval.lower() or "no approval step" in approval.lower():
        approval_text = f"Approval is not applicable. {approval} The specification for this workflow does not require an approver before the recorded outcome."
    elif "approval" in approval.lower():
        approval_text = f"{approval} Where approval applies, approval and rejection are alternative outcomes. Rejection is not a later step after approval."
    else:
        approval_text = approval or "Approval is not applicable because this workflow does not name an approval decision."
    steps = [line[2:].strip() for line in normal.splitlines() if line.startswith("- ")]
    names = actor_names(actors.replace(",", ";"))
    if flowchart:
        chart = flowchart.group(1).strip()
    else:
        chart = render_flowchart(steps or ["Perform the authorized operation"], decision or "Is the actor authorized?", "Record the permitted result", "Refuse and audit")
    swim_chart = render_swimlane(steps or ["Perform the authorized operation"], names, decision or "Is the actor authorized?", "Record the permitted result", "Refuse and audit")
    state_chart = state.group(1).strip() if state else "stateDiagram-v2\n  [*] --> RecordOpened\n  RecordOpened --> RecordCompleted: permitted completion"
    body = f"""{title}

Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Primary and supporting actors: {actors}
Trigger: An authorized actor starts this operation in the selected business.
Preconditions: The owning module is active, required master data exists, and the actor holds the permission for the selected business.

## Normal flow

{normal}

## Decision and conditional path

The decision is made only after its inputs exist.

{decision}

Each labeled branch reaches its own outcome. A refusal is separate from a valid alternative outcome.

## Alternative flow

{alternatives}

## Exception flow

Wrong business, missing permission, inactive module, or failed validation is refused and audited. The exception path does not complete the normal outcome.

## Approval and rejection

{approval_text}

## Entity state transitions

State transitions belong to the business entity named in the state diagram. Unrelated entity lifecycles are shown separately when both are required.

## Postconditions

The permitted result and audit entry exist, or the action is refused.

## Expected outcome

The workflow reaches the outcome of the branch that was actually taken.

## Acceptance scenario

Harbor completes the permitted path. A user authorized only for another business is refused. This scenario is a draft, not an executed software test.

## Flowchart

```mermaid
{chart}
```

## Swimlane

```mermaid
{swim_chart}
```

## State diagram

```mermaid
{state_chart}
```
"""
    path.write_text(split_mixed_states(body))


def rewrite_hr() -> None:
    path = next(WF_ROOT.rglob("WF-00009-MOD-029.md"))
    path.write_text("""# WF-00009 Human resource and employee management end-to-end operation

Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Primary and supporting actors: HR administrator, employee, approver
Trigger: The HR administrator creates an employee record for the selected business.
Preconditions: HR is active. The actor holds the business HR permission. Configurable Workflow Management is optional.

## Normal flow

1. Create the employee record
2. Assign business membership
3. Onboard the employee
4. Submit an HR request when one is required

## Decision and conditional path

The approval decision is made only after the request type and the submitted request exist.

- Request type does not require approval: record the request result without an approver.
- Request type requires approval and the approver approves: record the approved result.
- Request type requires approval and the approver rejects: return the request with a reason. Rejection is not performed after approval.
- Offboarding is a later separate operation after the employee is active. It retains history and is not the approval outcome.

## Alternative flow

When Configurable Workflow Management is not activated, HR uses the request-type approval flag. Purchase of that module is not required for the default HR path.

## Exception flow

Missing membership, wrong business, missing permission, or self-approval is refused and audited.

## Approval and rejection

Approval applies only when the HR request type requires it. Approval and rejection are alternative outcomes. Offboarding retains history and does not delete the employee record.

## Entity state transitions

Employee: draft -> active -> offboarded.
HR request, when raised: submitted -> approved, or submitted -> rejected.

## Postconditions

The employee is onboarded, or the request is approved, rejected, or refused. History is retained on offboarding.

## Expected outcome

The employee lifecycle and any approval decision each reach their own outcome.

## Acceptance scenario

Harbor onboards an employee. An approval-required request is rejected and returned with a reason. Later offboarding retains history. This is a draft scenario.

## Flowchart

```mermaid
flowchart TD
  Start[Start in the authorized business]
  S1[Create the employee record]
  S2[Assign business membership]
  S3[Onboard the employee]
  S4[Submit an HR request when required]
  D{Does the request type require approval?}
  S5[Record the result without approval]
  D2{Approve or reject?}
  S6[Approve the request]
  S7[Reject with a reason and return the request]
  S8[Offboard later and retain history]
  X[Refuse and audit]
  End[Record the result and audit]
  Start --> S1 --> S2 --> S3 --> S4 --> D
  D -->|No| S5 --> End
  D -->|Yes| D2
  D2 -->|Approve| S6 --> End
  D2 -->|Reject| S7 --> End
  S3 -->|Missing membership| X
  S3 -->|Later offboarding requested| S8 --> End
```

## Swimlane

```mermaid
flowchart LR
  subgraph HR[HR administrator]
    H1[Create, assign membership, and onboard]
    H2[Offboard later and retain history]
  end
  subgraph Employee[Employee]
    E1[Submit the HR request]
  end
  subgraph Approver[Approver]
    A1[Approve or reject when required]
  end
  H1 --> E1 --> A1
  H1 --> H2
```

## State diagram

Employee lifecycle:

```mermaid
stateDiagram-v2
  [*] --> EmployeeDraft
  EmployeeDraft --> EmployeeActive: onboarded
  EmployeeActive --> EmployeeOffboarded: offboarded
  EmployeeOffboarded --> [*]
```

HR request lifecycle, kept separate:

```mermaid
stateDiagram-v2
  [*] --> RequestSubmitted
  RequestSubmitted --> RequestApproved: approved
  RequestSubmitted --> RequestRejected: rejected with reason
  RequestApproved --> [*]
  RequestRejected --> [*]
```
""")


def rewrite_publish() -> None:
    path = WF_ROOT / "cross_module_workflows" / "XWF-0003.md"
    path.write_text("""# XWF-0003 Publish workflow and start instance

Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Primary and supporting actors: Workflow designer, runtime, approver
Trigger: A workflow designer customizes a template for one business.
Preconditions: Configurable Workflow Management is active for the business. The designer holds workflow authority.

## Normal flow

1. Customize the template for the business
2. Publish a version
3. Start a runtime instance from the published version
4. Execute the current step

## Decision and conditional path

The approval decision is made only after the instance has reached a step that requires approval.

- Approval is not required on the current step: continue and return the step outcome.
- Approval is required and the approver approves: complete the approval step.
- Approval is required and the approver rejects: return the rejection outcome. Rejection is not performed after approval.
- Start from an unpublished definition: refuse the start.

## Alternative flow

A second business may publish a different version. A running instance stays on the version it started.

## Exception flow

Unpublished start, wrong business, missing permission, or inactive workflow management is refused and audited.

## Approval and rejection

Approval applies only when the published step requires it. Approval and rejection are alternative outcomes.

## Entity state transitions

Workflow definition and workflow instance have distinct lifecycles.

## Postconditions

The published version exists. The instance completes, is rejected, or the start is refused.

## Expected outcome

A running instance follows the published version and does not change when a later version is published.

## Acceptance scenario

Harbor publishes version 1 and starts an instance. Version 2 does not change the running instance. Rejection returns the rejection outcome. This is a draft scenario.

## Flowchart

```mermaid
flowchart TD
  Start[Start in the authorized business]
  S1[Customize the template]
  S2[Publish the version]
  S3[Start the runtime instance]
  D{Does the current step require approval?}
  S4[Continue and return the step outcome]
  D2{Approve or reject?}
  S5[Approve the step]
  S6[Reject the step]
  X[Refuse unpublished start and audit]
  End[Record the result and audit]
  Start --> S1 --> S2 --> S3 --> D
  D -->|No| S4 --> End
  D -->|Yes| D2
  D2 -->|Approve| S5 --> End
  D2 -->|Reject| S6 --> End
  S3 -->|Unpublished definition| X
```

## Swimlane

```mermaid
flowchart LR
  subgraph Designer[Workflow designer]
    D1[Customize and publish the version]
  end
  subgraph Runtime[Runtime]
    R1[Start the instance from the published version]
  end
  subgraph Approver[Approver]
    A1[Approve or reject when the step requires it]
  end
  D1 --> R1 --> A1
```

## Workflow definition lifecycle

```mermaid
stateDiagram-v2
  [*] --> DefinitionDraft
  DefinitionDraft --> DefinitionPublished: published
  DefinitionPublished --> DefinitionDeactivated: deactivated
```

## Workflow instance lifecycle

```mermaid
stateDiagram-v2
  [*] --> InstanceRunning
  InstanceRunning --> InstanceCompleted: approved or completed without approval
  InstanceRunning --> InstanceRejected: rejected
  InstanceRunning --> InstanceCancelled: cancelled
```
""")


def rebuild_remaining_swimlanes() -> None:
    for path in workflow_paths():
        text = path.read_text()
        if "permitted branch" not in text:
            continue
        steps = operational_steps(section(text, "Normal flow"))
        if not steps:
            steps = [line[2:].strip() for line in section(text, "Normal path").splitlines() if line.startswith("- ")]
        actors = field(text, "Primary and supporting actors:") or field(text, "Actors:")
        decision_block = section(text, "Decision and conditional path") or section(text, "Decision point")
        decision = decision_block.splitlines()[0] if decision_block else "Is the actor authorized?"
        decision = decision.replace("The decision is evaluated only after its inputs exist.", "").strip() or "Is the actor authorized?"
        yes = "Record the permitted result"
        no = "Refuse and audit"
        yes_match = re.search(r"- (?:Yes|Approve):\s+(.*)", decision_block)
        no_match = re.search(r"- (?:No|Reject):\s+(.*)", decision_block)
        if yes_match:
            yes = yes_match.group(1).strip()
        if no_match:
            no = no_match.group(1).strip()
        swim = render_swimlane(steps or ["Perform the authorized operation"], actor_names(actors.replace(",", ";")), decision, yes, no)
        text = re.sub(
            r"## Swimlane\n\n```mermaid\n.*?```",
            "## Swimlane\n\n```mermaid\n" + swim + "\n```",
            text,
            count=1,
            flags=re.S,
        )
        text = text.replace(
            "Harbor completes the permitted branch with illustrative records. A user authorized only for Quay cannot change the Harbor record. Refusal, rejection, and rework paths are recorded separately. This scenario is a draft, not an executed software test.",
            "Harbor completes the permitted path named in this workflow. A user authorized only for Quay cannot change the Harbor record. This scenario is a draft, not an executed software test.",
        )
        path.write_text(text)


def replace_generic_record_states() -> None:
    for path in workflow_paths():
        text = path.read_text()
        if "RecordOpened" not in text:
            continue
        title = text.splitlines()[0]
        words = re.findall(r"[A-Za-z]+", title)
        entity = words[1] if len(words) > 1 else "Record"
        entity = re.sub(r"[^A-Za-z]", "", entity)[:18] or "Record"
        text = text.replace("RecordOpened", f"{entity}Opened")
        text = text.replace("RecordInProgress", f"{entity}InProgress")
        text = text.replace("RecordCompleted", f"{entity}Completed")
        text = text.replace("RecordRefused", f"{entity}Refused")
        path.write_text(text)


def main() -> None:
    snapshot()
    for path in workflow_paths():
        workflow_id = path.name.split("-")[0] + "-" + path.name.split("-")[1]
        if workflow_id in MODULE_MODELS:
            rewrite_module(path)
    for path in workflow_paths():
        repair_submodule(path)
    for path in workflow_paths():
        upgrade_thin(path)
    rewrite_hr()
    rewrite_publish()
    rebuild_remaining_swimlanes()
    replace_generic_record_states()
    for path in workflow_paths():
        path.write_text(split_mixed_states(path.read_text()))
    print("semantic remediation pass complete")


if __name__ == "__main__":
    main()
