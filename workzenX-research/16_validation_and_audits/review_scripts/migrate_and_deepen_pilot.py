#!/usr/bin/env python3
"""Migrate B-2.P1 pilot records and add deepened capability evidence.

Rerunning refuses to write if the first deepened capability already exists.
Existing source, claim, and capability rows are preserved.
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
ACCESS = "2026-12-21"
UNKNOWN = "Not documented in the examined passage."


def read_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def write_rows(path: Path, headers: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def append_rows(path: Path, rows: list[dict[str, str]]) -> None:
    headers, existing = read_rows(path)
    write_rows(path, headers, existing + rows)


def blank(headers: list[str], values: dict[str, str]) -> dict[str, str]:
    row = {header: "" for header in headers}
    row.update(values)
    return row


def detail(
    detail_id: str,
    capability_id: str,
    classification: str,
    verification: str,
    **fields: str,
) -> dict[str, str]:
    row = {
        "detail_id": detail_id,
        "discovered_capability_id": capability_id,
        "research_classification": classification,
        "record_status": "active",
        "user_roles": UNKNOWN,
        "preconditions": UNKNOWN,
        "inputs": UNKNOWN,
        "outputs": UNKNOWN,
        "triggers": UNKNOWN,
        "workflow_steps": UNKNOWN,
        "business_rules": UNKNOWN,
        "configuration_options": UNKNOWN,
        "permissions": UNKNOWN,
        "approval_override": UNKNOWN,
        "exceptions_failures": UNKNOWN,
        "dependencies": UNKNOWN,
        "integration_direction": "none documented",
        "subscription_edition_restrictions": UNKNOWN,
        "regional_restrictions": "Not documented in the examined passage.",
        "outstanding_questions": "Workflow, permission, and exception detail remains incomplete where the examined passage did not state it.",
        "business_problem": UNKNOWN,
        "business_users": UNKNOWN,
        "target_industries": UNKNOWN,
        "required_master_data": UNKNOWN,
        "works_independently": "insufficient evidence",
        "external_system_required": "insufficient evidence",
        "cross_industry_applicability": "Not decided. Recorded only as research evidence.",
        "integration_portability": UNKNOWN,
        "evidence_verification_level": verification,
        "notes": "Research classification only. Not a workzenX feature.",
    }
    row.update(fields)
    return row


def evidence(
    evidence_id: str,
    claim_id: str,
    source: dict[str, str],
    section: str,
    page: str,
    locator: str,
    nature: str,
    version: str = "",
) -> dict[str, str]:
    return {
        "evidence_id": evidence_id,
        "claim_id": claim_id,
        "source_id": source["source_id"],
        "exact_url": source["source_url"],
        "document_title": source["source_title"],
        "document_version": version,
        "chapter_or_section": section,
        "page_number": page,
        "passage_locator": locator,
        "retrieval_status": source["retrieval_result"],
        "access_date": ACCESS,
        "evidence_nature": nature,
        "reviewer_disposition": "accepted_for_claim",
        "notes": "Locator recorded so the claim can be checked without reproducing the source passage.",
    }


def main() -> None:
    _, capabilities = read_rows(DATA / "discovered_capabilities.csv")
    if any(row["discovered_capability_id"] == "DCAP-000043" for row in capabilities):
        raise SystemExit("Refusing to rerun: deepened capability DCAP-000043 already exists. Existing evidence was not modified.")

    source_headers, sources = read_rows(DATA / "sources.csv")
    claim_headers, claims = read_rows(DATA / "evidence_claims.csv")
    cap_headers, capabilities = read_rows(DATA / "discovered_capabilities.csv")
    map_headers, mappings = read_rows(DATA / "product_capability_mappings.csv")
    sources_by_id = {row["source_id"]: row for row in sources}

    new_sources = [
        ["SRC-000377", "Optii", "Optii", "Optii 3.31.0 Release Notes", "https://help.optiisolutions.com/optii-3.31.0-release-notes-suite", "official release notes", "2026-10-28", ACCESS, "projects, housekeeping assignment, above property, reports", "Release notes document vacant-room-first preventive-maintenance assignment, timeline-only housekeeping assignment, Above Property Job Items, and new guest-service and turndown reports.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000378", "Optii", "Optii", "Lesson 5 Navigating the Timeline View", "https://help.optiisolutions.com/lesson-5-navigating-the-timeline-view", "official help article", "", ACCESS, "housekeeping timeline", "The written lesson documents opening the Timeline, changing dates and views, refresh timing, room filters, unassigned jobs, pending inspections, and roster assignment.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000379", "Optii", "Optii", "Optii Service and Chat General Overview", "https://help.optiisolutions.com/getting-started-with-optii-service-chat", "official help article", "", ACCESS, "service, chat, schedule, settings", "The service overview documents the jobs board, optional scheduling, chat, reporting, and settings for departments, roles, assets, notifications, and checklists.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000380", "Optii", "Optii", "Getting Started with Optii Projects", "https://help.optiisolutions.com/getting-started-with-optii-projects", "official help article", "", ACCESS, "projects", "The projects hub states that Optii Projects is available with the Projects subscription and covers structured projects across hotel departments.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000381", "Optii", "Optii", "Preventive Maintenance Scheduling Cycles Dates and Projects", "https://help.optiisolutions.com/preventive-maintenance-scheduling-cycles-dates-projects", "official help article", "", ACCESS, "preventive maintenance", "The scheduling article documents updating PM cycle dates, quarterly alignment, and finalizing a project so new jobs stop. Completed-job projects cannot be deleted.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000382", "Optii", "Optii", "Optii Housekeeping General Overview of Key Features", "https://help.optiisolutions.com/new-optii-housekeeping-product", "official help article", "", ACCESS, "housekeeping overview", "This overview repeats housekeeping key features, including cleaning-duration prediction and the above-property job-status view. It was retrieved as a second official description of the same feature list.", "Medium", "VERIFIED", "retrieved", "research"],
        ["SRC-000383", "ClickUp", "ClickUp", "Intro to Dependency Relationships", "https://help.clickup.com/hc/en-us/articles/6309155073303-Intro-to-Dependency-Relationships", "official help article", "", ACCESS, "task dependencies", "The dependencies article documents Blocks and Waiting-on relationships, optional dependency types, warnings, and automatic rescheduling.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000384", "ClickUp", "ClickUp", "Use task checklists", "https://help.clickup.com/hc/en-us/articles/6309942197783-Use-task-checklists", "official help article", "", ACCESS, "task checklists", "The checklist article documents creating checklists, assigning items, nesting, converting items to tasks, and checklist limits.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000385", "ClickUp", "ClickUp", "Customizable ClickUp features", "https://help.clickup.com/hc/en-us/articles/9559764679831-Customizable-ClickUp-features", "official help article", "", ACCESS, "task types, assignees, templates, permissions", "The customization article documents custom task types, the Multiple Assignees ClickApp, templates, and standard permission levels.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000386", "ClickUp", "ClickUp", "Use task templates", "https://help.clickup.com/hc/en-us/articles/6309918176535-Use-task-templates", "official help article", "", ACCESS, "task templates", "The task-template article documents saving and applying templates, including assignees, attachments, checklists, comments, dependencies, and followers.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000387", "ClickUp", "ClickUp", "Use the Spreadsheets Importer", "https://help.clickup.com/hc/en-us/articles/6310834724247-Use-the-Spreadsheets-Importer", "official help article", "", ACCESS, "imports", "The importer article documents spreadsheet import, field mapping, and the requirement that task name is present.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000388", "ClickUp", "ClickUp", "Custom Fields subtasks relationships and attachments", "https://help.clickup.com/hc/en-us/articles/34958820098839-Custom-Fields-subtasks-relationships-and-attachments", "official help article", "", ACCESS, "task sections", "The task-sections article documents checklists, assigned comments, and attachments on a task.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000389", "Homebase", "Homebase", "Time Off Requests Balances and Policies", "https://support.joinhomebase.com/s/article/Time-Off-Requests-Balances-Policies-new-experience", "official help article", "2026-10-19", ACCESS, "time off", "The time-off article documents manager review and approval, balances, accrual trail, and policy creation. Denying a request notifies the employee and does not record a reason.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000390", "Homebase", "Homebase", "How to Request Time Off", "https://support.joinhomebase.com/s/article/Requesting-time-off", "official help article", "2025-08-27", ACCESS, "time off", "The employee article documents requesting time off on web and mobile, cancelling an unapproved request, and the rule that approved requests are changed only by a manager.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000391", "Homebase", "Homebase", "How to Review Time Cards", "https://support.joinhomebase.com/s/article/How-to-Review-Time-Cards", "official help article", "2026-07-10", ACCESS, "timesheets", "The time-card article documents Needs Review issues and resolving a no-show by adding scheduled hours or recording a no-show reason.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000392", "Homebase", "Homebase", "Homebase Help Center topic catalog", "https://support.joinhomebase.com/s/topiccatalog", "official help index", "", ACCESS, "help center coverage", "The topic catalog lists getting-started, scheduling, payroll, team, HR, integrations, settings, billing, and team-member topics with article counts.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000393", "Homebase", "Homebase", "How to Automatically Create a Schedule", "https://support.joinhomebase.com/s/article/How-to-Automatically-Create-a-Schedule", "official help article", "2026-06-24", ACCESS, "scheduling", "The recommended-schedule article documents generating a weekly draft from the last published schedule, time off, and availability, then editing and publishing.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000394", "ClickUp", "ClickUp", "Intro to Custom Fields re-examination", "https://help.clickup.com/hc/en-us/articles/6303536766231-Intro-to-Custom-Fields", "official help article", "", ACCESS, "custom fields", "Re-examination of the custom-fields article recorded field location, task-type scope, plan limits, role permissions, ClickApp activation, and named field types. Same official URL as SRC-000376; retained as the re-examination record.", "High", "VERIFIED", "retrieved", "research"],
    ]
    # SRC-000394 duplicates SRC-000376 URL. Do not create a duplicate source row.
    new_sources = [row for row in new_sources if row[0] != "SRC-000394"]
    existing_urls = {row["source_url"] for row in sources}
    for row in new_sources:
        if row[4] in existing_urls:
            raise SystemExit(f"Refusing to add duplicate source URL {row[4]}")
    append_rows(DATA / "sources.csv", [blank(source_headers, dict(zip(source_headers, row))) for row in new_sources])
    _, sources = read_rows(DATA / "sources.csv")
    sources_by_id = {row["source_id"]: row for row in sources}

    # Correct incomplete source summaries without removing the original summary text.
    for source in sources:
        if source["source_id"] == "SRC-000364" and "cleaning durations" not in source["evidence_summary"]:
            source["evidence_summary"] += " Re-examination on 2026-12-21 confirmed the same article also states machine-learning prediction of cleaning durations and a permission-based job-status view that includes an above-property view."
        if source["source_id"] == "SRC-000373" and "task types" not in source["evidence_summary"]:
            source["evidence_summary"] += " Re-examination on 2026-12-21 confirmed the same article also documents custom task types, multiple assignees, checklists, assigned comments, attachments, followers, templates, and imports."
        if source["source_id"] == "SRC-000376" and "field types" not in source["evidence_summary"]:
            source["evidence_summary"] += " Re-examination on 2026-12-21 confirmed location scope, task-type fields, plan limits, role permissions, ClickApp activation, and named custom-field types."
    write_rows(DATA / "sources.csv", source_headers, sources)

    groupings = {
        "DCAP-000002": "Retained as a broad functional grouping. Child capabilities record availability search, guaranteed member rates, and multi-leg booking.",
        "DCAP-000010": "Retained as a broad functional grouping. Child capabilities record billing windows, charge posting, adjustments, transfers, payments, and folio generation.",
        "DCAP-000035": "Retained as a broad functional grouping. Child capabilities record task types, multiple assignees, dependencies, checklists, attachments, assigned comments, followers, templates, and imports.",
        "DCAP-000039": "Retained as a broad functional grouping. Child capabilities record field location, task-type scope, field types, permissions, and plan limits.",
    }
    for capability in capabilities:
        note = groupings.get(capability["discovered_capability_id"])
        if note and note not in capability["notes"]:
            capability["notes"] = capability["notes"] + " " + note
    write_rows(DATA / "discovered_capabilities.csv", cap_headers, capabilities)

    products = {
        "PR-0001": ("CO-0001", "CAT-001", "OPERA Cloud Services 26.5", "hospitality"),
        "PR-0226": ("CO-0126", "CAT-015", "examined help articles", "hospitality"),
        "PR-0227": ("CO-0127", "CAT-041", "examined help articles", "cross-industry workforce operations"),
        "PR-0228": ("CO-0128", "CAT-044", "examined help articles", "cross-industry work management"),
    }

    additions = [
        # OPERA Look to Book children
        ("DCAP-000043", "PR-0001", "Look to Book availability and pricing search", "Look to Book shows room type and pricing options for entered reservation dates and can narrow results by rate, room type, features, or a specific room.", "SRC-000362", "Native", "Reservations", "CLM-000257", "User Guide 26.5, Reservations, Look to Book Sales Screen, page 35 of 391.", "Front desk and reservations users.", "documented_procedure", "35 of 391"),
        ("DCAP-000044", "PR-0001", "Guaranteed member rate booking", "The user guide states that a guaranteed member can complete a reservation for a guaranteed rate even when the room and rate combination is closed by restriction, and that the Override User task is not required.", "SRC-000362", "Limited or partial support", "Reservations", "CLM-000258", "User Guide 26.5, Reservations, Look to Book, guaranteed member rates, page 35 of 391.", "Reservations users. Override User task is not required for this case.", "documented_procedure", "35 of 391"),
        ("DCAP-000045", "PR-0001", "Trip Composer multi-leg booking", "Look to Book Trip Composer creates multi-leg reservations for guests who need multi-rate reservations.", "SRC-000362", "Native", "Reservations", "CLM-000259", "User Guide 26.5, Reservations, Look to Book Trip Composer, page 35 of 391.", "Reservations users.", "official_capability_description", "35 of 391"),
        ("DCAP-000046", "PR-0001", "Billing windows", "Each reservation account is divided into eight billing windows, each linked to a payee profile and usable with charge routing when the Routing control is active.", "SRC-000362", "Native", "Cashiering", "CLM-000260", "User Guide 26.5, Cashiering and Finance, About Billing, page 82 of 197.", "Cashiers and front office users.", "official_capability_description", "82 of 197"),
        ("DCAP-000047", "PR-0001", "Post reservation charges", "From Manage Billing, a user selects Post Charge, chooses a billing window and charge code, and posts the charge to the reservation account.", "SRC-000362", "Native", "Cashiering", "CLM-000261", "User Guide 26.5, Cashiering and Finance, Posting Charges.", "Cashiers.", "documented_procedure", ""),
        ("DCAP-000048", "PR-0001", "Adjust reservation charges", "The posting-charges procedure allows a negative price or quantity to post a rebate or adjustment, and blocks negative charges when the Allow Negative Postings control is inactive.", "SRC-000362", "Native", "Cashiering", "CLM-000262", "User Guide 26.5, Cashiering and Finance, Posting Charges note on negative postings.", "Cashiers, subject to the negative-posting control.", "documented_procedure", ""),
        ("DCAP-000049", "PR-0001", "Transfer reservation charges", "Transfer Posting moves an entire folio or selected postings from a reservation billing screen.", "SRC-000362", "Native", "Cashiering", "CLM-000263", "User Guide 26.5, Cashiering and Finance, Transferring Charges using the Transfer Posting action, page 103 of 197.", "Cashiers.", "documented_procedure", "103 of 197"),
        ("DCAP-000050", "PR-0001", "Post reservation payments", "The Post Payment action applies card, cash, check, and other payments to any of the eight billing windows. A refund is entered as a negative amount.", "SRC-000362", "Native", "Cashiering", "CLM-000264", "User Guide 26.5, Cashiering and Finance, Posting Payments to a Reservation Account.", "Cashiers.", "documented_procedure", ""),
        ("DCAP-000051", "PR-0001", "Generate billing-window folio", "The guide documents generating a folio for a billing window, using the default folio style unless another style is selected.", "SRC-000362", "Native", "Cashiering", "CLM-000265", "User Guide 26.5, Cashiering and Finance, Generating a Folio for a Billing Window.", "Cashiers.", "documented_procedure", ""),
        ("DCAP-000052", "PR-0001", "Check out reservation", "Checkout starts from Front Desk Departures. The user searches, selects the reservation, checks out, settles billing windows, and completes checkout when balances are zero.", "SRC-000362", "Native", "Front desk", "CLM-000266", "User Guide 26.5, Front Desk, Checking Out Reservations, page 54 of 87.", "Front desk users.", "documented_procedure", "54 of 87"),
        ("DCAP-000053", "PR-0001", "Out of order rooms", "Out of order rooms are removed from inventory for the selected dates and cannot receive reservations. The procedure selects rooms and records a reason and dates.", "SRC-000362", "Native", "Inventory", "CLM-000267", "User Guide 26.5, Inventory, Out of Order Rooms and Adding Out of Order Rooms.", "Inventory or rooms users, subject to the Out of Order task.", "documented_procedure", ""),
        ("DCAP-000054", "PR-0001", "Cashier closure", "Close Cashier lets the cashier review shift postings and balances, confirm drop amounts, print reports, and close the shift. Cashiering later requires the cashier to be reopened.", "SRC-000362", "Native", "Cashiering", "CLM-000268", "User Guide 26.5, Cashiering and Finance, Closing Cashiers and Closing Your Cashier.", "Cashiers.", "documented_procedure", ""),
        # Optii omissions and broader products
        ("DCAP-000055", "PR-0226", "Cleaning duration prediction", "The housekeeping introduction states that machine learning predicts cleaning durations for each job to support scheduling and resource allocation.", "SRC-000364", "Native", "Housekeeping", "CLM-000269", "Optii Housekeeping General Introduction, Key Features, Machine Learning-Powered Predictions.", "Housekeeping managers.", "official_capability_description", ""),
        ("DCAP-000056", "PR-0226", "Above-property job status view", "The housekeeping introduction documents a centralized job-status view with permission-based access, including an above-property view.", "SRC-000364", "Native", "Housekeeping", "CLM-000270", "Optii Housekeeping General Introduction, Key Features, Comprehensive Job Status View.", "Property and above-property users, subject to permission.", "official_capability_description", ""),
        ("DCAP-000057", "PR-0226", "Above Property Job Items", "Release 3.31.0 documents creating, distributing, editing, and deactivating job items across selected properties from Above Property, Job Items.", "SRC-000377", "Native", "Above property administration", "CLM-000271", "Optii 3.31.0 Release Notes, Above Property Job Items.", "Portfolio and above-property admins.", "documented_procedure", ""),
        ("DCAP-000058", "PR-0226", "Timeline navigation and roster", "The timeline lesson documents opening the Timeline, changing date and view, filtering rooms and jobs, viewing unassigned jobs and inspections, and assigning team members to the roster.", "SRC-000378", "Native", "Housekeeping", "CLM-000272", "Lesson 5 Navigating the Timeline View, written lesson.", "Housekeeping managers and supervisors.", "documented_procedure", ""),
        ("DCAP-000059", "PR-0226", "Service job board", "The service overview documents guest and internal jobs in Not Started, In Progress, Done, and On Hold, with take, start, pause, and complete actions.", "SRC-000379", "Native", "Service operations", "CLM-000273", "Optii Service and Chat overview, Managing Jobs.", "Service staff, subject to permission.", "documented_procedure", ""),
        ("DCAP-000060", "PR-0226", "Team chat", "Optii Chat documents team channels, direct messages, group chats, tagging, photo upload, and real-time translation.", "SRC-000379", "Native", "Team communication", "CLM-000274", "Optii Service and Chat overview, Seamless Communication with Optii Chat.", "Hotel staff.", "official_capability_description", ""),
        ("DCAP-000061", "PR-0226", "Optional staff schedule for job assignment", "The service overview states that the Schedule tab is optional and is used so service jobs can be auto-assigned to rostered team members.", "SRC-000379", "Native", "Workforce scheduling", "CLM-000275", "Optii Service and Chat overview, Scheduling Your Team Members.", "Managers.", "official_capability_description", ""),
        ("DCAP-000062", "PR-0226", "Preventive maintenance cycle control", "The scheduling article documents updating PM cycle dates, aligning cycles to quarterly periods, and finalizing a project so new jobs stop. A project with completed jobs cannot be deleted.", "SRC-000381", "Native", "Maintenance", "CLM-000276", "Preventive Maintenance Scheduling article, cycle dates and project deletion.", "Engineering managers.", "documented_procedure", ""),
        ("DCAP-000063", "PR-0226", "Vacant-room-first maintenance assignment", "Release 3.31.0 documents Prioritize Vacant Rooms for Auto-Assignment, which assigns vacant rooms first and records each assignment decision.", "SRC-000377", "Native", "Maintenance", "CLM-000277", "Optii 3.31.0 Release Notes, Preventive Maintenance Auto-Assignment by Occupancy.", "Engineering managers.", "documented_procedure", ""),
        ("DCAP-000064", "PR-0226", "Asset register for maintenance projects", "Project creation requires asset types and assets to be set up in Settings before an asset can be attached to a preventive-maintenance project.", "SRC-000366", "Native", "Asset management", "CLM-000278", "Optii Project Creation, asset setup prerequisite.", "Engineering administrators.", "documented_procedure", ""),
        # Homebase standalone workforce
        ("DCAP-000065", "PR-0227", "Employee time-off request", "Employees can request whole-day or partial time off on web or mobile, choose a category set by company policy, and cancel a request that is not yet approved.", "SRC-000390", "Native", "Leave management", "CLM-000279", "How to Request Time Off, web and mobile steps.", "Employees.", "documented_procedure", ""),
        ("DCAP-000066", "PR-0227", "Time-off approval", "Managers and owners review pending requests, approve or decline them, including several at once, and can submit a request for an employee.", "SRC-000389", "Native", "Leave management", "CLM-000280", "Time Off Requests Balances and Policies, Requests tab.", "Managers and owners.", "documented_procedure", ""),
        ("DCAP-000067", "PR-0227", "Time-off balances and policies", "The Balances tab shows policy balances and an accrual trail. A wizard or classic form creates a time-off policy. Accrual rates, caps, and carryover were stated as unchanged by the page redesign.", "SRC-000389", "Native", "Leave management", "CLM-000281", "Time Off Requests Balances and Policies, Balances tab and policy wizard.", "Managers and payroll administrators.", "documented_procedure", ""),
        ("DCAP-000068", "PR-0227", "Time card review", "Managers review time cards for no-shows, missing clock-outs, unscheduled shifts, missed breaks, and missing payroll details, and resolve a no-show by adding scheduled hours or recording a reason.", "SRC-000391", "Native", "Timekeeping", "CLM-000282", "How to Review Time Cards, Needs Review and no-show resolution.", "Managers.", "documented_procedure", ""),
        ("DCAP-000069", "PR-0227", "Recommended weekly schedule", "Homebase can generate a weekly recommended schedule from a base week, time off, and availability. The draft is edited and then published. Daily and monthly automatic schedules are not available.", "SRC-000393", "Native", "Workforce scheduling", "CLM-000283", "How to Automatically Create a Schedule, web and mobile steps.", "Managers.", "documented_procedure", ""),
        # ClickUp task children and custom-field split
        ("DCAP-000070", "PR-0228", "Custom task types", "Custom task types categorize work items, and custom fields can be applied by task type.", "SRC-000373 SRC-000385", "Native", "Task management", "CLM-000284", "Intro to tasks, Task types; Customizable ClickUp features, Intro to custom task types.", "Workspace members.", "official_capability_description", ""),
        ("DCAP-000071", "PR-0228", "Multiple assignees", "A task can be assigned to a person or Team. Multiple Assignees can be enabled so responsibility is shared.", "SRC-000373 SRC-000385", "Native", "Task management", "CLM-000285", "Intro to tasks, Task assignees; Customizable ClickUp features, Multiple Assignees ClickApp.", "Workspace members.", "official_capability_description", ""),
        ("DCAP-000072", "PR-0228", "Task dependencies", "Dependency Relationships set one task to block another or to wait on another. Optional dependency types, warnings, and automatic rescheduling are documented.", "SRC-000383", "Native", "Task management", "CLM-000286", "Intro to Dependency Relationships, types and creation.", "Users with edit or full permission, including guests.", "documented_procedure", ""),
        ("DCAP-000073", "PR-0228", "Task checklists", "Checklists group to-do items inside a task. Items can be assigned, nested, and converted to tasks or subtasks.", "SRC-000384", "Native", "Task management", "CLM-000287", "Use task checklists, create and assign steps.", "Members and guests.", "documented_procedure", ""),
        ("DCAP-000074", "PR-0228", "Task attachments", "The task Attachments section accepts files from the device or cloud storage integrations.", "SRC-000388", "Native", "Task management", "CLM-000288", "Custom Fields, subtasks, relationships, and attachments, Attachments section.", "Task editors.", "official_capability_description", ""),
        ("DCAP-000075", "PR-0228", "Assigned comments", "Assigned comments on a task can be viewed and resolved by the assignee.", "SRC-000388", "Native", "Task management", "CLM-000289", "Custom Fields, subtasks, relationships, and attachments, Assigned comments.", "Task participants.", "official_capability_description", ""),
        ("DCAP-000076", "PR-0228", "Task followers", "A user can add themselves and others as followers on a task to receive updates.", "SRC-000373", "Native", "Task management", "CLM-000290", "Intro to tasks, Follow a task.", "Task participants.", "official_capability_description", ""),
        ("DCAP-000077", "PR-0228", "Task templates", "A task can be saved as a template and later applied, including selected properties such as assignees, attachments, checklists, dependencies, and followers.", "SRC-000386", "Native", "Task management", "CLM-000291", "Use task templates, create and apply steps.", "Users with edit or full edit permission, including guests.", "documented_procedure", ""),
        ("DCAP-000078", "PR-0228", "Spreadsheet task import", "The Spreadsheets Importer maps spreadsheet columns to task fields or custom fields and requires a task name.", "SRC-000387", "Native", "Data import", "CLM-000292", "Use the Spreadsheets Importer, import steps and task-name requirement.", "Users with import access. Plan and role limits are stated as varying.", "documented_procedure", ""),
        ("DCAP-000079", "PR-0228", "Custom field location scope", "Custom fields can be added to a Space, Folder, Subfolder, List, or the entire Workspace, and the same field can be used in multiple locations.", "SRC-000376", "Native", "Work configuration", "CLM-000293", "Intro to Custom Fields, Custom Fields by location.", "Members and admins, subject to role.", "official_capability_description", ""),
        ("DCAP-000080", "PR-0228", "Custom fields by task type", "Custom fields by task type appear on tasks of that custom task type anywhere in the Workspace.", "SRC-000376", "Native", "Work configuration", "CLM-000294", "Intro to Custom Fields, Custom Fields by task type.", "Members and admins, subject to role.", "official_capability_description", ""),
        ("DCAP-000081", "PR-0228", "Custom field types", "The custom-fields article names field types including phone, formula, dropdown, location, and other types used for search by AI features.", "SRC-000376", "Native", "Work configuration", "CLM-000295", "Intro to Custom Fields, Custom Field types and AI-searched field list.", "Members and admins, subject to role.", "official_capability_description", ""),
        ("DCAP-000082", "PR-0228", "Custom field permissions", "Guests and limited members cannot create custom fields. On Business Plus and above, members need the Manage Custom Fields permission. Field permissions can hide fields from guests and limited members.", "SRC-000376", "Native", "Access control", "CLM-000296", "Intro to Custom Fields, availability by user role and Set Custom Field permissions.", "Guests, limited members, members, and admins.", "documented_procedure", ""),
        ("DCAP-000083", "PR-0228", "Custom field plan limits", "Free Forever is limited to 60 custom-field uses. Unlimited and higher plans listed in the article have unlimited uses. Pinning and custom role permissions vary by plan.", "SRC-000376", "Limited or partial support", "Work configuration", "CLM-000297", "Intro to Custom Fields, availability by plan.", "Workspace owners and admins.", "official_capability_description", ""),
    ]

    new_caps = []
    new_maps = []
    new_claims = []
    mapping_number = 43
    for item in additions:
        cap_id, product_id, term, description, source_ids, availability, process, claim_id, locator, roles, nature, page = item
        company_id, category_id, version, industry = products[product_id]
        new_caps.append(blank(cap_headers, {
            "discovered_capability_id": cap_id,
            "company_id": company_id,
            "product_id": product_id,
            "vendor_term": term,
            "capability_description": description,
            "category_id": category_id,
            "business_process": process,
            "industry_applicability": industry,
            "product_version": version,
            "edition": "See capability detail record.",
            "deployment_scope": "cloud",
            "documented_limitations": "Limits are recorded only where the examined source stated them.",
            "source_ids": source_ids,
            "verification_status": "VERIFIED",
            "discovery_batch": "B-2.P1",
            "normalization_status": "pending",
            "mapped_feature_ids": "",
            "notes": f"Claim {claim_id}. Deepened pilot review. Not a canonical workzenX feature.",
        }))
        new_maps.append(blank(map_headers, {
            "mapping_id": f"PCM-{mapping_number:04d}",
            "product_id": product_id,
            "discovered_capability_id": cap_id,
            "feature_id": "",
            "availability_classification": availability,
            "source_ids": source_ids,
            "verification_status": "VERIFIED",
            "notes": "Native or integration classification from the examined source. Not a workzenX feature mapping.",
        }))
        mapping_number += 1
        company_for_claim = company_id
        new_claims.append(blank(claim_headers, {
            "claim_id": claim_id,
            "claim_statement": description,
            "claim_type": "documented product capability",
            "company_id": company_for_claim,
            "product_id": product_id,
            "discovered_capability_id": cap_id,
            "feature_id": "",
            "requirement_id": "",
            "confidence_level": "High",
            "verification_status": "VERIFIED",
            "source_ids": source_ids,
            "access_date": ACCESS,
            "notes": f"Evidence location: {locator} Roles: {roles} Deepened pilot. Not a canonical workzenX feature.",
        }))

    append_rows(DATA / "discovered_capabilities.csv", new_caps)
    append_rows(DATA / "product_capability_mappings.csv", new_maps)
    append_rows(DATA / "evidence_claims.csv", new_claims)

    _, capabilities = read_rows(DATA / "discovered_capabilities.csv")
    _, claims = read_rows(DATA / "evidence_claims.csv")
    detail_headers, _ = read_rows(DATA / "capability_details.csv")
    evidence_headers, _ = read_rows(DATA / "claim_source_evidence.csv")
    rel_headers, _ = read_rows(DATA / "capability_relationships.csv")

    grouping_ids = set(groupings)
    details = []
    for index, capability in enumerate(capabilities, start=1):
        cap_id = capability["discovered_capability_id"]
        classification = "broad_functional_grouping" if cap_id in grouping_ids else "independent_capability"
        if cap_id in {"DCAP-000014", "DCAP-000022", "DCAP-000023", "DCAP-000028", "DCAP-000042"}:
            classification = "integration_dependent_function"
        if cap_id in {"DCAP-000013", "DCAP-000039", "DCAP-000082"}:
            classification = "shared_platform_function" if cap_id != "DCAP-000039" else "broad_functional_grouping"
        if cap_id == "DCAP-000083":
            classification = "business_rule"
        industry = capability["industry_applicability"]
        details.append(detail(
            f"CDT-{index:06d}",
            cap_id,
            classification,
            capability["verification_status"],
            business_problem=capability["capability_description"],
            business_users="Recorded from the examined source where roles were stated; otherwise not documented.",
            target_industries=industry,
            cross_industry_applicability=(
                "Documented for hospitality operations."
                if industry == "hospitality"
                else "Documented as a horizontal function. Hospitality-only use is not required by the examined source."
            ),
            works_independently="yes" if classification != "integration_dependent_function" else "no",
            external_system_required="yes" if classification == "integration_dependent_function" else "no",
            subscription_edition_restrictions=capability["edition"] or UNKNOWN,
            notes=capability["notes"],
        ))
    write_rows(DATA / "capability_details.csv", detail_headers, details)

    relationships = []
    rel_n = 1
    children = {
        "DCAP-000002": ["DCAP-000043", "DCAP-000044", "DCAP-000045"],
        "DCAP-000010": ["DCAP-000046", "DCAP-000047", "DCAP-000048", "DCAP-000049", "DCAP-000050", "DCAP-000051"],
        "DCAP-000035": ["DCAP-000036", "DCAP-000040", "DCAP-000041", "DCAP-000070", "DCAP-000071", "DCAP-000072", "DCAP-000073", "DCAP-000074", "DCAP-000075", "DCAP-000076", "DCAP-000077", "DCAP-000078"],
        "DCAP-000039": ["DCAP-000079", "DCAP-000080", "DCAP-000081", "DCAP-000082", "DCAP-000083"],
    }
    for parent, kids in children.items():
        for child in kids:
            relationships.append({
                "relationship_id": f"CREL-{rel_n:06d}",
                "from_capability_id": child,
                "to_capability_id": parent,
                "relationship_type": "grouping_member",
                "notes": "Child of a retained broad functional grouping. Original evidence was not deleted.",
            })
            rel_n += 1
            relationships.append({
                "relationship_id": f"CREL-{rel_n:06d}",
                "from_capability_id": child,
                "to_capability_id": parent,
                "relationship_type": "split_from",
                "notes": "Created because the original record bundled this independently meaningful operation.",
            })
            rel_n += 1
    write_rows(DATA / "capability_relationships.csv", rel_headers, relationships)

    # Evidence rows for every capability claim.
    evidence_rows = []
    evidence_n = 1
    claims_by_id = {row["claim_id"]: row for row in claims}
    for claim in claims:
        if not claim.get("discovered_capability_id"):
            continue
        if claim.get("verification_status") != "VERIFIED":
            continue
        locator = claim.get("notes", "")
        section = locator
        page = ""
        if "Evidence location:" in locator:
            section = locator.split("Evidence location:", 1)[1].split("Roles:", 1)[0].strip()
        nature = "documented_procedure" if claim["product_id"] == "PR-0001" else "official_capability_description"
        if claim["claim_id"] >= "CLM-000257":
            # nature encoded in the addition tuple via claim notes is not stored; default below is overwritten for new claims
            nature = "documented_procedure"
        for source_id in claim["source_ids"].split():
            source = sources_by_id[source_id]
            version = "26.5 G62506-01" if source_id == "SRC-000362" else ""
            evidence_rows.append(evidence(
                f"CSE-{evidence_n:06d}",
                claim["claim_id"],
                source,
                section or source["source_title"],
                page,
                section or source["source_title"],
                nature,
                version,
            ))
            evidence_n += 1
    # Correct nature for overview-only new claims.
    overview_claims = {
        "CLM-000259", "CLM-000260", "CLM-000269", "CLM-000270", "CLM-000274", "CLM-000275",
        "CLM-000284", "CLM-000285", "CLM-000288", "CLM-000289", "CLM-000290", "CLM-000293",
        "CLM-000294", "CLM-000295", "CLM-000297",
    }
    for row in evidence_rows:
        if row["claim_id"] in overview_claims:
            row["evidence_nature"] = "official_capability_description"
        if row["claim_id"] < "CLM-000257" and row["source_id"] in {"SRC-000361", "SRC-000363", "SRC-000364", "SRC-000365", "SRC-000367"}:
            row["evidence_nature"] = "official_capability_description"
    write_rows(DATA / "claim_source_evidence.csv", evidence_headers, evidence_rows)

    coverage_headers, _ = read_rows(DATA / "documentation_coverage.csv")
    units = []

    def add_unit(product_id: str, unit_type: str, title: str, status: str, source_id: str = "", justification: str = "", notes: str = "", parent: str = "") -> None:
        units.append({
            "coverage_unit_id": f"DCV-{len(units)+1:06d}",
            "product_id": product_id,
            "research_batch_id": "B-2.P1",
            "unit_type": unit_type,
            "unit_title": title,
            "parent_unit_id": parent,
            "source_id": source_id,
            "coverage_status": status,
            "disposition_justification": justification,
            "notes": notes or "Declared research unit. Absence from examined text is not evidence that a capability does not exist.",
        })

    opera_parts = [
        ("Getting Started", "Capabilities extracted", "SRC-000362", "Page Composer and flex fields were extracted. Other Getting Started sections remain only partly reviewed."),
        ("Client Relations", "Capabilities extracted", "SRC-000362", "Profile and membership procedures were reviewed. Many profile subsections remain unextracted."),
        ("Reservations", "Capabilities extracted", "SRC-000362", "Look to Book, cancellation, blocks, Room Diary, and loyalty procedures were reviewed. The chapter was not exhausted."),
        ("Front Desk", "Capabilities extracted", "SRC-000362", "Check-in and checkout procedures were reviewed. Other front-desk procedures remain pending."),
        ("Inventory", "Capabilities extracted", "SRC-000362", "Task sheets and out-of-order rooms were reviewed. Other inventory procedures remain pending."),
        ("Cashiering and Finance", "Capabilities extracted", "SRC-000362", "Billing, payments, transfers, cashier closure, and end of day were reviewed. Accounts receivable and fiscal procedures remain pending."),
        ("Reports", "Capabilities extracted", "SRC-000362", "Report access and output were reviewed. Individual reports were not inventoried."),
        ("Role Manager", "Capabilities extracted", "SRC-000362", "Chain role and task assignment were reviewed."),
        ("Exchange", "Capabilities extracted", "SRC-000362", "Exchange overview was reviewed. Interface-specific procedures remain pending."),
        ("Channel", "Pending", "SRC-000362", "The user guide was retrieved. Channel chapter procedures were not reviewed in this deepening pass."),
        ("Mobile", "Pending", "SRC-000362", "Mobile guide parts were identified and not reviewed."),
        ("Administration", "Pending", "SRC-000362", "Administration chapter procedures were not reviewed."),
        ("Toolbox", "Pending", "SRC-000362", "Toolbox procedures were not reviewed."),
        ("Miscellaneous", "Pending", "SRC-000362", "Miscellaneous procedures were not reviewed."),
        ("OPERA Cloud product page", "Reviewed with no new capability", "SRC-000361", "Marketing page reviewed only as product identity context. It was not used as procedure evidence."),
        ("OPERA Cloud 26.4 table of contents", "Reviewed", "SRC-000363", "Used as a contents cross-check. Capability verification relied on the 26.5 guide."),
    ]
    add_unit("PR-0001", "product guide", "OPERA Cloud Services User Guide 26.5", "Retrieved", "SRC-000362", "", "Guide retrieved and partly reviewed chapter by chapter. Publicly documented coverage is not complete.")
    for title, status, source_id, note in opera_parts:
        add_unit("PR-0001", "guide chapter or source", title, status, source_id, "", note, "DCV-000001")

    optii_units = [
        ("Housekeeping general introduction", "Capabilities extracted", "SRC-000364"),
        ("Housekeeping overview of key features", "Duplicate", "SRC-000382"),
        ("Integrations article", "Capabilities extracted", "SRC-000365"),
        ("Project creation", "Capabilities extracted", "SRC-000366"),
        ("Reservation details", "Capabilities extracted", "SRC-000367"),
        ("Timeline lesson", "Capabilities extracted", "SRC-000378"),
        ("Service and Chat overview", "Capabilities extracted", "SRC-000379"),
        ("Projects getting started", "Reviewed", "SRC-000380"),
        ("Preventive maintenance scheduling", "Capabilities extracted", "SRC-000381"),
        ("Release notes 3.31.0", "Capabilities extracted", "SRC-000377"),
        ("Onboarding category", "Pending", ""),
        ("Platform Settings category", "Pending", ""),
        ("Housekeeping lessons beyond the examined introduction and timeline lesson", "Pending", ""),
        ("Service lessons beyond the examined overview", "Pending", ""),
        ("Reports category", "Pending", ""),
        ("Webinars", "Pending", ""),
        ("FAQs", "Pending", ""),
        ("Troubleshooting", "Pending", ""),
        ("Multilingual tutorials", "Pending", ""),
        ("Guest Messaging documentation", "Pending", ""),
        ("Above Property Dashboard documentation beyond release notes", "Pending", ""),
        ("API documentation", "Pending", ""),
    ]
    for title, status, source_id in optii_units:
        justification = "Same feature list as the housekeeping introduction; retained as a duplicate description." if status == "Duplicate" else ""
        add_unit("PR-0226", "help category or article", title, status, source_id, justification)

    homebase_units = [
        ("Time clocks", "Capabilities extracted", "SRC-000368"),
        ("Schedule shifts", "Capabilities extracted", "SRC-000369"),
        ("Schedule Builder", "Capabilities extracted", "SRC-000370"),
        ("Mobile time clock", "Capabilities extracted", "SRC-000371"),
        ("Multi-location payroll", "Capabilities extracted", "SRC-000372"),
        ("Time-off manager experience", "Capabilities extracted", "SRC-000389"),
        ("Time-off employee request", "Capabilities extracted", "SRC-000390"),
        ("Time card review", "Capabilities extracted", "SRC-000391"),
        ("Recommended schedule", "Capabilities extracted", "SRC-000393"),
        ("Help Center topic catalog", "Retrieved", "SRC-000392"),
        ("Getting Started with Homebase", "Pending", "SRC-000392"),
        ("Building Schedules and Tracking Time remaining articles", "Pending", "SRC-000392"),
        ("Running Payroll and Reporting remaining articles", "Pending", "SRC-000392"),
        ("Managing Teams Productivity and Communication", "Pending", "SRC-000392"),
        ("HR Management and Hiring", "Pending", "SRC-000392"),
        ("Integrations and Partners", "Pending", "SRC-000392"),
        ("Changing Settings", "Pending", "SRC-000392"),
        ("Account Management and Billing", "Pending", "SRC-000392"),
        ("Team member help topics", "Pending", "SRC-000392"),
        ("Mobile application documentation beyond examined time-clock and time-off articles", "Pending", ""),
        ("Subscription and plan comparison", "Pending", ""),
    ]
    for title, status, source_id in homebase_units:
        add_unit("PR-0227", "help category or article", title, status, source_id)

    clickup_units = [
        ("Intro to tasks", "Capabilities extracted", "SRC-000373"),
        ("Intro to views", "Capabilities extracted", "SRC-000374"),
        ("Intro to Automations", "Capabilities extracted", "SRC-000375"),
        ("Intro to Custom Fields", "Capabilities extracted", "SRC-000376"),
        ("Dependency relationships", "Capabilities extracted", "SRC-000383"),
        ("Task checklists", "Capabilities extracted", "SRC-000384"),
        ("Customizable ClickUp features", "Capabilities extracted", "SRC-000385"),
        ("Task templates", "Capabilities extracted", "SRC-000386"),
        ("Spreadsheets Importer", "Capabilities extracted", "SRC-000387"),
        ("Task sections for attachments and assigned comments", "Capabilities extracted", "SRC-000388"),
        ("Help Center category inventory beyond examined articles", "Pending", ""),
        ("Hierarchy and sharing administration", "Pending", ""),
        ("Docs, Whiteboards, Chat, and Goals", "Pending", ""),
        ("Dashboards and reporting", "Pending", ""),
        ("Time tracking", "Pending", ""),
        ("Mobile application documentation", "Pending", ""),
        ("API and webhooks", "Pending", ""),
        ("Plan comparison", "Pending", ""),
        ("Release notes", "Pending", ""),
        ("Imports other than spreadsheets", "Pending", ""),
    ]
    for title, status, source_id in clickup_units:
        add_unit("PR-0228", "help article or category", title, status, source_id)

    write_rows(DATA / "documentation_coverage.csv", coverage_headers, units)
    print(f"capabilities {len(capabilities)} claims added {len(new_claims)} coverage units {len(units)}")


if __name__ == "__main__":
    main()
