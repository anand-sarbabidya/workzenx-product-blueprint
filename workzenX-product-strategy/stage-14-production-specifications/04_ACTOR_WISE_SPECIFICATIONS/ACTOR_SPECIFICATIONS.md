# Actor-wise specifications

Date: 2026-12-24
Status: Developer-facing actor specification for review. Not implementation approval.
This expands the original Actor-Wise Structured Functionality Guide. Field tables are in `05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md`.
Prior actor catalog, reused: `workzenX-product-strategy/advanced-research/13_ACTOR_WISE_FUNCTIONALITY_CATALOG/`.

Reading order preserved from the original guide: Actor, Workspace, Activity, Screen, Fields, Validation, List, Dashboard, Workflow, Journey, API.

Each actor sees only the activities required for the job. The server still revalidates permission and scope. Hidden controls are not security enforcement.

## System Super Admin

- Workspace: platform administration.
- Business context: none. Scope SYSTEM.
- Permission: platform authority. The original guide does not assign a customer permission code to this actor.
- Navigation: Tenant/company provisioning, plans and subscriptions, module catalog, platform users, system health, feature flags, global integration monitoring, Security/audit.
- Activities: provision a tenant, publish catalog items, review platform exceptions.
- Dashboard: tenants by status, subscriptions and plans, module adoption, platform and API usage, integration health, system and security alerts. Plans, usage, and alert formulas remain evidence-incomplete because the guide names the metrics and gives no field table or formula.
- Refusal: a company administrator cannot perform these actions.
- Acceptance: publishing a submodule whose module is draft is refused. Retiring a catalog item does not delete customer history.

## Company Admin

- Workspace: customer administration.
- Business context: the customer's tenant and businesses. Scope COMPANY, pending AR-DEC-003.
- Permission: `core.user.create`, `core.role.manage`, `core.tenant.configure`.
- Navigation: company setup, sites and locations, users, roles, employees, module configuration, approval rules, integrations, reports, audit.
- Activities: create user and access; configure site and location; activate an entitled module for a business.
- Refusal: SYSTEM scope cannot be granted. Another tenant cannot be provisioned. Activation is refused without entitlement, published catalog item, and mandatory dependencies.
- Acceptance: attendance can be activated without payroll. A duplicate site code is refused.

## Property / Site Manager

- Workspace: site operations.
- Business context: assigned site. Scope SITE.
- Navigation: Site dashboard, workforce overview, attendance exceptions, Task oversight, housekeeping readiness, facility exceptions, Approvals, Reports.
- Activities: site dashboard, workforce overview, attendance exceptions, task oversight, housekeeping readiness, facility exceptions, approvals, reports.
- Dashboard: pending work, overdue or exceptions, items requiring decision, completed today, team or site workload.
- Limitation: the original facility SLA view remains required. The SLA calculation is undefined. PX-LIM-006. Meetings oversight remains decision-dependent under AR-DEC-005.
- Refusal: another site's records are not visible.

## HR / Workforce Admin

- Workspace: workforce.
- Scope: COMPANY/SITE, pending AR-DEC-003.
- Permission: `workforce.employee.create`, `workforce.employee.update`, `attendance.correction.approve`.
- Activities: create or update employee, review attendance corrections, maintain leave, review workforce reports.
- Dashboard: active headcount, present or absent, late, on leave, missing checkout, pending corrections, upcoming shifts. Late and present or absent formulas that need a grace period stay undefined. WFM-DEC-008.
- Refusal: termination date before hire date is refused. A rejected correction requires a comment and leaves the original event unchanged.

## Employee

- Workspace: My Day.
- Scope: OWN.
- Permission: `attendance.clock.execute`, `tasks.task.execute`, `facility.request.create`.
- Navigation: My Day, Clock in/out, My attendance, My schedule, My tasks, Requests, Inbox, Profile.
- Activities: clock in or out, view own attendance and schedule, execute assigned tasks, create a service request, read inbox.
- Dashboard: clock status, open tasks, requests, unread notifications. Next meeting remains decision-dependent because internal meetings have no canonical owner.
- Refusal: an invited or suspended account cannot clock. A second clock-in is refused.
- Mobile: clock actions may queue offline with the idempotency key. Unsupported actions are refused while offline.

## Team Leader / Department Manager

- Workspace: team work.
- Scope: TEAM/DEPARTMENT.
- Navigation: Team dashboard, team attendance, task assignment, task verification, approvals, workload, reports.
- Activities: team attendance, task assignment, task verification, approvals, workload, reports.
- Refusal: assignment outside the team or department scope is refused. Verification does not grant execution of another team's work.

## Housekeeping Staff

- Workspace: today's rooms.
- Scope: OWN/ASSIGNED.
- Permission: `housekeeping.cleaning.execute`, `housekeeping.lost_found.create`.
- Navigation: today's rooms, accept assignment, start cleaning, checklist, Amenities/linen, Report issue, lost and found, submit for inspection, Shift handover.
- Activities: accept assignment, start cleaning, complete checklist, record linen and amenity usage, report an issue, record lost and found, submit for inspection.
- Refusal: required checklist items block submission. Issue category and description are required when an issue is found. An unassigned room cannot be cleaned by this actor.
- Limitation: lost-and-found ownership between housekeeping and hotel service requests remains AR-DEC-002. The housekeeping record remains specified.

## Housekeeping Supervisor

- Workspace: housekeeping board.
- Scope: DEPARTMENT/SITE.
- Permission: `housekeeping.assignment.assign`, `housekeeping.inspection.verify`.
- Navigation: Room board, assign rooms, workload, Inspection queue, Inspect room, rework, Consumables/linen, lost and found, handover, reports.
- Activities: assign rooms, inspect, return rework, review lost-and-found custody, handover, reports.
- Dashboard: Dirty, Assigned, Cleaning, Pending Inspection, Rework, Ready, DND/OOO, staff workload, average turnaround. Average turnaround has no confirmed interval and stays evidence-incomplete.
- Refusal: PASS records inspection. It does not set the room Ready while HRS-DEC-003 is open. The original sentence "PASS sets Ready" is not approved.
- Acceptance: FAIL or REWORK returns the assignment to cleaning. A restricted room is not released.

## Facility Technician

- Workspace: my work orders.
- Scope: OWN/ASSIGNED.
- Permission: `facility.work_order.execute`, `assets.asset.view`.
- Navigation: my work orders, Accept/arrive/start, checklist, time log, parts, photos, asset scan, Hold/pending parts, Complete work.
- Activities: accept, arrive, start, checklist, time log, parts, photos, asset scan, hold, complete.
- Refusal: hold requires a reason. Completion requires a resolution. A work order assigned to another technician is refused. Scan resolves the public code inside the site.
- Limitation: asset register implementation remains deferred. Scan and view remain original requirements.

## Facility Supervisor / Manager

- Workspace: facility control.
- Scope: DEPARTMENT/SITE.
- Permission: `facility.request.manage`, `facility.work_order.assign`, `facility.work_order.verify`, `facility.work_order.view`.
- Navigation: Service request triage, Dispatch board, Work order assignment, SLA monitor, verification, assets, Preventive maintenance, Technician workload, reports.
- Activities: triage APPROVE, REJECT, or CONVERT; assign; verify PASS or REWORK; monitor workload.
- Refusal: rejection requires a reason. Rework requires verification notes. Completion without required verification does not close the work order. Verification does not release a room.
- Limitation: SLA monitor remains required and uncalculated. PX-LIM-006. Facility requests are MOD-027, not hotel request features.

## Meeting organizer

- Workspace: calendar and meetings.
- Scope: OWN/TEAM.
- Permission: `meetings.meeting.create`.
- Activities that the original guide tabulated: create a meeting with title, times, timezone, participants, conflict-checked location, optional virtual link, agenda, and attachments.
- Decision-dependent: minutes and action-item fields, AR-DEC-001. Canonical module owner, AR-DEC-005. Conversion to a task cannot be closed until ownership is decided.
- Refusal: end time must be after start. A location conflict is refused.
- These requirements are not marked functionally specified while ownership and minutes fields remain open.

## Approver / Verifier

- Workspace: my approvals.
- Scope: CONFIGURED.
- Permission: `*.approve`.
- Activities: review a pending request, approve or reject, verify, return rework, read decision history.
- Refusal: rejection comment is required where the guide requires it. Approval does not grant execution permission. An approver cannot approve their own restricted request where separation is configured.

## Integration Admin / Developer

- Workspace: connected apps.
- Scope: COMPANY, pending AR-DEC-003.
- Permission: `connect.integration.configure`, `connect.webhook.manage`.
- Activities: configure a connection, test, map fields, create a webhook, retry, inspect dead-letter.
- Refusal: enablement before a successful test is refused. Credentials are never returned. A webhook secret is shown once. Deliveries are signed and use HTTPS.

## Security / Audit Admin

- Workspace: security review.
- Scope: COMPANY/SYSTEM, pending AR-DEC-003 for the COMPANY part.
- Permission: `audit.view`. Audit export permission remains AR-DEC-006.
- Activities: audit trail, sessions, devices, denied actions, sync conflicts, security events.
- Dashboard: active sessions, registered devices, denied actions, recent privileged changes, sync conflicts, security events.
- Refusal: audit records are read-only. A reviewer outside scope does not see another business's events.
- Acceptance: a denied cross-business action appears for an authorized reviewer.

## Communications

Screen structure: Inbox, Announcements, Templates, Delivery Logs, Preferences. Notices are queued by MOD-052. Delivery failure does not reverse the business transaction. Template and preference fields are specified only to the extent the original guide names the screens. Delivery logs show queued, delivered, failed, and retrying.

Shared communications screens named by the original guide: Communications: Inbox, Announcements, Templates, Delivery Logs, Preferences.

## Shared journey

1. Sign in and resolve tenant context from the session.
2. Select an authorized business.
3. Open the actor's activity.
4. Server checks entitlement, account, membership, module activation, permission, and scope.
5. Validate fields and current state.
6. Commit, audit, queue notice, refresh lists and dashboards.
7. On failure, keep entered values where the action was a form, show the error, and leave stored state unchanged.
