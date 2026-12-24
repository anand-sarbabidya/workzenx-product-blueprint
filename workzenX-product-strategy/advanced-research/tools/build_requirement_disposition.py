#!/usr/bin/env python3
"""Classify existing requirements for the pre-Stage 13 review archive.

This script does not change historical classifications and does not add research.
A requirement may belong to more than one review group.
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "33_REQUIREMENT_DISPOSITION_REGISTER.csv"

STAGE13_SECTIONS = {
    "How developers should read this guide",
    "Data scopes",
    "Permission codes",
    "Backend and API contract",
    "List and search requirements",
    "UX states",
    "Standard detail page structure",
    "Company Admin.1 Create User / Access",
    "Company Admin.1 fields",
    "Company Admin.1 workflow",
    "Company Admin.2 Configure Site / Location",
    "Company Admin.2 fields",
    "HR / Workforce Admin.1 Create / Update Employee",
    "HR employee fields",
    "HR employee workflow",
    "HR / Workforce Admin.2 Attendance Correction Review",
    "Attendance correction fields",
    "Attendance correction workflow",
    "Employee.1 Clock In / Out",
    "Clock fields",
    "Clock workflow",
    "Employee.2 Create / Execute Task",
    "Task fields",
    "Task workflow",
    "Employee.3 Create Service Request",
    "Service request fields",
    "Service request workflow",
    "Housekeeping Staff.1 Execute Room Cleaning",
    "Room cleaning fields",
    "Housekeeping Supervisor.1 Assign Rooms",
    "Assign room fields",
    "Housekeeping Supervisor.2 Inspect Room",
    "Inspection fields",
    "Inspection workflow",
    "Facility Supervisor.1 Triage Service Request",
    "Triage fields",
    "Facility Technician.1 Execute Work Order",
    "Work order execution fields",
    "Facility Supervisor.2 Assign / Verify Work Order",
    "Work order assign and verify fields",
    "Integration Admin.2 Webhook Endpoint",
    "Webhook fields",
    "Webhook workflow",
    "Security / Audit Admin.1 Audit Review",
    "Audit review fields",
    "Approver / Verifier.1 Approval Decision",
    "Approval fields",
}

STAGE13_NAV = {
    ("System Super Admin", "Tenant/company provisioning"),
    ("System Super Admin", "Module catalog"),
    ("Company Admin", "Sites and location hierarchy"),
    ("Company Admin", "Users"),
    ("Company Admin", "Roles and permissions"),
    ("Company Admin", "Module configuration"),
    ("Company Admin", "Integrations"),
    ("Company Admin", "Audit"),
    ("HR / Workforce Admin", "Employees"),
    ("HR / Workforce Admin", "Attendance corrections"),
    ("Employee", "Clock in/out"),
    ("Employee", "My attendance"),
    ("Employee", "My tasks"),
    ("Employee", "Requests"),
    ("Housekeeping Staff", "Today's rooms"),
    ("Housekeeping Staff", "Checklist"),
    ("Housekeeping Supervisor", "Assign rooms"),
    ("Housekeeping Supervisor", "Inspect room"),
    ("Facility Technician", "My work orders"),
    ("Facility Supervisor / Manager", "Service request triage"),
    ("Facility Supervisor / Manager", "Verification"),
    ("Integration Admin / Developer", "Webhooks"),
    ("Security / Audit Admin", "Audit trail"),
    ("Security / Audit Admin", "Export audit"),
}

STAGE13_DASHBOARD = {
    ("HR / Workforce Admin", "Pending corrections"),
    ("Employee", "Clock status / shift"),
    ("Employee", "Open tasks"),
    ("Housekeeping Supervisor", "Pending Inspection"),
    ("Housekeeping Supervisor", "Rework"),
    ("Facility Supervisor / Manager", "Open work orders"),
    ("Facility Supervisor / Manager", "Pending verification"),
    ("Integration Admin / Developer", "Failures"),
    ("Security / Audit Admin", "Denied actions"),
}

DECISION_TOKENS = (
    "AR-DEC",
    "MBD-",
    "HRS-DEC",
    "WFM-DEC",
    "PX-DEC",
    "GAP-",
    "AR-DEC-004",
)


def main() -> None:
    original = list(csv.DictReader((ROOT / "02_ORIGINAL_REQUIREMENT_REGISTER.csv").open()))
    semantic = {
        row["requirement_id"]: row
        for row in csv.DictReader((ROOT / "26_SEMANTIC_COVERAGE_REGISTER.csv").open())
    }
    if len(original) != 500 or len(semantic) != 500:
        raise SystemExit("expected 500 requirements")

    counts = Counter()
    with OUTPUT.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "requirement_id",
                "pdf_page",
                "actor",
                "pdf_section",
                "requirement_type",
                "original_requirement",
                "historical_classification",
                "semantic_status",
                "stage13_demonstration",
                "production_development",
                "stakeholder_decision",
                "later_implementation",
                "disposition_note",
            ],
        )
        writer.writeheader()
        for row in original:
            sem = semantic[row["requirement_id"]]
            stage13, production, decision, later, note = classify(row, sem)
            for flag, name in (
                (stage13, "stage13"),
                (production, "production"),
                (decision, "decision"),
                (later, "later"),
            ):
                if flag == "Yes":
                    counts[name] += 1
            writer.writerow(
                {
                    "requirement_id": row["requirement_id"],
                    "pdf_page": row["pdf_page"],
                    "actor": row["actor"],
                    "pdf_section": row["pdf_section"],
                    "requirement_type": row["requirement_type"],
                    "original_requirement": row["original_requirement"],
                    "historical_classification": row["classification"],
                    "semantic_status": sem["semantic_status"],
                    "stage13_demonstration": stage13,
                    "production_development": production,
                    "stakeholder_decision": decision,
                    "later_implementation": later,
                    "disposition_note": note,
                }
            )
    print(f"wrote {OUTPUT}")
    for key in ("stage13", "production", "decision", "later"):
        print(f"{key}: {counts[key]}")


def classify(row: dict, sem: dict) -> tuple[str, str, str, str, str]:
    kind = row["requirement_type"]
    section = row["pdf_section"]
    text = row["original_requirement"]
    limitation = sem["outstanding_limitations"]
    status = sem["semantic_status"]

    if kind == "document note" or status == "Document observation":
        return ("No", "No", "No", "No", "Document observation. Not a functional requirement.")

    decision = "No"
    if status in {"Awaiting stakeholder clarification", "Conflicting and unresolved"}:
        decision = "Yes"
    if row["classification"] in {"Requires stakeholder clarification", "Conflicting"}:
        decision = "Yes"
    if any(token in limitation for token in DECISION_TOKENS):
        decision = "Yes"
    if kind == "technical convention" or "COMPANY" in text and kind == "data scope":
        decision = "Yes"
    if "Meeting" in section or "minutes" in text.lower() or text in {"Minutes", "Action items", "Meetings"}:
        decision = "Yes"
    if row["field_name"] in {"linen_usage", "amenity_usage", "scan_value", "meter_reading", "sla_policy_id"}:
        decision = "Yes"

    stage13 = "No"
    if section in STAGE13_SECTIONS:
        stage13 = "Yes"
    if kind == "navigation" and (row["actor"], text) in STAGE13_NAV:
        stage13 = "Yes"
    if kind == "dashboard" and (row["actor"], text) in STAGE13_DASHBOARD:
        stage13 = "Yes"
    if kind == "actor" and row["actor"] in {
        "System Super Admin",
        "Company Admin",
        "HR / Workforce Admin",
        "Employee",
        "Housekeeping Staff",
        "Housekeeping Supervisor",
        "Facility Technician",
        "Facility Supervisor / Manager",
        "Integration Admin / Developer",
        "Security / Audit Admin",
        "Approver / Verifier",
    }:
        stage13 = "Yes"
    if kind == "permission code" and row["permission_code"] in {
        "core.user.create",
        "core.role.manage",
        "core.tenant.configure",
        "workforce.employee.create",
        "workforce.employee.update",
        "attendance.correction.approve",
        "attendance.clock.execute",
        "tasks.task.create",
        "tasks.task.execute",
        "facility.request.create",
        "housekeeping.cleaning.execute",
        "housekeeping.assignment.assign",
        "housekeeping.inspection.verify",
        "facility.work_order.execute",
        "facility.request.manage",
        "facility.work_order.assign",
        "facility.work_order.verify",
        "connect.webhook.manage",
        "audit.view",
        "*.approve",
    }:
        stage13 = "Yes"
    if row["field_name"] in {"linen_usage", "amenity_usage"}:
        stage13 = "No"

    production = "Yes"
    if kind == "technical convention":
        production = "No"

    later = "Yes" if stage13 == "No" else "No"
    if decision == "Yes" and stage13 == "Yes":
        note = "Needed to demonstrate the journey, and the open decision must remain visible."
    elif stage13 == "Yes":
        note = "Needed for a Stage 13 demonstration journey."
    elif decision == "Yes":
        note = "Further stakeholder or architecture decision is required before closure."
    elif later == "Yes":
        note = "Suitable for later implementation after the demonstration slice."
    else:
        note = "Review classification."
    if production == "Yes" and stage13 == "No" and decision == "No":
        note = "Necessary for production development and suitable for later implementation."
    return stage13, production, decision, later, note


if __name__ == "__main__":
    main()
