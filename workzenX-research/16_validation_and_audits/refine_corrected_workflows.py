#!/usr/bin/env python3
"""Refine workflow order, swimlanes, and entity states after the structural pass."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WF_ROOT = ROOT / "05_workflows"


def paths() -> list[Path]:
    return sorted(list(WF_ROOT.rglob("WF-*.md")) + list(WF_ROOT.rglob("XWF-*.md")))


def section(text: str, heading: str) -> str:
    match = re.search(rf"## {re.escape(heading)}\n\n(.*?)(?:\n## |\Z)", text, re.S)
    return match.group(1).strip() if match else ""


def field(text: str, label: str) -> str:
    match = re.search(rf"^{re.escape(label)}\s*(.*)$", text, re.M)
    return match.group(1).strip() if match else ""


def label(text: str) -> str:
    cleaned = re.sub(r"[\[\]{}|]", " ", text)
    return re.sub(r"\s+", " ", cleaned).strip()[:90]


ROLE_WORDS = (
    "manager",
    "administrator",
    "operator",
    "staff",
    "clerk",
    "user",
    "agent",
    "supervisor",
    "approver",
    "attendant",
    "inspector",
    "technician",
    "employee",
    "guest",
    "server",
    "cashier",
    "starter",
    "chef",
    "analyst",
    "storekeeper",
    "designer",
    "runtime",
    "service",
)


def actor_names(actor_line: str) -> list[str]:
    names: list[str] = []
    for chunk in re.split(r"[.;]", actor_line.replace(",", ";")):
        words = chunk.strip().split()
        if not words:
            continue
        role: list[str] = []
        for word in words:
            bare = re.sub(r"[^A-Za-z]", "", word)
            if not bare:
                continue
            if bare.lower() in {"or", "and"}:
                if role:
                    break
                continue
            role.append(bare)
            if bare.lower() in ROLE_WORDS or len(role) >= 3:
                break
        name = " ".join(role).strip()
        if name and name not in names:
            names.append(name)
    return names[:5] or ["Authorized user"]


def assign(step: str, actors: list[str]) -> str:
    lowered = step.lower()
    hints = [
        ("seat", "server"),
        ("ticket", "kitchen"),
        ("clean", "attendant"),
        ("inspect", "inspector"),
        ("clock", "employee"),
        ("request leave", "employee"),
        ("approve", "approver"),
        ("decline", "approver"),
        ("reject", "approver"),
        ("payment", "cashier"),
        ("stock", "storekeeper"),
        ("publish", "manager"),
        ("guest", "guest"),
    ]
    for token, role in hints:
        if token in lowered:
            for actor in actors:
                if role in actor.lower():
                    return actor
    for actor in actors:
        if any(part.lower() in lowered for part in actor.split() if len(part) > 3):
            return actor
    return actors[0]


def flowchart_swimlane(text: str, actors: list[str]) -> str | None:
    match = re.search(r"## Flowchart\n\n```mermaid\nflowchart TD\n(.*?)```", text, re.S)
    if not match:
        return None
    chart = match.group(1)
    nodes = re.findall(r"^\s*([A-Za-z][A-Za-z0-9]*)(?:\[(.*?)\]|\{(.*?)\})", chart, re.M)
    edges = re.findall(r"([A-Za-z][A-Za-z0-9]*)\s*-->(?:\|([^|]+)\|)?\s*([A-Za-z][A-Za-z0-9]*)", chart)
    if not nodes:
        return None
    lanes: dict[str, list[str]] = {actor: [] for actor in actors}
    rendered: dict[str, str] = {}
    for node, box, diamond in nodes:
        caption = box or diamond or node
        if node in {"Start", "End", "X"} or node.startswith("D") or diamond:
            lane = "Decision"
        elif node in {"YesPath", "NoPath"}:
            lane = "Decision"
        else:
            lane = assign(caption, actors)
        lanes.setdefault(lane, [])
        shape = f"{node}{{{label(caption)}}}" if diamond or node.startswith("D") else f"{node}[{label(caption)}]"
        rendered[node] = shape
        lanes[lane].append(node)
    lines = ["flowchart LR"]
    for index, (lane, node_ids) in enumerate(lanes.items()):
        if not node_ids:
            continue
        lines.append(f"  subgraph Lane{index}[{label(lane)}]")
        for node_id in node_ids:
            lines.append(f"    {rendered[node_id]}")
        lines.append("  end")
    for source, edge_label, target in edges:
        if edge_label:
            lines.append(f"  {source} -->|{label(edge_label)}| {target}")
        else:
            lines.append(f"  {source} --> {target}")
    return "\n".join(lines)


def replace_swimlane(text: str, swim: str) -> str:
    if "## Swimlane" not in text:
        return text
    return re.sub(
        r"## Swimlane\n\n```mermaid\n.*?```",
        "## Swimlane\n\n```mermaid\n" + swim + "\n```",
        text,
        count=1,
        flags=re.S,
    )


def repair_follow_on(path: Path) -> None:
    text = path.read_text()
    if "Follow-on rule after a permitted result" not in text:
        return
    steps = []
    for line in section(text, "Normal flow").splitlines():
        match = re.match(r"\d+\.\s+(.*)", line.strip())
        if match:
            steps.append(match.group(1).strip())
    follow = ""
    found = re.search(r"Follow-on rule after a permitted result:\s*(.*)", text)
    if found:
        follow = found.group(1).strip().rstrip(".")
    required = "required business inputs"
    decision_line = section(text, "Decision and conditional path").splitlines()
    for line in decision_line:
        if line.startswith("Are the required inputs present:"):
            required = line.replace("Are the required inputs present:", "").strip().rstrip("?")
    outcome_step = None
    work_steps = []
    for step in steps:
        if re.search(r"store success or failure|record delivery status|record the provider result|store the failure", step, re.I):
            outcome_step = step
        else:
            work_steps.append(step)
    if not work_steps:
        work_steps = steps
    title = path.read_text().splitlines()[0]
    entity = re.sub(r"[^A-Za-z]", "", title.split(" ", 2)[1] if " " in title else "Record")[:16] or "Record"
    actors = field(text, "Primary and supporting actors:")
    validation = f"Are these inputs present: {required}?"
    lines = [
        "flowchart TD",
        "  Start[Start in the authorized business]",
        "  S0[Collect the required inputs]",
        f"  D1{{{label(validation)}}}",
        "  X[Refuse missing inputs, wrong business, or missing authority and audit]",
    ]
    previous = "D1"
    lines.append("  Start --> S0 --> D1")
    lines.append("  D1 -->|No| X")
    for index, step in enumerate(work_steps, start=1):
        lines.append(f"  S{index}[{label(step)}]")
        if index == 1:
            lines.append("  D1 -->|Yes| S1")
        else:
            lines.append(f"  S{index-1} --> S{index}")
        previous = f"S{index}"
    if outcome_step:
        lines.append("  D2{Did the operation succeed?}")
        lines.append("  YesPath[Keep the successful result]")
        lines.append(f"  NoPath[{label(follow or 'Record the failure and keep the last successful result')}]")
        lines.append("  End[Record the branch result and audit]")
        lines.append(f"  {previous} --> D2")
        lines.append("  D2 -->|Yes| YesPath --> End")
        lines.append("  D2 -->|No| NoPath --> End")
        decision_text = (
            f"The input decision is made after the required inputs are collected and before the operation is completed.\n\n"
            f"{validation}\n\n"
            "- No: refuse the operation and audit the refusal.\n"
            "- Yes: perform the operation.\n\n"
            "The outcome decision is made only after the operation result exists.\n\n"
            "- Success: keep the successful result.\n"
            f"- Failure: {follow or 'record the failure and keep the last successful result'}.\n"
        )
        states = f"""stateDiagram-v2
  [*] --> {entity}Draft
  {entity}Draft --> {entity}Submitted: operation sent
  {entity}Submitted --> {entity}Succeeded: successful result
  {entity}Submitted --> {entity}Failed: failed result
  {entity}Draft --> {entity}Refused: required inputs missing
  {entity}Succeeded --> [*]
  {entity}Failed --> [*]
  {entity}Refused --> [*]"""
    else:
        lines.append(f"  Done[{label(follow or 'Record the permitted result')}]")
        lines.append("  End[Record the branch result and audit]")
        lines.append(f"  {previous} --> Done --> End")
        decision_text = (
            f"The input decision is made after the required inputs are collected and before the operation is completed.\n\n"
            f"{validation}\n\n"
            "- No: refuse the operation and audit the refusal.\n"
            "- Yes: perform the listed operation.\n"
            f"- After a permitted result: {follow or 'record the permitted result'}.\n"
        )
        states = f"""stateDiagram-v2
  [*] --> {entity}Draft
  {entity}Draft --> {entity}Completed: required inputs present and operation accepted
  {entity}Draft --> {entity}Refused: required inputs missing or unauthorized
  {entity}Completed --> [*]
  {entity}Refused --> [*]"""
    text = re.sub(
        r"## Decision and conditional path\n\n.*?(?=\n## Alternative flow)",
        "## Decision and conditional path\n\n" + decision_text + "\n",
        text,
        count=1,
        flags=re.S,
    )
    text = re.sub(
        r"## Flowchart\n\n```mermaid\n.*?```",
        "## Flowchart\n\n```mermaid\n" + "\n".join(lines) + "\n```",
        text,
        count=1,
        flags=re.S,
    )
    text = re.sub(
        r"## State diagram\n\n```mermaid\n.*?```",
        "## State diagram\n\n```mermaid\n" + states + "\n```",
        text,
        count=1,
        flags=re.S,
    )
    swim = flowchart_swimlane(text, actor_names(actors))
    if swim:
        text = replace_swimlane(text, swim)
    path.write_text(text)


def fix_restaurant_module() -> None:
    path = next(WF_ROOT.rglob("WF-00126-MOD-017.md"))
    text = path.read_text()
    text = text.replace(
        "Business objective: Restaurant Management covers outlet service beyond the register: tables, service periods, kitchen tickets, and intended recipe and food-cost records. Point of sale remains the check and payment surface.",
        "Business objective: Open outlet service, seat a table, send a kitchen ticket, and mark the ticket prepared. Recipe, food cost, waste, room service, and minibar are separate processes.",
    )
    text = text.replace(
        """1. Open the outlet service period
2. Confirm the service period is open
3. Seat the table""",
        """1. Open the outlet service period
2. Seat the table
3. Send ordered items as a kitchen ticket
4. Mark the ticket prepared when kitchen work is done""",
    )
    text = text.replace(
        """Is the service period open and is the table available to seat?

- Yes: Send the kitchen ticket and mark it prepared when kitchen work is done.
- No: Refuse seating or ticket send.""",
        """After the service period is opened and before seating, is the service period open and is the table available?

- Yes: seat the table, send the kitchen ticket, and mark it prepared when kitchen work is done.
- No: refuse seating or ticket send.""",
    )
    text = text.replace(
        "FR-000399 FR-000403 FR-000404 FR-000405 FR-000406 FR-000407 FR-000408 FR-000409 FR-000410 FR-000411",
        "FR-000399 FR-000403 FR-000404 FR-000405 FR-000406. Recipe, cost, waste, room-service, and minibar requirements are covered by WF-00115 and WF-00167 through WF-00170.",
    )
    flowchart = """flowchart TD
  Start[Start in the authorized business]
  S1[Open the outlet service period]
  D{Is the service period open and is the table available?}
  S2[Seat the table]
  S3[Send ordered items as a kitchen ticket]
  S4[Mark the ticket prepared]
  X[Refuse seating or ticket send and audit]
  End[Record the result and audit]
  Start --> S1 --> D
  D -->|Yes| S2 --> S3 --> S4 --> End
  D -->|No| X"""
    swim = """flowchart LR
  subgraph Manager[Outlet manager]
    M1[Open the outlet service period]
  end
  subgraph Server[Server]
    V1[Seat the table]
    V2[Send ordered items as a kitchen ticket]
  end
  subgraph Kitchen[Kitchen staff]
    K1[Mark the ticket prepared]
  end
  subgraph Control[Service control]
    D1{Is the service period open and is the table available?}
    X1[Refuse seating or ticket send]
  end
  M1 --> D1
  D1 -->|Yes| V1 --> V2 --> K1
  D1 -->|No| X1"""
    states = """Service period lifecycle:

```mermaid
stateDiagram-v2
  [*] --> ServiceClosed
  ServiceClosed --> ServiceOpen: period opened
  ServiceOpen --> ServiceClosed: period closed
```

Table lifecycle:

```mermaid
stateDiagram-v2
  [*] --> TableAvailable
  TableAvailable --> TableSeated: party seated
  TableSeated --> TableAvailable: table released
```

Kitchen ticket lifecycle:

```mermaid
stateDiagram-v2
  [*] --> TicketDraft
  TicketDraft --> TicketSent: items sent
  TicketSent --> TicketPrepared: kitchen finished
  TicketSent --> TicketVoided: manager voids the ticket
```"""
    text = re.sub(r"## Flowchart\n\n```mermaid\n.*?```", "## Flowchart\n\n```mermaid\n" + flowchart + "\n```", text, count=1, flags=re.S)
    text = re.sub(r"## Swimlane\n\n```mermaid\n.*?```", "## Swimlane\n\n```mermaid\n" + swim + "\n```", text, count=1, flags=re.S)
    text = re.sub(r"## State diagram\n\n```mermaid\n.*?```", "## State diagram\n\n" + states, text, count=1, flags=re.S)
    path.write_text(text)


def restore_cleaning_swimlane() -> None:
    path = next(WF_ROOT.rglob("WF-00067-SUB-0012.md"))
    text = path.read_text()
    swim = """flowchart LR
  subgraph Supervisor[Supervisor]
    S1[Generate the cleaning task]
    S2[Assign the attendant]
    S6[Release the room when the required checks have passed]
  end
  subgraph Attendant[Attendant]
    A1[Clean the room]
    A2[Complete rework when inspection fails]
  end
  subgraph Inspector[Inspector]
    I1[Decide whether inspection is required after cleaning]
    I2[Inspect the cleaned room]
  end
  S1 --> S2 --> A1 --> I1
  I1 -->|Inspection required| I2
  I2 -->|Passed| S6
  I2 -->|Failed| A2 --> I2
  I1 -->|Inspection not required| S6"""
    path.write_text(replace_swimlane(text, swim))


def fix_leave_and_attendance() -> None:
    leave = next(WF_ROOT.rglob("WF-00030-MOD-032.md"))
    text = leave.read_text()
    swim = """flowchart LR
  subgraph Employee[Employee]
    E1[Check balance]
    E2[Request leave]
  end
  subgraph Approver[Leave approver]
    A1[Approve or decline the submitted request]
  end
  subgraph Control[Leave control]
    D1{Does the request pass balance and policy checks?}
    X1[Refuse the request and audit]
  end
  E1 --> E2 --> D1
  D1 -->|Yes| A1
  D1 -->|No| X1"""
    leave.write_text(replace_swimlane(text, swim))

    attendance = next(WF_ROOT.rglob("WF-00012-MOD-031.md"))
    text = attendance.read_text()
    text = text.replace(
        "  S5[Review and approve time]",
        "  D2{Approve or reject the reviewed time?}\n  S5[Approve the reviewed time]\n  S6[Reject the reviewed time and return it for correction]",
    )
    text = text.replace("  D -->|Yes| S5 --> End", "  D -->|Yes| D2\n  D2 -->|Approve| S5 --> End\n  D2 -->|Reject| S6 --> End")
    swim = """flowchart LR
  subgraph Admin[Attendance administrator]
    A1[Activate attendance and import minimum employees]
    A2[Configure policy]
  end
  subgraph Employee[Employee]
    E1[Record clock]
  end
  subgraph Approver[Approver]
    P1[Approve or reject reviewed time]
  end
  subgraph Control[Attendance control]
    D1{Does the clock pass policy and location checks?}
    X1[Refuse the clock and audit]
  end
  A1 --> A2 --> E1 --> D1
  D1 -->|Yes| P1
  D1 -->|No| X1"""
    attendance.write_text(replace_swimlane(text, swim))


def clean_approval_notes() -> None:
    old = "Approval is not applicable unless the owning specification names an approval decision for this process. Where the specification names approval or rejection, those outcomes are alternative branches."
    new = "Approval is not applicable to this process unless the decision path above names an approval. Where approval is named, approval and rejection are alternative outcomes."
    for path in paths():
        text = path.read_text()
        if "Where the specification names approval" in text:
            text = text.replace(old, new)
            text = text.replace(
                "Where the specification names approval or rejection, those outcomes are alternative branches.",
                "Where approval is named, approval and rejection are alternative outcomes.",
            )
            path.write_text(text)


def shorten_states() -> None:
    replacements = {
        "ReservationHeldAtCenter": "HeldAtCenter",
        "ExpenseReadyForReimbursement": "ReadyToReimburse",
        "NotificationsInProgress": "NoticeInProgress",
    }
    for path in paths():
        text = path.read_text()
        changed = False
        for old, new in replacements.items():
            if old in text:
                text = text.replace(old, new)
                changed = True
        if changed:
            path.write_text(text)


def rebuild_generated_swimlanes() -> None:
    for path in paths():
        text = path.read_text()
        if "subgraph Lane" not in text and "Lane4[Authorization]" not in text:
            continue
        actors = field(text, "Primary and supporting actors:") or field(text, "Actors:")
        swim = flowchart_swimlane(text, actor_names(actors))
        if swim:
            path.write_text(replace_swimlane(text, swim))


def main() -> None:
    for path in paths():
        repair_follow_on(path)
    fix_restaurant_module()
    restore_cleaning_swimlane()
    fix_leave_and_attendance()
    clean_approval_notes()
    shorten_states()
    rebuild_generated_swimlanes()
    restore_cleaning_swimlane()
    fix_leave_and_attendance()
    print("refinement complete")


if __name__ == "__main__":
    main()
