#!/usr/bin/env python3
"""Populate B-2.P1 pilot records from examined official documentation."""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path("/agent/repos/tmp-7f18b78bb420240f/workzenX-research")
DATA = ROOT / "data"
NOTES = ROOT / "15_source_registry" / "notes"
COMPANIES = ROOT / "02_competitor_research" / "companies"
PRODUCTS = ROOT / "02_competitor_research" / "products"
CAPS = ROOT / "02_competitor_research" / "capabilities"


def read_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def write_rows(path: Path, headers: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in headers})


def append(path: Path, new_rows: list[dict[str, str]]) -> None:
    headers, rows = read_rows(path)
    known = {row[headers[0]] for row in rows}
    for row in new_rows:
        if row[headers[0]] not in known:
            rows.append(row)
    write_rows(path, headers, rows)


SOURCES = [
    ("SRC-000361", "Oracle", "OPERA Cloud Property Management", "OPERA Cloud Property Management product page", "https://www.oracle.com/hospitality/hotel-property-management/", "official product page", "Product page describes reservations, profiles, arrivals, housekeeping, billing, reporting, and chain or property configuration."),
    ("SRC-000362", "Oracle", "OPERA Cloud Property Management", "OPERA Cloud Services User Guide Release 26.5", "https://docs.oracle.com/en/industries/hospitality/opera-cloud/26.5/ocsuh/G62506_01.pdf", "official user guide", "User Guide Release 26.5, G62506-01, December 2026, documents bookings, front desk, inventory, financials, housekeeping, roles, and interfaces."),
    ("SRC-000363", "Oracle", "OPERA Cloud Property Management", "OPERA Cloud Services User Guide 26.4 table of contents", "https://docs.oracle.com/en/industries/hospitality/opera-cloud/26.4/ocsuh/toc.htm", "official user guide contents", "Table of contents lists Client Relations, Bookings, Front Desk, Inventory, Financials, reports, administration, roles, and exchange interfaces."),
    ("SRC-000364", "Optii", "Optii", "Optii Housekeeping General Introduction", "https://help.optiisolutions.com/optii-housekeeping-general-introduction", "official help article", "Help article documents job assignment, timeline, mobile attendant use, checklists, service requests, reporting, languages, and two-way PMS integration."),
    ("SRC-000365", "Optii", "Optii", "Optii integrations help article", "https://help.optiisolutions.com/does-the-optii-system-integrate-with-our-other-hotel-systems", "official help article", "Help article lists PMS, guest messaging, and API integration availability by subscription."),
    ("SRC-000366", "Optii", "Optii", "Optii Project Creation", "https://help.optiisolutions.com/optii-preventive-maintenance-creation", "official help article", "Help article documents preventive-maintenance projects, job actions, asset linkage, and checklists."),
    ("SRC-000367", "Optii", "Optii", "Optii Platform Guest Reservations Details", "https://help.optiisolutions.com/reservations-details-in-optii-platform", "official help article", "Help article documents reservation details shown in Optii after PMS integration is configured."),
    ("SRC-000368", "Homebase", "Homebase", "How to Choose Which Time Clock to Use", "https://support.joinhomebase.com/s/article/Time-Clocks", "official help article", "Help article documents web, tablet, mobile, and POS time clocks. Footer names Pioneer Works, Inc."),
    ("SRC-000369", "Homebase", "Homebase", "How to Add and Edit Shifts in the Schedule", "https://support.joinhomebase.com/s/article/Step-3-Adding-Editing-Shifts-in-the-Schedule", "official help article", "Help article documents adding, editing, copying, publishing shifts, time off, labor forecasts, and schedule printing."),
    ("SRC-000370", "Homebase", "Homebase", "Schedule Builder", "https://support.joinhomebase.com/s/article/Schedule-Builder", "official help article", "Help article documents AI draft schedules, conflict review, and return to manual scheduling."),
    ("SRC-000371", "Homebase", "Homebase", "How to Set Up the Mobile Time Clock", "https://support.joinhomebase.com/s/article/Mobile-Time-Clock-Set-Up", "official help article", "Help article documents mobile clock-in, GPS snapshots, and one geofence per location."),
    ("SRC-000372", "Homebase", "Homebase", "How to Run Payroll Across Multiple Locations", "https://support.joinhomebase.com/s/article/Run-payroll-across-multiple-locations-Homebase-Payroll", "official help article", "Help article documents multi-location payroll for locations under one FEIN."),
    ("SRC-000373", "ClickUp", "ClickUp", "Intro to tasks", "https://help.clickup.com/hc/en-us/articles/10552031987735-Intro-to-tasks", "official help article", "Help article documents task IDs, statuses, assignees, custom fields, subtasks, sharing, and recurring tasks."),
    ("SRC-000374", "ClickUp", "ClickUp", "Intro to views", "https://help.clickup.com/hc/en-us/articles/6329880717719-Intro-to-views", "official help article", "Help article documents List, Board, Calendar, Gantt, Team, Workload, and other views, including plan and role limits."),
    ("SRC-000375", "ClickUp", "ClickUp", "Intro to Automations", "https://help.clickup.com/hc/en-us/articles/6312102752791-Intro-to-Automations", "official help article", "Help article documents triggers, conditions, actions, hierarchy scope, usage limits, and integration automations."),
    ("SRC-000376", "ClickUp", "ClickUp", "Intro to Custom Fields", "https://help.clickup.com/hc/en-us/articles/6303536766231-Intro-to-Custom-Fields", "official help article", "Help article documents custom field location, task type, plan limits, and role permissions."),
]

# capability tuple:
# dcap, company, product, category, vendor_term, description, process, applicability, version, edition, deployment, limitations, sources, claim, claim_type, availability, roles, evidence_location
CAPS_DATA = [
    ("DCAP-000001", "CO-0001", "PR-0001", "CAT-001", "Profiles", "User guide documents creating and managing guest, contact, and sales account profiles, including preferences, memberships, negotiated rates, and identification details.", "Client relations", "hospitality", "OPERA Cloud Services 26.5", "subscription and OPERA Controls vary", "cloud", "Some profile functions depend on active OPERA Controls.", "SRC-000362 SRC-000363", "The OPERA Cloud Services User Guide documents managing guest or contact profiles and sales account profiles.", "documented product capability", "Native", "Front office and sales users, subject to roles", "User Guide 26.5, Client Relations, Managing Profiles"),
    ("DCAP-000002", "CO-0001", "PR-0001", "CAT-001", "Look to Book", "User guide contents list a Look to Book sales screen for booking reservations, including rate and availability selection.", "Reservations", "hospitality", "OPERA Cloud Services 26.5", "not fully enumerated in the examined contents", "cloud", "Detailed booking rules were not fully extracted in this pilot.", "SRC-000362 SRC-000363", "The OPERA Cloud user guide contents include Using Look to Book Sales Screen and Booking Reservations.", "documented product capability", "Native", "Reservation agents", "User Guide 26.5 contents, Bookings"),
    ("DCAP-000003", "CO-0001", "PR-0001", "CAT-001", "Cancel and reinstate reservations", "User guide documents cancelling reservations, viewing cancellation history, and reinstating reservations.", "Reservations", "hospitality", "OPERA Cloud Services 26.5", "not stated", "cloud", "Cancellation charge posting depends on OPERA Controls.", "SRC-000362", "The user guide documents cancelling reservations, viewing cancellation history, and reinstating reservations.", "documented product capability", "Native", "Reservation and front office users", "User Guide 26.5, Bookings, cancellation and reinstatement procedures"),
    ("DCAP-000004", "CO-0001", "PR-0001", "CAT-001", "Blocks", "User guide documents creating and managing blocks, including master and sub blocks.", "Group sales and inventory", "hospitality", "OPERA Cloud Services 26.5", "block functions have listed prerequisites", "cloud", "Catering package functions on blocks have separate prerequisites.", "SRC-000362 SRC-000363", "The user guide documents creating blocks and managing master and sub blocks.", "documented product capability", "Native", "Sales and reservations users", "User Guide 26.5, Blocks"),
    ("DCAP-000005", "CO-0001", "PR-0001", "CAT-001", "Room Diary", "User guide contents include About the Room Diary and Using the Room Diary.", "Inventory and room assignment", "hospitality", "OPERA Cloud Services 26.5", "Room Diary prerequisites are listed", "cloud", "Pilot recorded the documented function; screen-level rules were not fully extracted.", "SRC-000362", "The user guide contents include About the Room Diary and Using the Room Diary.", "documented product capability", "Native", "Front office users", "User Guide 26.5 contents, Room Diary"),
    ("DCAP-000006", "CO-0001", "PR-0001", "CAT-001", "Arrivals and Check In", "User guide documents arrivals and check-in, including advance check-in.", "Front desk", "hospitality", "OPERA Cloud Services 26.5", "not stated", "cloud", "Payment and identity-document steps vary by configuration.", "SRC-000362 SRC-000363", "The user guide documents Arrivals and Check In and Advance Checking In Reservations.", "documented product capability", "Native", "Front desk users", "User Guide 26.5, Front Desk, Arrivals and Check In"),
    ("DCAP-000007", "CO-0001", "PR-0001", "CAT-001", "Queue Reservations", "Dashboard documentation says Queue Reservations shows arrival reservations on queue and rooms available by room type and room status when the Queue Room OPERA Control is active.", "Front desk", "hospitality", "OPERA Cloud Services 26.5", "requires Queue Room OPERA Control", "cloud", "Unavailable unless the Queue Room control is active.", "SRC-000362", "The user guide states Queue Reservations shows arrival reservations on queue when the Queue Room OPERA Control is active.", "documented product capability", "Native", "Front desk users", "User Guide 26.5, dashboard tile Queue Reservations"),
    ("DCAP-000008", "CO-0001", "PR-0001", "CAT-001", "Room Status", "Dashboard documentation says Room Status shows a count of rooms by room status and front office status, plus discrepancies and queue rooms.", "Housekeeping and front office", "hospitality", "OPERA Cloud Services 26.5", "not stated", "cloud", "Dashboard content can be configured.", "SRC-000362", "The user guide states the Room Status tile shows room counts by room status and front office status.", "documented product capability", "Native", "Front office and housekeeping supervisors", "User Guide 26.5, dashboard tile Room Status"),
    ("DCAP-000009", "CO-0001", "PR-0001", "CAT-001", "Housekeeping task sheets", "User guide documents housekeeping sections, task scheduling, task sheets, and housekeeping status reports.", "Housekeeping", "hospitality", "OPERA Cloud Services 26.5", "not stated", "cloud", "Mobile housekeeping tasks are described on the product page and need separate mobile-guide confirmation.", "SRC-000362 SRC-000361", "The user guide documents housekeeping task scheduling, task sheets, and a housekeeping status report.", "documented product capability", "Native", "Housekeeping supervisors and attendants", "User Guide 26.5, Housekeeping Task Scheduling and Housekeeping Status Report"),
    ("DCAP-000010", "CO-0001", "PR-0001", "CAT-001", "Billing and folios", "User guide documents billing windows, folio settlement settings, and posting no-show or cancellation charges when the related OPERA Control is active.", "Cashiering", "hospitality", "OPERA Cloud Services 26.5", "some billing actions require OPERA Controls", "cloud", "Fiscal folio requirements vary by local configuration.", "SRC-000362", "The user guide documents billing windows, folio settlement, and no-show or cancellation postings when the related control is active.", "documented product capability", "Native", "Cashiers and front office users", "User Guide 26.5, Financials, Billing"),
    ("DCAP-000011", "CO-0001", "PR-0001", "CAT-001", "End of Day", "User guide contents include End of Day (Night Audit) Procedures and end of day reports.", "Night audit", "hospitality", "OPERA Cloud Services 26.5", "not stated", "cloud", "Procedure sequence was not fully extracted in this pilot.", "SRC-000362 SRC-000363", "The user guide contents include End of Day (Night Audit) Procedures and End of Day Reports.", "documented product capability", "Native", "Night audit users", "User Guide 26.5 contents, End of Day"),
    ("DCAP-000012", "CO-0001", "PR-0001", "CAT-001", "Page Composer and flex fields", "User guide documents Page Composer customization and user-definable flex fields on profile, reservation, block, and check-in pages.", "Configuration", "hospitality", "OPERA Cloud Services 26.5", "administrative permission required", "cloud", "Customization does not by itself establish a workflow rule.", "SRC-000362", "The user guide documents Page Composer and flex fields on reservation and check-in pages.", "documented product capability", "Native", "Property administrators", "User Guide 26.5, Page Composer and Flex Fields"),
    ("DCAP-000013", "CO-0001", "PR-0001", "CAT-001", "Roles and tasks", "User guide contents include Role Manager prerequisites, About Roles, Managing Users, and OPERA Cloud Tasks.", "Security administration", "hospitality", "OPERA Cloud Services 26.5", "not stated", "cloud", "The full permission matrix was not extracted in this pilot.", "SRC-000363", "The user guide contents include Role Manager, About Roles, Managing Users, and OPERA Cloud Tasks.", "documented product capability", "Native", "Administrators", "User Guide 26.4 contents, Role Manager"),
    ("DCAP-000014", "CO-0001", "PR-0001", "CAT-036", "OPERA Cloud Exchange interfaces", "User guide contents include Exchange interface setup, mapping, controls, message status, resync, and monitoring.", "Integrations", "hospitality", "OPERA Cloud Services 26.5", "interface license and setup required", "cloud", "External system behavior is outside OPERA native processing.", "SRC-000363", "The user guide contents document OPERA Cloud Exchange interface setup, mapping, and monitoring.", "documented product capability", "Available through integration", "Interface administrators", "User Guide 26.4 contents, Exchange"),
    ("DCAP-000015", "CO-0001", "PR-0001", "CAT-033", "Operational reports", "User guide contents include reports for operations, housekeeping, and end of day. The product page says dashboards and reports cover arrivals, occupancy, and financial activity.", "Reporting", "hospitality", "OPERA Cloud Services 26.5", "report access depends on roles", "cloud", "The separate OPERA Cloud Reporting and Analytics product was not profiled in this pilot.", "SRC-000362 SRC-000361", "The user guide contents include operational, housekeeping, and end-of-day reports.", "documented product capability", "Native", "Managers", "User Guide 26.5 contents, About Reports"),
    ("DCAP-000016", "CO-0001", "PR-0001", "CAT-011", "Membership claims and loyalty awards", "User guide documents membership claim management and loyalty award redemption when the related loyalty subscription or OPERA Control is active.", "Loyalty", "hospitality", "OPERA Cloud Services 26.5", "loyalty subscription or control required", "cloud", "Full loyalty operation may depend on OPERA Cloud Loyalty, a separate product record.", "SRC-000362", "The user guide documents managing membership claims and redeeming loyalty awards when the related subscription or control is active.", "documented product capability", "Limited or partial support", "Loyalty and front office users", "User Guide 26.5, Membership Claims and Redeeming Loyalty Awards"),
    ("DCAP-000017", "CO-0126", "PR-0226", "CAT-015", "Intelligent Job Assignment", "Help article says Optii can automatically distribute cleaning and inspection jobs by credit quotas, working hours, and preferred locations, or allow manual adjustment.", "Housekeeping", "hospitality", "not stated", "Housekeeping subscription", "cloud", "Assignment rules depend on configured credits, hours, and locations.", "SRC-000364", "The Optii housekeeping help article documents automatic and manual distribution of cleaning and inspection jobs.", "documented product capability", "Native", "Housekeeping supervisors", "Optii Housekeeping General Introduction, Key Features"),
    ("DCAP-000018", "CO-0126", "PR-0226", "CAT-015", "Timeline View", "Help article describes a color-coded timeline of daily cleaning and inspection jobs, with job type, duration, reservation status, and rush indicators.", "Housekeeping", "hospitality", "not stated", "Housekeeping subscription", "cloud", "Timeline updates automatically; Rooms View requires manual refresh according to the getting-started FAQ.", "SRC-000364", "The Optii housekeeping help article documents the Timeline View of daily cleaning and inspection jobs.", "documented product capability", "Native", "Housekeeping supervisors", "Optii Housekeeping General Introduction, Understanding the Interface"),
    ("DCAP-000019", "CO-0126", "PR-0226", "CAT-015", "Room attendant mobile jobs", "Help article says room attendants use a mobile interface that mirrors timeline information, prioritizes job order, and provides buttons to complete tasks or log issues.", "Housekeeping", "hospitality", "not stated", "Housekeeping subscription", "mobile and cloud", "Mobile use depends on attendant access.", "SRC-000364", "The Optii housekeeping help article documents a mobile interface for room attendants and inspectors.", "documented product capability", "Native", "Room attendants and inspectors", "Optii Housekeeping General Introduction, Mobile Device View"),
    ("DCAP-000020", "CO-0126", "PR-0226", "CAT-015", "Customizable checklists", "Help article says cleaning jobs can use optional or mandatory checklists.", "Housekeeping", "hospitality", "not stated", "Housekeeping subscription", "cloud", "Checklist content is configured by the property.", "SRC-000364", "The Optii housekeeping help article documents optional or mandatory checklists for cleaning jobs.", "documented product capability", "Native", "Housekeeping managers", "Optii Housekeeping General Introduction, Key Features"),
    ("DCAP-000021", "CO-0126", "PR-0226", "CAT-016", "Service request integration", "Help article says housekeeping can create maintenance requests and send them to engineering through the Optii service module.", "Maintenance handoff", "hospitality", "not stated", "Service module required", "cloud", "Requires the service module.", "SRC-000364", "The Optii housekeeping help article documents creating maintenance requests through the service module.", "documented product capability", "Native", "Housekeeping and engineering", "Optii Housekeeping General Introduction, Key Features"),
    ("DCAP-000022", "CO-0126", "PR-0226", "CAT-015", "Two-way PMS integration", "Help article says Optii can generate unassigned job lists from reservation updates and send room status updates back to the PMS.", "Housekeeping and PMS synchronization", "hospitality", "not stated", "PMS integration required", "cloud", "Integration must be configured. Supported PMS list is vendor-stated and not independently tested.", "SRC-000364 SRC-000365", "Optii help documents two-way PMS integration that generates jobs from reservation updates and returns room status.", "documented product capability", "Available through integration", "Administrators and operations users", "Optii Housekeeping General Introduction and integrations article"),
    ("DCAP-000023", "CO-0126", "PR-0226", "CAT-015", "Guest reservation details", "Help article says that after PMS integration, clicking a room can show guest name, reservation ID, arrival and departure details, occupancy, VIP codes, traces, and PMS notes.", "Guest operations", "hospitality", "not stated", "PMS integration required", "cloud", "Reservation details are not visible until the PMS integration is configured.", "SRC-000367", "The Optii reservation-details help article lists guest and reservation fields displayed after PMS integration.", "documented product capability", "Available through integration", "Housekeeping and service staff", "Optii Platform Guest Reservations Details"),
    ("DCAP-000024", "CO-0126", "PR-0226", "CAT-016", "Preventive maintenance projects", "Help article documents creating a preventive-maintenance project with dates, optional frequency, job action, linked assets, and an optional checklist.", "Engineering", "hospitality", "not stated", "Projects subscription", "cloud", "Asset types and assets must be set up before they can be attached.", "SRC-000366", "The Optii project creation article documents preventive-maintenance projects linked to assets.", "documented product capability", "Native", "Engineering managers", "Optii Project Creation"),
    ("DCAP-000025", "CO-0126", "PR-0226", "CAT-015", "Housekeeping reporting", "Help article says Optii provides filterable reports with scheduled delivery, downloads, and BI tool integration.", "Reporting", "hospitality", "not stated", "Housekeeping subscription", "cloud", "BI integration details were not examined beyond the help statement.", "SRC-000364", "The Optii housekeeping help article documents filterable reports, scheduled delivery, downloads, and BI integration.", "documented product capability", "Native", "Managers", "Optii Housekeeping General Introduction, Key Features"),
    ("DCAP-000026", "CO-0126", "PR-0226", "CAT-015", "Multi-language support", "Help article says Optii supports more than 20 languages.", "Workforce usability", "hospitality", "not stated", "not stated", "cloud", "The supported language list was not examined.", "SRC-000364", "The Optii housekeeping help article states support for more than 20 languages.", "documented product capability", "Native", "All operational users", "Optii Housekeeping General Introduction, Key Features"),
    ("DCAP-000027", "CO-0127", "PR-0227", "CAT-042", "Time clocks", "Help article documents web, tablet, and mobile time clocks, including PIN clock-in and photo capture on tablet clocks.", "Time and attendance", "cross-industry", "not stated", "time clock options must be enabled", "cloud and mobile", "Different clocks must be enabled in Time Clock Options. Tablet clock is not available on Kindle Fire.", "SRC-000368", "The Homebase time clock help article documents web, tablet, and mobile time clocks.", "documented product capability", "Native", "Employees and managers", "How to Choose Which Time Clock to Use"),
    ("DCAP-000028", "CO-0127", "PR-0227", "CAT-042", "POS time clock integration", "Help article says Homebase integrates with selected POS time clocks, including Clover, Square, Toast, and others, and may require setup in both systems.", "Time and attendance", "cross-industry", "not stated", "POS connection required", "integration", "Availability depends on the POS. Not all POS clocks were examined.", "SRC-000368", "The Homebase time clock help article documents POS time clock integrations with named POS systems.", "documented product capability", "Available through integration", "Managers", "How to Choose Which Time Clock to Use, Point of Sale Time Clock"),
    ("DCAP-000029", "CO-0127", "PR-0227", "CAT-042", "GPS snapshots and geofencing", "Help article documents GPS snapshots on mobile clock events and one geofence per location with radius options of 150 feet, one block, or five blocks.", "Time and attendance", "cross-industry", "not stated", "Essentials plan or higher for mobile clock, GPS, and geofence", "mobile", "Only one geofence per location. Location services must be enabled.", "SRC-000371", "The Homebase mobile time clock article documents GPS snapshots and geofence setup.", "documented product capability", "Native", "Managers and employees", "How to Set Up the Mobile Time Clock"),
    ("DCAP-000030", "CO-0127", "PR-0227", "CAT-041", "Schedule shifts", "Help article documents adding, editing, copying, and publishing shifts, including role, time, notes, and drag-and-drop reassignment.", "Scheduling", "cross-industry", "not stated", "department or role publishing requires Plus or higher", "cloud and mobile", "Schedules must be published before the team can view them.", "SRC-000369", "The Homebase schedule help article documents adding, editing, copying, and publishing shifts.", "documented product capability", "Native", "Managers", "How to Add and Edit Shifts in the Schedule"),
    ("DCAP-000031", "CO-0127", "PR-0227", "CAT-041", "Time off on the schedule", "Help article documents adding time off from the schedule builder, including category, reason, note, and partial-day hours. Time off does not need to be published.", "Scheduling", "cross-industry", "not stated", "not stated", "cloud", "Approval workflow for employee requests was not fully examined in this pilot.", "SRC-000369", "The Homebase schedule help article documents adding time off directly on the schedule.", "documented product capability", "Native", "Managers", "How to Add and Edit Shifts in the Schedule, Adding time off"),
    ("DCAP-000032", "CO-0127", "PR-0227", "CAT-041", "Labor forecast bar", "Help article documents schedule forecasts for hours, wages, people, estimated sales, weather, and labor percentage by department.", "Labor planning", "cross-industry", "not stated", "wage visibility can be hidden by filter", "cloud", "Estimated sales can come from manual entry or POS data from the past two weeks.", "SRC-000369", "The Homebase schedule help article documents the forecast bar for hours, wages, sales, and labor percentage.", "documented product capability", "Native", "Managers", "How to Add and Edit Shifts in the Schedule, Forecast bar"),
    ("DCAP-000033", "CO-0127", "PR-0227", "CAT-041", "Schedule Builder draft", "Help article documents an AI draft schedule for an empty unpublished week, with conflict review before publish and the option to return to manual scheduling.", "Scheduling", "cross-industry", "not stated", "web app for managers and owners", "cloud", "Appears only for a week with no published schedule. Blocking conflicts include pending time off, overtime, and insufficient rest.", "SRC-000370", "The Homebase Schedule Builder article documents AI draft schedules and conflict review before publishing.", "documented product capability", "Native", "Managers and owners", "Schedule Builder"),
    ("DCAP-000034", "CO-0127", "PR-0227", "CAT-040", "Multi-location payroll", "Help article documents one payroll run across multiple locations that share one FEIN, with hours pulled from timesheets.", "Payroll", "cross-industry", "not stated", "payroll subscription; single FEIN only", "cloud", "Locations with different FEINs are not supported for multi-location payroll.", "SRC-000372", "The Homebase payroll help article documents multi-location payroll for locations under one FEIN.", "documented product capability", "Native", "Payroll administrators", "How to Run Payroll Across Multiple Locations"),
    ("DCAP-000035", "CO-0128", "PR-0228", "CAT-044", "Tasks", "Help article documents tasks as actionable work items with IDs, titles, statuses, assignees, dates, descriptions, comments, and activity history.", "Work management", "cross-industry", "not stated", "feature availability varies by plan and role", "cloud", "Tasks must live in at least one List. Statuses and fields follow the home List.", "SRC-000373", "The ClickUp tasks help article documents task IDs, statuses, assignees, fields, comments, and activity.", "documented product capability", "Native", "Members and permitted guests", "Intro to tasks"),
    ("DCAP-000036", "CO-0128", "PR-0228", "CAT-044", "Subtasks", "Help article documents subtasks and nested subtasks.", "Work management", "cross-industry", "not stated", "not stated", "cloud", "Nesting limits were not examined.", "SRC-000373", "The ClickUp tasks help article documents subtasks and nested subtasks.", "documented product capability", "Native", "Task editors", "Intro to tasks, Subtasks"),
    ("DCAP-000037", "CO-0128", "PR-0228", "CAT-044", "Task views", "Help article documents List, Board, Calendar, Gantt, Team, Timeline, Workload, Table, and other views, with List view always required.", "Work management", "cross-industry", "not stated", "feature availability varies by plan and role", "cloud", "Some views must be enabled. Plan limits were not fully extracted.", "SRC-000374", "The ClickUp views help article documents multiple task views including List, Board, Calendar, and Gantt.", "documented product capability", "Native", "Workspace users", "Intro to views"),
    ("DCAP-000038", "CO-0128", "PR-0228", "CAT-043", "Automations", "Help article documents automations with triggers, optional conditions, and actions, scoped to the hierarchy location where they are created.", "Workflow automation", "cross-industry", "not stated", "Conditions available on Business Plan and above; monthly action limits apply", "cloud", "When the monthly action limit is reached, automations pause until the next reset.", "SRC-000375", "The ClickUp automations help article documents triggers, conditions, actions, and monthly action limits.", "documented product capability", "Native", "Users with edit permission in the location", "Intro to Automations"),
    ("DCAP-000039", "CO-0128", "PR-0228", "CAT-044", "Custom Fields", "Help article documents custom fields by location or task type, field types, plan limits, and role-based create and edit rights.", "Work management", "cross-industry", "not stated", "Free Forever limited to 60 uses; permissions vary by plan and role", "cloud", "Guests and limited members cannot create custom fields.", "SRC-000376", "The ClickUp custom fields help article documents field location, plan limits, and role permissions.", "documented product capability", "Native", "Members and admins, subject to role", "Intro to Custom Fields"),
    ("DCAP-000040", "CO-0128", "PR-0228", "CAT-044", "Recurring tasks", "Help article documents recurring tasks for routine work or scheduled meetings.", "Work management", "cross-industry", "not stated", "not stated", "cloud", "Recurrence options were not fully extracted.", "SRC-000373", "The ClickUp tasks help article documents recurring tasks.", "documented product capability", "Native", "Task creators", "Intro to tasks, Use recurring tasks"),
    ("DCAP-000041", "CO-0128", "PR-0228", "CAT-044", "Task sharing", "Help article documents sharing a task by invitation, public or private link, or Workspace membership, including view-only public sharing.", "Collaboration", "cross-industry", "not stated", "public sharing gives view-only access", "cloud", "Public sharing exposes view-only access outside the organization.", "SRC-000373", "The ClickUp tasks help article documents task sharing by invitation, link, or public view-only access.", "documented product capability", "Native", "Task owners and permitted users", "Intro to tasks, Share tasks"),
    ("DCAP-000042", "CO-0128", "PR-0228", "CAT-043", "Integration automations", "Help article documents automations that use integrations, including Google Calendar, email, and webhook automations.", "Integrations", "cross-industry", "not stated", "integration setup required", "cloud", "External app behavior is not native ClickUp processing.", "SRC-000375", "The ClickUp automations help article documents integration, email, calendar, and webhook automations.", "documented product capability", "Available through integration", "Automation administrators", "Intro to Automations, Set up Automations Integrations"),
]


def source_rows() -> list[dict[str, str]]:
    rows = []
    for source_id, company, product, title, url, source_type, summary in SOURCES:
        rows.append({
            "source_id": source_id,
            "company_name": company,
            "product_name": product,
            "source_title": title,
            "source_url": url,
            "source_type": source_type,
            "publication_or_update_date": "",
            "access_date": "2026-12-21",
            "relevant_module_or_feature": "B-2.P1 pilot capability research",
            "evidence_summary": summary,
            "confidence_level": "High",
            "verification_status": "VERIFIED",
            "retrieval_result": "retrieved",
            "record_purpose": "research",
        })
        (NOTES / f"{source_id}_b2p1.md").write_text(
            f"# {source_id} — {title}\n\n"
            f"- Exact URL: {url}\n"
            f"- Access date: 2026-12-21\n"
            f"- Retrieval result: retrieved\n"
            f"- Company: {company}\n"
            f"- Product: {product}\n\n"
            f"## Evidence summary\n\n{summary}\n\n"
            f"## Limitations\n\n"
            f"This pilot examined selected official pages. It is not a complete product manual review. "
            f"Search snippets were not used as verification.\n"
        )
    return rows


def main() -> None:
    _, existing = read_rows(DATA / "discovered_capabilities.csv")
    if any(row.get("discovered_capability_id") == "DCAP-000001" for row in existing):
        raise SystemExit("Refusing to rerun: pilot capability records already exist. Existing evidence was not modified.")
    CAPS.mkdir(parents=True, exist_ok=True)
    append(DATA / "sources.csv", source_rows())

    claims = []
    capabilities = []
    mappings = []
    for index, item in enumerate(CAPS_DATA, start=1):
        (
            dcap, company, product, category, term, description, process, applicability,
            version, edition, deployment, limitations, sources, claim_statement, claim_type,
            availability, roles, location,
        ) = item
        claim_id = f"CLM-{214 + index:06d}"
        claims.append({
            "claim_id": claim_id,
            "claim_statement": claim_statement,
            "claim_type": claim_type,
            "company_id": company,
            "product_id": product,
            "discovered_capability_id": dcap,
            "feature_id": "",
            "requirement_id": "",
            "confidence_level": "High",
            "verification_status": "VERIFIED",
            "source_ids": sources,
            "access_date": "2026-12-21",
            "notes": f"Evidence location: {location}. Roles: {roles}. B-2.P1 pilot. Not a canonical workzenX feature.",
        })
        capabilities.append({
            "discovered_capability_id": dcap,
            "company_id": company,
            "product_id": product,
            "vendor_term": term,
            "capability_description": description,
            "category_id": category,
            "business_process": process,
            "industry_applicability": applicability,
            "product_version": version,
            "edition": edition,
            "deployment_scope": deployment,
            "documented_limitations": limitations,
            "source_ids": sources,
            "verification_status": "VERIFIED",
            "discovery_batch": "B-2.P1",
            "normalization_status": "pending",
            "mapped_feature_ids": "",
            "notes": f"Claim {claim_id}. Evidence location: {location}. Roles and permissions: {roles}. Native or integration classification: {availability}. Inputs, outputs, approvals, and configuration are recorded only where the examined source stated them.",
        })
        mappings.append({
            "mapping_id": f"PCM-{index:04d}",
            "product_id": product,
            "discovered_capability_id": dcap,
            "feature_id": "",
            "availability_classification": availability,
            "source_ids": sources,
            "verification_status": "VERIFIED",
            "notes": f"Pre-taxonomy mapping. {availability}. No canonical workzenX feature ID assigned.",
        })
        (CAPS / f"{dcap}.md").write_text(
            f"# {dcap} — {term}\n\n"
            f"- Company ID: {company}\n"
            f"- Product ID: {product}\n"
            f"- Discovery batch: B-2.P1\n"
            f"- Normalization status: pending\n"
            f"- Verification status: VERIFIED\n\n"
            f"## Original vendor terminology\n\n{term}\n\n"
            f"## Capability description\n\n{description}\n\n"
            f"## Software category\n\n{category}\n\n"
            f"## Relevant business process\n\n{process}\n\n"
            f"## Industry applicability\n\n{applicability}\n\n"
            f"## Product version, edition, and deployment scope\n\n"
            f"- Version: {version}\n- Edition or subscription: {edition}\n- Deployment: {deployment}\n\n"
            f"## User roles and permissions\n\n{roles}\n\n"
            f"## Documented limitations\n\n{limitations}\n\n"
            f"## Native versus integration\n\n{availability}\n\n"
            f"## Source and evidence claim IDs\n\n- Sources: {sources}\n- Claim: {claim_id}\n- Evidence location: {location}\n\n"
            f"## Normalization notes\n\nPending Phase 3. No canonical feature ID assigned.\n\n"
            f"## Mapped canonical workzenX feature IDs\n\nLeave empty until Phase 3 mapping exists.\n\n"
            f"## Claim type\n\n{claim_type}\n"
        )

    append(DATA / "evidence_claims.csv", claims)
    append(DATA / "discovered_capabilities.csv", capabilities)
    append(DATA / "product_capability_mappings.csv", mappings)

    # product and company status updates
    headers, products = read_rows(DATA / "products.csv")
    urls = {
        "PR-0001": "https://www.oracle.com/hospitality/hotel-property-management/",
        "PR-0226": "https://help.optiisolutions.com/optii-housekeeping-general-introduction",
        "PR-0227": "https://support.joinhomebase.com/s/article/Time-Clocks",
        "PR-0228": "https://help.clickup.com/hc/en-us/articles/10552031987735-Intro-to-tasks",
    }
    for row in products:
        if row["product_id"] in urls:
            row["research_status"] = "pilot_profiled"
            row["official_website"] = urls[row["product_id"]]
            row["notes"] = row["notes"] + " B-2.P1 pilot profile completed from examined official documentation. Not a complete manual review."
    write_rows(DATA / "products.csv", headers, products)

    headers, companies = read_rows(DATA / "companies.csv")
    for row in companies:
        if row["company_id"] in {"CO-0001", "CO-0126", "CO-0127", "CO-0128"}:
            row["research_status"] = "pilot_profiled"
    write_rows(DATA / "companies.csv", headers, companies)

    headers, assignments = read_rows(DATA / "phase2_product_assignments.csv")
    for row in assignments:
        if row["product_id"] in urls:
            row["research_status"] = "pilot_complete_pending_sponsor_review"
    write_rows(DATA / "phase2_product_assignments.csv", headers, assignments)

    print("capabilities", len(capabilities), "claims", len(claims), "sources", len(SOURCES))


if __name__ == "__main__":
    main()
