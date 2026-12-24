# Reporting and KPI catalog

Date: 2026-12-24
Status: Functional reporting requirements. Metric formulas that the source documents do not define are marked evidence-incomplete.
Canonical placement: MOD-056. Business-scoped reporting is the default. Consolidated reporting remains MBD-008.

No tested reporting performance result exists.

## Common rules

- A report uses the same tenant, business, site, and role scope as the operational screen.
- Drill-down opens the source records the actor is allowed to see.
- Export is an authorized action and is audited.
- Cross-business reporting is unavailable until an explicit grant exists.
- Dashboard widgets refresh after a committed mutation that changes their source records.
- Calculation logic below uses only fields or states named in the original guide or later research. Where the guide names a metric and does not define the formula, the formula is proposed and marked.

## Platform

| Metric | Class | Source | Proposed calculation | Status |
| --- | --- | --- | --- | --- |
| Tenants by status | Management | Tenant status | Count tenants in each status | Proposed. PDF names the metric and does not define status values beyond the later lifecycle |
| Subscriptions and plans | Management | Commercial records | Count by plan | Evidence-incomplete. Plans are named and not specified |
| Module adoption | Management | Module activation | Count businesses with the module active | Proposed |
| Platform and API usage | Operational | API usage records | Count calls by client and period | Evidence-incomplete |
| Integration health | Exception | Connector status | Count healthy, warning, and error | Proposed from the integration dashboard |
| System and security alerts | Exception | Security events | Count open alerts | Evidence-incomplete |

## Company administration

Sites or properties, active users and employees, enabled modules, pending approvals, integration health, and audit or security exceptions. Filters: business, site, status, date range. Access: Company Admin, COMPANY scope pending the tenant decision.

## Workforce and attendance

| Metric | Source | Proposed calculation | Permission |
| --- | --- | --- | --- |
| Active headcount | Employee status ACTIVE | Count active employees in scope | HR |
| Present, absent, late | Clock events and schedule where scheduling is active | Counts for the selected day and site | HR, site manager |
| On leave | Approved leave covering the day | Count employees | HR |
| Missing checkout | Attendance records with clock-in and no clock-out after the expected end | Count exceptions | HR |
| Pending corrections | Correction requests in pending state | Count | HR, approver |
| Upcoming shifts | Published shifts | Count or list | HR, employee own schedule |

Late and absent formulas that depend on grace periods are not defined. No statutory grace period is invented. WFM-DEC-008.

Operational reports: attendance records, corrections, missing checkouts. Management reports: headcount and exception aging. Export: authorized HR and audit roles.

## Housekeeping

Supervisor dashboard metrics preserved from the PDF: Dirty, Assigned, Cleaning, Pending Inspection, Rework, Ready, DND/OOO, staff workload, average turnaround.

Proposed calculations:

- State counts are counts of rooms or assignments in that state for the site and service date.
- Staff workload is the count of open assignments per housekeeper or team.
- Average turnaround needs a confirmed start and end event. The PDF names the metric and does not define the interval. Evidence-incomplete.

Linen and amenity consumption reports use the usage rows. Linen reporting remains required even though FEAT-00321 is deferred.

## Facility

Technician metrics: assigned today, current work, SLA due soon, pending parts, completed today.
Supervisor metrics: new requests, open work orders, critical, SLA risk, pending verification, technician workload, PM due, assets out of service.

SLA due soon and SLA risk cannot be calculated until an SLA policy is configured. The calculation rule is not taken from an unverified competitor procedure. PX-LIM-006. The reports remain required.

## Meetings, approvals, integrations, and security

- Meeting organizer dashboard in the PDF reuses the generic pending, overdue, decision, completed, and workload metrics. Meeting-specific counts for today's meetings and open action items are proposed additions and are not original PDF metrics.
- Approver dashboard uses items requiring decision and decision history.
- Integration dashboard: connected systems, health, events today, failures, retrying, last sync, API usage.
- Security dashboard: active sessions, registered devices, denied actions, recent privileged changes, sync conflicts, security events.

## Access and drill-down

Each metric drills down to the filtered list for that actor. A site manager does not drill into another site. An employee sees only own metrics. Export follows the same scope and is written to audit.
