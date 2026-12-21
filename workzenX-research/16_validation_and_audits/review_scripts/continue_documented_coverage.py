#!/usr/bin/env python3
"""Append capabilities found by continuing documented coverage review.

Rerunning refuses to write if DCAP-000099 already exists.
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


def blank(headers: list[str], values: dict[str, str]) -> dict[str, str]:
    row = {header: "" for header in headers}
    row.update(values)
    return row


def main() -> None:
    _, capabilities = read_rows(DATA / "discovered_capabilities.csv")
    if any(row["discovered_capability_id"] == "DCAP-000099" for row in capabilities):
        raise SystemExit(
            "Refusing to rerun: continued capability DCAP-000099 already exists. Existing evidence was not modified."
        )

    source_headers, sources = read_rows(DATA / "sources.csv")
    claim_headers, claims = read_rows(DATA / "evidence_claims.csv")
    cap_headers, capabilities = read_rows(DATA / "discovered_capabilities.csv")
    map_headers, mappings = read_rows(DATA / "product_capability_mappings.csv")
    detail_headers, details = read_rows(DATA / "capability_details.csv")
    evidence_headers, evidence_rows = read_rows(DATA / "claim_source_evidence.csv")
    rel_headers, relationships = read_rows(DATA / "capability_relationships.csv")
    cov_headers, coverage = read_rows(DATA / "documentation_coverage.csv")

    new_sources = [
        ["SRC-000410", "Mews", "Mews", "The Check-out report", "https://help.mews.com/s/article/check-out-report?language=en_US", "official help article", "", ACCESS, "checkout", "Rendered official help documents the check-out report, multi-reservation checkout, dirty room status, bill closure, and Pro and Enterprise availability.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000411", "Mews", "Mews", "How to change the status of a space", "https://help.mews.com/s/article/change-a-space-s-status?language=en_US", "official help article", "", ACCESS, "housekeeping", "Rendered official help documents changing space status in Mews Operations and the Mews app, including inspected status before check-in and the Perform housekeeping permission.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000412", "Homebase", "Homebase", "How to Set Up Tasks", "https://support.joinhomebase.com/s/article/Task-Manager", "official help article", "2025-08-28", ACCESS, "task manager", "The task article documents shift task lists, assignment by person, role, department, or team, mobile completion, and optional photo proof.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000413", "Homebase", "Homebase", "How to Run an Off-Cycle Payroll", "https://support.joinhomebase.com/s/article/Off-Cycle-Payroll", "official help article", "2026-09-10", ACCESS, "payroll", "The off-cycle payroll article documents paying outside the regular schedule, hour entry or timecard import, and submission cutoffs.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000414", "Homebase", "Homebase", "How to Create Announcements", "https://support.joinhomebase.com/s/article/Team-Messenger-Announcements", "official help article", "2026-07-10", ACCESS, "announcements", "The announcements article documents audience selection, email notice, dashboard pinning, and optional acknowledgment.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000415", "Homebase", "Homebase", "Job Basics: Creating, Editing, Closing and Reposting Jobs", "https://support.joinhomebase.com/s/article/Creating-Job-Posts-Common-FAQs", "official help article", "2026-07-10", ACCESS, "hiring", "The hiring article documents job creation, screener questions, job-board posting, editing, closing, and copying a closed job.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000416", "Homebase", "Homebase", "Homebase Payroll - Common FAQs", "https://support.joinhomebase.com/s/article/Homebase-Payroll-FAQs", "official help article", "2026-09-14", ACCESS, "payroll eligibility", "The payroll FAQ states that only US-based businesses can use Homebase Payroll, while time tracking and scheduling remain available outside the US.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000417", "Optii", "Optii", "Optii Learning Center", "https://help.optiisolutions.com/", "official help index", "", ACCESS, "learning center categories", "The learning center lists onboarding, platform settings, service and chat, housekeeping, projects, reports, webinars, FAQs, release notes, troubleshooting, and other-language tutorials.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000418", "Optii", "Optii", "Optii Housekeeping NEW Platform category", "https://help.optiisolutions.com/optii-housekeeping-new-platform", "official help category", "", ACCESS, "housekeeping lessons", "The housekeeping category lists assignment, attendant, inspection, timeline, exception, mobile, settings, FAQ, and report lessons.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000419", "Optii", "Optii", "NEW Lesson 4 Housekeeping Room Assignments", "https://help.optiisolutions.com/new-lesson-4-housekeeping-room-assignments", "official help article", "", ACCESS, "housekeeping assignment", "The lesson documents rostering, auto-assignment, manual assignment, workload balancing, notes, tags, rush jobs, and room exception actions.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000420", "Optii", "Optii", "Lesson 8 Housekeeping History Report", "https://help.optiisolutions.com/lesson-8-reports-for-optii-housekeeping", "official help article", "2025-04-11", ACCESS, "housekeeping history report", "The lesson documents filters, completion counts, scheduled and actual duration, cost, exception statuses, and job-level history.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000421", "ClickUp", "ClickUp", "ClickUp Help Center", "https://help.clickup.com/hc/en-us", "official help index", "", ACCESS, "help categories", "The help center lists get started, agents, AI, features and ClickApps, chat, integrations and API, mobile, technical support, and privacy categories.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000422", "ClickUp", "ClickUp", "Intro to Docs", "https://help.clickup.com/hc/en-us/articles/6328174371351-Intro-to-Docs", "official help article", "", ACCESS, "docs", "The Docs article documents Docs and wikis, pages, sharing, import and export, comments, and plan availability.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000423", "ClickUp", "ClickUp", "Intro to Dashboards", "https://help.clickup.com/hc/en-us/articles/6312197753239-Intro-to-Dashboards", "official help article", "", ACCESS, "dashboards", "The Dashboards article documents creating dashboards, cards, filters, sharing, PDF export, and plan and role limits.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000424", "ClickUp", "ClickUp", "Intro to time tracking", "https://help.clickup.com/hc/en-us/articles/6304291811479-Intro-to-time-tracking", "official help article", "", ACCESS, "time tracking", "The time-tracking article documents admin enablement, tracking time on tasks, timesheets, reports, guest permissions, and plan limits.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000425", "ClickUp", "ClickUp", "What is Chat?", "https://help.clickup.com/hc/en-us/articles/25790737416855-What-is-Chat", "official help article", "", ACCESS, "chat", "The Chat article documents channels, direct messages, creating tasks from messages, and plan and role limits.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000426", "ClickUp", "ClickUp", "Intro to the mobile app", "https://help.clickup.com/hc/en-us/articles/15145935126679-Intro-to-the-mobile-app", "official help article", "", ACCESS, "mobile", "The mobile article documents iOS and Android task, comment, and Chat use, and lists features unavailable on mobile.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000427", "Cloudbeds", "Cloudbeds", "Cloudbeds Help Center", "https://myfrontdesk.cloudbeds.com/hc/en-us", "official help index", "", ACCESS, "help categories", "The help center lists configuration, front desk, channels, apps, payments, reporting, guest experience, and revenue categories.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000428", "Cloudbeds", "Cloudbeds", "Channel Distribution FAQ", "https://myfrontdesk.cloudbeds.com/hc/en-us/articles/22066119732507-Channel-Distribution-FAQ", "official help article", "2026-07-02", ACCESS, "channel distribution", "The FAQ documents that Cloudbeds sends rates, availability, and stay restrictions to channels, with stated exceptions.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000429", "Cloudbeds", "Cloudbeds", "Add, edit or delete roles", "https://myfrontdesk.cloudbeds.com/hc/en-us/articles/218512377-Add-edit-or-delete-roles", "official help article", "2026-11-06", ACCESS, "roles and permissions", "The roles article documents creating, editing, and deleting roles and assigning privileges, subject to the Roles and Permissions privilege.", "High", "VERIFIED", "retrieved", "research"],
    ]
    for values in new_sources:
        sources.append(blank(source_headers, dict(zip(source_headers, values))))
    sources_by_id = {row["source_id"]: row for row in sources}
    for row in sources:
        if row["source_id"] == "SRC-000362" and "Channel sell limits" not in row["evidence_summary"]:
            row["evidence_summary"] += " Continued chapter review also examined front-desk, inventory, receivables, channel, miscellaneous, mobile, administration, and toolbox procedures recorded in later claims."

    # capability_id, company, product, term, description, category, process, industry, sources, claim, batch, classification, locator, page, section, nature, extra detail
    records = [
        ("DCAP-000099", "CO-0001", "PR-0001", "Walk-in reservation", "The user guide says Walk In creates a reservation and then processes check-in.", "CAT-001", "Front desk", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Creating a Walk In Reservation", "691", "Front Desk, Creating a Walk In Reservation", "documented_procedure", {"workflow_steps": "Open Arrivals, choose Walk In Reservation, create the reservation in Look to Book, assign a room, and check in.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000100", "CO-0001", "PR-0001", "Rooms on hold", "The user guide says a room can be placed on hold so other users cannot assign it, for a configured period or until released.", "CAT-001", "Front desk", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Managing Rooms on Hold", "691", "Front Desk, Managing Rooms on Hold", "documented_procedure", {"business_rules": "Hold duration depends on HOLD condition configuration. A Room Hold Override task is required to take a room held by another user.", "permissions": "Hold conditions available depend on hold tasks assigned to the role.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000101", "CO-0001", "PR-0001", "Swap or shift assigned rooms", "The user guide says assigned rooms can be swapped or shifted between two reservations with matching arrival dates and room type before check-in.", "CAT-001", "Front desk", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Swapping or Shifting Assigned Rooms", "692", "Front Desk, Swapping or Shifting Assigned Rooms", "documented_procedure", {"exceptions_failures": "Swap or shift is not possible when the alternate room is unavailable for the stay or a reservation is marked Do Not Move.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000102", "CO-0001", "PR-0001", "Advance check-in", "The user guide says an arrival reservation for the current business date with a valid payment method can be flagged for Advance Check In, with or without a room.", "CAT-001", "Front desk", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Advance Checking In Reservations", "706", "Front Desk, Advance Checking In Reservations", "documented_procedure", {"preconditions": "Arrival due in on the current business date and a valid payment method.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000103", "CO-0001", "PR-0001", "Mass check-in", "The user guide says Mass Check In checks in multiple block or individual arrival reservations in one process.", "CAT-001", "Front desk", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Checking In Multiple Reservations (Mass Check In)", "716", "Front Desk, Checking In Multiple Reservations", "documented_procedure", {"preconditions": "Reservations must be due in, have a valid payment method, and have vacant assigned rooms where rooms are already assigned.", "exceptions_failures": "Reservations that fail remain in arrival status.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000104", "CO-0001", "PR-0001", "Reverse check-in", "The user guide says a reservation checked in today with a zero balance can be reversed to arrival status.", "CAT-001", "Front desk", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Reversing (Cancelling) Check-In", "730", "Front Desk, Reversing Check-In", "documented_procedure", {"preconditions": "Checked in today and zero balance.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000105", "CO-0001", "PR-0001", "In-house room move", "The user guide says Room Move assigns a different room, and possibly a different room type, to an in-house reservation.", "CAT-001", "Front desk", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Moving an In House Reservation", "730", "Front Desk, Moving an In House Reservation", "documented_procedure", {"exceptions_failures": "A reservation cannot be moved to an Out of Order room.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000106", "CO-0001", "PR-0001", "Quick check-out", "The user guide says Quick Check Out checks out reservations when the payment method is credit card or direct bill, or when the balance is zero.", "CAT-001", "Front desk", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Using Quick Check-Out", "733", "Front Desk, Using Quick Check-Out", "documented_procedure", {"preconditions": "Credit card authorization must cover the balance, direct-bill accounts must not be restricted or over limit, and cash folios must have a zero balance.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000107", "CO-0001", "PR-0001", "Post-stay charging and open folio", "The user guide says a departing reservation can be checked out with Post Stay Charging so the account remains open until the end of the business date.", "CAT-001", "Billing", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Using Post Stay Charging and Open Folio Status", "737", "Front Desk, Post Stay Charging and Open Folio", "documented_procedure", {"configuration_options": "Post Stay Charging can be restricted to payment types in the Reservation Payment Types control.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000108", "CO-0001", "PR-0001", "Scheduled check-out", "The user guide says a due-out reservation with a zero balance can be scheduled to check out automatically at a specified time.", "CAT-001", "Front desk", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Scheduling a Checkout", "739", "Front Desk, Scheduling a Checkout", "documented_procedure", {"exceptions_failures": "Scheduled checkout does not complete if a charge is posted and not settled before the specified time.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000109", "CO-0001", "PR-0001", "Reinstate checked-out reservation", "The user guide says a checked-out reservation can be reinstated only before End of Day on the departure date.", "CAT-001", "Front desk", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Reinstating Checked Out Reservations", "740", "Front Desk, Reinstating Checked Out Reservations", "documented_procedure", {"business_rules": "Reinstatement deducts the room type from inventory and may require overbooking tasks.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000110", "CO-0001", "PR-0001", "Guest messages", "The user guide says Guest Messages can be sent to one reservation or a selected group, marked received, printed, or sent by SMS when the related control and an SMS provider subscription are present.", "CAT-001", "Guest communication", "hospitality", "SRC-000362", "B-2.P1", "integration_dependent_function", "Managing Guest Messages", "741", "Front Desk, Managing Guest Messages", "documented_procedure", {"integration_direction": "outbound to SMS provider or in-room systems when interfaces are configured", "external_system_required": "SMS requires a subscription with an SMS service provider. In-room display requires the related interface.", "works_independently": "partial; printed or on-screen messages do not require SMS", "business_rules": "Guest messages are purged 30 days after checkout, no-show, or cancellation."}),
        ("DCAP-000111", "CO-0001", "PR-0001", "Wake-up calls", "The user guide says wake-up calls can be set, viewed, and cancelled for in-house reservations, with or without a PBX interface.", "CAT-001", "Front desk", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Managing Wake Up Calls", "745", "Front Desk, Managing Wake Up Calls", "documented_procedure", {"preconditions": "The reservation must be in-house.", "integration_direction": "optional outbound to PBX", "external_system_required": "no; PBX interface is optional", "works_independently": "yes"}),
        ("DCAP-000112", "CO-0001", "PR-0001", "Batch room assignment", "The user guide says Room Assignment assigns rooms to multiple reservations for an arrival date, automatically or one reservation at a time.", "CAT-001", "Front desk", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Using Batch Room Assignment", "746", "Front Desk, Using Batch Room Assignment", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000113", "CO-0001", "PR-0001", "Inventory restrictions", "The user guide documents viewing and adding inventory restrictions, including house-level restrictions.", "CAT-001", "Inventory", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Managing Restrictions", "785", "Inventory, Managing Restrictions", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000114", "CO-0001", "PR-0001", "Property availability", "The user guide says Property Availability shows house and room-type availability, and room-class availability when that control is active.", "CAT-001", "Inventory", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Viewing Property Availability", "791", "Inventory, Viewing Property Availability", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000115", "CO-0001", "PR-0001", "Sell limits", "The user guide says Sell Limits set booking limits for a date period at house, room class, or room type level, including overbooking or underbooking.", "CAT-001", "Inventory", "hospitality", "SRC-000362", "B-2.P1", "business_rule", "Managing Sell Limits", "792", "Inventory, Managing Sell Limits", "documented_procedure", {"business_rules": "A positive sell limit allows overbooking. A negative sell limit underbooks.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000116", "CO-0001", "PR-0001", "Housekeeping board", "The user guide says the Housekeeping Board shows room status and reservation details and can update the status of one room or a range of rooms.", "CAT-001", "Housekeeping", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Using the Housekeeping Board", "796", "Inventory, Using the Housekeeping Board", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000117", "CO-0001", "PR-0001", "Room discrepancies", "The user guide says housekeeping can mark a room Skip or Sleep discrepant when housekeeping status conflicts with front-office occupancy.", "CAT-001", "Housekeeping", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Managing Room Discrepancies", "800", "Inventory, Managing Room Discrepancies", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000118", "CO-0001", "PR-0001", "Room maintenance requests", "The user guide says Room Maintenance records and resolves guest-room maintenance requests and can assign them by staff skills or qualifications.", "CAT-001", "Maintenance", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Managing Room Maintenance Requests", "802", "Inventory, Managing Room Maintenance Requests", "documented_procedure", {"cross_industry_applicability": "Documented for guest rooms. Maintenance request handling is not limited by the source to a single hotel brand workflow.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000119", "CO-0001", "PR-0001", "Out of service rooms", "The user guide says Out of Service rooms stay in inventory and can still be assigned if needed.", "CAT-001", "Inventory", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Managing Out of Service Rooms", "805", "Inventory, Managing Out of Service Rooms", "documented_procedure", {"business_rules": "Out of Service rooms are not removed from room inventory.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000120", "CO-0001", "PR-0001", "Room conditions", "The user guide says a temporary room condition can make a room available or unavailable in Available Room search, depending on the condition code.", "CAT-001", "Inventory", "hospitality", "SRC-000362", "B-2.P1", "configuration_option", "Managing Room Conditions", "806", "Inventory, Managing Room Conditions", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000121", "CO-0001", "PR-0001", "Attendant console", "The user guide says the Attendant Console shows housekeeping attendant progress, room service time, credits, and location from the task-sheet companion.", "CAT-001", "Housekeeping", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Using the Attendant Console", "808", "Inventory, Using the Attendant Console", "documented_procedure", {"dependencies": "Information is gathered from the Mobile Task Sheet Companion or Task Sheet Companion.", "works_independently": "depends on task-sheet companion use", "external_system_required": "no"}),
        ("DCAP-000122", "CO-0001", "PR-0001", "Channel sell limits", "The user guide documents setting sell limits for a distribution channel, room type, date range, and days of week.", "CAT-001", "Distribution", "hospitality", "SRC-000362", "B-2.P1", "integration_dependent_function", "Managing Channel Sell Limits", "1032", "Channel, Managing Channel Sell Limits", "documented_procedure", {"workflow_steps": "Open Channel Inventory, search, choose Manage Sell Limits, create the limit, and save.", "integration_direction": "outbound availability control toward distribution channels", "external_system_required": "yes, a distribution channel", "works_independently": "no"}),
        ("DCAP-000123", "CO-0001", "PR-0001", "Room key encoding", "The user guide says Property Interface Control can create and manage room keys independently of check-in, and reports a failure reason if a key cannot be cut.", "CAT-001", "Front desk", "hospitality", "SRC-000362", "B-2.P1", "integration_dependent_function", "Managing Room Keys", "1046", "Miscellaneous, Managing Room Keys", "documented_procedure", {"integration_direction": "outbound to door lock system", "external_system_required": "yes, door lock system", "works_independently": "no", "exceptions_failures": "If the key cannot be cut, a Key Failed message displays the reason."}),
        ("DCAP-000124", "CO-0001", "PR-0001", "Service requests", "The user guide says service requests track incidents, complaints, or general requests and can be associated with a profile, reservation, or room.", "CAT-001", "Guest services", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Managing Service Requests", "1054", "Miscellaneous, Managing Service Requests", "documented_procedure", {"business_rules": "Each opened service request must be resolved and later followed up before it is completed and closed.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000125", "CO-0001", "PR-0001", "Changes log", "The user guide says the Changes Log records the user, date, time, activity type, and description of operational and configuration changes.", "CAT-001", "Audit", "hospitality", "SRC-000362", "B-2.P1", "shared_platform_function", "Viewing Changes Log Details", "1055", "Miscellaneous, Viewing Changes Log Details", "documented_procedure", {"regional_restrictions": "South Korea properties can display workstation device details when the related control is active.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000126", "CO-0001", "PR-0001", "Log It shift handover", "The user guide says Log It records department log-book entries for shift handover and future reminders.", "CAT-001", "Operations communication", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Managing Log It", "1056", "Miscellaneous, Managing Log It", "documented_procedure", {"works_independently": "yes", "external_system_required": "no", "cross_industry_applicability": "Documented as department handover. The examined passage is inside a hotel PMS guide."}),
        ("DCAP-000127", "CO-0001", "PR-0001", "Track It item requests", "The user guide documents Track It requests for parcel, valet, baggage, or lost items, including location, action, and assignment.", "CAT-001", "Guest services", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Managing Track It Requests", "1058", "Miscellaneous, Managing Track It Requests", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000128", "CO-0001", "PR-0001", "Data exports", "The user guide documents creating and generating exports from a template or a blank definition, including prompted date parameters for manual runs.", "CAT-036", "Data export", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Managing Exports and Generating Exports", "1062", "Miscellaneous, Exports", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000129", "CO-0001", "PR-0001", "Scheduled exports", "The user guide says exports can be scheduled at a defined frequency, with documented limits on hourly, daily, and parameterized schedules.", "CAT-036", "Data export", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Managing Scheduled Exports", "1128", "Miscellaneous, Managing Scheduled Exports", "documented_procedure", {"business_rules": "No more than five scheduled exports in the same hourly frequency, no more than 20 exports per day, and exports that require parameter input cannot be scheduled.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000130", "CO-0001", "PR-0001", "eFolio export", "The user guide says folio data can be exported to XML during End of Day or on demand, and eFolio export is not supported by scheduled exports.", "CAT-001", "Billing", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Using eFolio Exports", "1140", "Miscellaneous, Using eFolio Exports", "documented_procedure", {"business_rules": "eFolio Export is not supported by scheduled exports.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000131", "CO-0001", "PR-0001", "Fiscal supporting documents", "The user guide says information folios, pro-forma folios, and confirmation letters can be generated as supporting documents for a fiscal partner and resent when status is Failure.", "CAT-001", "Fiscal compliance", "hospitality", "SRC-000362", "B-2.P1", "integration_dependent_function", "Using Supporting Documents", "1193", "Miscellaneous, Using Supporting Documents", "documented_procedure", {"integration_direction": "outbound to fiscal partner", "external_system_required": "yes, fiscal partner", "works_independently": "no"}),
        ("DCAP-000132", "CO-0001", "PR-0001", "Async API queue monitoring", "The user guide says the Async Queue screen lets integration administrators monitor asynchronous API requests and their results.", "CAT-036", "Integration monitoring", "hospitality", "SRC-000362", "B-2.P1", "integration_dependent_function", "Monitoring Async Queue", "1194", "Miscellaneous, Monitoring Async Queue", "documented_procedure", {"user_roles": "Integration Administrators", "integration_direction": "inbound monitoring of asynchronous API jobs", "external_system_required": "used for integration jobs", "works_independently": "monitoring is internal; the jobs originate from asynchronous APIs"}),
        ("DCAP-000133", "CO-0001", "PR-0001", "Service order management", "The user guide says Service Order Management records, assigns, prioritizes, tracks, and completes guest and internal service requests, including room issues and repairs.", "CAT-001", "Maintenance", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Using Service Order Management Workspace", "1196", "Miscellaneous, Service Order Management", "documented_procedure", {"works_independently": "yes", "external_system_required": "no", "cross_industry_applicability": "The workspace manages operational work orders. The examined passage is inside a hotel PMS guide."}),
        ("DCAP-000134", "CO-0001", "PR-0001", "Accounts receivable", "The user guide says Accounts Receivables creates AR accounts linked to profiles and manages invoices and payment collection, including direct-bill balances transferred after end of day.", "CAT-001", "Accounts receivable", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Accounts Receivables", "853", "Financials, Accounts Receivables", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000135", "CO-0001", "PR-0001", "Mobile task companion", "The user guide says the mobile Task Companion provides real-time housekeeping task management and can restrict an attendant to the assigned task sheet.", "CAT-001", "Housekeeping", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "PWA - Task Companion", "1452", "Mobile Progressive Web App, Task Companion", "documented_procedure", {"permissions": "Without Access All Task Assignments, the user can access only the assigned task sheet.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000136", "CO-0001", "PR-0001", "Mobile room status update", "The user guide says mobile Room Status updates a room status and, when the discrepant-room control is active, can mark a skip or sleep discrepancy.", "CAT-001", "Housekeeping", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Mobile Room Status", "1529", "Mobile, Room Status", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000137", "CO-0001", "PR-0001", "Enterprise administration configuration", "The user guide says the Enterprise menu configures global property and control settings, interfaces, scheduled processes, and images. Individual configuration procedures were not exhausted.", "CAT-001", "Administration", "hospitality", "SRC-000362", "B-2.P1", "broad_functional_grouping", "Enterprise Administration", "1538", "Administration, Enterprise Administration", "official_capability_description", {"user_roles": "Users responsible for global property and control settings.", "outstanding_questions": "Individual enterprise configuration procedures remain pending.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000138", "CO-0001", "PR-0001", "Data synchronization utilities", "The user guide says synchronization utilities recalculate inventory, block rates, stay records, financial statistics, and related data, and can synchronize future room availability.", "CAT-001", "Administration", "hospitality", "SRC-000362", "B-2.P1", "independent_capability", "Utilities, Data Synchronization and Synchronizing Room Inventory", "3075", "Toolbox, Utilities", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000139", "CO-0126", "PR-0226", "Housekeeping room assignment", "The housekeeping assignment lesson documents rostering staff and assigning departure, stayover, and inspection jobs by auto-assignment or manual assignment.", "CAT-015", "Housekeeping", "hospitality", "SRC-000419", "B-2.P1", "independent_capability", "Step 1 Roster Your Staff and Step 2 Room Allocation", "", "NEW Lesson 4 Housekeeping Room Assignments", "documented_procedure", {"user_roles": "Hotel managers, housekeeping managers, and supervisors named in the lesson.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000140", "CO-0126", "PR-0226", "Housekeeping room exception actions", "The assignment lesson documents marking a room Do Not Disturb, No Service Required, or Sleep Out, and marking a job as rush.", "CAT-015", "Housekeeping", "hospitality", "SRC-000419", "B-2.P1", "independent_capability", "Step 4 Add Notes, Tags, and Special Actions", "", "NEW Lesson 4 Housekeeping Room Assignments", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000141", "CO-0126", "PR-0226", "Housekeeping history report", "The history-report lesson documents filters, completion counts, scheduled and actual duration, cost, exception statuses, and job-level history.", "CAT-015", "Housekeeping reporting", "hospitality", "SRC-000420", "B-2.P1", "independent_capability", "What is the Housekeeping History Report?", "", "Lesson 8 Housekeeping History Report", "documented_procedure", {"user_roles": "Managers named in the lesson.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000142", "CO-0127", "PR-0227", "Shift task lists", "The task article documents creating repeating or one-time tasks assigned to a person, role, department, or the whole team, with mobile completion and optional photo proof.", "CAT-041", "Task management", "cross-industry", "SRC-000412", "B-2.P1", "independent_capability", "How to Set Up Tasks", "", "How to Set Up Tasks", "documented_procedure", {"permissions": "Managers or general managers can create tasks when they have the Team Permission to contribute to the Manager Log.", "subscription_edition_restrictions": "Task Manager is available on the web and mobile scheduling app, and not on the Time Clock tablet app.", "works_independently": "yes", "external_system_required": "no", "cross_industry_applicability": "Documented for team shift tasks. The article uses opening and kitchen examples and is not limited to hotels.", "target_industries": "cross-industry workforce operations"}),
        ("DCAP-000143", "CO-0127", "PR-0227", "Run payroll from timecards", "The multi-location payroll article documents starting payroll so the run pulls timecards for the pay period.", "CAT-040", "Payroll", "cross-industry", "SRC-000372 SRC-000416", "B-2.P1", "independent_capability", "Running Payroll for Multiple Locations", "", "How to Run Payroll Across Multiple Locations", "documented_procedure", {"regional_restrictions": "The payroll FAQ states that only US-based businesses can use Homebase Payroll.", "works_independently": "depends on time records already captured", "external_system_required": "no", "cross_industry_applicability": "Payroll is documented for businesses generally, with the US eligibility restriction.", "target_industries": "cross-industry payroll"}),
        ("DCAP-000144", "CO-0127", "PR-0227", "Off-cycle payroll", "The off-cycle article documents paying outside the regular schedule by entering hours or importing timecards, then submitting the run.", "CAT-040", "Payroll", "cross-industry", "SRC-000413 SRC-000416", "B-2.P1", "independent_capability", "Running an Off-Cycle Payroll", "", "How to Run an Off-Cycle Payroll", "documented_procedure", {"regional_restrictions": "The payroll FAQ states that only US-based businesses can use Homebase Payroll.", "business_rules": "Off-cycle runs use the same withholding, deduction, and contribution fields as a regular run. Direct deposit follows the regular processing timeline.", "works_independently": "yes", "external_system_required": "no", "target_industries": "cross-industry payroll"}),
        ("DCAP-000145", "CO-0127", "PR-0227", "Team announcements", "The announcements article documents sending a company announcement to a selected audience, notifying users by email, and optionally requiring acknowledgment.", "CAT-041", "Team communication", "cross-industry", "SRC-000414", "B-2.P1", "independent_capability", "Creating a New Announcement", "", "How to Create Announcements", "documented_procedure", {"preconditions": "Announcements cannot be created if employee messaging is turned off.", "exceptions_failures": "Announcements cannot be deleted. They can be unpinned and disappear after acknowledgment.", "works_independently": "yes", "external_system_required": "no", "target_industries": "cross-industry workforce communication"}),
        ("DCAP-000146", "CO-0127", "PR-0227", "Job posting and hiring intake", "The hiring article documents creating a job, screening questions, posting to named job boards, editing a live job, closing a job, and copying a closed job.", "CAT-041", "Hiring", "cross-industry", "SRC-000415", "B-2.P1", "integration_dependent_function", "How do I create a job?", "", "Job Basics", "documented_procedure", {"integration_direction": "outbound to job boards", "external_system_required": "external job boards are used when posting beyond the Homebase career page", "works_independently": "career-page posting can be used without external boards; the article says that may produce fewer applicants", "subscription_edition_restrictions": "Dealbreakers are available for Homebase Hiring subscribers.", "target_industries": "cross-industry hiring"}),
        ("DCAP-000147", "CO-0128", "PR-0228", "Docs and wikis", "The Docs article documents creating Docs and wikis, pages, sharing, import and export, and comments. Docs are available on every plan.", "CAT-044", "Document collaboration", "cross-industry", "SRC-000422", "B-2.P1", "independent_capability", "What you'll need and Create a Doc", "", "Intro to Docs", "documented_procedure", {"subscription_edition_restrictions": "Docs are available on every ClickUp plan. Protecting Docs and pages is available on Business Plus and above.", "works_independently": "yes", "external_system_required": "no", "target_industries": "cross-industry work management"}),
        ("DCAP-000148", "CO-0128", "PR-0228", "Dashboards", "The Dashboards article documents creating a dashboard from scratch or a template, adding cards, filtering, sharing, and exporting a PDF.", "CAT-044", "Reporting", "cross-industry", "SRC-000423", "B-2.P1", "independent_capability", "Create a Dashboard", "", "Intro to Dashboards", "documented_procedure", {"subscription_edition_restrictions": "Dashboard availability and limits vary by plan and user role.", "works_independently": "yes", "external_system_required": "no", "target_industries": "cross-industry work management"}),
        ("DCAP-000149", "CO-0128", "PR-0228", "Time tracking", "The time-tracking article documents enabling time tracking, tracking time on tasks, editing entries, using timesheets, and reporting.", "CAT-044", "Time tracking", "cross-industry", "SRC-000424", "B-2.P1", "independent_capability", "Enable time tracking and Use timesheets", "", "Intro to time tracking", "documented_procedure", {"user_roles": "An admin or owner must enable time tracking.", "subscription_edition_restrictions": "Feature availability and limits vary by plan. Tracking time without a task is available on Business Plan and above.", "works_independently": "yes", "external_system_required": "no", "target_industries": "cross-industry time tracking", "cross_industry_applicability": "The article names software implementations, client deliverables, or any kind of work."}),
        ("DCAP-000150", "CO-0128", "PR-0228", "Chat channels and direct messages", "The Chat article documents channels, direct messages, and creating tasks from chat messages.", "CAT-044", "Team communication", "cross-industry", "SRC-000425", "B-2.P1", "independent_capability", "Channels and Direct messages", "", "What is Chat?", "documented_procedure", {"subscription_edition_restrictions": "Feature availability and limits vary by plan and user role.", "works_independently": "yes", "external_system_required": "no", "target_industries": "cross-industry team communication"}),
        ("DCAP-000151", "CO-0128", "PR-0228", "Mobile task and communication access", "The mobile article documents updating tasks, replying to comments and Chat, and lists features that are not available on the mobile app.", "CAT-044", "Mobile access", "cross-industry", "SRC-000426", "B-2.P1", "shared_platform_function", "Mobile features and Features not available on mobile", "", "Intro to the mobile app", "documented_procedure", {"subscription_edition_restrictions": "The mobile app is available on every plan and only for iOS and Android.", "exceptions_failures": "Whiteboards, Gantt view, dashboard creation and editing, templates, billing settings, Goals, new custom fields, guest invites, and timesheet approvals are not available on mobile.", "works_independently": "mobile access depends on the workspace", "external_system_required": "no", "target_industries": "cross-industry work management"}),
        ("DCAP-000152", "CO-0002", "PR-0011", "Check-out report", "The rendered check-out report article documents checking out one or more reservations with a zero balance, marking rooms dirty, and closing open bill items.", "CAT-001", "Front desk", "hospitality", "SRC-000410", "B-2.B1.1", "independent_capability", "Reservations available for check-out", "", "The Check-out report", "documented_procedure", {"subscription_edition_restrictions": "The Check-out report is only available for Pro and Enterprise subscriptions.", "exceptions_failures": "A booking is not listed as available when a companion still has a remaining balance. Items not allocated to a bill at check-in cannot be closed by checkout.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000153", "CO-0002", "PR-0011", "Change space status", "The rendered space-status article documents changing a space status in Mews Operations or the Mews app, including Clean, Inspected, or Out of service.", "CAT-001", "Housekeeping", "hospitality", "SRC-000411", "B-2.B1.1", "independent_capability", "In Mews Operations and In the Mews app", "", "How to change the status of a space", "documented_procedure", {"permissions": "The Perform housekeeping permission is required to inspect a space and mark it Inspected.", "business_rules": "A space must be inspected and marked Inspected before a reservation can be checked into it.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000154", "CO-0003", "PR-0013", "Channel rate and availability distribution", "The channel FAQ documents that Cloudbeds sends room rates, availability, and minimum and maximum stay restrictions to distribution channels, with stated channel exceptions.", "CAT-001", "Distribution", "hospitality", "SRC-000428", "B-2.B1.1", "integration_dependent_function", "What information does Cloudbeds PMS send to distribution channels?", "", "Channel Distribution FAQ", "official_capability_description", {"integration_direction": "outbound to distribution channels", "external_system_required": "yes, distribution channels", "works_independently": "no", "business_rules": "Calendar-based channels such as Airbnb iCal and VRBO accept and transmit availability only. Additional guest prices are not sent to channel extranets."}),
        ("DCAP-000155", "CO-0003", "PR-0013", "Role and permission configuration", "The roles article documents creating, editing, and deleting roles and assigning privileges. The Roles and Permissions privilege is required.", "CAT-001", "Access control", "hospitality", "SRC-000429", "B-2.B1.1", "shared_platform_function", "Add a role", "", "Add, edit or delete roles", "documented_procedure", {"permissions": "The Roles and Permissions privilege is required.", "exceptions_failures": "Deleting a role cannot be undone.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000156", "CO-0003", "PR-0013", "Add folio charges", "The folio article documents adding products, taxes or fees, and room revenue to a reservation folio.", "CAT-001", "Billing", "hospitality", "SRC-000402", "B-2.B1.1", "independent_capability", "Add items to the folio", "", "Reservation Details: Overview and Folio actions", "documented_procedure", {"business_rules": "Room revenue service date must fall within the stay.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000157", "CO-0003", "PR-0013", "Post folio payment", "The folio article documents adding or recording a guest payment, including stored card, terminal, new card, or pay-by-link methods.", "CAT-001", "Billing", "hospitality", "SRC-000402", "B-2.B1.1", "independent_capability", "Add items to the folio, Payment", "", "Reservation Details: Overview and Folio actions", "documented_procedure", {"works_independently": "yes", "external_system_required": "terminal and pay-by-link depend on payment setup", "integration_direction": "payment collection may use a terminal or payment link"}),
        ("DCAP-000158", "CO-0003", "PR-0013", "Adjust folio charges", "The folio article documents adjusting existing charges when the adjustment date falls within the stay.", "CAT-001", "Billing", "hospitality", "SRC-000402", "B-2.B1.1", "independent_capability", "Add items to the folio, Adjustment", "", "Reservation Details: Overview and Folio actions", "documented_procedure", {"business_rules": "The adjustment date must fall within the stay.", "works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000159", "CO-0003", "PR-0013", "Refund folio payment", "The folio article documents adding a refund transaction on the reservation folio.", "CAT-001", "Billing", "hospitality", "SRC-000402", "B-2.B1.1", "independent_capability", "Add items to the folio, Refund", "", "Reservation Details: Overview and Folio actions", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
        ("DCAP-000160", "CO-0003", "PR-0013", "Create folio invoice", "The folio article documents creating an invoice or pro forma invoice from the folio and emailing, printing, or exporting folio information.", "CAT-001", "Billing", "hospitality", "SRC-000402", "B-2.B1.1", "independent_capability", "Configure the folio and use more actions", "", "Reservation Details: Overview and Folio actions", "documented_procedure", {"works_independently": "yes", "external_system_required": "no"}),
    ]

    claim_number = 313
    mapping_number = 99
    detail_number = 99
    evidence_number = 111
    for item in records:
        (cap_id, company, product, term, description, category, process, industry, source_ids, batch, classification, locator, page, section, nature, extra) = item
        claim_id = f"CLM-{claim_number:06d}"
        claim_number += 1
        capabilities.append(blank(cap_headers, {
            "discovered_capability_id": cap_id,
            "company_id": company,
            "product_id": product,
            "vendor_term": term,
            "capability_description": description,
            "category_id": category,
            "business_process": process,
            "industry_applicability": industry,
            "product_version": "examined official documentation",
            "edition": "See capability detail record.",
            "deployment_scope": "cloud",
            "documented_limitations": "Limits are recorded only where the examined source stated them.",
            "source_ids": source_ids,
            "verification_status": "VERIFIED",
            "discovery_batch": batch,
            "normalization_status": "pending",
            "mapped_feature_ids": "",
            "notes": f"Claim {claim_id}. Continued documentation review. Not a canonical workzenX feature.",
        }))
        claims.append(blank(claim_headers, {
            "claim_id": claim_id,
            "claim_statement": description,
            "claim_type": "documented product capability",
            "company_id": company,
            "product_id": product,
            "discovered_capability_id": cap_id,
            "feature_id": "",
            "requirement_id": "",
            "confidence_level": "High",
            "verification_status": "VERIFIED",
            "source_ids": source_ids,
            "access_date": ACCESS,
            "notes": f"Evidence location: {section}. Continued documentation review. Not a canonical workzenX feature.",
        }))
        mappings.append(blank(map_headers, {
            "mapping_id": f"PCM-{mapping_number:04d}",
            "product_id": product,
            "discovered_capability_id": cap_id,
            "feature_id": "",
            "availability_classification": "Available through integration" if classification == "integration_dependent_function" else "Native",
            "source_ids": source_ids,
            "verification_status": "VERIFIED",
            "notes": "Availability classification from the examined source. Not a workzenX feature mapping.",
        }))
        mapping_number += 1
        detail = blank(detail_headers, {
            "detail_id": f"CDT-{detail_number:06d}",
            "discovered_capability_id": cap_id,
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
            "regional_restrictions": UNKNOWN,
            "outstanding_questions": "Further procedure detail remains pending where the examined passage did not state it.",
            "business_problem": description,
            "business_users": extra.get("user_roles", "Users named by the source where stated; otherwise not documented."),
            "target_industries": extra.get("target_industries", industry),
            "required_master_data": UNKNOWN,
            "works_independently": extra.get("works_independently", "insufficient evidence"),
            "external_system_required": extra.get("external_system_required", "insufficient evidence"),
            "cross_industry_applicability": extra.get("cross_industry_applicability", "Recorded only as research evidence. No workzenX packaging decision."),
            "integration_portability": UNKNOWN,
            "evidence_verification_level": "VERIFIED",
            "notes": "Research classification only. Not a workzenX feature.",
        })
        detail.update({key: value for key, value in extra.items() if key in detail})
        details.append(detail)
        detail_number += 1
        primary_source = sources_by_id[source_ids.split()[0]]
        evidence_rows.append({
            "evidence_id": f"CSE-{evidence_number:06d}",
            "claim_id": claim_id,
            "source_id": primary_source["source_id"],
            "exact_url": primary_source["source_url"],
            "document_title": primary_source["source_title"],
            "document_version": primary_source.get("publication_or_update_date", ""),
            "chapter_or_section": section,
            "page_number": page,
            "passage_locator": locator,
            "retrieval_status": primary_source["retrieval_result"],
            "access_date": ACCESS,
            "evidence_nature": nature,
            "reviewer_disposition": "accepted_for_claim",
            "notes": "Locator recorded so the claim can be checked without reproducing the source passage.",
        })
        evidence_number += 1
        if len(source_ids.split()) > 1:
            second = sources_by_id[source_ids.split()[1]]
            evidence_rows.append({
                "evidence_id": f"CSE-{evidence_number:06d}",
                "claim_id": claim_id,
                "source_id": second["source_id"],
                "exact_url": second["source_url"],
                "document_title": second["source_title"],
                "document_version": second.get("publication_or_update_date", ""),
                "chapter_or_section": "Homebase Payroll eligibility",
                "page_number": "",
                "passage_locator": "Can I use Homebase Payroll if my business is outside of the US?",
                "retrieval_status": second["retrieval_result"],
                "access_date": ACCESS,
                "evidence_nature": "official_capability_description",
                "reviewer_disposition": "accepted_for_claim",
                "notes": "Used only for the documented US eligibility restriction.",
            })
            evidence_number += 1

    for row in details:
        if row["discovered_capability_id"] == "DCAP-000093":
            row["research_classification"] = "broad_functional_grouping"
            row["notes"] = "Retained as a broad functional grouping after folio actions were recorded separately. Research classification only."
    rel_number = 53
    for child in ["DCAP-000156", "DCAP-000157", "DCAP-000158", "DCAP-000159", "DCAP-000160"]:
        relationships.append({
            "relationship_id": f"CREL-{rel_number:06d}",
            "from_capability_id": child,
            "to_capability_id": "DCAP-000093",
            "relationship_type": "grouping_member",
            "notes": "Folio action recorded separately from the retained reservation folio grouping.",
        })
        rel_number += 1
        relationships.append({
            "relationship_id": f"CREL-{rel_number:06d}",
            "from_capability_id": child,
            "to_capability_id": "DCAP-000093",
            "relationship_type": "split_from",
            "notes": "Created because the original folio record bundled independently meaningful accounting operations.",
        })
        rel_number += 1

    updates = {
        "DCV-000011": ("Capabilities extracted", "SRC-000362", "Channel sell limits and channel inventory setup were reviewed. Channel procedures were not exhausted."),
        "DCV-000012": ("Capabilities extracted", "SRC-000362", "Progressive web app task companion and mobile room status were reviewed. Other mobile procedures and the legacy mobile part remain pending."),
        "DCV-000013": ("Reviewed", "SRC-000362", "Enterprise Administration introduction and configuration headings were reviewed. Individual configuration procedures remain pending."),
        "DCV-000014": ("Capabilities extracted", "SRC-000362", "Toolbox introduction and data synchronization were reviewed. Other toolbox utilities remain pending."),
        "DCV-000015": ("Capabilities extracted", "SRC-000362", "Room keys, service requests, changes log, Log It, Track It, exports, supporting documents, async queue, and service orders were reviewed. Remaining miscellaneous procedures were not exhausted."),
        "DCV-000030": ("Pending", "SRC-000418", "Housekeeping category inventory was retrieved. Assignment and history-report lessons were examined separately. Other housekeeping lessons remain pending."),
        "DCV-000071": ("Retrieved", "SRC-000421", "Help-center categories were retrieved. Examined feature articles are recorded as separate units."),
        "DCV-000073": ("Capabilities extracted", "SRC-000422", "Intro to Docs and What is Chat were examined. Whiteboards and Goals remain pending."),
        "DCV-000074": ("Capabilities extracted", "SRC-000423", "Intro to Dashboards was examined. Individual dashboard card articles remain pending."),
        "DCV-000075": ("Capabilities extracted", "SRC-000424", "Intro to time tracking was examined. Time-tracking integration articles remain pending."),
        "DCV-000076": ("Capabilities extracted", "SRC-000426", "Intro to the mobile app was examined. Platform-specific mobile articles remain pending."),
        "DCV-000091": ("Capabilities extracted", "SRC-000411", "The official space-status article was rendered and examined. The earlier guessed URL remains unavailable and is recorded separately."),
        "DCV-000097": ("Pending", "SRC-000427", "Help-center categories were retrieved again. Configuration Hub articles remain pending."),
    }
    for row in coverage:
        if row["coverage_unit_id"] in updates:
            status, source_id, note = updates[row["coverage_unit_id"]]
            row["coverage_status"] = status
            row["source_id"] = source_id
            row["notes"] = note
            if status != "Pending":
                row["disposition_justification"] = ""

    new_coverage = [
        ["DCV-000111", "PR-0001", "B-2.P1", "guide procedure group", "Front Desk procedures beyond original check-in and checkout", "DCV-000005", "SRC-000362", "Capabilities extracted", "", "Walk-in, hold, room move, advance and mass check-in, reverse check-in, guest messages, wake-up calls, and batch assignment were reviewed. Other front-desk procedures remain pending."],
        ["DCV-000112", "PR-0001", "B-2.P1", "guide procedure group", "Inventory procedures beyond task sheets and out-of-order rooms", "DCV-000006", "SRC-000362", "Capabilities extracted", "", "Restrictions, availability, sell limits, housekeeping board, discrepancies, maintenance, out of service, room conditions, and attendant console were reviewed."],
        ["DCV-000113", "PR-0001", "B-2.P1", "guide procedure group", "Accounts Receivables", "DCV-000007", "SRC-000362", "Capabilities extracted", "", "Accounts Receivables introduction was reviewed. Invoice and payment procedures inside the chapter remain pending."],
        ["DCV-000114", "PR-0001", "B-2.P1", "guide part", "OPERA Cloud Mobile Application legacy", "DCV-000012", "SRC-000362", "Pending", "", "Legacy mobile part was identified and not reviewed."],
        ["DCV-000115", "PR-0001", "B-2.P1", "guide procedure group", "Administration configuration procedures", "DCV-000013", "SRC-000362", "Pending", "", "Configuration headings were inventoried. Individual administration procedures were not reviewed."],
        ["DCV-000116", "PR-0001", "B-2.P1", "guide procedure group", "Toolbox utilities other than data synchronization", "DCV-000014", "SRC-000362", "Pending", "", "Data management, business date, room utilities, and transaction management remain pending."],
        ["DCV-000117", "PR-0226", "B-2.P1", "help index", "Optii Learning Center home", "", "SRC-000417", "Retrieved", "", "Category list retrieved."],
        ["DCV-000118", "PR-0226", "B-2.P1", "help article", "Housekeeping room assignments lesson", "DCV-000030", "SRC-000419", "Capabilities extracted", "", "Assignment lesson examined."],
        ["DCV-000119", "PR-0226", "B-2.P1", "help article", "Housekeeping history report lesson", "DCV-000030", "SRC-000420", "Capabilities extracted", "", "History report lesson examined."],
        ["DCV-000120", "PR-0226", "B-2.P1", "help article", "Housekeeping attendant job lesson", "DCV-000030", "", "Pending", "", "Lesson 6 was identified from the category page and not fully examined in this pass."],
        ["DCV-000121", "PR-0227", "B-2.P1", "help article", "Task Manager", "DCV-000053", "SRC-000412", "Capabilities extracted", "", "Task Manager article examined. Other team-management articles remain pending."],
        ["DCV-000122", "PR-0227", "B-2.P1", "help article", "Off-cycle payroll", "DCV-000052", "SRC-000413", "Capabilities extracted", "", "Off-cycle payroll article examined."],
        ["DCV-000123", "PR-0227", "B-2.P1", "help article", "Payroll eligibility FAQ", "DCV-000052", "SRC-000416", "Reviewed", "", "Used for the documented US payroll restriction."],
        ["DCV-000124", "PR-0227", "B-2.P1", "help article", "Team announcements", "DCV-000053", "SRC-000414", "Capabilities extracted", "", "Announcements article examined."],
        ["DCV-000125", "PR-0227", "B-2.P1", "help article", "Job posting", "DCV-000054", "SRC-000415", "Capabilities extracted", "", "Job posting article examined. Candidate review and onboarding remain pending."],
        ["DCV-000126", "PR-0228", "B-2.P1", "help article", "Intro to Docs", "DCV-000073", "SRC-000422", "Capabilities extracted", "", "Docs introduction examined."],
        ["DCV-000127", "PR-0228", "B-2.P1", "help article", "What is Chat?", "DCV-000073", "SRC-000425", "Capabilities extracted", "", "Chat introduction examined."],
        ["DCV-000128", "PR-0011", "B-2.B1.1", "help article", "Check-out report", "DCV-000081", "SRC-000410", "Capabilities extracted", "", "Rendered check-out report examined."],
        ["DCV-000129", "PR-0011", "B-2.B1.1", "help article", "Guessed space-status URL", "DCV-000081", "", "Unavailable", "The guessed how-to-change-the-status-of-a-space URL returned an invalid page.", "Replaced by the official change-a-space-s-status article."],
        ["DCV-000130", "PR-0013", "B-2.B1.1", "help article", "Channel Distribution FAQ", "DCV-000098", "SRC-000428", "Capabilities extracted", "", "Channel distribution FAQ examined. Channel connection guides remain pending."],
        ["DCV-000131", "PR-0013", "B-2.B1.1", "help article", "Roles and permissions", "DCV-000097", "SRC-000429", "Capabilities extracted", "", "Role configuration article examined."],
        ["DCV-000132", "PR-0013", "B-2.B1.1", "help article", "Folio payment, adjustment, refund, and invoice actions", "DCV-000095", "SRC-000402", "Capabilities extracted", "", "Previously retrieved folio article was re-examined for independently meaningful accounting operations."],
    ]
    for values in new_coverage:
        coverage.append(blank(cov_headers, dict(zip(cov_headers, values))))

    write_rows(DATA / "sources.csv", source_headers, sources)
    write_rows(DATA / "evidence_claims.csv", claim_headers, claims)
    write_rows(DATA / "discovered_capabilities.csv", cap_headers, capabilities)
    write_rows(DATA / "product_capability_mappings.csv", map_headers, mappings)
    write_rows(DATA / "capability_details.csv", detail_headers, details)
    write_rows(DATA / "claim_source_evidence.csv", evidence_headers, evidence_rows)
    write_rows(DATA / "capability_relationships.csv", rel_headers, relationships)
    write_rows(DATA / "documentation_coverage.csv", cov_headers, coverage)
    print(f"Appended {len(records)} capabilities. Last claim CLM-{claim_number-1:06d}.")


if __name__ == "__main__":
    main()
