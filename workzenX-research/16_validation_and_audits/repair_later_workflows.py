#!/usr/bin/env python3
"""Repair later Phase 5 workflows whose diagrams decided before the operational inputs."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WF = ROOT / "05_workflows"

TARGETS = [
    "XWF-0015", "XWF-0016", "XWF-0017", "XWF-0018", "XWF-0019", "XWF-0020", "XWF-0021",
    "XWF-0022", "XWF-0023", "XWF-0024", "WF-00149", "WF-00150", "WF-00151", "WF-00154",
    "WF-00155", "WF-00156", "WF-00157", "WF-00158", "WF-00159", "WF-00160", "WF-00161",
    "WF-00162", "WF-00163", "WF-00164", "WF-00165", "WF-00166",
]


def safe(label: str, limit: int = 68) -> str:
    text = re.sub(r"[\[\]{}|]", " ", label)
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def field(text: str, label: str) -> str:
    match = re.search(rf"^{re.escape(label)}:\s*(.*)$", text, re.M)
    return match.group(1).strip() if match else ""


def section(text: str, title: str) -> str:
    match = re.search(rf"## {re.escape(title)}\n\n(.*?)(?:\n## |\Z)", text, re.S)
    return match.group(1).strip() if match else ""


def steps_of(text: str) -> list[str]:
    return re.findall(r"^\d+\.\s+(.*)$", section(text, "Normal flow"), re.M)


def decision_of(text: str) -> tuple[str, str, str]:
    block = section(text, "Decision and conditional path")
    lines = [line.strip() for line in block.splitlines() if line.strip()]
    question = lines[0] if lines else "Is the requested action permitted?"
    yes = "Continue the permitted path"
    no = "Take the alternative permitted path"
    for line in lines[1:]:
        if line.lower().startswith("yes:"):
            yes = line.split(":", 1)[1].strip()
        if line.lower().startswith("no:"):
            no = line.split(":", 1)[1].strip()
    return question, yes, no


def actors_of(text: str) -> list[str]:
    raw = field(text, "Primary and supporting actors")
    parts = re.split(r"\s+and\s+|,\s*", raw)
    return [part.strip() for part in parts if part.strip()] or ["Authorized user"]


OVERRIDES = {
    "WF-00150": {
        "decision": "Is a hotel folio required to store this accounting invoice?",
        "yes": "Refuse only if a later approved policy requires a folio. No such policy is approved in this draft.",
        "no": "Store INV-10 without a folio reference",
        "approval": "Approval is not applicable to issuing a standalone accounting invoice. Period close authority is specified separately.",
        "states": ["Draft", "Issued", "PartiallyPaid"],
    },
    "WF-00156": {
        "steps": ["Enroll member Asha", "Check membership access", "Suspend the membership when suspension is requested", "Check access again after suspension"],
        "decision": "Is the membership active at the time of the access check?",
        "yes": "Allow access",
        "no": "Refuse access and retain membership history",
        "approval": "Suspension and reinstatement require manager authority. An ordinary access check does not require a separate approval.",
        "states": ["Active", "Suspended"],
    },
    "WF-00157": {
        "steps": ["Configure whether this business requires approval for the document type", "Requester submits the document", "Determine the approval path for this business"],
        "decision": "Is approval configured for this business, and if so did the approver approve or reject?",
        "yes": "Approved document proceeds",
        "no": "If approval is not configured, use the configured path without approval. If the approver rejects, return the document with a reason.",
        "approval": "When approval is configured, approval and rejection are alternative outcomes. When approval is not configured, approval is not applicable for that business document type.",
        "states": ["Draft", "Submitted", "Approved"],
        "extra_state": "Submitted --> Rejected: rejected with reason",
    },
    "WF-00158": {
        "steps": ["Create draft requisition RQ-10", "Submit RQ-10", "Approver decides the submitted requisition"],
        "decision": "Did the approver approve RQ-10?",
        "yes": "Post the purchase order and receive goods within the ordered quantity",
        "no": "Return the rejected document with its reason",
        "approval": "Approval and rejection are alternative outcomes. Rejection requires a reason. Posting is not itself approval.",
        "states": ["Draft", "Submitted", "Approved", "Posted", "Received"],
        "extra_state": "Submitted --> Rejected: rejected with reason",
    },
    "WF-00161": {
        "steps": ["Record PAY-10", "Send the provider request", "Store the provider result"],
        "decision": "Did the provider succeed?",
        "yes": "Mark PAY-10 captured. A later refund is a separate action against the captured payment.",
        "no": "Leave PAY-10 failed or pending and do not mark it captured",
        "approval": "Refund may require supervisor authority. Capture does not require approval.",
        "states": ["Requested", "PendingProvider", "Captured"],
        "extra_state": "Captured --> Refunded: refund authorized",
    },
    "WF-00163": {
        "steps": ["Issue INV-10", "Prepare the related journal", "Check whether the accounting period is open"],
        "decision": "Is accounting period P-12 open?",
        "yes": "Post the journal",
        "no": "Refuse the post and keep the period closed",
        "approval": "Period close and reopening require controller authority. Ordinary journal post does not require a second approval.",
        "states": ["InvoiceDraft", "InvoiceIssued"],
        "extra": "Journal and period are separate entities. Journal: prepared -> posted or refused. Period: open -> closed.",
    },
    "WF-00149": {
        "approval": "Approval is not applicable to opening service, seating a table, or sending a kitchen ticket. Voiding a sent ticket may require manager authority.",
    },
    "XWF-0017": {
        "states": ["FindingOpen", "FindingReferred"],
        "extra": "Housekeeping task remains open. Work order, when created, moves created -> assigned. Those states are not appended to the finding lifecycle.",
    },
    "XWF-0015": {
        "approval": "Approval is not applicable to recording a receipt. Receipt quantity cannot exceed the posted order.",
        "states": ["Posted", "Received"],
        "extra": "Stock balance changes only when inventory is active. Stock states are not appended to the purchase-order lifecycle.",
    },
    "XWF-0023": {
        "states": ["FolioBalanceOpen", "FolioReduced"],
        "extra": "Payment states remain on the payment: requested -> captured or failed. Folio reduction occurs only after capture.",
    },
}


def render(path: Path) -> str:
    text = path.read_text()
    workflow_id = path.name.split("-")[0] + "-" + path.name.split("-")[1]
    title = text.splitlines()[0].lstrip("# ").strip()
    override = OVERRIDES.get(workflow_id, {})
    steps = override.get("steps") or steps_of(text)
    question, yes, no = decision_of(text)
    question = override.get("decision", question)
    yes = override.get("yes", yes)
    no = override.get("no", no)
    actors = field(text, "Primary and supporting actors")
    actor_list = actors_of(text)
    approval = override.get("approval") or section(text, "Approval and rejection")
    if "Approval is used only when" in approval:
        approval = (
            "Approval is not applicable unless the owning specification names an approval decision for this process. "
            "Where the specification names approval or rejection, those outcomes are alternative branches."
        )
    states = override.get("states")
    if not states:
        raw = section(text, "Entity state transitions")
        states = [part.strip() for part in raw.split("->") if part.strip()]
    lines = [
        f"# {title}",
        "",
        "Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.",
        f"Workflow type: {field(text, 'Workflow type')}",
        f"Business objective: {field(text, 'Business objective')}",
        f"Primary and supporting actors: {actors}",
        f"Trigger: {field(text, 'Trigger')}",
        "Preconditions: The owning business is selected, the actor is authorized, required master data exists, and the module is active for that business.",
        "",
        "## Normal flow",
        "",
    ]
    for index, step in enumerate(steps, start=1):
        lines.append(f"{index}. {step}")
    lines += [
        "",
        "## Decision and conditional path",
        "",
        f"The decision is evaluated after the operational inputs exist. {question}",
        f"- Yes: {yes}",
        f"- No: {no}",
        "- Refusal for wrong business, missing permission, or failed validation is a separate exception path.",
        "",
        "## Alternative flow",
        "",
        "The actor may stop before commit and leave records unchanged. A valid no branch is an operational outcome, not an authorization failure.",
        "",
        "## Exception flow",
        "",
        section(text, "Exception flow") or "Wrong business, missing permission, inactive required module, or failed validation is refused and audited.",
        "",
        "## Approval and rejection",
        "",
        approval,
        "",
        "## Business rules",
        "",
        section(text, "Business rules") or "Unresolved policies remain proposed.",
        "",
        "## Entity state transitions",
        "",
        " -> ".join(states) + ". " + override.get("extra", "Transitions stay on the entity named by this workflow."),
        "",
        "## Postconditions",
        "",
        section(text, "Postconditions"),
        "",
        "## Related functional requirements",
        "",
        section(text, "Related functional requirements"),
        "",
        "## Expected outcome",
        "",
        section(text, "Expected outcome"),
        "",
        "## Acceptance scenario",
        "",
        "Harbor exercises both the yes branch and the no branch with illustrative records. A Quay-only user cannot change the Harbor record. This is a draft scenario, not an executed software test.",
        "",
        "## Flowchart",
        "",
        "```mermaid",
        "flowchart TD",
        "  Start[Start in the authorized business]",
    ]
    for index, step in enumerate(steps, start=1):
        lines.append(f"  S{index}[{safe(step)}]")
    lines += [
        f"  D{{{safe(question, 60)}}}",
        f"  YesPath[{safe(yes)}]",
        f"  NoPath[{safe(no)}]",
        "  X[Refuse an unauthorized or invalid request and audit]",
        "  End[Record the branch result and audit]",
        "  Start --> S1",
    ]
    for index in range(1, len(steps)):
        lines.append(f"  S{index} --> S{index + 1}")
    lines += [
        f"  S{len(steps)} --> D",
        "  D -->|Yes| YesPath",
        "  D -->|No| NoPath",
        "  YesPath --> End",
        "  NoPath --> End",
        "  S1 -->|Wrong business or missing permission| X",
        "```",
        "",
        "## Swimlane",
        "",
        "```mermaid",
        "flowchart LR",
    ]
    for index, actor in enumerate(actor_list[:3]):
        step = steps[min(index, len(steps) - 1)]
        lines.append(f"  subgraph Lane{index}[{safe(actor, 32)}]")
        lines.append(f"    A{index}[{safe(step)}]")
        lines.append("  end")
    lines += [
        "  subgraph Control[Business control]",
        f"    Decide[{safe(question, 48)}]",
        "  end",
        "  A0 --> Decide",
        "  Decide -->|yes| YesResult[Yes branch recorded]",
        "  Decide -->|no| NoResult[No branch recorded]",
        "```",
        "",
        "## State diagram",
        "",
        "```mermaid",
        "stateDiagram-v2",
        f"  [*] --> {re.sub(r'[^A-Za-z0-9]', '', states[0]) or 'StartState'}",
    ]
    ids = [re.sub(r"[^A-Za-z0-9]", "", state) or f"State{index}" for index, state in enumerate(states)]
    for left, right in zip(ids, ids[1:]):
        lines.append(f"  {left} --> {right}: permitted transition")
    if override.get("extra_state"):
        lines.append("  " + override["extra_state"])
    lines += [f"  {ids[-1]} --> [*]", "```", ""]
    return "\n".join(lines)


def main() -> None:
    for workflow_id in TARGETS:
        path = next(WF.rglob(workflow_id + "*.md"))
        path.write_text(render(path))
    print(f"repaired {len(TARGETS)} later workflows")


if __name__ == "__main__":
    main()
