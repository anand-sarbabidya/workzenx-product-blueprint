#!/usr/bin/env python3
"""Rewrite Phase 5 workflows that failed the external semantic audit.

The script reads module and submodule specifications and writes operational
workflow documents. It does not invent requirements or close unresolved seeds.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "04_module_specifications"
WF = ROOT / "05_workflows"
DATA = ROOT / "data"

ALT_WORDS = (
    "cancel",
    "reject",
    "void",
    "no-show",
    "decline",
    "refund",
    "reopen",
    "revoke",
)
ORDER_WORDS = (
    "map",
    "configure",
    "maintain",
    "define",
    "register",
    "create",
    "draft",
    "enroll",
    "schedule",
    "book",
    "open",
    "search",
    "submit",
    "assign",
    "start",
    "send",
    "encode",
    "record",
    "add",
    "hold",
    "approve",
    "confirm",
    "issue",
    "post",
    "release",
    "receive",
    "complete",
    "seat",
    "check",
    "close",
)


def section(text: str, title: str) -> str:
    match = re.search(rf"## {re.escape(title)}\n\n(.*?)(?:\n## |\Z)", text, re.S)
    return match.group(1).strip() if match else ""


def bullets(block: str) -> list[str]:
    return [line[2:].strip() for line in block.splitlines() if line.startswith("- ")]


def safe(label: str, limit: int = 72) -> str:
    text = re.sub(r"[\[\]{}|]", " ", label)
    text = re.sub(r"\s+", " ", text).strip()
    text = text.replace('"', "'")
    if len(text) > limit:
        text = text[: limit - 1].rstrip() + "…"
    return text or "Step"


def state_id(label: str) -> str:
    parts = re.findall(r"[A-Za-z0-9]+", label)
    if not parts:
        return "State"
    ident = "".join(part[:1].upper() + part[1:] for part in parts)
    if ident[0].isdigit():
        ident = "S" + ident
    return ident[:32]


def parse_features(text: str) -> list[dict[str, str]]:
    rows = []
    for match in re.finditer(
        r"^- (FEAT-\d+) (.+?) \((VERIFIED|PARTIALLY VERIFIED|PROPOSED|INFERRED|UNVERIFIED)\)\. (FR-\d+): (.+)$",
        text,
        re.M,
    ):
        rows.append(
            {
                "feature_id": match.group(1),
                "name": match.group(2),
                "status": match.group(3),
                "requirement_id": match.group(4),
                "statement": match.group(5),
            }
        )
    return rows


def parse_rules(text: str) -> list[str]:
    return [line[2:].strip() for line in text.splitlines() if line.startswith("- BR-")]


def load_submodule(submodule_id: str) -> dict:
    matches = list((SPEC / "submodules").glob(f"{submodule_id}-*.md"))
    if not matches:
        raise FileNotFoundError(submodule_id)
    text = matches[0].read_text()
    parent = re.search(r"Parent module: (MOD-\d+)", text)
    return {
        "id": submodule_id,
        "path": matches[0],
        "text": text,
        "title": text.splitlines()[0].lstrip("# ").strip(),
        "module_id": parent.group(1) if parent else "",
        "actors": section(text, "Actors and responsibilities"),
        "master": section(text, "Master data requirements"),
        "trigger": section(text, "Preconditions and triggers"),
        "logic": section(text, "Business processing logic"),
        "validation": section(text, "Validation requirements"),
        "configuration": section(text, "Configuration options"),
        "states": section(text, "Statuses and state transitions"),
        "approval": section(text, "Approval and rejection mechanisms"),
        "permissions": section(text, "Permissions and data visibility"),
        "notifications": section(text, "Notifications and escalations"),
        "exceptions": section(text, "Exception handling"),
        "features": parse_features(text),
        "rules": parse_rules(text),
    }


def load_module(module_id: str) -> dict:
    matches = list(SPEC.glob(f"{module_id}-*.md"))
    if not matches:
        raise FileNotFoundError(module_id)
    text = matches[0].read_text()
    subs = re.findall(r"\[(SUB-\d+) ([^\]]+)\]", text)
    overview = section(text, "Module overview")
    if not overview:
        overview = section(text, "Module overview") or text
    return {
        "id": module_id,
        "path": matches[0],
        "text": text,
        "title": text.splitlines()[0].lstrip("# ").strip(),
        "overview": overview,
        "submodules": subs,
        "standalone": section(text, "Standalone operation") or section(text, "Dependencies and standalone operation"),
        "dependencies": section(text, "Integration dependencies") or section(text, "Dependencies and standalone operation"),
        "unresolved": section(text, "Unresolved decisions"),
        "business_types": section(text, "Applicable business types and settings"),
    }


def is_alternative(name: str) -> bool:
    lowered = name.lower()
    if "approve or reject" in lowered or "release or reject" in lowered:
        return False
    return any(word in lowered for word in ALT_WORDS)


def feature_rank(name: str) -> tuple[int, str]:
    lowered = name.lower()
    for index, word in enumerate(ORDER_WORDS):
        if word in lowered:
            return (index, lowered)
    return (len(ORDER_WORDS), lowered)


def split_actors(actors: str) -> list[str]:
    if not actors:
        return ["Authorized business user"]
    parts = re.split(r"\.\s+", actors.strip())
    names = []
    for part in parts:
        words = part.split()
        if not words:
            continue
        # Keep the leading role phrase before the first verb-like token.
        role = []
        for word in words:
            if word.lower() in {"records", "reviews", "creates", "maintains", "opens", "books", "schedules", "assigns", "sets", "publishes", "uses", "inspects", "raises", "plans", "imports", "runs", "connects", "submits", "monitors", "grants", "encodes", "sets"}:
                break
            role.append(word)
            if len(role) >= 4:
                break
        label = " ".join(role).strip(" .")
        if label and label not in names:
            names.append(label)
    return names or ["Authorized business user"]


def state_groups(states: str) -> list[tuple[str, list[str]]]:
    if not states:
        return [("Business record", ["Recorded", "Closed"])]
    groups = []
    chunks = re.split(r"(?<=\.)\s+", states.strip())
    for chunk in chunks:
        chunk = chunk.strip().rstrip(".")
        if not chunk:
            continue
        # "Recipe draft or active" / "Publication drafted, sent, succeeded, or failed."
        cleaned = chunk.replace(" or ", ", ")
        bits = [bit.strip(" .") for bit in cleaned.split(",") if bit.strip(" .")]
        if len(bits) == 1 and " " in bits[0]:
            words = bits[0].split()
            entity = words[0]
            rest = " ".join(words[1:])
            rest_bits = re.split(r"\s+or\s+|,\s*", chunk)
            labels = []
            for bit in rest_bits:
                bit = bit.strip(" .")
                if bit.lower().startswith(entity.lower()):
                    bit = bit[len(entity) :].strip()
                if bit:
                    labels.append(bit)
            if len(labels) < 2:
                labels = [rest] if rest else [bits[0]]
            groups.append((entity, labels))
        else:
            entity = bits[0].split()[0] if bits else "Record"
            labels = []
            for bit in bits:
                label = bit
                if label.lower().startswith(entity.lower() + " "):
                    label = label[len(entity) :].strip()
                labels.append(label or bit)
            groups.append((entity, labels))
    return groups or [("Business record", ["Recorded", "Closed"])]


def approval_text(approval: str) -> str:
    text = approval.strip()
    if not text:
        return (
            "Approval is not applicable to this operation. The owning specification "
            "does not name an approval or rejection decision for the normal path."
        )
    lowered = text.lower()
    if lowered.startswith("ordinary") and "does not require" in lowered:
        return text + " Where no approval is named, approval is not applicable because the specification treats the action as an ordinary operational step."
    if "does not require approval" in lowered and "may require" not in lowered:
        return text + " Approval is not applicable to the ordinary path for that reason."
    return text


def render_workflow(doc: dict) -> str:
    steps = doc["steps"]
    actors = doc["actors"]
    lines = [
        f"# {doc['id']} {doc['name']}",
        "",
        "Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.",
        f"Workflow type: {doc['type']}",
        f"Business objective: {doc['objective']}",
        f"Primary and supporting actors: {actors}",
        f"Trigger: {doc['trigger']}",
        f"Preconditions: {doc['preconditions']}",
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
        doc["decision_intro"],
        "",
    ]
    for branch in doc["branches"]:
        lines.append(f"- {branch}")
    lines += [
        "",
        "## Alternative flow",
        "",
        doc["alternative"],
        "",
        "## Exception flow",
        "",
        doc["exception"],
        "",
        "## Approval and rejection",
        "",
        doc["approval"],
        "",
        "## Business rules",
        "",
    ]
    for rule in doc["rules"]:
        lines.append(f"- {rule}")
    if not doc["rules"]:
        lines.append("- The owning specification rules apply. Unresolved policies remain proposed.")
    lines += [
        "",
        "## Entity state transitions",
        "",
        doc["state_summary"],
        "",
        "## Related processes",
        "",
        doc["related"],
        "",
        "## Postconditions",
        "",
        doc["postconditions"],
        "",
        "## Related functional requirements",
        "",
        doc["requirements"],
        "",
        "## Expected outcome",
        "",
        doc["outcome"],
        "",
        "## Acceptance scenario",
        "",
        doc["acceptance"],
        "",
        "## Flowchart",
        "",
        "```mermaid",
        "flowchart TD",
    ]
    lines.extend(doc["flowchart"])
    lines += ["```", "", "## Swimlane", "", "```mermaid", "flowchart LR"]
    lines.extend(doc["swimlane"])
    lines += ["```", "", "## State diagram", "", "```mermaid", "stateDiagram-v2"]
    lines.extend(doc["state_diagram"])
    lines += ["```", ""]
    if doc.get("extra_diagrams"):
        lines.append(doc["extra_diagrams"].rstrip())
        lines.append("")
    return "\n".join(lines)


def flowchart_linear(steps: list[str], decision: str, yes_label: str, no_target: str, no_label: str) -> list[str]:
    lines = ["  Start[Start in the authorized business]"]
    for index, step in enumerate(steps, start=1):
        lines.append(f"  S{index}[{safe(step)}]")
    lines.append(f"  D{{{safe(decision, 64)}}}")
    lines.append(f"  Y[{safe(yes_label)}]")
    lines.append(f"  N[{safe(no_label)}]")
    lines.append("  X[Refuse and audit]")
    lines.append("  End[Record the permitted result and audit]")
    lines.append("  Start --> S1")
    for index in range(1, len(steps)):
        lines.append(f"  S{index} --> S{index + 1}")
    lines.append(f"  S{len(steps)} --> D")
    lines.append("  D -->|Yes| Y")
    lines.append(f"  D -->|No| {no_target}")
    lines.append("  Y --> End")
    if no_target == "N":
        lines.append("  N --> End")
    lines.append("  S1 -->|Missing authority or invalid input| X")
    return lines


def swimlane_for(actors: list[str], steps: list[str], decision: str) -> list[str]:
    lines = []
    lanes = actors[:3] or ["Authorized user"]
    # Distribute meaningful steps across actor lanes, then a control lane.
    buckets = [[] for _ in lanes]
    for index, step in enumerate(steps):
        buckets[index % len(lanes)].append((index + 1, step))
    previous = None
    for lane_index, lane in enumerate(lanes):
        lines.append(f"  subgraph Lane{lane_index + 1}[{safe(lane, 40)}]")
        if not buckets[lane_index]:
            lines.append(f"    L{lane_index + 1}a[{safe(steps[0] if steps else 'Perform the authorized step')}]")
        for step_index, step in buckets[lane_index]:
            lines.append(f"    L{step_index}[{safe(step)}]")
        lines.append("  end")
    lines.append("  subgraph Control[Business control]")
    lines.append(f"    Decide[{safe(decision, 56)}]")
    lines.append("    Refuse[Refuse and audit]")
    lines.append("  end")
    # Connect first step of each populated lane in order, keeping operational steps visible.
    ordered = []
    for index in range(1, len(steps) + 1):
        ordered.append(f"L{index}")
    if ordered:
        lines.append(f"  {ordered[0]} --> Decide")
        for left, right in zip(ordered, ordered[1:]):
            lines.append(f"  {left} --> {right}")
        lines.append(f"  {ordered[-1]} --> Decide")
    lines.append("  Decide -->|accepted| Done[Permitted result recorded]")
    lines.append("  Decide -->|refused| Refuse")
    return lines


def state_diagram(groups: list[tuple[str, list[str]]]) -> tuple[str, list[str], str]:
    entity, labels = groups[0]
    ids = [state_id(f"{entity} {label}") for label in labels]
    # Keep transitions inside one entity.
    diagram = [f"  [*] --> {ids[0]}"]
    for left, right in zip(ids, ids[1:]):
        diagram.append(f"  {left} --> {right}: permitted transition")
    if len(ids) > 1:
        diagram.append(f"  {ids[0]} --> {ids[-1]}: alternative outcome where the specification allows it")
    diagram.append(f"  {ids[-1]} --> [*]")
    summary = f"{entity}: " + " -> ".join(labels) + ". Transitions stay on this entity."
    extra = ""
    if len(groups) > 1:
        extra_lines = ["## Separate entity state diagrams", ""]
        for entity_name, entity_labels in groups[1:]:
            entity_ids = [state_id(f"{entity_name} {label}") for label in entity_labels]
            extra_lines += ["```mermaid", "stateDiagram-v2", f"  [*] --> {entity_ids[0]}"]
            for left, right in zip(entity_ids, entity_ids[1:]):
                extra_lines.append(f"  {left} --> {right}: permitted transition")
            extra_lines += [f"  {entity_ids[-1]} --> [*]", "```", ""]
            summary += f" {entity_name} states are recorded separately and are not appended to the {entity} lifecycle."
        extra = "\n".join(extra_lines)
    return summary, diagram, extra


def submodule_doc(workflow_id: str, name: str, spec: dict, feature_filter: list[str] | None = None) -> dict:
    features = spec["features"]
    if feature_filter:
        features = [row for row in features if row["feature_id"] in feature_filter]
        missing = [feature_id for feature_id in feature_filter if feature_id not in {row["feature_id"] for row in features}]
        if missing:
            raise SystemExit(f"{workflow_id} missing features {missing}")
    primary = [row for row in features if not is_alternative(row["name"])]
    alternatives = [row for row in features if is_alternative(row["name"])]
    primary = sorted(primary, key=lambda row: feature_rank(row["name"]))
    if not primary:
        primary = features[:1]
    steps = [row["name"] for row in primary]
    actors = split_actors(spec["actors"])
    groups = state_groups(spec["states"])
    summary, diagram, extra = state_diagram(groups)
    decision = spec["validation"] or "Are the required business inputs present and authorized?"
    decision_short = decision.split(".")[0]
    branches = [
        f"Yes: the required inputs exist, so the operation continues to {steps[-1]}.",
        "No: the operation is refused and audited. No business record is changed.",
    ]
    if alternatives:
        branches.append(
            "Alternative outcome: "
            + "; ".join(row["name"] for row in alternatives)
            + ". These outcomes replace the normal completion path and are not later steps after completion."
        )
    approval = approval_text(spec["approval"])
    related = "This workflow covers one operational process. Independent processes in the same submodule are not sequenced after it."
    requirements = " ".join(row["requirement_id"] for row in features) or "See the owning submodule specification."
    rules = spec["rules"] or ["Unresolved policies in the owning specification remain proposed."]
    return {
        "id": workflow_id,
        "name": name,
        "type": "submodule",
        "objective": f"Complete {name} for one authorized business.",
        "actors": spec["actors"] or ", ".join(actors),
        "trigger": spec["trigger"] or "An authorized user starts the named operation.",
        "preconditions": "The owning module is active for the selected business, required master data exists, and the actor holds the business permission.",
        "steps": steps,
        "decision_intro": (
            f"The decision is made only after the inputs it needs exist. The system checks: {decision}"
        ),
        "branches": branches,
        "alternative": (
            "The actor may stop before commit, and no business record changes. "
            + (
                "Alternative operational outcomes are: " + "; ".join(row["name"] for row in alternatives) + "."
                if alternatives
                else "No separate cancellation feature is named for this process."
            )
        ),
        "exception": spec["exceptions"]
        or "Wrong business, missing permission, inactive module, or failed validation is refused and audited.",
        "approval": approval,
        "rules": rules,
        "state_summary": summary,
        "related": related,
        "postconditions": "The owning business record and audit entry exist, or the action is refused and audited.",
        "requirements": requirements,
        "outcome": f"{name} completes only for the authorized business, on the branch that matches the decision.",
        "acceptance": (
            "Harbor completes the permitted path with illustrative records. A user authorized only for Quay cannot change the Harbor record. "
            "The refusal path is audited. This scenario is a draft, not an executed software test."
        ),
        "flowchart": flowchart_with_alternatives(steps, decision_short, alternatives),
        "swimlane": swimlane_for(actors, steps, decision_short),
        "state_diagram": diagram,
        "extra_diagrams": extra,
    }


def flowchart_with_alternatives(steps: list[str], decision: str, alternatives: list[dict]) -> list[str]:
    lines = ["  Start[Start in the authorized business]"]
    for index, step in enumerate(steps, start=1):
        lines.append(f"  S{index}[{safe(step)}]")
    lines.append(f"  D{{{safe(decision, 64)}}}")
    lines.append("  X[Refuse and audit]")
    lines.append("  End[Record the permitted result and audit]")
    lines.append("  Start --> S1")
    # Decision after the opening input step, and only if later steps remain.
    if len(steps) == 1:
        lines.append("  S1 --> D")
        lines.append("  D -->|Inputs accepted| End")
        lines.append("  D -->|Inputs refused| X")
    else:
        lines.append("  S1 --> D")
        lines.append("  D -->|Inputs accepted| S2")
        lines.append("  D -->|Inputs refused| X")
        for index in range(2, len(steps)):
            lines.append(f"  S{index} --> S{index + 1}")
        lines.append(f"  S{len(steps)} --> End")
    for index, row in enumerate(alternatives, start=1):
        lines.append(f"  A{index}[{safe(row['name'])}]")
        lines.append(f"  S1 -->|Alternative outcome| A{index}")
        lines.append(f"  A{index} --> EndAlt{index}[Alternative outcome recorded]")
    return lines


def write_doc(folder: Path, filename: str, doc: dict) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / filename).write_text(render_workflow(doc))


# Explicit process splits. Historical IDs are retained for the first process.
SPLITS = {
    "WF-00115": {
        "keep": ("Recipe maintenance", ["FEAT-00407"]),
        "new": [
            ("WF-00167", "Food cost recording", ["FEAT-00408"]),
            ("WF-00168", "Outlet waste recording", ["FEAT-00409"]),
            ("WF-00169", "Room-service order", ["FEAT-00410"]),
            ("WF-00170", "Minibar posting", ["FEAT-00411"]),
        ],
    },
    "WF-00077": {
        "keep": ("Market observation and parity review", ["FEAT-00390", "FEAT-00127", "FEAT-00391"]),
        "new": [("WF-00171", "Metasearch bid or match recording", ["FEAT-00139"])],
    },
    "WF-00084": {
        "keep": ("Outlet check lifecycle", ["FEAT-00111", "FEAT-00412", "FEAT-00413", "FEAT-00414"]),
        "new": [("WF-00172", "Menu item maintenance", ["FEAT-00168"])],
    },
    "WF-00114": {
        "keep": ("Journal posting and period close", ["FEAT-00353", "FEAT-00354", "FEAT-00358", "FEAT-00359"]),
        "new": [
            ("WF-00173", "Supplier payable recording", ["FEAT-00355"]),
            ("WF-00174", "Cash and bank movement recording", ["FEAT-00356", "FEAT-00357"]),
        ],
    },
    "WF-00081": {
        "keep": ("Guest messaging", ["FEAT-00065", "FEAT-00128", "FEAT-00398"]),
        "new": [
            ("WF-00175", "Wake-up call scheduling", ["FEAT-00158", "FEAT-00399"]),
            ("WF-00176", "Guest itinerary maintenance", ["FEAT-00131"]),
        ],
    },
    "WF-00113": {
        "keep": ("Stock issue and transfer", ["FEAT-00343", "FEAT-00344", "FEAT-00345"]),
        "new": [("WF-00177", "Stock count and variance", ["FEAT-00346"])],
    },
}


def generated_submodule_workflows() -> list[tuple[str, str, str]]:
    rows = list(csv.DictReader((DATA / "workflows.csv").open()))
    found = []
    for row in rows:
        path = next(WF.rglob(f"{row['workflow_id']}-*.md"), None)
        if path and "After the opening step" in path.read_text() and row["workflow_type"] == "submodule":
            found.append((row["workflow_id"], row["workflow_name"], row["submodule_id"]))
    return found


def rewrite_generated_submodules() -> list[dict]:
    created = []
    for workflow_id, workflow_name, submodule_id in generated_submodule_workflows():
        spec = load_submodule(submodule_id)
        if workflow_id in SPLITS:
            keep_name, keep_features = SPLITS[workflow_id]["keep"]
            doc = submodule_doc(workflow_id, keep_name, spec, keep_features)
            doc["related"] = (
                "Independent processes formerly sequenced in this workflow are now separate workflows: "
                + ", ".join(item[0] for item in SPLITS[workflow_id]["new"])
                + ". Historical identifier "
                + workflow_id
                + " is retained for this process."
            )
            filename = f"{workflow_id}-{submodule_id}.md"
            write_doc(WF / "submodule_workflows", filename, doc)
            for new_id, new_name, feature_ids in SPLITS[workflow_id]["new"]:
                new_doc = submodule_doc(new_id, new_name, spec, feature_ids)
                new_doc["related"] = (
                    f"Split from {workflow_id} because the owning specification treats this as a separate trigger and record."
                )
                write_doc(WF / "submodule_workflows", f"{new_id}-{submodule_id}.md", new_doc)
                created.append(
                    {
                        "workflow_id": new_id,
                        "workflow_name": new_name,
                        "module_id": spec["module_id"],
                        "submodule_id": submodule_id,
                        "workflow_type": "submodule",
                        "documentation_status": "draft",
                        "source_ids": "",
                    }
                )
        else:
            # Feature IDs in a split filter may not match if the parser missed a feature.
            doc = submodule_doc(workflow_id, workflow_name.replace(" operation", ""), spec)
            write_doc(WF / "submodule_workflows", f"{workflow_id}-{submodule_id}.md", doc)
    return created


def module_steps(module: dict, children: list[dict]) -> tuple[list[str], str, list[str]]:
    primary = children[0]
    features = [row for row in primary["features"] if not is_alternative(row["name"])]
    features = sorted(features, key=lambda row: feature_rank(row["name"]))
    steps = [row["name"] for row in features[:4]] or ["Start the module operation in the selected business"]
    decision = primary["validation"] or "Are the required inputs present for the selected business?"
    branches = [
        "Yes: continue the primary operational process for this business.",
        "No: refuse the action and audit it. Do not change another business.",
    ]
    if len(children) > 1:
        second = children[1]
        branches.append(
            f"Separate decision: use {second['title']} only when that process is required. It is not a later step of every {primary['title']} case."
        )
        steps.append(f"When required, start the separate {second['title']} process")
    return steps, decision.split(".")[0], branches


def rewrite_blank_modules() -> None:
    rows = list(csv.DictReader((DATA / "workflows.csv").open()))
    for row in rows:
        number = int(row["workflow_id"].split("-")[1]) if row["workflow_id"].startswith("WF-") else 0
        if not (116 <= number <= 148):
            continue
        module = load_module(row["module_id"])
        children = [load_submodule(sub_id) for sub_id, _ in module["submodules"]]
        steps, decision, branches = module_steps(module, children)
        actors = "; ".join(child["actors"] for child in children if child["actors"])
        rules = []
        requirements = []
        for child in children:
            rules.extend(child["rules"])
            requirements.extend(item["requirement_id"] for item in child["features"])
        approvals = " ".join(child["approval"] for child in children if child["approval"])
        exceptions = " ".join(child["exceptions"] for child in children if child["exceptions"])
        groups = state_groups(children[0]["states"])
        summary, diagram, extra = state_diagram(groups)
        related_bits = [f"{child['id']} {child['title']}" for child in children]
        if row["module_id"] == "MOD-017":
            steps = [
                "Open the outlet service period",
                "Seat the table",
                "Send the kitchen ticket",
                "Mark the kitchen ticket prepared",
            ]
            decision = "Is the service period open and the table seated in this outlet?"
            branches = [
                "Yes: send and prepare the kitchen ticket for this outlet.",
                "No: refuse seating or ticket send and audit the refusal.",
                "Recipe maintenance, food costing, waste recording, room-service orders, and minibar postings are separate processes and are not steps of table service.",
            ]
            related_bits.append("WF-00115 recipe maintenance")
            related_bits.append("WF-00167 food cost recording")
            related_bits.append("WF-00168 outlet waste recording")
            related_bits.append("WF-00169 room-service order")
            related_bits.append("WF-00170 minibar posting")
        if row["module_id"] == "MOD-012":
            steps = [
                "Select source, product, and date",
                "Record the observed market rate",
                "Compare the observation with the business rate when that rate exists",
                "Record the parity review outcome",
            ]
            decision = "Does the business have its own rate for the same product and date?"
            branches = [
                "Yes: compare the rates and open a parity difference when they differ.",
                "No: record the comparison as unavailable. A missing business rate is not treated as a match.",
                "A metasearch bid or match is a separate process and does not change the stored rate by itself.",
            ]
        if row["module_id"] == "MOD-041":
            steps = [
                "Create the requisition or purchase order",
                "Submit the document for approval",
                "Approver approves or rejects the submitted document",
                "Post the approved order and receive goods against it",
            ]
            decision = "Did the approver approve the submitted document?"
            branches = [
                "Approve: the document may be posted and later received.",
                "Reject: a reason is required and the document returns to the requester. Rejection is not a step after approval.",
                "No decision, self-approval, or missing rejection reason is refused.",
            ]
        doc = {
            "id": row["workflow_id"],
            "name": row["workflow_name"],
            "type": "module_end_to_end",
            "objective": module["overview"].split("\n")[0][:240] or row["workflow_name"],
            "actors": actors or "Authorized business users named in the submodule specifications",
            "trigger": children[0]["trigger"] or "An authorized user starts the module operation.",
            "preconditions": "The module is entitled and activated for the selected business. The actor is authorized for that business.",
            "steps": steps,
            "decision_intro": f"The decision follows the inputs it needs. The system checks: {decision}",
            "branches": branches,
            "alternative": "The actor may stop before commit. Optional integrations that are inactive use the fallback in the module specification. Independent submodule processes are started only when their own trigger occurs.",
            "exception": exceptions or "Wrong business, missing permission, inactive module, or failed validation is refused and audited.",
            "approval": approval_text(approvals),
            "rules": rules[:8] or ["Unresolved module policies remain proposed."],
            "state_summary": summary,
            "related": "Related specifications and processes: " + "; ".join(related_bits) + ". " + (module["standalone"][:300] if module["standalone"] else ""),
            "postconditions": "The business record for this module exists, or the action is refused and audited. Other businesses in the tenant are unchanged.",
            "requirements": " ".join(dict.fromkeys(requirements)),
            "outcome": f"{module['title']} completes its primary operation for the authorized business.",
            "acceptance": "Harbor completes the permitted path. A Quay-only user cannot change the Harbor record. This is a draft scenario, not an executed software test.",
            "flowchart": module_flowchart(steps, decision, branches),
            "swimlane": swimlane_for(split_actors(actors), steps, decision),
            "state_diagram": diagram,
            "extra_diagrams": extra,
        }
        write_doc(WF / "module_workflows", f"{row['workflow_id']}-{row['module_id']}.md", doc)


def module_flowchart(steps: list[str], decision: str, branches: list[str]) -> list[str]:
    lines = ["  Start[Start in the authorized business]"]
    for index, step in enumerate(steps, start=1):
        lines.append(f"  S{index}[{safe(step)}]")
    lines.append(f"  D{{{safe(decision, 64)}}}")
    lines.append("  X[Refuse and audit]")
    lines.append("  End[Record the permitted result and audit]")
    lines.append("  Start --> S1")
    # Put the decision after the step that supplies its inputs. For a multi-step
    # process that is after the opening data step and before completion.
    if len(steps) >= 2:
        lines.append("  S1 --> S2")
        lines.append("  S2 --> D")
        lines.append("  D -->|Yes| S3" if len(steps) >= 3 else "  D -->|Yes| End")
        if len(steps) >= 3:
            for index in range(3, len(steps)):
                lines.append(f"  S{index} --> S{index + 1}")
            lines.append(f"  S{len(steps)} --> End")
        lines.append("  D -->|No| X")
    else:
        lines.append("  S1 --> D")
        lines.append("  D -->|Yes| End")
        lines.append("  D -->|No| X")
    if any(branch.startswith("Approve:") for branch in branches):
        lines = ["  Start[Start in the authorized business]"]
        for index, step in enumerate(steps, start=1):
            lines.append(f"  S{index}[{safe(step)}]")
        lines += [
            "  D{Did the approver approve the submitted document}",
            "  Reject[Reject with a reason and return the document]",
            "  X[Refuse and audit]",
            "  End[Record the permitted result and audit]",
            "  Start --> S1 --> S2 --> D",
            "  D -->|Approve| S4",
            "  D -->|Reject| Reject",
            "  D -->|No valid decision| X",
            "  S4 --> End",
            "  Reject --> End",
        ]
    return lines


def main() -> None:
    created = rewrite_generated_submodules()
    rewrite_blank_modules()
    if created:
        path = DATA / "workflows.csv"
        existing = list(csv.DictReader(path.open()))
        known = {row["workflow_id"] for row in existing}
        with path.open("a", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(existing[0].keys()))
            for row in created:
                if row["workflow_id"] not in known:
                    writer.writerow(row)
    print(f"rewrote generated submodule workflows; added {len(created)} split workflows")


if __name__ == "__main__":
    main()
