#!/usr/bin/env python3
"""Second-pass semantic refinement of rewritten Phase 5 workflows."""

from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "04_module_specifications"
WF = ROOT / "05_workflows"
DATA = ROOT / "data"


def section(text: str, title: str) -> str:
    match = re.search(rf"## {re.escape(title)}\n\n(.*?)(?:\n## |\Z)", text, re.S)
    return match.group(1).strip() if match else ""


def safe(label: str, limit: int = 70) -> str:
    text = re.sub(r"[\[\]{}|]", " ", label)
    text = re.sub(r"\s+", " ", text).strip().replace('"', "'")
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def sentences(text: str) -> list[str]:
    parts = [part.strip() for part in re.split(r"(?<=\.)\s+", text.strip()) if part.strip()]
    return parts


def load_sub(submodule_id: str) -> dict:
    path = next((SPEC / "submodules").glob(f"{submodule_id}-*.md"))
    text = path.read_text()
    return {
        "id": submodule_id,
        "title": path.read_text().splitlines()[0].lstrip("# "),
        "actors": section(text, "Actors and responsibilities"),
        "logic": section(text, "Business processing logic"),
        "validation": section(text, "Validation requirements"),
        "states": section(text, "Statuses and state transitions"),
        "approval": section(text, "Approval and rejection mechanisms"),
        "exceptions": section(text, "Exception handling"),
        "trigger": section(text, "Preconditions and triggers"),
        "rules": [line[2:] for line in text.splitlines() if line.startswith("- BR-")],
        "requirements": re.findall(r"FR-\d{6}", section(text, "Functional requirements")),
    }


def actor_names(actors: str) -> list[str]:
    names = []
    for part in re.split(r"\.\s+", actors):
        words = part.split()
        if words:
            names.append(words[0] if words[0][0].isupper() else " ".join(words[:2]))
    # Prefer the leading role words already used in the specification sentence.
    roles = []
    for part in re.split(r"\.\s+", actors):
        match = re.match(r"([A-Z][A-Za-z\- ]+?)(?:\s+(?:records|reviews|creates|maintains|opens|books|schedules|assigns|sets|publishes|uses|inspects|raises|plans|imports|runs|connects|submits|monitors|grants|encodes|maintains|operates|completes|marks|takes|adds|holds|confirms|registers|links|retires|enrolls|renews|suspends|encodes|issues|posts|closes|enters|checks))", part)
        roles.append(match.group(1).strip() if match else part.split(" ")[0])
    cleaned = []
    for role in roles:
        if role and role not in cleaned:
            cleaned.append(role)
    return cleaned or ["Authorized user"]


def render(model: dict) -> str:
    steps = model["steps"]
    lines = [
        f"# {model['id']} {model['name']}",
        "",
        "Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.",
        f"Workflow type: {model['type']}",
        f"Business objective: {model['objective']}",
        f"Primary and supporting actors: {model['actors']}",
        f"Trigger: {model['trigger']}",
        f"Preconditions: {model['preconditions']}",
        "",
        "## Normal flow",
        "",
    ]
    for index, step in enumerate(steps, start=1):
        lines.append(f"{index}. {step}")
    lines += ["", "## Decision and conditional path", "", model["decision_intro"], ""]
    for branch in model["branches"]:
        lines.append(f"- {branch}")
    lines += [
        "",
        "## Alternative flow",
        "",
        model["alternative"],
        "",
        "## Exception flow",
        "",
        model["exception"],
        "",
        "## Approval and rejection",
        "",
        model["approval"],
        "",
        "## Business rules",
        "",
    ]
    for rule in model["rules"]:
        lines.append(f"- {rule}")
    lines += [
        "",
        "## Entity state transitions",
        "",
        model["state_summary"],
        "",
        "## Related processes",
        "",
        model["related"],
        "",
        "## Postconditions",
        "",
        model["postconditions"],
        "",
        "## Related functional requirements",
        "",
        model["requirements"],
        "",
        "## Expected outcome",
        "",
        model["outcome"],
        "",
        "## Acceptance scenario",
        "",
        "Harbor completes the permitted branch with illustrative records. A user authorized only for Quay cannot change the Harbor record. Refusal, rejection, and rework paths are recorded separately. This scenario is a draft, not an executed software test.",
        "",
        "## Flowchart",
        "",
        "```mermaid",
        "flowchart TD",
        *model["flowchart"],
        "```",
        "",
        "## Swimlane",
        "",
        "```mermaid",
        "flowchart LR",
        *model["swimlane"],
        "```",
        "",
        "## State diagram",
        "",
        "```mermaid",
        "stateDiagram-v2",
        *model["state_diagram"],
        "```",
        "",
    ]
    if model.get("extra"):
        lines.append(model["extra"])
        lines.append("")
    return "\n".join(lines)


def linear_flow(steps: list[str], decision: str, yes: str, no: str, decision_after: int) -> list[str]:
    lines = ["  Start[Start in the authorized business]"]
    for index, step in enumerate(steps, start=1):
        lines.append(f"  S{index}[{safe(step)}]")
    lines += [
        f"  D{{{safe(decision, 62)}}}",
        f"  YesPath[{safe(yes)}]",
        f"  NoPath[{safe(no)}]",
        "  End[Record the branch result and audit]",
        "  Start --> S1",
    ]
    after = max(1, min(decision_after, len(steps)))
    for index in range(1, after):
        lines.append(f"  S{index} --> S{index + 1}")
    lines.append(f"  S{after} --> D")
    lines.append("  D -->|Yes| YesPath")
    lines.append("  D -->|No| NoPath")
    # Remaining steps belong on the yes path only when they occur after the decision.
    if after < len(steps):
        lines.append("  YesPath --> S" + str(after + 1))
        for index in range(after + 1, len(steps)):
            lines.append(f"  S{index} --> S{index + 1}")
        lines.append(f"  S{len(steps)} --> End")
    else:
        lines.append("  YesPath --> End")
    lines.append("  NoPath --> End")
    return lines


def approval_flow(steps: list[str], approve: str, reject: str) -> list[str]:
    lines = ["  Start[Start in the authorized business]"]
    for index, step in enumerate(steps, start=1):
        lines.append(f"  S{index}[{safe(step)}]")
    lines += [
        "  D{Approve or reject}",
        f"  Approve[{safe(approve)}]",
        f"  Reject[{safe(reject)}]",
        "  X[Refuse an invalid or unauthorized decision and audit]",
        "  End[Record the decision and audit]",
        "  Start --> S1",
    ]
    for index in range(1, len(steps)):
        lines.append(f"  S{index} --> S{index + 1}")
    lines += [
        f"  S{len(steps)} --> D",
        "  D -->|Approve| Approve",
        "  D -->|Reject with reason| Reject",
        "  D -->|Invalid decision| X",
        "  Approve --> End",
        "  Reject --> End",
    ]
    return lines


def swim(actors: list[str], steps: list[str], decision: str) -> list[str]:
    lanes = actors[:3]
    lines = []
    for lane_index, lane in enumerate(lanes):
        lines.append(f"  subgraph Lane{lane_index}[{safe(lane, 36)}]")
        owned = [step for index, step in enumerate(steps) if index % len(lanes) == lane_index]
        if not owned:
            owned = [steps[0]]
        for step_index, step in enumerate(owned, start=1):
            lines.append(f"    L{lane_index}_{step_index}[{safe(step)}]")
        lines.append("  end")
    lines += [
        "  subgraph Control[Business control]",
        f"    Decide[{safe(decision, 52)}]",
        "    Refuse[Refuse and audit]",
        "  end",
    ]
    first = "L0_1"
    lines.append(f"  {first} --> Decide")
    lines.append("  Decide -->|permitted branch| Done[Branch result recorded]")
    lines.append("  Decide -->|refused| Refuse")
    # Keep later operational steps visible in sequence inside their lanes.
    for lane_index, lane in enumerate(lanes):
        owned_count = len([step for index, step in enumerate(steps) if index % len(lanes) == lane_index]) or 1
        for step_index in range(1, owned_count):
            lines.append(f"  L{lane_index}_{step_index} --> L{lane_index}_{step_index + 1}")
    return lines


def states_from(summary: str, transitions: list[tuple[str, str, str]]) -> list[str]:
    lines = [f"  [*] --> {transitions[0][0]}"]
    for source, target, label in transitions:
        lines.append(f"  {source} --> {target}: {safe(label, 40)}")
    lines.append(f"  {transitions[-1][1]} --> [*]")
    return lines


SCOPED = {
    "WF-00115": {
        "name": "Recipe maintenance",
        "actors": "Chef maintains a recipe reference for an authorized outlet.",
        "trigger": "The chef saves a recipe reference for a menu item.",
        "steps": ["Select the outlet and menu item", "Enter the recipe ingredients", "Save the recipe reference as draft or active"],
        "decision": "Are business and menu-item identity present?",
        "yes": "Store the recipe reference for this business",
        "no": "Refuse the save and audit it",
        "approval": "Approval is not applicable to recipe maintenance. The specification does not require an approver to save a recipe reference. FSEED-087 remains unresolved.",
        "exception": "Missing item or wrong business is refused.",
        "states": [("RecipeDraft", "RecipeActive", "activated"), ("RecipeActive", "RecipeDraft", "returned to draft")],
        "state_summary": "Recipe: draft -> active. Cost, waste, room-service, and minibar records are separate entities.",
        "requirements": "FR-000407",
        "related": "Food costing is WF-00167. Waste recording is WF-00168. Room-service orders are WF-00169. Minibar postings are WF-00170.",
    },
    "WF-00167": {
        "name": "Food cost recording",
        "actors": "Cost clerk records an intended food-cost amount.",
        "trigger": "The cost clerk records an intended food cost for a menu item.",
        "steps": ["Select the menu item", "Enter the intended food-cost amount", "Store the intended amount"],
        "decision": "Is the food-cost amount present and non-negative?",
        "yes": "Store the intended food-cost amount",
        "no": "Refuse a missing or negative amount",
        "approval": "Approval is not applicable. No costing method or approval threshold is approved. FSEED for food cost remains unresolved.",
        "exception": "Negative cost, missing item, and wrong business are refused.",
        "states": [("FoodCostUnrecorded", "FoodCostRecorded", "amount stored")],
        "state_summary": "Food-cost record: unrecorded -> recorded. This is not a recipe state.",
        "requirements": "FR-000408",
        "related": "Recipe maintenance is WF-00115. The stored amount is not an approved costing method.",
    },
    "WF-00168": {
        "name": "Outlet waste recording",
        "actors": "Manager records outlet waste. A configured quantity may require manager authority.",
        "trigger": "A waste quantity is recorded for the outlet.",
        "steps": ["Select the outlet and item", "Enter the waste quantity", "Submit the waste record"],
        "decision": "Does the waste quantity exceed the configured manager threshold?",
        "yes": "Hold the waste record for manager authority",
        "no": "Record the waste for the outlet",
        "approval": "Waste above a configured quantity may require manager authority. No quantity threshold is approved, so the threshold remains proposed configuration.",
        "exception": "Missing item, missing quantity, and wrong business are refused.",
        "states": [("WasteDraft", "WasteRecorded", "accepted"), ("WasteDraft", "WasteAwaitingAuthority", "threshold exceeded")],
        "state_summary": "Waste record: draft -> recorded, or draft -> awaiting authority. FSEED-082 remains unresolved.",
        "requirements": "FR-000409",
        "related": "Waste recording is independent of recipe maintenance and table service.",
    },
    "WF-00169": {
        "name": "Room-service order",
        "actors": "Manager or server records a room-service order.",
        "trigger": "A room-service order is placed.",
        "steps": ["Capture the room reference and items", "Open the room-service order", "Mark the order delivered when service is complete"],
        "decision": "Are the room reference and items present for this business?",
        "yes": "Open the room-service order",
        "no": "Refuse the order and audit it",
        "approval": "Approval is not applicable to opening a room-service order. The specification does not name an approval step. FSEED-090 remains unresolved.",
        "exception": "Missing item, missing room reference, and wrong business are refused.",
        "states": [("RoomServiceOpen", "RoomServiceDelivered", "delivered")],
        "state_summary": "Room-service order: open -> delivered. Hotel PMS is not required; the room reference may be stored without a stay record.",
        "requirements": "FR-000410",
        "related": "Room service is independent of table seating and minibar posting.",
    },
    "WF-00170": {
        "name": "Minibar posting",
        "actors": "Manager records a minibar posting as an outlet charge reference.",
        "trigger": "A minibar consumption is posted.",
        "steps": ["Identify the room or outlet reference", "Enter the minibar items", "Record the minibar posting"],
        "decision": "Are the item and business identity present?",
        "yes": "Record the minibar posting",
        "no": "Refuse the posting and audit it",
        "approval": "Approval is not applicable to recording a minibar posting. The specification does not name an approval step. FSEED-091 remains unresolved.",
        "exception": "Missing item and wrong business are refused.",
        "states": [("MinibarUnposted", "MinibarPosted", "posting recorded")],
        "state_summary": "Minibar posting: unposted -> posted. The posting does not change recipe or waste states.",
        "requirements": "FR-000411",
        "related": "Minibar posting is independent of room-service delivery and recipe maintenance.",
    },
}


def approval_model(workflow_id: str, name: str, spec: dict, steps: list[str], requirements: str) -> dict:
    actors = spec["actors"]
    return base_model(
        workflow_id,
        name,
        "submodule",
        f"Decide a submitted record for one authorized business.",
        actors,
        spec["trigger"],
        steps,
        "After the submitted record is opened, does the authorized approver approve or reject it?",
        [
            "Approve: the record proceeds on the approved path.",
            "Reject: a reason is required and the record returns to the requester. Rejection is not performed after approval.",
            "Invalid: self-approval, missing reason, wrong business, or a record that is not submitted is refused.",
        ],
        spec["approval"],
        spec["exceptions"],
        [("Submitted", "Approved", "approved"), ("Submitted", "Rejected", "rejected with reason")],
        "Submitted -> approved, or submitted -> rejected. These are alternative outcomes.",
        requirements,
        "Approval and rejection are alternative decisions on the same submitted record.",
        approval_flow_needed=True,
    )


def base_model(workflow_id, name, wtype, objective, actors, trigger, steps, decision, branches, approval, exception, transitions, state_summary, requirements, related, approval_flow_needed=False, decision_after=None, yes="Continue the permitted path", no="Take the alternative permitted path", rules=None):
    actor_list = actor_names(actors)
    if approval_flow_needed:
        flow = approval_flow(steps, branches[0], branches[1])
    else:
        flow = linear_flow(steps, decision, yes, no, decision_after or len(steps))
    diagram = states_from(state_summary, transitions)
    return {
        "id": workflow_id,
        "name": name,
        "type": wtype,
        "objective": objective,
        "actors": actors,
        "trigger": trigger,
        "preconditions": "The owning module is active for the selected business, required master data exists, and the actor holds the business permission.",
        "steps": steps,
        "decision_intro": f"The decision is evaluated only after its inputs exist. {decision}",
        "branches": branches,
        "alternative": "The actor may stop before commit and leave the record unchanged. A valid alternative outcome follows its own branch and is not a later step of the normal completion path.",
        "exception": exception or "Wrong business, missing permission, or failed validation is refused and audited.",
        "approval": approval or "Approval is not applicable because the owning specification does not name an approval decision for this process.",
        "rules": rules or ["Unresolved policies in the owning specification remain proposed."],
        "state_summary": state_summary,
        "related": related,
        "postconditions": "The branch result and audit entry exist. Records of other businesses are unchanged.",
        "requirements": requirements,
        "outcome": f"{name} reaches the outcome of the branch that was actually taken.",
        "flowchart": flow,
        "swimlane": swim(actor_list, steps, decision),
        "state_diagram": diagram,
    }


def write(folder: str, filename: str, model: dict) -> None:
    (WF / folder / filename).write_text(render(model))


def refine_scoped() -> None:
    for workflow_id, scoped in SCOPED.items():
        model = base_model(
            workflow_id,
            scoped["name"],
            "submodule",
            scoped["name"],
            scoped["actors"],
            scoped["trigger"],
            scoped["steps"],
            scoped["decision"],
            [f"Yes: {scoped['yes']}.", f"No: {scoped['no']}."],
            scoped["approval"],
            scoped["exception"],
            scoped["states"],
            scoped["state_summary"],
            scoped["requirements"],
            scoped["related"],
            yes=scoped["yes"],
            no=scoped["no"],
            decision_after=2,
        )
        sub = "SUB-0086"
        write("submodule_workflows", f"{workflow_id}-{sub}.md", model)


def refine_approval_workflows() -> None:
    cases = {
        "WF-00102": ("Procurement approval", "SUB-0063", ["Open the submitted procurement document", "Confirm the approver is authorized and is not the creator"], "FR-000279 FR-000292"),
        "WF-00096": ("Expense report approval", "SUB-0057", ["Claimant creates the expense report and adds lines", "Claimant submits the report", "Approver opens the submitted report"], "FR-000307 FR-000323 FR-000324 FR-000325 FR-000326"),
    }
    # Expense workflow keeps creation and approval in one submodule process, with approval as a later decision.
    spec = load_sub("SUB-0057")
    model = base_model(
        "WF-00096",
        "Expense report submission and approval",
        "submodule",
        "Submit an expense report and record approval or rejection.",
        spec["actors"],
        spec["trigger"],
        ["Create the draft expense report", "Add expense lines and receipt references", "Submit the report", "Approver opens the submitted report"],
        "After submission, does the approver approve or reject the report?",
        [
            "Approve: the report becomes approved and may later be marked ready for reimbursement.",
            "Reject: a reason is required and the report returns to the claimant.",
            "Invalid: empty report, self-approval, missing rejection reason, or wrong business is refused.",
        ],
        spec["approval"],
        spec["exceptions"],
        [("Draft", "Submitted", "submitted"), ("Submitted", "Approved", "approved"), ("Submitted", "Rejected", "rejected"), ("Approved", "ReadyForReimbursement", "marked ready")],
        "Expense report: draft -> submitted -> approved or rejected. Approved -> ready for reimbursement. Rejection is not a successor of approval.",
        " ".join(spec["requirements"]),
        "Reimbursement readiness is available only after approval.",
        approval_flow_needed=True,
        rules=spec["rules"],
    )
    write("submodule_workflows", "WF-00096-SUB-0057.md", model)
    spec = load_sub("SUB-0063")
    model = approval_model(
        "WF-00102",
        "Procurement approval",
        spec,
        ["Open the submitted procurement document", "Confirm the approver is authorized and is not the creator"],
        "FR-000279 FR-000292",
    )
    model["rules"] = spec["rules"]
    write("submodule_workflows", "WF-00102-SUB-0063.md", model)


def logic_steps(logic: str) -> list[str]:
    steps = sentences(logic)
    return steps[:5] or ["Perform the specified operation"]


def refine_remaining_generated() -> None:
    rows = list(csv.DictReader((DATA / "workflows.csv").open()))
    skip = set(SCOPED) | {"WF-00102", "WF-00096"}
    for row in rows:
        if row["workflow_type"] != "submodule" or row["workflow_id"] in skip:
            continue
        path = next(WF.rglob(f"{row['workflow_id']}-*.md"), None)
        if not path or "corrected after external semantic audit" not in path.read_text():
            continue
        spec = load_sub(row["submodule_id"])
        steps = logic_steps(spec["logic"])
        approval = spec["approval"]
        needs_approval = bool(re.search(r"approv|reject|authority|release", approval, re.I)) and "does not require approval" not in approval.lower()
        decision = spec["validation"].split(".")[0] if spec["validation"] else "Are the required inputs present?"
        branches = [
            f"Yes: {steps[-1]}.",
            "No: refuse the operation and audit the refusal.",
        ]
        if needs_approval:
            branches.append("Where the specification names approval or rejection, those outcomes are decided after the submitted record exists and are not sequential steps.")
        transitions = [("Opened", "Completed", "permitted completion")]
        # Use the first status sentence only, so unrelated entities are not chained.
        first_state = spec["states"].split(".")[0]
        labels = [bit.strip() for bit in re.split(r",| or ", first_state) if bit.strip()]
        if len(labels) >= 2:
            ids = []
            for label in labels:
                ident = "".join(word[:1].upper() + word[1:] for word in re.findall(r"[A-Za-z0-9]+", label))[:28] or "State"
                ids.append(ident)
            transitions = [(ids[index], ids[index + 1], "permitted transition") for index in range(len(ids) - 1)]
            transitions.append((ids[0], ids[-1], "alternative outcome where specified"))
        model = base_model(
            row["workflow_id"],
            row["workflow_name"],
            "submodule",
            spec["logic"],
            spec["actors"],
            spec["trigger"],
            steps,
            decision,
            branches,
            approval if approval else "Approval is not applicable because the specification does not name an approval decision.",
            spec["exceptions"],
            transitions,
            first_state + ". Other entity states in this submodule are not appended to this lifecycle.",
            " ".join(spec["requirements"]),
            "Independent triggers in this submodule are separate starts of this process or of a split workflow, not later steps after completion.",
            decision_after=1,
            yes=steps[-1],
            no="Refuse and leave the record unchanged",
            rules=spec["rules"],
        )
        if needs_approval and re.search(r"approve or reject|rejection", spec["logic"] + " " + approval, re.I):
            model = base_model(
                row["workflow_id"],
                row["workflow_name"],
                "submodule",
                spec["logic"],
                spec["actors"],
                spec["trigger"],
                steps[:-1] or steps,
                "After the record is ready for decision, does the authorized actor approve or reject it?",
                [
                    "Approve: record the approval and continue the permitted path.",
                    "Reject: require a reason and return the record. Rejection is not a step after approval.",
                    "Invalid decision, wrong business, or self-approval is refused.",
                ],
                approval,
                spec["exceptions"],
                [("Submitted", "Approved", "approved"), ("Submitted", "Rejected", "rejected")],
                "The decided record moves from submitted to approved or rejected.",
                " ".join(spec["requirements"]),
                "Approval and rejection are alternative outcomes.",
                approval_flow_needed=True,
                rules=spec["rules"],
            )
        write("submodule_workflows", path.name, model)


def refine_modules() -> None:
    journeys = {
        "MOD-007": (["Map the channel product", "Prepare rates, availability, and restrictions", "Send the publication when a connection exists", "Store success or failure"], "Did the channel publication succeed?", "Keep the successful published values", "Record the failure and keep the last successful values", "A bulk update may require distribution-manager authority. An ordinary single update does not require approval."),
        "MOD-008": (["Publish the booking widget", "Guest searches direct-booking availability", "Guest submits a booking request"], "Is reservation management active?", "Hand the request to reservation management", "Keep the request pending in direct booking", "Publishing a widget requires distribution authority. Guest submission does not require approval."),
        "MOD-009": (["Create the central reservation", "Guide missing booking data", "Confirm the reservation at the center"], "Is property handoff configured?", "Hand the reservation to the property business", "Keep the confirmed reservation at the center", "Cancellation after handoff may require supervisor authority."),
        "MOD-010": (["Set or upload the price set", "Submit the price set when approval is configured", "Release the approved prices"], "Is price approval configured and has the set been approved?", "Release the approved set to selling modules", "Leave the unreleased set unavailable to selling prices", "Approval applies only when the business configures price approval."),
        "MOD-011": (["Save a content draft", "Attach media references", "Publish an approved version"], "Does publication require publisher authority, and has it been given?", "Publish the version to the selected targets", "Leave the content as draft", "Publication may require publisher authority."),
        "MOD-012": (["Select source, product, and date", "Record the observed market rate", "Compare with the business rate when it exists", "Record the review outcome"], "Does the business have its own rate for the same product and date?", "Open a parity difference when the rates differ", "Record the comparison as unavailable", "Closing a parity difference may require analyst authority. A metasearch action is WF-00171."),
        "MOD-013": (["Create or update the customer profile", "Record a suspected duplicate when found", "Unify or keep profiles according to steward authority"], "Is unification requested and authorized?", "Keep one surviving profile and retain merged identifiers", "Leave the profiles separate", "Unification may require steward authority."),
        "MOD-014": (["Enroll the member", "Record points earned", "Submit an award claim"], "Is the claim accepted?", "Issue or redeem the award and reduce the balance", "Reject the claim and leave the balance unchanged", "Claim acceptance may require program-manager authority."),
        "MOD-015": (["Draft the guest message", "Send the message", "Record delivery status"], "Was delivery successful?", "Store the sent message", "Record delivery failure without marking the message sent", "Ordinary messages do not require approval. A bulk message may require supervisor authority. Wake-up calls are WF-00175."),
        "MOD-016": (["Capture the review or survey response", "Record a response", "Close or escalate the feedback"], "Does the complaint require escalation?", "Create the follow-up and keep the feedback open", "Close the reviewed feedback", "Closing an escalated complaint may require manager authority."),
        "MOD-017": (["Open the outlet service period", "Seat the table", "Send the kitchen ticket", "Mark the ticket prepared"], "Is the service period open and the table seated?", "Send and prepare the kitchen ticket", "Refuse seating or ticket send", "Voiding a sent ticket may require manager authority. Recipes, costing, waste, room service, and minibar are separate workflows."),
        "MOD-018": (["Open the outlet check", "Add active menu items", "Take payment or leave the check open"], "Is payment requested and valid?", "Record the payment against the check", "Leave the check open", "Void of a paid check may require manager authority. Menu maintenance is WF-00172."),
        "MOD-019": (["Book the dining reservation if capacity allows", "Modify time or party size when requested", "Seat the arrived party"], "Did the guest arrive?", "Seat the reservation", "Record cancellation or no-show as an alternative outcome", "Cancellation does not require approval in this draft. Deposit handling remains unresolved."),
        "MOD-020": (["Schedule the spa service", "Assign an eligible therapist", "Complete the appointment"], "Is the therapist free and eligible?", "Confirm the assignment", "Refuse the overlapping assignment", "Ordinary completion does not require approval. Cancellation is an alternative outcome."),
        "MOD-021": (["Select the course and tee time", "Book the open tee time", "Check the players in"], "Is the tee time open for that course?", "Confirm the booking", "Refuse a closed time or excess players", "Moving a booked group may require starter authority. Each course keeps its own tee sheet."),
        "MOD-022": (["Create the event inquiry", "Hold function space", "Confirm the event"], "Is the function space free for the requested time?", "Confirm the event and keep the hold", "Refuse the conflicting hold", "Confirmation may require manager authority. Contract and catering references remain unresolved seeds."),
        "MOD-027": (["Create the work order", "Prioritize and assign an eligible technician", "Start the work order", "Record labor and parts and complete the work"], "Was the work order started before completion?", "Complete the work order and release any room restriction when authorized", "Refuse completion and keep the work order open", "Ordinary completion does not require a separate approval. A room-release override requires supervisor authority."),
        "MOD-028": (["Register the asset", "Record location and condition", "Link the asset to a work order when required"], "Is the asset active in this business?", "Store the link or condition update", "Refuse a link to a retired asset", "Retirement requires asset-clerk authority. No accounting approval is specified."),
        "MOD-035": (["Maintain the training course", "Assign the course to a learner", "Record completion or identify overdue training"], "Is the assignment complete by the due date?", "Record completion", "Mark the open assignment overdue", "Waiving a required course may require manager authority."),
        "MOD-036": (["Maintain the billing account", "Create the draft invoice", "Issue the invoice", "Allocate a receipt"], "Does the receipt exceed the outstanding balance?", "Refuse the over-allocation", "Reduce the outstanding balance", "Issuing a credit note may require credit-controller authority. Journal and period close remain a separate accounting process."),
        "MOD-037": (["Create the expense report", "Submit the report", "Approver decides the submitted report"], "Did the approver approve the report?", "Mark the approved report ready for reimbursement when requested", "Return the rejected report with its reason", "Approval and rejection are the decision steps. Rejection requires a reason."),
        "MOD-038": (["Create the budget version", "Submit the version", "Approve or leave the version unapproved"], "Is the submitted version approved?", "Freeze the approved budget", "Keep the version unapproved and unavailable as the approved budget", "Approval is required before a version becomes the approved budget when approval is configured. Forecast revision is separate."),
        "MOD-039": (["Create the payment request", "Send the provider request when integration is active", "Record capture, decline, or failure"], "Did the provider capture the payment?", "Mark the payment captured", "Record decline or failure without marking the payment captured", "Refund may require supervisor authority. A void applies only before capture."),
        "MOD-040": (["Select the business report", "Confirm the requester's business scope", "Run the permitted report"], "Does the request stay inside the permitted business scope?", "Return the permitted business results", "Refuse a cross-business request that lacks consolidated access", "Publishing a shared definition may require report-owner authority. Consolidated access remains subject to proposed MBD-008."),
        "MOD-041": (["Create the requisition or purchase order", "Submit the document", "Approver approves or rejects", "Post and receive only after approval"], "Did the approver approve the submitted document?", "Post the order and receive goods within the ordered quantity", "Return the rejected document with its reason", "Approval and rejection are alternative decisions. Posting is not itself approval."),
        "MOD-042": (["Create the storeroom", "Record stock on hand", "Issue or transfer stock"], "Is the source quantity available?", "Post the issue or transfer", "Refuse an issue that exceeds stock on hand", "Variance adjustment requires supervisor authority. Stock count is WF-00177."),
        "MOD-043": (["Enroll the member for a term", "Check membership at the access point", "Renew, suspend, or reinstate when requested"], "Is the membership active?", "Allow access", "Refuse access for expired, suspended, or cancelled membership", "Suspension and reinstatement require manager authority."),
        "MOD-044": (["Record parking entry and create the ticket", "Record payment when payment is required", "Record exit"], "Is the ticket paid or configured as free?", "Close the ticket on exit", "Refuse exit until the required payment is recorded", "Fee waiver may require supervisor authority."),
        "MOD-045": (["Encode or issue the credential", "Grant the authorized access points", "Revoke access when required"], "Is the credential active and unrevoked?", "Allow the authorized access", "Refuse access after expiry or revocation", "Revocation of staff access may require supervisor authority. Wi-Fi grants are a separate guest-technology process."),
        "MOD-046": (["Record the occupancy-based energy mode", "Apply the configured mode", "Record a manual override when used"], "Is a manual override requested?", "Record the override and the authority used", "Keep the occupancy-based mode", "Manual override may require engineer authority. Sustainability readings are a separate process."),
        "MOD-047": (["Propose the casino and hospitality guest match", "Review a disputed or failed match", "Exchange only configured fields after confirmation"], "Is the match confirmed?", "Record the exchange result", "Store the failed match without creating a hospitality stay", "Confirming a disputed match may require supervisor authority."),
        "MOD-054": (["Configure the endpoint and field map", "Submit the exchange request", "Store success or failure"], "Did the exchange succeed?", "Store the successful result", "Store the failure and leave the calling transaction incomplete", "Endpoint configuration changes require administrator authority. Retry does not require a second approval."),
        "MOD-058": (["Confirm the provider connection", "Submit the authorization request", "Record the provider result"], "Did the provider succeed?", "Store the successful provider result", "Store decline or failure without marking the business payment captured", "Connection changes require administrator authority. A retry does not require a second approval."),
    }
    rows = {row["module_id"]: row for row in csv.DictReader((DATA / "workflows.csv").open()) if row["workflow_type"] == "module_end_to_end"}
    for module_id, journey in journeys.items():
        row = rows[module_id]
        steps, decision, yes, no, approval = journey
        children = []
        module_text = next(SPEC.glob(f"{module_id}-*.md")).read_text()
        for sub_id in re.findall(r"SUB-\d{4}", module_text):
            if (SPEC / "submodules").glob(f"{sub_id}-*.md"):
                children.append(load_sub(sub_id))
        rules = []
        requirements = []
        exceptions = []
        for child in children:
            rules.extend(child["rules"][:3])
            requirements.extend(child["requirements"])
            if child["exceptions"]:
                exceptions.append(child["exceptions"])
        approval_needed = module_id in {"MOD-037", "MOD-041"}
        model = base_model(
            row["workflow_id"],
            row["workflow_name"],
            "module_end_to_end",
            section(module_text, "Module overview").split("\n")[0],
            "; ".join(child["actors"] for child in children),
            children[0]["trigger"],
            steps,
            decision,
            [f"Yes: {yes}.", f"No: {no}.", "A refusal for missing authority is separate from a valid no branch."],
            approval,
            " ".join(exceptions) or "Wrong business, missing permission, or failed validation is refused and audited.",
            [("InProgress", "Completed", "yes branch"), ("InProgress", "AlternativeOutcome", "no branch")],
            "The primary business record moves from in progress to the outcome of the branch taken. Unrelated entity states are not concatenated.",
            " ".join(dict.fromkeys(requirements)),
            "Standalone note: " + (section(module_text, "Standalone operation") or section(module_text, "Dependencies and standalone operation"))[:400],
            approval_flow_needed=approval_needed,
            decision_after=len(steps),
            yes=yes,
            no=no,
            rules=rules or ["Unresolved module policies remain proposed."],
        )
        # Approval modules still need the decision after submission inputs exist.
        if approval_needed:
            model["flowchart"] = approval_flow(steps[:2], yes, no)
            model["decision_intro"] = "The approval decision is evaluated only after the document has been submitted. Approve and reject are alternative outcomes."
        write("module_workflows", f"{row['workflow_id']}-{module_id}.md", model)


def main() -> None:
    refine_scoped()
    refine_approval_workflows()
    refine_remaining_generated()
    refine_modules()
    print("refined workflow semantics")


if __name__ == "__main__":
    main()
