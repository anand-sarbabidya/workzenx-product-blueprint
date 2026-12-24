# Screen and field specifications

Date: 2026-12-24
Status: Developer field specification for review.
Original conventions and field tables are preserved. Client control names from the historical stack are recorded as historical conventions. They are not an approved architecture. AR-DEC-004.

Prior field specifications, reused: `workzenX-product-strategy/advanced-research/14_SCREEN_AND_FIELD_SPECIFICATIONS/`.

Complex workflow actions are not ordinary editable status fields. A workflow action is a button or action sheet. The server validates the transition.

## Global field conventions

| Type | Meaning | Server rule |
| --- | --- | --- |
| text | Short free text | Trim. Enforce the activity maximum length. |
| textarea | Description, note, or reason | Required when the transition says so. Sanitize stored text. |
| number or decimal | Quantity, score, or reading | Decimal rules are server-side. Reject out-of-range values. |
| select | Controlled enumeration or reference | Value must be in the allowed set. |
| remote select | Server-filtered site, employee, asset, or reference | Reference must belong to the tenant and the allowed scope. |
| multi-select | Assignees, roles, scopes, or participants | Each value must be grantable or in scope. |
| date or datetime | Operational date or time | Store UTC. Display the user or site timezone. |
| switch | Boolean | Stored as true or false. |
| upload | Evidence or document | File policy applies. Mobile may use camera, gallery, or file picker. |
| scanner | Public asset or location code | Server resolves the code. A failed scan is refused. |
| workflow action | State change | Not an arbitrary status dropdown. |
| dynamic checklist | Required responses | Required items block the transition. |

## List, detail, and interface states

- Quick search uses the primary reference, title, name, code, and relevant actor or entity.
- Advanced filters include status, site, department, team, assignee, date range, and activity-specific filters.
- Default sort is urgent, overdue, or SLA first for operational work, and newest first for requests and audit. SLA order is unavailable until the SLA calculation is decided.
- Row actions are permission and state aware. The backend revalidates even if a control is visible.
- Detail shows overview, activity, attachments, and related records the actor may see.
- After a committed mutation, invalidate the activity list, detail, and affected dashboard widgets.
- Loading does not jump the layout. Empty explains that there are no records and shows the permitted next action. Validation keeps entered values. Forbidden shows an access message and safe navigation. Conflict tells the user the record changed and refreshes server state. Offline mobile queues only supported actions as Pending Sync and keeps the idempotency key. Success shows the server-returned status or reference.

Pagination: list endpoints return a page and a continuation marker. The default page size is a proposed contract of 50 rows. This is not a measured performance result.

Web and mobile: the same permission, validation, and state rules apply. Mobile uses dedicated workflow screens for clock, cleaning, and work-order actions.

## Create user and access

Screen: `SCR-USER-INVITE`. Actor: Company Admin. Permission: `core.user.create`, `core.role.manage`.

| Field | Label | Type | Required | Default | Allowed values | Validation | Editable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| email | Email | email | Yes | none | normalized email | Unique in the identity model | Yes before activation |
| display_name | Display name | text | Yes | none | text | Required | Yes |
| employee_id | Employee | remote select | No | none | tenant employees | Must belong to the tenant | Yes |
| roles | Roles | multi-select | Yes | none | grantable roles | Only roles the administrator can grant | Yes |
| scope_type | Scope | select | Yes | none | OWN, TEAM, DEPARTMENT, SITE, COMPANY. SYSTEM only for platform | COMPANY pending AR-DEC-003 | Yes |
| scope_ids | Scope targets | multi-select | Conditional | none | in-scope records | Required when scope is not company-wide | Yes |
| status | Status | workflow | Yes | invited path | created, invited, active, suspended | Direct active without activation is refused | Action only |
| send_invite | Send invite | switch | No | off | true or false | Sends the onboarding notice | Yes |

Empty: no users. Error: duplicate email or ungrantable role. Acceptance: an invited user cannot operate.

## Configure site and location

Screen: `SCR-SITE`. Permission: `core.tenant.configure`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| site_code | text | Yes | Unique in the tenant |
| name | text | Yes | Property or site display name |
| timezone | select | Yes | IANA timezone |
| currency | select | No | Operational currency |
| address | textarea | No | Site address |
| location_parent_id | tree select | Conditional | No cycles |
| location_type | select | Conditional | BUILDING, FLOOR, ZONE, ROOM, SPACE, or configured equivalent |
| is_active | switch | Yes | Inactive sites reject new transactions |

## Create or update employee

Screen: `SCR-EMPLOYEE`. Permission: `workforce.employee.create` or `workforce.employee.update`. Minimum fields remain provisional under WFM-DEC-002.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| employee_no | text | Yes | Unique in the tenant |
| first_name | text | Yes | Maximum 100 |
| last_name | text | No | Maximum 100 |
| work_email | email | No | Valid email |
| work_phone | phone | No | Normalize |
| employment_type | select | Yes | FULL_TIME, PART_TIME, CONTRACT, CASUAL, INTERN, VENDOR |
| employment_status | select or workflow | Yes | PENDING, ACTIVE, ON_LEAVE, SUSPENDED, TERMINATED |
| job_title | text | No | Current title |
| primary_site_id | remote select | No | Scoped |
| department_id | remote select | No | Belongs to tenant or site |
| team_id | remote select | No | Belongs to department if configured |
| manager_employee_id | remote select | No | No self reference or cycle |
| hire_date | date | No | Start date |
| termination_date | date | Conditional | Not before hire date |
| attendance_required | switch | No | Default true |

## Clock in or out

Screen: `SCR-CLOCK`. Permission: `attendance.clock.execute`. Channels: mobile and web.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| event_type | enum | Yes | CLOCK_IN, CLOCK_OUT, BREAK_START, BREAK_END. The action determines the event |
| occurred_at | datetime | Yes | Prefer server time. Offline may send device time. Server validates drift |
| source | enum | Yes | MOBILE, QR, BIOMETRIC, NFC, KIOSK, MANUAL, API. Set by the trusted client |
| site_id | select | Conditional | Permitted site |
| latitude | decimal | Conditional | Only when location policy is enabled. -90 to 90 |
| longitude | decimal | Conditional | Only when location policy is enabled. -180 to 180 |
| device_id | string | Conditional | Registered reference. Not sole identity |

## Attendance correction review

Screen: `SCR-ATTENDANCE-CORRECTION`. Permission: `attendance.correction.approve`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| correction_id | reference | Yes | Employee-submitted request |
| decision | segmented | Yes | APPROVE or REJECT |
| comment | textarea | Conditional | Required on rejection |
| approved_value | datetime or action | Conditional | Corrected value. Audit before and after |

## Create or execute task

Screen: `SCR-TASK`. Permission: `tasks.task.create` or `tasks.task.execute`.

| Field | Type | Required | Default | Validation |
| --- | --- | --- | --- | --- |
| title | text | Yes | none | Maximum 220 |
| description | textarea | No | empty | Sanitize |
| site_id | remote select | Conditional | current site | Scoped |
| department_id | remote select | No | none | Belongs to selected site or tenant |
| priority | select | Yes | MEDIUM | LOW, MEDIUM, HIGH, CRITICAL |
| assignee_employee_ids | multi-select | Conditional | none | Active and in scope |
| starts_at | datetime | No | none | Stored UTC |
| due_at | datetime | No | none | Not before start |
| requires_verification | switch | No | false | Completion waits for verification when true |
| checklist | dynamic checklist | Conditional | empty | Required items pass before completion |
| attachments | upload | Conditional | none | File policy |

## Facility request, triage, and work order

Create request permission: `facility.request.create`. Fields: category, title, description, site, location, optional asset, priority, attachments, preferred contact. Location belongs to the site. Preferred contact avoids unnecessary personal information.

Triage permission: `facility.request.manage`. Fields: request, category, priority, optional SLA policy reference, team, decision APPROVE, REJECT, or CONVERT, reason required for rejection. The SLA calculation is not defined.

Execute permission: `facility.work_order.execute`. Actions: ACCEPT, ARRIVE, START, HOLD, RESUME, SUBMIT_COMPLETE. Hold reason and completion resolution are required when those actions are used. Parts quantity is greater than zero.

Verify permission: `facility.work_order.assign` or `facility.work_order.verify`. Planned end is not before planned start. Verification notes are required for rework.

Asset scan permission: `assets.asset.view`. Fields: `scan_value` resolves the public asset code on the server; `site_context` narrows and validates the scan; `manual_code` is the fallback if the scanner is unavailable; `meter_reading` is optional. A monotonic meter rule applies only when a later asset rule confirms it. Asset implementation remains deferred. These fields remain original requirements.

Approval decision permission: `*.approve`. Fields: `request_id` identifies the pending request; `decision` is APPROVE or REJECT; `comment` is required for rejection or configured approvals; `attachments` are optional decision evidence.

## Housekeeping

Cleaning permission: `housekeeping.cleaning.execute`. Actions: ACCEPT, START, SUBMIT_INSPECTION. Required checklist items are mandatory. Linen and amenity quantities are zero or greater. Issue details are required when an issue is found.

Assignment permission: `housekeeping.assignment.assign`. Service date, eligible rooms, service type, employee or team, priority.

Inspection permission: `housekeeping.inspection.verify`. Result PASS, FAIL, or REWORK. Score 0 to 100 when used. Notes required for fail or rework. PASS does not set Ready while HRS-DEC-003 is open.

Lost and found permission: `housekeeping.lost_found.create`. Room, found time, category, description, storage location. Status FOUND, STORED, CLAIMED, RETURNED, DISPOSED changes by action. Ownership versus hotel requests remains AR-DEC-002.

## Industry screens specified for canonical operations

| Screen | Actor | Permission | Required fields | Refusal |
| --- | --- | --- | --- | --- |
| SCR-LEAVE | Employee | leave.request | leave type, start, end | End before start refused |
| SCR-LEAVE-DECISION | Approver | *.approve | decision, comment on reject | Balance unchanged on reject |
| SCR-SHIFT | Scheduler | schedule.publish | employee, start, end | Overlap refused. Draft is not published by generation |
| SCR-RESERVATION | Reservation agent | reservations.manage | guest, arrival, departure, room type | Missing dates or guest refused |
| SCR-CHECKIN | Front desk | frontdesk.checkin | reservation, room | Missing reservation or room context refused |
| SCR-CHECKOUT | Front desk | frontdesk.checkin | stay | Checkout dirties the room and does not release it |
| SCR-POS-CHECK | Outlet staff | pos.check.manage | check, items | Unpaid close refused. New check after day close refused |
| SCR-PURCHASE | Buyer | procurement.manage | supplier, lines | Receipt before confirmation refused. Confirmation does not change stock |
| SCR-STOCK-COUNT | Storekeeper | inventory.manage | storeroom, counted quantity | Duplicate consumption of the same source refused |
| SCR-MODULE-ACTIVATE | Company Admin | core.tenant.configure | business, module | Missing entitlement or dependency refused |
| SCR-WORKFLOW-PUBLISH | Workflow designer | workflow.design | definition | Draft cannot be executed |
| SCR-INTEGRATION | Integration Admin | connect.integration.configure | name, type, method, scopes | Enablement before successful test refused |
| SCR-WEBHOOK | Integration Admin | connect.webhook.manage | HTTPS URL, events | Unsigned delivery is not success |
| SCR-AUDIT | Security Admin | audit.view | filters | Read-only. Out-of-scope events hidden |

## Meeting fields

The original create-meeting fields are tabulated: title, description, starts_at, ends_at after start, timezone, participants, conflict-checked location, virtual meeting URL, agenda items, attachments. Minutes and action-item fields are not specified because the guide gives no field table. AR-DEC-001. Canonical owner remains AR-DEC-005.

## Metadata contracts

Representative JSON contracts are in this folder. They preserve key, title, endpoint, permission, sections, field name, label, type, required rule, description, and conditions. List contracts carry quick search, columns, and filters. They are proposed contracts. They do not approve a form framework.

## Acceptance

An authorized actor can submit a valid form and receive the server status. An invalid required field returns a validation error and keeps entered values. An unauthorized actor is refused. A stale record returns a conflict. These checks are production acceptance rules. Stage 13 browser results are demonstration inputs only.
