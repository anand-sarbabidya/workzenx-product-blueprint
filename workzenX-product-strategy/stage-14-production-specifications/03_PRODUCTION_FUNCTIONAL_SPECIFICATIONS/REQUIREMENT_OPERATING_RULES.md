# Original requirement operating rules

Date: 2026-12-24
Each requirement is restated with an operating rule and an exact Stage 14 reference.
A similarly named feature, screen, or prototype control is not treated as completion.

## ORG-0001

Obligation: The guide is written for backend, React web, Flutter mobile, QA, UI/UX, and solution architects. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Shared journey.
Limitation: Developer reading order and server revalidation are specified.

## ORG-0002

Obligation: Developers read Actor, Workspace, Activity, Screen, Fields, Validation, List, Dashboard, Workflow, Journey, and API. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Shared journey.
Limitation: Developer reading order and server revalidation are specified.

## ORG-0003

Obligation: Laravel is authoritative for tenant isolation, RBAC, workflow state, and validation. Actor: All. A failed check returns an error and does not change the stored record.

Stage 14 status: Architecture-dependent.
Specification: 16_STAKEHOLDER_DECISION_REGISTER.md section AR-DEC-004.
Limitation: Historical stack remains unapproved. Server authority is specified separately and is not a stack decision.

## ORG-0004

Obligation: The web client is React, TypeScript, and Ant Design, with ordinary CRUD generated from metadata JSON. Actor: All. A failed check returns an error and does not change the stored record.

Stage 14 status: Architecture-dependent.
Specification: 16_STAKEHOLDER_DECISION_REGISTER.md section AR-DEC-004.
Limitation: Historical stack remains unapproved. Server authority is specified separately and is not a stack decision.

## ORG-0005

Obligation: The mobile client is Flutter, with a role-aware operational experience and dedicated workflow screens. Actor: All. Owning module rule: Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity. Refusal leaves state unchanged. Acceptance: An unsupported action is refused while offline. A revoked permission fails at sync. A failed check returns an error and does not change the stored record.

Stage 14 status: Architecture-dependent.
Specification: 16_STAKEHOLDER_DECISION_REGISTER.md section AR-DEC-004.
Limitation: Historical stack remains unapproved. Server authority is specified separately and is not a stack decision.

## ORG-0006

Obligation: Start from the actor, not from the database table. Each actor sees only the activities required for the job. Actor: All. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Shared journey.
Limitation: Developer reading order and server revalidation are specified.

## ORG-0007

Obligation: Each activity states the required action and data scope. Actor: All. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0007.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0008

Obligation: The client validates, and the server revalidates. Actor: All. Owning module rule: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. Refusal leaves state unchanged. Acceptance: An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Shared journey.
Limitation: Developer reading order and server revalidation are specified.

## ORG-0009

Obligation: Each activity states which changes and actions must be traceable. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/TRANCHE_A.md section MOD-053 Audit and change history.
Limitation: Audit behavior is specified. Retention remains open.

## ORG-0010

Obligation: Each activity states what must refresh, invalidate, or sync. Actor: All. Owning module rule: Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity. Refusal leaves state unchanged. Acceptance: An unsupported action is refused while offline. A revoked permission fails at sync. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 11_NON_FUNCTIONAL_REQUIREMENTS.md section Proposed targets.
Limitation: Offline recovery is a proposed requirement. Not measured.

## ORG-0011

Obligation: text: Short free text. Web Ant Design Input. Mobile TextFormField. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Global field conventions.
Limitation: Functional type and server rule are specified. Historical client control names remain architecture-dependent.

## ORG-0012

Obligation: textarea: Descriptions, notes, and reasons. Web TextArea. Mobile multiline field. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Global field conventions.
Limitation: Functional type and server rule are specified. Historical client control names remain architecture-dependent.

## ORG-0013

Obligation: number/decimal: Quantity, score, or reading. Decimal rules are server-side. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Global field conventions.
Limitation: Functional type and server rule are specified. Historical client control names remain architecture-dependent.

## ORG-0014

Obligation: select: Controlled enumeration or reference. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Global field conventions.
Limitation: Functional type and server rule are specified. Historical client control names remain architecture-dependent.

## ORG-0015

Obligation: remote select: Server-filtered site, employee, asset, or reference data. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Global field conventions.
Limitation: Functional type and server rule are specified. Historical client control names remain architecture-dependent.

## ORG-0016

Obligation: multi-select: Assignees, roles, scopes, or participants. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Global field conventions.
Limitation: Functional type and server rule are specified. Historical client control names remain architecture-dependent.

## ORG-0017

Obligation: date/datetime: Store UTC. Display the user or site timezone. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Global field conventions.
Limitation: Functional type and server rule are specified. Historical client control names remain architecture-dependent.

## ORG-0018

Obligation: switch: Boolean configuration. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Global field conventions.
Limitation: Functional type and server rule are specified. Historical client control names remain architecture-dependent.

## ORG-0019

Obligation: upload: Evidence or document. File policy applies. Mobile camera, gallery, or file picker. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Global field conventions.
Limitation: Functional type and server rule are specified. Historical client control names remain architecture-dependent.

## ORG-0020

Obligation: scanner: Resolve public asset or location identifiers. Mobile QR or barcode scanner. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Global field conventions.
Limitation: Functional type and server rule are specified. Historical client control names remain architecture-dependent.

## ORG-0021

Obligation: workflow action: Never an editable arbitrary status dropdown. Web button or modal. Mobile bottom action sheet. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Global field conventions.
Limitation: Functional type and server rule are specified. Historical client control names remain architecture-dependent.

## ORG-0022

Obligation: dynamic checklist: Required responses are enforced before the transition. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Global field conventions.
Limitation: Functional type and server rule are specified. Historical client control names remain architecture-dependent.

## ORG-0023

Obligation: System Super Admin: Platform owner. Default scope SYSTEM. Primary activities: Tenant and company provisioning, plans and subscriptions, module catalog, platform users, system health, feature flags, global integration monitoring, and security or audit. Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section System Super Admin.
Limitation: Actor activity is specified for review.

## ORG-0024

Obligation: Company Admin: Customer administrator. Default scope COMPANY. Primary activities: Company setup, sites and location hierarchy, users, roles and permissions, employees, module configuration, approval rules, integrations, reports, and audit. Actor: Company Admin. Data scope: COMPANY. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Company Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0025

Obligation: Property / Site Manager: Operational manager. Default scope SITE. Primary activities: Site dashboard, workforce overview, attendance exceptions, task oversight, housekeeping readiness, facility SLA, meetings, approvals, and reports. Actor: Property / Site Manager. Data scope: SITE. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Facility SLA.
Limitation: The SLA metric or policy field is retained. The calculation is not defined. PX-LIM-006.

## ORG-0026

Obligation: HR / Workforce Admin: Workforce administrator. Default scope COMPANY/SITE. Primary activities: Employees, departments, teams, shifts and rosters, attendance policies, attendance corrections, leave, and workforce reports. Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section HR / Workforce Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0027

Obligation: Employee: General workforce user. Default scope OWN. Primary activities: My Day, clock in or out, my attendance, my schedule, my tasks, meetings, requests, inbox, and profile. Actor: Employee. Data scope: OWN. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Employee.
Limitation: Actor activity is specified for review.

## ORG-0028

Obligation: Team Leader / Department Manager: People and work manager. Default scope TEAM/DEPARTMENT. Primary activities: Team dashboard, team attendance, task assignment, task verification, approvals, meetings, workload, and reports. Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Team Leader / Department Manager.
Limitation: Actor activity is specified for review.

## ORG-0029

Obligation: Housekeeping Staff: Operational worker. Default scope OWN/ASSIGNED. Primary activities: Today's rooms, accept assignment, start cleaning, checklist, amenities and linen, report issue, lost and found, submit for inspection, and shift handover. Actor: Housekeeping Staff. Data scope: OWN/ASSIGNED. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Staff.
Limitation: Actor activity is specified for review.

## ORG-0030

Obligation: Housekeeping Supervisor: Housekeeping controller. Default scope DEPARTMENT/SITE. Primary activities: Room board, assign rooms, workload, inspection queue, inspect room, rework, consumables and linen, lost and found, handover, and reports. Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: Actor activity is specified for review.

## ORG-0031

Obligation: Facility Technician: Maintenance worker. Default scope OWN/ASSIGNED. Primary activities: My work orders, accept, arrive, start, checklist, time log, parts, photos, asset scan, hold or pending parts, and complete work. Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Technician.
Limitation: Actor activity is specified for review.

## ORG-0032

Obligation: Facility Supervisor / Manager: Facility controller. Default scope DEPARTMENT/SITE. Primary activities: Service request triage, dispatch board, work order assignment, SLA monitor, verification, assets, preventive maintenance, technician workload, and reports. Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Facility SLA.
Limitation: The SLA metric or policy field is retained. The calculation is not defined. PX-LIM-006.

## ORG-0033

Obligation: Meeting Organizer / Manager: Collaboration user. Default scope OWN/TEAM. Primary activities: Calendar, create meeting, participants, resource booking, agenda, minutes, action items, and convert to task. Actor: Meeting Organizer / Manager. Data scope: OWN/TEAM. Owning module rule: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. Refusal leaves state unchanged. Acceptance: An event without a date cannot be confirmed. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0034

Obligation: Approver / Verifier: Workflow decision maker. Default scope CONFIGURED. Primary activities: My approvals, review request, approve or reject, verification, rework, and decision history. Actor: Approver / Verifier. Data scope: CONFIGURED. Owning module rule: Transitions use explicit actions and the current state. An invalid state returns a conflict. Approval and execution are different authorities. Refusal leaves state unchanged. Acceptance: A running instance continues on the version it started with after a later publication. An approver cannot use execution permission as approval authority. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Approver / Verifier.
Limitation: Actor activity is specified for review.

## ORG-0035

Obligation: Integration Admin / Developer: Integration operator. Default scope COMPANY. Primary activities: Connected apps, API clients, scopes, webhooks, mappings, sync rules, test connection, event logs, retry and dead-letter, and API usage. Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Integration Admin / Developer.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0036

Obligation: Security / Audit Admin: Security reviewer. Default scope COMPANY/SYSTEM. Primary activities: Audit trail, sessions, devices, denied actions, mobile sync conflicts, security events, and export audit. Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Security / Audit Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0037

Obligation: Tenant/company provisioning Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section System Super Admin.
Limitation: Actor activity is specified for review.

## ORG-0038

Obligation: Plans and subscriptions Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section System Super Admin.
Limitation: Plans and subscriptions are required. The original guide gives no field table.

## ORG-0039

Obligation: Module catalog Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section System Super Admin.
Limitation: Actor activity is specified for review.

## ORG-0040

Obligation: Platform users Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section System Super Admin.
Limitation: Actor activity is specified for review.

## ORG-0041

Obligation: System health Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section System Super Admin.
Limitation: Actor activity is specified for review.

## ORG-0042

Obligation: Feature flags Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section System Super Admin.
Limitation: Actor activity is specified for review.

## ORG-0043

Obligation: Global integration monitoring Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section System Super Admin.
Limitation: Actor activity is specified for review.

## ORG-0044

Obligation: Security/audit Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section System Super Admin.
Limitation: Actor activity is specified for review.

## ORG-0045

Obligation: Tenants by status Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0046

Obligation: Subscriptions/plans Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section System Super Admin.
Limitation: Plans and subscriptions are required. The original guide gives no field table.

## ORG-0047

Obligation: Module adoption Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: The metric is named in the reporting specification and still carries an open limitation.

## ORG-0048

Obligation: Platform/API usage Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Evidence-incomplete metrics.
Limitation: The metric name is retained. The formula is not invented.

## ORG-0049

Obligation: Integration health Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0050

Obligation: System/security alerts Actor: System Super Admin. Data scope: SYSTEM. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Evidence-incomplete metrics.
Limitation: The metric name is retained. The formula is not invented.

## ORG-0051

Obligation: Company setup Actor: Company Admin. Data scope: COMPANY. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Company Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0052

Obligation: Sites and location hierarchy Actor: Company Admin. Data scope: COMPANY. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Company Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0053

Obligation: Users Actor: Company Admin. Data scope: COMPANY. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Company Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0054

Obligation: Roles and permissions Actor: Company Admin. Data scope: COMPANY. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Company Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0055

Obligation: Employees Actor: Company Admin. Data scope: COMPANY. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Company Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0056

Obligation: Module configuration Actor: Company Admin. Data scope: COMPANY. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Company Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0057

Obligation: Approval rules Actor: Company Admin. Data scope: COMPANY. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Company Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0058

Obligation: Integrations Actor: Company Admin. Data scope: COMPANY. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Company Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0059

Obligation: Reports Actor: Company Admin. Data scope: COMPANY. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Company Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0060

Obligation: Audit Actor: Company Admin. Data scope: COMPANY. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Company Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0061

Obligation: Sites/properties Actor: Company Admin. Data scope: COMPANY. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: The metric is named in the reporting specification and still carries an open limitation.

## ORG-0062

Obligation: Active users/employees Actor: Company Admin. Data scope: COMPANY. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Evidence-incomplete metrics.
Limitation: The metric name is retained. A confirmed formula was not found in the reporting specification.

## ORG-0063

Obligation: Enabled modules Actor: Company Admin. Data scope: COMPANY. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: The metric is named in the reporting specification and still carries an open limitation.

## ORG-0064

Obligation: Pending approvals Actor: Company Admin. Data scope: COMPANY. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0065

Obligation: Integration health Actor: Company Admin. Data scope: COMPANY. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0066

Obligation: Audit/security exceptions Actor: Company Admin. Data scope: COMPANY. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0067

Obligation: Create or invite a user, assign roles and data scope, and send an invitation. Permission core.user.create and core.role.manage. Actor: Company Admin. Permission: core.user.create / core.role.manage. Data scope: COMPANY. Owning module rule: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. Refusal leaves state unchanged. Acceptance: An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Company Admin.
Limitation: Activity behavior is specified for review.

## ORG-0068

Obligation: email: Normalize. Unique according to the identity model. Actor: Company Admin. Permission: core.user.create. Data scope: COMPANY. Field email uses type email and required rule Yes. The server revalidates the value. Owning module rule: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. Refusal leaves state unchanged. Acceptance: An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create user and access.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0069

Obligation: display_name: Name shown in the interface. Actor: Company Admin. Permission: core.user.create. Data scope: COMPANY. Field display_name uses type text and required rule Yes. The server revalidates the value. Owning module rule: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. Refusal leaves state unchanged. Acceptance: An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create user and access.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0070

Obligation: employee_id: Optional employee link. Must belong to the tenant. Actor: Company Admin. Permission: core.user.create. Data scope: COMPANY. Field employee_id uses type remote select and required rule No. The server revalidates the value. Owning module rule: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. Refusal leaves state unchanged. Acceptance: An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create user and access.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0071

Obligation: roles: Only roles the administrator can grant. Actor: Company Admin. Permission: core.user.create. Data scope: COMPANY. Field roles uses type multi-select and required rule Yes. The server revalidates the value. Owning module rule: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. Refusal leaves state unchanged. Acceptance: An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create user and access.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0072

Obligation: scope_type: OWN, TEAM, DEPARTMENT, SITE, or COMPANY. SYSTEM is platform only. Actor: Company Admin. Permission: core.user.create. Data scope: COMPANY. Field scope_type uses type select and required rule Yes. The server revalidates the value. Owning module rule: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. Refusal leaves state unchanged. Acceptance: An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create user and access.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0073

Obligation: scope_ids: Required for a non-company scoped assignment. Actor: Company Admin. Permission: core.user.create. Data scope: COMPANY. Field scope_ids uses type multi-select and required rule Conditional. The server revalidates the value. Owning module rule: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. Refusal leaves state unchanged. Acceptance: An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create user and access.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0074

Obligation: status: ACTIVE, INVITED, SUSPENDED, and related account states. Actor: Company Admin. Permission: core.user.create. Data scope: COMPANY. Field status uses type workflow and required rule Yes. The server revalidates the value. Owning module rule: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. Refusal leaves state unchanged. Acceptance: An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create user and access.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0075

Obligation: send_invite: Send the onboarding email. Actor: Company Admin. Permission: core.user.create. Data scope: COMPANY. Field send_invite uses type switch and required rule No. The server revalidates the value. Owning module rule: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. Refusal leaves state unchanged. Acceptance: An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create user and access.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0076

Obligation: Administration, Users, invite or create, role and scope, send invite, user activates, audit. Actor: Company Admin. Permission: core.user.create. Owning module rule: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. Refusal leaves state unchanged. Acceptance: An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-048.md section Transition table.
Limitation: Workflow transitions are specified. Open decisions on the same journey stay open.

## ORG-0077

Obligation: Configure a site and location hierarchy. Permission core.tenant.configure. Actor: Company Admin. Permission: core.tenant.configure. Data scope: COMPANY. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Company Admin.
Limitation: Activity behavior is specified for review.

## ORG-0078

Obligation: site_code: Tenant-unique site or property code. Actor: Company Admin. Permission: core.tenant.configure. Data scope: COMPANY. Field site_code uses type text and required rule Yes. The server revalidates the value. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Configure site and location.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0079

Obligation: name: Property or site display name. Actor: Company Admin. Permission: core.tenant.configure. Data scope: COMPANY. Field name uses type text and required rule Yes. The server revalidates the value. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Configure site and location.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0080

Obligation: timezone: IANA timezone used for operations. Actor: Company Admin. Permission: core.tenant.configure. Data scope: COMPANY. Field timezone uses type select and required rule Yes. The server revalidates the value. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Configure site and location.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0081

Obligation: currency: Default operational currency. Actor: Company Admin. Permission: core.tenant.configure. Data scope: COMPANY. Field currency uses type select and required rule No. The server revalidates the value. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Configure site and location.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0082

Obligation: address: Site address. Actor: Company Admin. Permission: core.tenant.configure. Data scope: COMPANY. Field address uses type textarea and required rule No. The server revalidates the value. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Configure site and location.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0083

Obligation: location_parent_id: Building, floor, or zone parent. No cycles. Actor: Company Admin. Permission: core.tenant.configure. Data scope: COMPANY. Field location_parent_id uses type tree select and required rule Conditional. The server revalidates the value. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Configure site and location.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0084

Obligation: location_type: BUILDING, FLOOR, ZONE, ROOM, SPACE, and similar. Actor: Company Admin. Permission: core.tenant.configure. Data scope: COMPANY. Field location_type uses type select and required rule Conditional. The server revalidates the value. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Configure site and location.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0085

Obligation: is_active: Availability for new transactions. Actor: Company Admin. Permission: core.tenant.configure. Data scope: COMPANY. Field is_active uses type switch and required rule Yes. The server revalidates the value. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Configure site and location.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0086

Obligation: Quick search uses the primary reference, title, name, code, and relevant actor or entity. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0087

Obligation: Advanced filters include status, site, department, team, assignee, date range, and activity-specific filters. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0088

Obligation: Default sort is urgent, overdue, or SLA first for operational work, and newest first for requests and audit. Actor: All. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Facility SLA.
Limitation: The SLA metric or policy field is retained. The calculation is not defined. PX-LIM-006.

## ORG-0089

Obligation: Row and card actions are permission and state aware. Impossible actions are hidden. The backend still revalidates. Actor: All. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0090

Obligation: Detail shows overview, activity, attachments or evidence, and module-specific related records. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0091

Obligation: After a committed mutation, invalidate the activity list, detail, and affected dashboard widgets. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0092

Obligation: Resolve tenant from the authenticated session or API client. Never trust a client-submitted com_id as authorization. Actor: All. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Proposed technical contract.
Specification: 08_API_FUNCTIONAL_CONTRACTS/API_FUNCTIONAL_CONTRACTS.md section Common rules.
Limitation: Proposed API rule. Not an implemented API.

## ORG-0093

Obligation: Check the activity permission and the target data scope before processing. Actor: All. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Proposed technical contract.
Specification: 08_API_FUNCTIONAL_CONTRACTS/API_FUNCTIONAL_CONTRACTS.md section Common rules.
Limitation: Proposed API rule. Not an implemented API.

## ORG-0094

Obligation: Validate that reference identifiers belong to the same tenant and the allowed site or scope. Actor: All. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Proposed technical contract.
Specification: 08_API_FUNCTIONAL_CONTRACTS/API_FUNCTIONAL_CONTRACTS.md section Common rules.
Limitation: Proposed API rule. Not an implemented API.

## ORG-0095

Obligation: Workflow changes use explicit action endpoints and validate the allowed current state. Actor: All. Owning module rule: Transitions use explicit actions and the current state. An invalid state returns a conflict. Approval and execution are different authorities. Refusal leaves state unchanged. Acceptance: A running instance continues on the version it started with after a later publication. An approver cannot use execution permission as approval authority. A failed check returns an error and does not change the stored record.

Stage 14 status: Proposed technical contract.
Specification: 08_API_FUNCTIONAL_CONTRACTS/API_FUNCTIONAL_CONTRACTS.md section Common rules.
Limitation: Proposed API rule. Not an implemented API.

## ORG-0096

Obligation: Write audit and activity after a successful transaction and publish the domain event after commit. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Proposed technical contract.
Specification: 08_API_FUNCTIONAL_CONTRACTS/API_FUNCTIONAL_CONTRACTS.md section Common rules.
Limitation: Proposed API rule. Not an implemented API.

## ORG-0097

Obligation: Return 422 for field validation, 403 for permission or scope, and 409 for state, concurrency, or idempotency conflict. Actor: All. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Proposed technical contract.
Specification: 08_API_FUNCTIONAL_CONTRACTS/API_FUNCTIONAL_CONTRACTS.md section Common rules.
Limitation: Proposed API rule. Not an implemented API.

## ORG-0098

Obligation: Use idempotency keys for retryable mobile and integration operational actions. Actor: All. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Proposed technical contract.
Specification: 08_API_FUNCTIONAL_CONTRACTS/API_FUNCTIONAL_CONTRACTS.md section Common rules.
Limitation: Proposed API rule. Not an implemented API.

## ORG-0099

Obligation: Loading: Skeleton or loader without layout jump. Actor: All. Owning module rule: Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity. Refusal leaves state unchanged. Acceptance: An unsupported action is refused while offline. A revoked permission fails at sync. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0100

Obligation: Empty: Explain that there are no records and show the permitted next action. Actor: All. Owning module rule: Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity. Refusal leaves state unchanged. Acceptance: An unsupported action is refused while offline. A revoked permission fails at sync. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0101

Obligation: Validation: Inline field error and summary. Keep entered values. Actor: All. Owning module rule: Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity. Refusal leaves state unchanged. Acceptance: An unsupported action is refused while offline. A revoked permission fails at sync. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0102

Obligation: Forbidden: Show an access message and safe navigation. Do not create a destructive redirect loop. Actor: All. Owning module rule: Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity. Refusal leaves state unchanged. Acceptance: An unsupported action is refused while offline. A revoked permission fails at sync. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0103

Obligation: Conflict: Tell the user the record changed. Refresh authoritative server state before retry. Actor: All. Owning module rule: Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity. Refusal leaves state unchanged. Acceptance: An unsupported action is refused while offline. A revoked permission fails at sync. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0104

Obligation: Offline Mobile: Queue only supported actions, mark Pending Sync, and preserve the idempotency key. Actor: All. Owning module rule: Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity. Refusal leaves state unchanged. Acceptance: An unsupported action is refused while offline. A revoked permission fails at sync. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0105

Obligation: Success: Show the server-returned status or reference and refresh dependent interface. Actor: All. Owning module rule: Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity. Refusal leaves state unchanged. Acceptance: An unsupported action is refused while offline. A revoked permission fails at sync. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0106

This row is a blank-page observation. It creates no functional obligation.

Stage 14 status: Document observation.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0106.
Limitation: Excluded from functional completeness.

## ORG-0107

Obligation: Site dashboard Actor: Property / Site Manager. Data scope: SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Property / Site Manager.
Limitation: Actor activity is specified for review.

## ORG-0108

Obligation: Workforce overview Actor: Property / Site Manager. Data scope: SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Property / Site Manager.
Limitation: Actor activity is specified for review.

## ORG-0109

Obligation: Attendance exceptions Actor: Property / Site Manager. Data scope: SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Property / Site Manager.
Limitation: Actor activity is specified for review.

## ORG-0110

Obligation: Task oversight Actor: Property / Site Manager. Data scope: SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Property / Site Manager.
Limitation: Actor activity is specified for review.

## ORG-0111

Obligation: Housekeeping readiness Actor: Property / Site Manager. Data scope: SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Property / Site Manager.
Limitation: Actor activity is specified for review.

## ORG-0112

Obligation: Facility SLA Actor: Property / Site Manager. Data scope: SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Facility SLA.
Limitation: The SLA metric or policy field is retained. The calculation is not defined. PX-LIM-006.

## ORG-0113

Obligation: Meetings Actor: Property / Site Manager. Data scope: SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0114

Obligation: Approvals Actor: Property / Site Manager. Data scope: SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Property / Site Manager.
Limitation: Actor activity is specified for review.

## ORG-0115

Obligation: Reports Actor: Property / Site Manager. Data scope: SITE. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Property / Site Manager.
Limitation: Actor activity is specified for review.

## ORG-0116

Obligation: Pending work Actor: Property / Site Manager. Data scope: SITE. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0117

Obligation: Overdue/exceptions Actor: Property / Site Manager. Data scope: SITE. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0118

Obligation: Items requiring decision Actor: Property / Site Manager. Data scope: SITE. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0119

Obligation: Completed today Actor: Property / Site Manager. Data scope: SITE. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0120

Obligation: Relevant team/site workload Actor: Property / Site Manager. Data scope: SITE. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0121

Obligation: Employees Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section HR / Workforce Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0122

Obligation: Departments Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section HR / Workforce Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0123

Obligation: Teams Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section HR / Workforce Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0124

Obligation: Shifts and rosters Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section HR / Workforce Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0125

Obligation: Attendance policies Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section HR / Workforce Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0126

Obligation: Attendance corrections Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section HR / Workforce Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0127

Obligation: Leave Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section HR / Workforce Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0128

Obligation: Workforce reports Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section HR / Workforce Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0129

Obligation: Active headcount Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0130

Obligation: Present/absent Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Evidence-incomplete metrics.
Limitation: The metric name is retained. The formula is not invented.

## ORG-0131

Obligation: Late Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Evidence-incomplete metrics.
Limitation: The metric name is retained. The formula is not invented.

## ORG-0132

Obligation: On leave Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0133

Obligation: Missing checkout Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0134

Obligation: Pending corrections Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0135

Obligation: Upcoming shifts Actor: HR / Workforce Admin. Data scope: COMPANY/SITE. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0136

Obligation: Create or update an employee. Permission workforce.employee.create/update. Actor: HR / Workforce Admin. Permission: workforce.employee.create/update. Data scope: COMPANY/SITE. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section HR / Workforce Admin.
Limitation: Activity behavior is specified for review.

## ORG-0137

Obligation: employee_no: Tenant-unique workforce identifier. Uppercase or normalize if policy requires. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field employee_no uses type text and required rule Yes. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0138

Obligation: first_name: Maximum 100. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field first_name uses type text and required rule Yes. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0139

Obligation: last_name: Maximum 100. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field last_name uses type text and required rule No. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0140

Obligation: work_email: Valid email. Uniqueness follows policy. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field work_email uses type email and required rule No. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0141

Obligation: work_phone: Normalize. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field work_phone uses type phone and required rule No. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0142

Obligation: employment_type: FULL_TIME, PART_TIME, CONTRACT, CASUAL, INTERN, VENDOR. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field employment_type uses type select and required rule Yes. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0143

Obligation: employment_status: PENDING, ACTIVE, ON_LEAVE, SUSPENDED, TERMINATED. Status changes may require an action. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field employment_status uses type select/workflow and required rule Yes. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0144

Obligation: job_title: Current role or title. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field job_title uses type text and required rule No. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0145

Obligation: primary_site_id: Scoped primary work site. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field primary_site_id uses type remote select and required rule No. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0146

Obligation: department_id: Must belong to the tenant or site. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field department_id uses type remote select and required rule No. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0147

Obligation: team_id: Must belong to the department if configured. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field team_id uses type remote select and required rule No. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0148

Obligation: manager_employee_id: No self-reference or cycle. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field manager_employee_id uses type remote select and required rule No. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0149

Obligation: hire_date: Employment start date. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field hire_date uses type date and required rule No. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0150

Obligation: termination_date: Cannot precede hire date. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field termination_date uses type date and required rule Conditional. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0151

Obligation: attendance_required: Default true. Whether attendance rules apply. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Data scope: COMPANY/SITE. Field attendance_required uses type switch and required rule No. The server revalidates the value. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Employee fields are specified. The minimum employee record remains WFM-DEC-002.

## ORG-0152

Obligation: Workforce, Employees, Add, sections, validate, save, assign shift or role if needed. Actor: HR / Workforce Admin. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-029.md section Transition table.
Limitation: Workflow transitions are specified. Open decisions on the same journey stay open.

## ORG-0153

Obligation: Review an employee correction request. Permission attendance.correction.approve. Actor: HR / Workforce Admin. Permission: attendance.correction.approve. Data scope: COMPANY/SITE. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section HR / Workforce Admin.
Limitation: Activity behavior is specified for review.

## ORG-0154

Obligation: correction_id: Employee-submitted correction request. Actor: HR / Workforce Admin. Permission: attendance.correction.approve. Data scope: COMPANY/SITE. Field correction_id uses type reference and required rule Yes. The server revalidates the value. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Attendance correction review.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0155

Obligation: decision: APPROVE or REJECT. Actor: HR / Workforce Admin. Permission: attendance.correction.approve. Data scope: COMPANY/SITE. Field decision uses type segmented and required rule Yes. The server revalidates the value. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Attendance correction review.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0156

Obligation: comment: Required on rejection. Actor: HR / Workforce Admin. Permission: attendance.correction.approve. Data scope: COMPANY/SITE. Field comment uses type textarea and required rule Conditional. The server revalidates the value. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0157

Obligation: approved_value: Final corrected timestamp or event where policy permits. Audit before and after. Actor: HR / Workforce Admin. Permission: attendance.correction.approve. Data scope: COMPANY/SITE. Field approved_value uses type datetime/action and required rule Conditional. The server revalidates the value. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Attendance correction review.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0158

Obligation: Correction queue, compare original and requested, approve or reject, recalculate attendance, audit. Actor: HR / Workforce Admin. Permission: attendance.correction.approve. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-031.md section Transition table.
Limitation: Workflow transitions are specified. Open decisions on the same journey stay open.

## ORG-0159

Obligation: My Day Actor: Employee. Data scope: OWN. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Employee.
Limitation: Actor activity is specified for review.

## ORG-0160

Obligation: Clock in/out Actor: Employee. Data scope: OWN. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Employee.
Limitation: Actor activity is specified for review.

## ORG-0161

Obligation: My attendance Actor: Employee. Data scope: OWN. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Employee.
Limitation: Actor activity is specified for review.

## ORG-0162

Obligation: My schedule Actor: Employee. Data scope: OWN. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Employee.
Limitation: Actor activity is specified for review.

## ORG-0163

Obligation: My tasks Actor: Employee. Data scope: OWN. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Employee.
Limitation: Actor activity is specified for review.

## ORG-0164

Obligation: Meetings Actor: Employee. Data scope: OWN. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0165

Obligation: Requests Actor: Employee. Data scope: OWN. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Employee.
Limitation: Actor activity is specified for review.

## ORG-0166

Obligation: Inbox Actor: Employee. Data scope: OWN. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Employee.
Limitation: Actor activity is specified for review.

## ORG-0167

Obligation: Profile Actor: Employee. Data scope: OWN. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Employee.
Limitation: Actor activity is specified for review.

## ORG-0168

Obligation: Clock status / shift Actor: Employee. Data scope: OWN. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0169

Obligation: Open tasks Actor: Employee. Data scope: OWN. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0170

Obligation: Next meeting Actor: Employee. Data scope: OWN. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0171

Obligation: Requests Actor: Employee. Data scope: OWN. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0172

Obligation: Unread notifications Actor: Employee. Data scope: OWN. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0173

Obligation: Record clock and break events. Permission attendance.clock.execute. Channels mobile and web. Actor: Employee. Permission: attendance.clock.execute. Data scope: OWN. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Employee.
Limitation: Activity behavior is specified for review.

## ORG-0174

Obligation: event_type: CLOCK_IN, CLOCK_OUT, BREAK_START, BREAK_END. The action button determines the event. Do not expose an arbitrary final sequence. Actor: Employee. Permission: attendance.clock.execute. Data scope: OWN. Field event_type uses type enum and required rule Yes. The server revalidates the value. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Clock in or out.
Limitation: Field behavior is specified for review.

## ORG-0175

Obligation: occurred_at: Prefer server time. Offline may send device time plus sync metadata. Server validates policy and drift. Actor: Employee. Permission: attendance.clock.execute. Data scope: OWN. Field occurred_at uses type datetime and required rule Yes. The server revalidates the value. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Clock in or out.
Limitation: Field behavior is specified for review.

## ORG-0176

Obligation: source: MOBILE, QR, BIOMETRIC, NFC, KIOSK, MANUAL, API. Set by a trusted client or integration. Actor: Employee. Permission: attendance.clock.execute. Data scope: OWN. Field source uses type enum and required rule Yes. The server revalidates the value. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Clock in or out.
Limitation: Field behavior is specified for review.

## ORG-0177

Obligation: site_id: Must be a permitted site. Actor: Employee. Permission: attendance.clock.execute. Data scope: OWN. Field site_id uses type select and required rule Conditional. The server revalidates the value. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Clock in or out.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0178

Obligation: latitude: Captured only where geofence or location policy is enabled. Range -90 to 90. Actor: Employee. Permission: attendance.clock.execute. Data scope: OWN. Field latitude uses type decimal and required rule Conditional. The server revalidates the value. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Clock in or out.
Limitation: Field behavior is specified for review.

## ORG-0179

Obligation: longitude: Captured only where geofence or location policy is enabled. Range -180 to 180. Actor: Employee. Permission: attendance.clock.execute. Data scope: OWN. Field longitude uses type decimal and required rule Conditional. The server revalidates the value. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Clock in or out.
Limitation: Field behavior is specified for review.

## ORG-0180

Obligation: device_id: Registered mobile, kiosk, or device reference. Never trust as sole identity. Actor: Employee. Permission: attendance.clock.execute. Data scope: OWN. Field device_id uses type string and required rule Conditional. The server revalidates the value. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Clock in or out.
Limitation: Field behavior is specified for review.

## ORG-0181

Obligation: Home, Clock In, permission and location check, server validation, success status, My Day updates. Actor: Employee. Permission: attendance.clock.execute. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-031.md section Transition table.
Limitation: Workflow transitions are specified. Open decisions on the same journey stay open.

## ORG-0182

Obligation: Create or execute a task. Permission tasks.task.create / execute. Actor: Employee. Permission: tasks.task.create / execute. Data scope: OWN. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Employee.
Limitation: Activity behavior is specified for review.

## ORG-0183

Obligation: title: Maximum 220. Actor: Employee. Permission: tasks.task.execute. Data scope: OWN. Field title uses type text and required rule Yes. The server revalidates the value. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field behavior is specified for review.

## ORG-0184

Obligation: description: Sanitize rich or plain text. Actor: Employee. Permission: tasks.task.execute. Data scope: OWN. Field description uses type textarea and required rule No. The server revalidates the value. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0185

Obligation: site_id: Scoped operational site. Actor: Employee. Permission: tasks.task.execute. Data scope: OWN. Field site_id uses type remote select and required rule Conditional. The server revalidates the value. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0186

Obligation: department_id: Must belong to the selected site or tenant. Actor: Employee. Permission: tasks.task.execute. Data scope: OWN. Field department_id uses type remote select and required rule No. The server revalidates the value. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Field behavior is specified for review.

## ORG-0187

Obligation: priority: LOW, MEDIUM, HIGH, CRITICAL. Default MEDIUM. Actor: Employee. Permission: tasks.task.execute. Data scope: OWN. Field priority uses type select and required rule Yes. The server revalidates the value. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field behavior is specified for review.

## ORG-0188

Obligation: assignee_employee_ids: Active and in scope. Actor: Employee. Permission: tasks.task.execute. Data scope: OWN. Field assignee_employee_ids uses type multi-select and required rule Conditional. The server revalidates the value. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field behavior is specified for review.

## ORG-0189

Obligation: starts_at: UTC storage. Actor: Employee. Permission: tasks.task.execute. Data scope: OWN. Field starts_at uses type datetime and required rule No. The server revalidates the value. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0190

Obligation: due_at: Must be greater than or equal to starts_at. Actor: Employee. Permission: tasks.task.execute. Data scope: OWN. Field due_at uses type datetime and required rule No. The server revalidates the value. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field behavior is specified for review.

## ORG-0191

Obligation: requires_verification: Default false. Actor: Employee. Permission: tasks.task.execute. Data scope: OWN. Field requires_verification uses type switch and required rule No. The server revalidates the value. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0192

Obligation: checklist: Required items must pass before completion. Actor: Employee. Permission: tasks.task.execute. Data scope: OWN. Field checklist uses type dynamic checklist and required rule Conditional. The server revalidates the value. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field behavior is specified for review.

## ORG-0193

Obligation: attachments: File policy applies. Actor: Employee. Permission: tasks.task.execute. Data scope: OWN. Field attachments uses type upload and required rule Conditional. The server revalidates the value. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0194

Obligation: My Work, Task, Start, checklist, comments, and evidence, Complete, verification if required, Done. Actor: Employee. Permission: tasks.task.execute. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-023.md section Transition table.
Limitation: Workflow transitions are specified. Open decisions on the same journey stay open.

## ORG-0195

Obligation: Create a facility service request. Permission facility.request.create. Actor: Employee. Permission: facility.request.create. Data scope: OWN. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Employee.
Limitation: Activity behavior is specified for review.

## ORG-0196

Obligation: category_id: Active category such as electrical, plumbing, HVAC, cleaning, or general. Actor: Employee. Permission: facility.request.create. Data scope: OWN. Field category_id uses type remote select and required rule Yes. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0197

Obligation: title: Maximum 220. Actor: Employee. Permission: facility.request.create. Data scope: OWN. Field title uses type text and required rule Yes. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field behavior is specified for review.

## ORG-0198

Obligation: description: Observed issue and useful context. Actor: Employee. Permission: facility.request.create. Data scope: OWN. Field description uses type textarea and required rule Yes. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0199

Obligation: site_id: Scoped affected site. Actor: Employee. Permission: facility.request.create. Data scope: OWN. Field site_id uses type remote select and required rule Yes. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0200

Obligation: location_id: Must belong to the site. Actor: Employee. Permission: facility.request.create. Data scope: OWN. Field location_id uses type tree select and required rule Yes. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0201

Obligation: asset_id: Must be at a compatible site or location. Actor: Employee. Permission: facility.request.create. Data scope: OWN. Field asset_id uses type remote select and required rule No. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0202

Obligation: priority: Requested urgency. Triage may recalculate it. Actor: Employee. Permission: facility.request.create. Data scope: OWN. Field priority uses type select and required rule Yes. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field behavior is specified for review.

## ORG-0203

Obligation: attachments: Photos or documents. Actor: Employee. Permission: facility.request.create. Data scope: OWN. Field attachments uses type upload and required rule No. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0204

Obligation: preferred_contact: Avoid unnecessary personal information. Actor: Employee. Permission: facility.request.create. Data scope: OWN. Field preferred_contact uses type text and required rule No. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0205

Obligation: Quick action, report issue, submit, triage, linked work order, notifications, resolution. Actor: Employee. Permission: facility.request.create. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-027.md section Transition table.
Limitation: Workflow transitions are specified. Open decisions on the same journey stay open.

## ORG-0206

Obligation: Team dashboard Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Team Leader / Department Manager.
Limitation: Actor activity is specified for review.

## ORG-0207

Obligation: Team attendance Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Team Leader / Department Manager.
Limitation: Actor activity is specified for review.

## ORG-0208

Obligation: Task assignment Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Team Leader / Department Manager.
Limitation: Actor activity is specified for review.

## ORG-0209

Obligation: Task verification Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Team Leader / Department Manager.
Limitation: Actor activity is specified for review.

## ORG-0210

Obligation: Approvals Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Team Leader / Department Manager.
Limitation: Actor activity is specified for review.

## ORG-0211

Obligation: Meetings Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0212

Obligation: Workload Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Team Leader / Department Manager.
Limitation: Actor activity is specified for review.

## ORG-0213

Obligation: Reports Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Team Leader / Department Manager.
Limitation: Actor activity is specified for review.

## ORG-0214

Obligation: Pending work Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0215

Obligation: Overdue/exceptions Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0216

Obligation: Items requiring decision Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0217

Obligation: Completed today Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0218

Obligation: Relevant team/site workload Actor: Team Leader / Department Manager. Data scope: TEAM/DEPARTMENT. Owning module rule: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. Refusal leaves state unchanged. Acceptance: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0219

Obligation: Today's rooms Actor: Housekeeping Staff. Data scope: OWN/ASSIGNED. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Staff.
Limitation: Actor activity is specified for review.

## ORG-0220

Obligation: Accept assignment Actor: Housekeeping Staff. Data scope: OWN/ASSIGNED. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Staff.
Limitation: Actor activity is specified for review.

## ORG-0221

Obligation: Start cleaning Actor: Housekeeping Staff. Data scope: OWN/ASSIGNED. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Staff.
Limitation: Actor activity is specified for review.

## ORG-0222

Obligation: Checklist Actor: Housekeeping Staff. Data scope: OWN/ASSIGNED. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Staff.
Limitation: Actor activity is specified for review.

## ORG-0223

Obligation: Amenities/linen Actor: Housekeeping Staff. Data scope: OWN/ASSIGNED. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Staff.
Limitation: Actor activity is specified for review.

## ORG-0224

Obligation: Report issue Actor: Housekeeping Staff. Data scope: OWN/ASSIGNED. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Staff.
Limitation: Actor activity is specified for review.

## ORG-0225

Obligation: Lost and found Actor: Housekeeping Staff. Data scope: OWN/ASSIGNED. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Staff.
Limitation: Actor activity is specified for review.

## ORG-0226

Obligation: Submit for inspection Actor: Housekeeping Staff. Data scope: OWN/ASSIGNED. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Staff.
Limitation: Actor activity is specified for review.

## ORG-0227

Obligation: Shift handover Actor: Housekeeping Staff. Data scope: OWN/ASSIGNED. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Staff.
Limitation: Actor activity is specified for review.

## ORG-0228

Obligation: Accept, start, and submit a room cleaning assignment. Permission housekeeping.cleaning.execute. Mobile primary. Actor: Housekeeping Staff. Permission: housekeeping.cleaning.execute. Data scope: OWN/ASSIGNED. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Staff.
Limitation: Activity behavior is specified for review.

## ORG-0229

Obligation: assignment_id: Must be assigned to the user or team. Actor: Housekeeping Staff. Permission: housekeeping.cleaning.execute. Data scope: OWN/ASSIGNED. Field assignment_id uses type hidden/reference and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0230

Obligation: action: ACCEPT, START, SUBMIT_INSPECTION. Backend validates the transition. Actor: Housekeeping Staff. Permission: housekeeping.cleaning.execute. Data scope: OWN/ASSIGNED. Field action uses type action and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0231

Obligation: checklist_responses: Required items are mandatory. Actor: Housekeeping Staff. Permission: housekeeping.cleaning.execute. Data scope: OWN/ASSIGNED. Field checklist_responses uses type dynamic checklist and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0232

Obligation: linen_usage: Linen item and quantity used or changed. Quantity greater than or equal to zero. Actor: Housekeeping Staff. Permission: housekeeping.cleaning.execute. Data scope: OWN/ASSIGNED. Field linen_usage uses type repeatable rows and required rule No. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0233

Obligation: amenity_usage: Amenity or consumable item and quantity. Quantity greater than or equal to zero. Actor: Housekeeping Staff. Permission: housekeeping.cleaning.execute. Data scope: OWN/ASSIGNED. Field amenity_usage uses type repeatable rows and required rule No. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0234

Obligation: minibar_notes: Depends on hotel setup. Actor: Housekeeping Staff. Permission: housekeeping.cleaning.execute. Data scope: OWN/ASSIGNED. Field minibar_notes uses type textarea/repeatable and required rule No. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0235

Obligation: issue_found: If true, issue details are required. Actor: Housekeeping Staff. Permission: housekeeping.cleaning.execute. Data scope: OWN/ASSIGNED. Field issue_found uses type switch and required rule No. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0236

Obligation: issue_category: Required when issue_found. Actor: Housekeeping Staff. Permission: housekeeping.cleaning.execute. Data scope: OWN/ASSIGNED. Field issue_category uses type select and required rule Conditional. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0237

Obligation: issue_description: Required when issue_found. Actor: Housekeeping Staff. Permission: housekeeping.cleaning.execute. Data scope: OWN/ASSIGNED. Field issue_description uses type textarea and required rule Conditional. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0238

Obligation: evidence: Configured by checklist or policy. Actor: Housekeeping Staff. Permission: housekeeping.cleaning.execute. Data scope: OWN/ASSIGNED. Field evidence uses type camera/upload and required rule Conditional. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0239

Obligation: notes: Operational notes for the supervisor. Actor: Housekeeping Staff. Permission: housekeeping.cleaning.execute. Data scope: OWN/ASSIGNED. Field notes uses type textarea and required rule No. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0240

Obligation: Record a found item. Permission housekeeping.lost_found.create. Actor: Housekeeping Staff. Permission: housekeeping.lost_found.create. Data scope: OWN/ASSIGNED. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Staff.
Limitation: Activity behavior is specified for review.

## ORG-0241

Obligation: room_id: Site scoped. Actor: Housekeeping Staff. Permission: housekeeping.lost_found.create. Data scope: OWN/ASSIGNED. Field room_id uses type select and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0242

Obligation: found_at: Date and time the item was found. Actor: Housekeeping Staff. Permission: housekeeping.lost_found.create. Data scope: OWN/ASSIGNED. Field found_at uses type datetime and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0243

Obligation: item_category: Item category. Actor: Housekeeping Staff. Permission: housekeeping.lost_found.create. Data scope: OWN/ASSIGNED. Field item_category uses type select and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0244

Obligation: description: Identifying description without unnecessary sensitive details. Actor: Housekeeping Staff. Permission: housekeeping.lost_found.create. Data scope: OWN/ASSIGNED. Field description uses type textarea and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0245

Obligation: found_by: Server derives the employee when possible. Actor: Housekeeping Staff. Permission: housekeeping.lost_found.create. Data scope: OWN/ASSIGNED. Field found_by uses type readonly and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0246

Obligation: storage_location: Secure handover or storage point. Actor: Housekeeping Staff. Permission: housekeeping.lost_found.create. Data scope: OWN/ASSIGNED. Field storage_location uses type select/text and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0247

Obligation: photo: Optional item photo. Actor: Housekeeping Staff. Permission: housekeeping.lost_found.create. Data scope: OWN/ASSIGNED. Field photo uses type camera/upload and required rule No. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0248

Obligation: status: FOUND, STORED, CLAIMED, RETURNED, DISPOSED. Changed by actions. Actor: Housekeeping Staff. Permission: housekeeping.lost_found.create. Data scope: OWN/ASSIGNED. Field status uses type workflow and required rule System. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create user and access.
Limitation: Field behavior is specified for review.

## ORG-0249

Obligation: Quick action, lost and found, record, supervisor custody, claim or return workflow. Actor: Housekeeping Staff. Permission: housekeeping.lost_found.create. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-006.md section Transition table.
Limitation: Workflow transitions are specified. Open decisions on the same journey stay open.

## ORG-0250

Obligation: Room board Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: Actor activity is specified for review.

## ORG-0251

Obligation: Assign rooms Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: Actor activity is specified for review.

## ORG-0252

Obligation: Workload Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: Actor activity is specified for review.

## ORG-0253

Obligation: Inspection queue Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: Actor activity is specified for review.

## ORG-0254

Obligation: Inspect room Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: Actor activity is specified for review.

## ORG-0255

Obligation: Rework Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: Actor activity is specified for review.

## ORG-0256

Obligation: Consumables/linen Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: Actor activity is specified for review.

## ORG-0257

Obligation: Lost and found Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: Actor activity is specified for review.

## ORG-0258

Obligation: Handover Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: Actor activity is specified for review.

## ORG-0259

Obligation: Reports Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: Actor activity is specified for review.

## ORG-0260

Obligation: Dirty Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0261

Obligation: Assigned Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0262

Obligation: Cleaning Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0263

Obligation: Pending Inspection Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0264

Obligation: Rework Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0265

Obligation: Ready Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0266

Obligation: DND/OOO Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0267

Obligation: Staff workload Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0268

Obligation: Average turnaround Actor: Housekeeping Supervisor. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Evidence-incomplete metrics.
Limitation: The metric name is retained. The formula is not invented.

## ORG-0269

Obligation: Assign rooms to a housekeeper or team. Permission housekeeping.assignment.assign. Actor: Housekeeping Supervisor. Permission: housekeeping.assignment.assign. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: Activity behavior is specified for review.

## ORG-0270

Obligation: service_date: Operational cleaning date. Actor: Housekeeping Supervisor. Permission: housekeeping.assignment.assign. Data scope: DEPARTMENT/SITE. Field service_date uses type date and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0271

Obligation: room_ids: Only eligible rooms from the current queue. Actor: Housekeeping Supervisor. Permission: housekeeping.assignment.assign. Data scope: DEPARTMENT/SITE. Field room_ids uses type multi-select and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0272

Obligation: service_type: CHECKOUT_CLEAN, STAYOVER, DEEP_CLEAN, TURNDOWN, and similar. Actor: Housekeeping Supervisor. Permission: housekeeping.assignment.assign. Data scope: DEPARTMENT/SITE. Field service_type uses type select and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0273

Obligation: employee_id: Active, available, and in scope. Actor: Housekeeping Supervisor. Permission: housekeeping.assignment.assign. Data scope: DEPARTMENT/SITE. Field employee_id uses type remote select and required rule Conditional. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create user and access.
Limitation: Field behavior is specified for review.

## ORG-0274

Obligation: team_id: Employee or team required. Actor: Housekeeping Supervisor. Permission: housekeeping.assignment.assign. Data scope: DEPARTMENT/SITE. Field team_id uses type remote select and required rule Conditional. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Field behavior is specified for review.

## ORG-0275

Obligation: priority: LOW, MEDIUM, HIGH, CRITICAL. Actor: Housekeeping Supervisor. Permission: housekeeping.assignment.assign. Data scope: DEPARTMENT/SITE. Field priority uses type select and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field behavior is specified for review.

## ORG-0276

Obligation: expected_start_at: Planning time. Actor: Housekeeping Supervisor. Permission: housekeeping.assignment.assign. Data scope: DEPARTMENT/SITE. Field expected_start_at uses type datetime and required rule No. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0277

Obligation: notes: Special operational notes. Actor: Housekeeping Supervisor. Permission: housekeeping.assignment.assign. Data scope: DEPARTMENT/SITE. Field notes uses type textarea and required rule No. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0278

Obligation: Inspect a submitted cleaning job. Permission housekeeping.inspection.verify. Actor: Housekeeping Supervisor. Permission: housekeeping.inspection.verify. Data scope: DEPARTMENT/SITE. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: Activity behavior is specified for review.

## ORG-0279

Obligation: assignment_id: Must be pending inspection. Actor: Housekeeping Supervisor. Permission: housekeeping.inspection.verify. Data scope: DEPARTMENT/SITE. Field assignment_id uses type reference and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0280

Obligation: result: PASS, FAIL, or REWORK. Actor: Housekeeping Supervisor. Permission: housekeeping.inspection.verify. Data scope: DEPARTMENT/SITE. Field result uses type segmented/select and required rule Yes. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0281

Obligation: score: 0 to 100. Actor: Housekeeping Supervisor. Permission: housekeeping.inspection.verify. Data scope: DEPARTMENT/SITE. Field score uses type number and required rule No. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0282

Obligation: checklist_results: Configured required items. Actor: Housekeeping Supervisor. Permission: housekeeping.inspection.verify. Data scope: DEPARTMENT/SITE. Field checklist_results uses type dynamic checklist and required rule Conditional. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0283

Obligation: notes: Required for fail or rework. Actor: Housekeeping Supervisor. Permission: housekeeping.inspection.verify. Data scope: DEPARTMENT/SITE. Field notes uses type textarea and required rule Conditional. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0284

Obligation: evidence: Inspection photos. Actor: Housekeeping Supervisor. Permission: housekeeping.inspection.verify. Data scope: DEPARTMENT/SITE. Field evidence uses type camera/upload and required rule No. The server revalidates the value. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Housekeeping.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0285

Obligation: Inspection queue, room, inspect. PASS sets Ready. FAIL or REWORK returns to staff. Notify. Actor: Housekeeping Supervisor. Permission: housekeeping.inspection.verify. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Housekeeping Supervisor.
Limitation: The PDF says PASS sets Ready. HRS-DEC-003 keeps inspection and release separate.

## ORG-0286

Obligation: My work orders Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Technician.
Limitation: Actor activity is specified for review.

## ORG-0287

Obligation: Accept/arrive/start Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Technician.
Limitation: Actor activity is specified for review.

## ORG-0288

Obligation: Checklist Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Technician.
Limitation: Actor activity is specified for review.

## ORG-0289

Obligation: Time log Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Technician.
Limitation: Actor activity is specified for review.

## ORG-0290

Obligation: Parts Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Technician.
Limitation: Actor activity is specified for review.

## ORG-0291

Obligation: Photos Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Technician.
Limitation: Actor activity is specified for review.

## ORG-0292

Obligation: Asset scan Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters. Refusal leaves state unchanged. Acceptance: A retired asset is refused on a new work order. A scan outside the site is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Technician.
Limitation: Actor activity is specified for review.

## ORG-0293

Obligation: Hold/pending parts Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Technician.
Limitation: Actor activity is specified for review.

## ORG-0294

Obligation: Complete work Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Technician.
Limitation: Actor activity is specified for review.

## ORG-0295

Obligation: Assigned today Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0296

Obligation: Current work Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0297

Obligation: SLA due soon Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Facility SLA.
Limitation: The SLA metric or policy field is retained. The calculation is not defined. PX-LIM-006.

## ORG-0298

Obligation: Pending parts Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0299

Obligation: Completed today Actor: Facility Technician. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0300

Obligation: Execute an assigned work order. Permission facility.work_order.execute. Actor: Facility Technician. Permission: facility.work_order.execute. Data scope: OWN/ASSIGNED. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Technician.
Limitation: Activity behavior is specified for review.

## ORG-0301

Obligation: work_order_id: Assigned work order. Actor: Facility Technician. Permission: facility.work_order.execute. Data scope: OWN/ASSIGNED. Field work_order_id uses type reference and required rule Yes. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0302

Obligation: action: ACCEPT, ARRIVE, START, HOLD, RESUME, SUBMIT_COMPLETE. State validated. Actor: Facility Technician. Permission: facility.work_order.execute. Data scope: OWN/ASSIGNED. Field action uses type action and required rule Yes. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0303

Obligation: checklist_responses: Required items enforced. Actor: Facility Technician. Permission: facility.work_order.execute. Data scope: OWN/ASSIGNED. Field checklist_responses uses type dynamic checklist and required rule Conditional. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0304

Obligation: time_log: Work, break, or travel time where configured. No overlapping invalid logs. Actor: Facility Technician. Permission: facility.work_order.execute. Data scope: OWN/ASSIGNED. Field time_log uses type timer/action and required rule Conditional. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0305

Obligation: parts: Item, quantity, unit, optional cost reference. Quantity greater than zero. Actor: Facility Technician. Permission: facility.work_order.execute. Data scope: OWN/ASSIGNED. Field parts uses type repeatable rows and required rule No. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0306

Obligation: resolution: Required on completion. Actor: Facility Technician. Permission: facility.work_order.execute. Data scope: OWN/ASSIGNED. Field resolution uses type textarea and required rule Conditional. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0307

Obligation: hold_reason: Required for HOLD. Actor: Facility Technician. Permission: facility.work_order.execute. Data scope: OWN/ASSIGNED. Field hold_reason uses type select/textarea and required rule Conditional. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0308

Obligation: photos: Policy dependent. Actor: Facility Technician. Permission: facility.work_order.execute. Data scope: OWN/ASSIGNED. Field photos uses type camera/upload and required rule Conditional. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0309

Obligation: meter_reading: Optional asset meter reading. Monotonic rules if applicable. Actor: Facility Technician. Permission: facility.work_order.execute. Data scope: OWN/ASSIGNED. Field meter_reading uses type number and required rule No. The server revalidates the value. Owning module rule: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters. Refusal leaves state unchanged. Acceptance: A retired asset is refused on a new work order. A scan outside the site is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field behavior is specified for review.

## ORG-0310

Obligation: Scan a QR or barcode and resolve the asset. Permission assets.asset.view. Actor: Facility Technician. Permission: assets.asset.view. Data scope: OWN/ASSIGNED. Owning module rule: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters. Refusal leaves state unchanged. Acceptance: A retired asset is refused on a new work order. A scan outside the site is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Technician.
Limitation: Activity behavior is specified for review.

## ORG-0311

Obligation: scan_value: Resolve the public asset code on the server. Actor: Facility Technician. Permission: assets.asset.view. Data scope: OWN/ASSIGNED. Field scan_value uses type scanner and required rule Yes. The server revalidates the value. Owning module rule: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters. Refusal leaves state unchanged. Acceptance: A retired asset is refused on a new work order. A scan outside the site is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field behavior is specified for review.

## ORG-0312

Obligation: site_context: Current site narrows and validates the scan. Actor: Facility Technician. Permission: assets.asset.view. Data scope: OWN/ASSIGNED. Field site_context uses type hidden and required rule Yes. The server revalidates the value. Owning module rule: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters. Refusal leaves state unchanged. Acceptance: A retired asset is refused on a new work order. A scan outside the site is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field behavior is specified for review.

## ORG-0313

Obligation: manual_code: Fallback if the scanner is unavailable. Actor: Facility Technician. Permission: assets.asset.view. Data scope: OWN/ASSIGNED. Field manual_code uses type text and required rule No. The server revalidates the value. Owning module rule: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters. Refusal leaves state unchanged. Acceptance: A retired asset is refused on a new work order. A scan outside the site is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field behavior is specified for review.

## ORG-0314

Obligation: Service request triage Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Supervisor / Manager.
Limitation: Actor activity is specified for review.

## ORG-0315

Obligation: Dispatch board Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Supervisor / Manager.
Limitation: Actor activity is specified for review.

## ORG-0316

Obligation: Work order assignment Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Supervisor / Manager.
Limitation: Actor activity is specified for review.

## ORG-0317

Obligation: SLA monitor Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Facility SLA.
Limitation: The SLA metric or policy field is retained. The calculation is not defined. PX-LIM-006.

## ORG-0318

Obligation: Verification Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Supervisor / Manager.
Limitation: Actor activity is specified for review.

## ORG-0319

Obligation: Assets Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters. Refusal leaves state unchanged. Acceptance: A retired asset is refused on a new work order. A scan outside the site is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Supervisor / Manager.
Limitation: Actor activity is specified for review.

## ORG-0320

Obligation: Preventive maintenance Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Supervisor / Manager.
Limitation: Actor activity is specified for review.

## ORG-0321

Obligation: Technician workload Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Supervisor / Manager.
Limitation: Actor activity is specified for review.

## ORG-0322

Obligation: Reports Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Supervisor / Manager.
Limitation: Actor activity is specified for review.

## ORG-0323

Obligation: New requests Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0324

Obligation: Open work orders Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0325

Obligation: Critical Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0326

Obligation: SLA risk Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Facility SLA.
Limitation: The SLA metric or policy field is retained. The calculation is not defined. PX-LIM-006.

## ORG-0327

Obligation: Pending verification Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0328

Obligation: Technician workload Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0329

Obligation: PM due Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: The metric is named in the reporting specification and still carries an open limitation.

## ORG-0330

Obligation: Assets out of service Actor: Facility Supervisor / Manager. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: The metric is named in the reporting specification and still carries an open limitation.

## ORG-0331

Obligation: Triage a service request. Permission facility.request.manage. Decisions APPROVE, REJECT, CONVERT. Actor: Facility Supervisor / Manager. Permission: facility.request.manage. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Supervisor / Manager.
Limitation: Activity behavior is specified for review.

## ORG-0332

Obligation: request_id: Incoming service request. Actor: Facility Supervisor / Manager. Permission: facility.request.manage. Data scope: DEPARTMENT/SITE. Field request_id uses type reference and required rule Yes. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field behavior is specified for review.

## ORG-0333

Obligation: category_id: Final service classification. Actor: Facility Supervisor / Manager. Permission: facility.request.manage. Data scope: DEPARTMENT/SITE. Field category_id uses type select and required rule Yes. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0334

Obligation: priority: Operational priority. Actor: Facility Supervisor / Manager. Permission: facility.request.manage. Data scope: DEPARTMENT/SITE. Field priority uses type select and required rule Yes. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or execute task.
Limitation: Field behavior is specified for review.

## ORG-0335

Obligation: sla_policy_id: Derived if configured. Applicable response and resolution policy. Actor: Facility Supervisor / Manager. Permission: facility.request.manage. Data scope: DEPARTMENT/SITE. Field sla_policy_id uses type select and required rule Conditional. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Facility SLA.
Limitation: The SLA metric or policy field is retained. The calculation is not defined. PX-LIM-006.

## ORG-0336

Obligation: team_id: Responsible facility team. Actor: Facility Supervisor / Manager. Permission: facility.request.manage. Data scope: DEPARTMENT/SITE. Field team_id uses type select and required rule No. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Field behavior is specified for review.

## ORG-0337

Obligation: decision: APPROVE, REJECT, or CONVERT. Actor: Facility Supervisor / Manager. Permission: facility.request.manage. Data scope: DEPARTMENT/SITE. Field decision uses type action and required rule Yes. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Attendance correction review.
Limitation: Field behavior is specified for review.

## ORG-0338

Obligation: reason: Required for rejection. Actor: Facility Supervisor / Manager. Permission: facility.request.manage. Data scope: DEPARTMENT/SITE. Field reason uses type textarea and required rule Conditional. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0339

Obligation: Assign and verify a work order. Permission facility.work_order.assign / verify. Actor: Facility Supervisor / Manager. Permission: facility.work_order.assign / verify. Data scope: DEPARTMENT/SITE. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Facility Supervisor / Manager.
Limitation: Activity behavior is specified for review.

## ORG-0340

Obligation: employee_id: Active and available technician. Actor: Facility Supervisor / Manager. Permission: facility.work_order.verify. Data scope: DEPARTMENT/SITE. Field employee_id uses type select and required rule Conditional. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create user and access.
Limitation: Field behavior is specified for review.

## ORG-0341

Obligation: team_id: Employee or team. Actor: Facility Supervisor / Manager. Permission: facility.work_order.verify. Data scope: DEPARTMENT/SITE. Field team_id uses type select and required rule Conditional. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Create or update employee.
Limitation: Field behavior is specified for review.

## ORG-0342

Obligation: planned_start_at: Scheduled work start. Actor: Facility Supervisor / Manager. Permission: facility.work_order.verify. Data scope: DEPARTMENT/SITE. Field planned_start_at uses type datetime and required rule No. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0343

Obligation: planned_end_at: Must be greater than or equal to start. Actor: Facility Supervisor / Manager. Permission: facility.work_order.verify. Data scope: DEPARTMENT/SITE. Field planned_end_at uses type datetime and required rule No. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0344

Obligation: verification_result: PASS or REWORK. Only after completion submission. Actor: Facility Supervisor / Manager. Permission: facility.work_order.verify. Data scope: DEPARTMENT/SITE. Field verification_result uses type segmented and required rule Conditional. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0345

Obligation: verification_notes: Required for rework. Actor: Facility Supervisor / Manager. Permission: facility.work_order.verify. Data scope: DEPARTMENT/SITE. Field verification_notes uses type textarea and required rule Conditional. The server revalidates the value. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0346

Obligation: Calendar Actor: Meeting Organizer / Manager. Data scope: OWN/TEAM. Owning module rule: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. Refusal leaves state unchanged. Acceptance: An event without a date cannot be confirmed. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0347

Obligation: Create meeting Actor: Meeting Organizer / Manager. Data scope: OWN/TEAM. Owning module rule: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. Refusal leaves state unchanged. Acceptance: An event without a date cannot be confirmed. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0348

Obligation: Participants Actor: Meeting Organizer / Manager. Data scope: OWN/TEAM. Owning module rule: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. Refusal leaves state unchanged. Acceptance: An event without a date cannot be confirmed. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0349

Obligation: Resource booking Actor: Meeting Organizer / Manager. Data scope: OWN/TEAM. Owning module rule: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. Refusal leaves state unchanged. Acceptance: An event without a date cannot be confirmed. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0350

Obligation: Agenda Actor: Meeting Organizer / Manager. Data scope: OWN/TEAM. Owning module rule: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. Refusal leaves state unchanged. Acceptance: An event without a date cannot be confirmed. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0351

Obligation: Minutes Actor: Meeting Organizer / Manager. Data scope: OWN/TEAM. Owning module rule: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. Refusal leaves state unchanged. Acceptance: An event without a date cannot be confirmed. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0352

Obligation: Action items Actor: Meeting Organizer / Manager. Data scope: OWN/TEAM. Owning module rule: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. Refusal leaves state unchanged. Acceptance: An event without a date cannot be confirmed. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0353

Obligation: Convert to task Actor: Meeting Organizer / Manager. Data scope: OWN/TEAM. Owning module rule: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. Refusal leaves state unchanged. Acceptance: An event without a date cannot be confirmed. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0354

Obligation: Create a meeting with conflict-checked room booking. Permission meetings.meeting.create. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. Data scope: OWN/TEAM. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0355

Obligation: title: Purpose or name. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. Data scope: OWN/TEAM. Field title uses type text and required rule Yes. The server revalidates the value. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0356

Obligation: description: Context or agenda summary. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. Data scope: OWN/TEAM. Field description uses type textarea and required rule No. The server revalidates the value. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0357

Obligation: starts_at: Meeting start. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. Data scope: OWN/TEAM. Field starts_at uses type datetime and required rule Yes. The server revalidates the value. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0358

Obligation: ends_at: Must be after start. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. Data scope: OWN/TEAM. Field ends_at uses type datetime and required rule Yes. The server revalidates the value. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0359

Obligation: timezone: Display and interpretation timezone. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. Data scope: OWN/TEAM. Field timezone uses type select/text and required rule Yes. The server revalidates the value. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0360

Obligation: participants: Employees, users, or approved external participants. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. Data scope: OWN/TEAM. Field participants uses type multi-select and required rule Yes. The server revalidates the value. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0361

Obligation: location_id: Physical resource. Conflict checked. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. Data scope: OWN/TEAM. Field location_id uses type select and required rule No. The server revalidates the value. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0362

Obligation: virtual_meeting_url: Online meeting link. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. Data scope: OWN/TEAM. Field virtual_meeting_url uses type url and required rule No. The server revalidates the value. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0363

Obligation: agenda_items: Ordered agenda entries. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. Data scope: OWN/TEAM. Field agenda_items uses type repeatable and required rule No. The server revalidates the value. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0364

Obligation: attachments: Meeting files. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. Data scope: OWN/TEAM. Field attachments uses type upload and required rule No. The server revalidates the value. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0365

Obligation: Calendar, create, conflict check, invite, meeting, minutes, action items, tasks. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0366

Obligation: Minutes and action items are required by the meeting workflow and sidebar. The PDF does not give a separate field table for minutes text, action owner, due date, or conversion. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Meeting fields.
Limitation: Minutes and action-item fields are not in the original guide. AR-DEC-001.

## ORG-0367

Obligation: Approve or reject a workflow request. Permission *.approve. Actor: Approver / Verifier. Permission: *.approve. Data scope: CONFIGURED. Owning module rule: Transitions use explicit actions and the current state. An invalid state returns a conflict. Approval and execution are different authorities. Refusal leaves state unchanged. Acceptance: A running instance continues on the version it started with after a later publication. An approver cannot use execution permission as approval authority. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Approver / Verifier.
Limitation: Activity behavior is specified for review.

## ORG-0368

Obligation: request_id: Workflow request. Actor: Approver / Verifier. Permission: *.approve. Data scope: CONFIGURED. Field request_id uses type reference and required rule Yes. The server revalidates the value. Owning module rule: Transitions use explicit actions and the current state. An invalid state returns a conflict. Approval and execution are different authorities. Refusal leaves state unchanged. Acceptance: A running instance continues on the version it started with after a later publication. An approver cannot use execution permission as approval authority. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field behavior is specified for review.

## ORG-0369

Obligation: decision: APPROVE or REJECT. Actor: Approver / Verifier. Permission: *.approve. Data scope: CONFIGURED. Field decision uses type segmented and required rule Yes. The server revalidates the value. Owning module rule: Transitions use explicit actions and the current state. An invalid state returns a conflict. Approval and execution are different authorities. Refusal leaves state unchanged. Acceptance: A running instance continues on the version it started with after a later publication. An approver cannot use execution permission as approval authority. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Attendance correction review.
Limitation: Field behavior is specified for review.

## ORG-0370

Obligation: comment: Required for rejection or configured approvals. Actor: Approver / Verifier. Permission: *.approve. Data scope: CONFIGURED. Field comment uses type textarea and required rule Conditional. The server revalidates the value. Owning module rule: Transitions use explicit actions and the current state. An invalid state returns a conflict. Approval and execution are different authorities. Refusal leaves state unchanged. Acceptance: A running instance continues on the version it started with after a later publication. An approver cannot use execution permission as approval authority. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field behavior is specified for review.

## ORG-0371

Obligation: attachments: Optional decision evidence. Actor: Approver / Verifier. Permission: *.approve. Data scope: CONFIGURED. Field attachments uses type upload and required rule No. The server revalidates the value. Owning module rule: Transitions use explicit actions and the current state. An invalid state returns a conflict. Approval and execution are different authorities. Refusal leaves state unchanged. Acceptance: A running instance continues on the version it started with after a later publication. An approver cannot use execution permission as approval authority. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Approval attachments are optional decision evidence.

## ORG-0372

Obligation: Connected apps Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Integration Admin / Developer.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0373

Obligation: API clients Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Integration Admin / Developer.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0374

Obligation: Scopes Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Integration Admin / Developer.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0375

Obligation: Webhooks Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Integration Admin / Developer.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0376

Obligation: Mappings Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Integration Admin / Developer.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0377

Obligation: Sync rules Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Integration Admin / Developer.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0378

Obligation: Test connection Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Integration Admin / Developer.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0379

Obligation: Event logs Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Integration Admin / Developer.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0380

Obligation: Retry/dead-letter Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Integration Admin / Developer.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0381

Obligation: API usage Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Integration Admin / Developer.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0382

Obligation: Connected systems Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0383

Obligation: Healthy/warning/error Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0384

Obligation: Events today Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0385

Obligation: Failures Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0386

Obligation: Retrying Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0387

Obligation: Last sync Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0388

Obligation: API usage Actor: Integration Admin / Developer. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: The metric is named in the reporting specification and still carries an open limitation.

## ORG-0389

Obligation: Configure a connected system. Permission connect.integration.configure. Enable only after a successful test. Actor: Integration Admin / Developer. Permission: connect.integration.configure. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Integration Admin / Developer.
Limitation: Activity behavior is specified for review.

## ORG-0390

Obligation: name: Friendly tenant-specific name. Actor: Integration Admin / Developer. Permission: connect.integration.configure. Data scope: COMPANY. Field name uses type text and required rule Yes. The server revalidates the value. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Configure site and location.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0391

Obligation: integration_type: PMS, HRMS, PAYROLL, ERP, BIOMETRIC, BMS_IOT, CUSTOM. Actor: Integration Admin / Developer. Permission: connect.integration.configure. Data scope: COMPANY. Field integration_type uses type select and required rule Yes. The server revalidates the value. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0392

Obligation: connection_method: PLUGIN, REST_API, WEBHOOK, SFTP, OAUTH. Actor: Integration Admin / Developer. Permission: connect.integration.configure. Data scope: COMPANY. Field connection_method uses type select and required rule Yes. The server revalidates the value. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0393

Obligation: base_url: Allowlist and SSRF protection on the server. Actor: Integration Admin / Developer. Permission: connect.integration.configure. Data scope: COMPANY. Field base_url uses type url and required rule Conditional. The server revalidates the value. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0394

Obligation: auth_type: OAuth2, API key, basic, or custom supported type. Actor: Integration Admin / Developer. Permission: connect.integration.configure. Data scope: COMPANY. Field auth_type uses type select and required rule Yes. The server revalidates the value. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0395

Obligation: credentials: Encrypt and store on the server. Never return plaintext. Actor: Integration Admin / Developer. Permission: connect.integration.configure. Data scope: COMPANY. Field credentials uses type sensitive fields and required rule Conditional. The server revalidates the value. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0396

Obligation: scopes: Least-privilege workzenX API scopes. Actor: Integration Admin / Developer. Permission: connect.integration.configure. Data scope: COMPANY. Field scopes uses type multi-select and required rule Yes. The server revalidates the value. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0397

Obligation: enabled: Only after test success. Actor: Integration Admin / Developer. Permission: connect.integration.configure. Data scope: COMPANY. Field enabled uses type switch and required rule Yes. The server revalidates the value. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0398

Obligation: Manage a webhook endpoint. Permission connect.webhook.manage. Actor: Integration Admin / Developer. Permission: connect.webhook.manage. Data scope: COMPANY. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Integration Admin / Developer.
Limitation: Activity behavior is specified for review.

## ORG-0399

Obligation: url: HTTPS callback. SSRF and domain validation. Actor: Integration Admin / Developer. Permission: connect.webhook.manage. Data scope: COMPANY. Field url uses type url and required rule Yes. The server revalidates the value. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0400

Obligation: events: Allowed outbound event names. Actor: Integration Admin / Developer. Permission: connect.webhook.manage. Data scope: COMPANY. Field events uses type multi-select and required rule Yes. The server revalidates the value. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0401

Obligation: signing_secret: Generated and rotatable. Show once. Hash or encrypt on the server. Actor: Integration Admin / Developer. Permission: connect.webhook.manage. Data scope: COMPANY. Field signing_secret uses type secret and required rule System. The server revalidates the value. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0402

Obligation: is_active: Delivery enabled. Actor: Integration Admin / Developer. Permission: connect.webhook.manage. Data scope: COMPANY. Field is_active uses type switch and required rule Yes. The server revalidates the value. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Configure site and location.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0403

Obligation: retry_policy: Configured retry and backoff policy. Actor: Integration Admin / Developer. Permission: connect.webhook.manage. Data scope: COMPANY. Field retry_policy uses type select and required rule No. The server revalidates the value. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0404

Obligation: Create endpoint, verify or configure, subscribe events, sign deliveries, retry, dead-letter if exhausted. Actor: Integration Admin / Developer. Permission: connect.webhook.manage. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-054.md section Transition table.
Limitation: Workflow transitions are specified. Open decisions on the same journey stay open.

## ORG-0405

This row is a blank-page observation. It creates no functional obligation.

Stage 14 status: Document observation.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0405.
Limitation: Excluded from functional completeness.

## ORG-0406

Obligation: Audit trail Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Security / Audit Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0407

Obligation: Sessions Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Security / Audit Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0408

Obligation: Devices Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Security / Audit Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0409

Obligation: Denied actions Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Security / Audit Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0410

Obligation: Mobile sync conflicts Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Security / Audit Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0411

Obligation: Security events Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Security / Audit Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0412

Obligation: Export audit Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Security / Audit Admin.
Limitation: Actor activity is specified. COMPANY scope remains AR-DEC-003.

## ORG-0413

Obligation: Active sessions Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0414

Obligation: Registered devices Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0415

Obligation: Denied actions Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0416

Obligation: Recent privileged changes Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0417

Obligation: Sync conflicts Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0418

Obligation: Security events Actor: Security / Audit Admin. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 13_REPORTING_AND_KPI_SPECIFICATIONS/REPORTING_AND_KPI.md section Specified counts.
Limitation: Count metric is specified from recorded states. Not a measured report.

## ORG-0419

Obligation: Search immutable audit events and export if permitted. Permission audit.view. Read-only. Actor: Security / Audit Admin. Permission: audit.view. Data scope: COMPANY/SYSTEM. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Security / Audit Admin.
Limitation: Activity behavior is specified for review.

## ORG-0420

Obligation: date_range: Audit time window. Actor: Security / Audit Admin. Permission: audit.view. Data scope: COMPANY/SYSTEM. Field date_range uses type date range and required rule No. The server revalidates the value. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0421

Obligation: actor: User, API client, or integration. Actor: Security / Audit Admin. Permission: audit.view. Data scope: COMPANY/SYSTEM. Field actor uses type search/select and required rule No. The server revalidates the value. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0422

Obligation: action: Audited action type. Actor: Security / Audit Admin. Permission: audit.view. Data scope: COMPANY/SYSTEM. Field action uses type select and required rule No. The server revalidates the value. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0423

Obligation: module: Source module. Actor: Security / Audit Admin. Permission: audit.view. Data scope: COMPANY/SYSTEM. Field module uses type select and required rule No. The server revalidates the value. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0424

Obligation: target: Entity type, identifier, or reference. Actor: Security / Audit Admin. Permission: audit.view. Data scope: COMPANY/SYSTEM. Field target uses type text and required rule No. The server revalidates the value. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0425

Obligation: site_id: Scoped site. Actor: Security / Audit Admin. Permission: audit.view. Data scope: COMPANY/SYSTEM. Field site_id uses type select and required rule No. The server revalidates the value. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Industry screens specified for canonical operations.
Limitation: Field is covered by the activity table. This is not production approval.

## ORG-0426

Obligation: request_id: Trace identifier from the API request. Actor: Security / Audit Admin. Permission: audit.view. Data scope: COMPANY/SYSTEM. Field request_id uses type text and required rule No. The server revalidates the value. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Facility request, triage, and work order.
Limitation: Field behavior is specified. COMPANY scope remains AR-DEC-003.

## ORG-0427

Obligation: Workforce: Dashboard, Employees, Employee Details, Departments, Teams, Shifts/Rosters, Leave, Reports. Actor: All. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Shared journey.
Limitation: Actor activity is specified for review.

## ORG-0428

Obligation: Attendance: Today, Records, Corrections, Policies, Sources/Devices, Reports. Forms: clock action, correction request and decision, policy. Actor: All. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Shared journey.
Limitation: Actor activity is specified for review.

## ORG-0429

Obligation: Tasks: My Tasks, Team Tasks, All Tasks, Overdue, Verification, Templates, Reports. Actor: All. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Shared journey.
Limitation: Actor activity is specified for review.

## ORG-0430

Obligation: Housekeeping: Board, Room Queue, Assignments, Inspections, Lost and Found, Linen/Consumables, Handover, Reports. Actor: All. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Shared journey.
Limitation: Actor activity is specified for review.

## ORG-0431

Obligation: Facility: Requests, Triage, Work Orders, Dispatch, SLA, PM, Reports. Actor: All. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Shared journey.
Limitation: SLA calculation or meeting ownership remains open.

## ORG-0432

Obligation: Assets: Register, Categories, QR/Barcode, Meters, History, Documents, Reports. Forms: asset, meter reading, document, retirement. Actor: All. Owning module rule: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters. Refusal leaves state unchanged. Acceptance: A retired asset is refused on a new work order. A scan outside the site is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Shared journey.
Limitation: Actor activity is specified for review.

## ORG-0433

Obligation: Meetings: My Calendar, Team Calendar, Meetings, Resources, Action Items, Reports. Actor: All. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0434

Obligation: Communications: Inbox, Announcements, Templates, Delivery Logs, Preferences. Actor: All. Owning module rule: A notice is queued only after the business transaction commits. Delivery failure does not reverse that transaction. A notice cannot be addressed outside the recipient's business without a grant. Refusal leaves state unchanged. Acceptance: A committed clock event remains committed if the notice fails. The failed notice is retryable. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Communications.
Limitation: Actor activity is specified for review.

## ORG-0435

Obligation: Connect: Connected Apps, Connectors, API Access, Webhooks, Mapping, Sync Rules, Event Logs, Failed/Retry, Usage. Actor: All. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Shared journey.
Limitation: Actor activity is specified for review.

## ORG-0436

Obligation: Administration: Organization, Sites/Locations, Users, Roles/Permissions, Approval Rules, Checklists, Security/Audit. Actor: All. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Shared journey.
Limitation: Actor activity is specified for review.

## ORG-0437

Obligation: Header: Reference or name, status, site or context, owner or assignee, key SLA or date, and state-aware primary actions. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0438

Obligation: Overview: Main business fields grouped into readable sections. Do not show raw identifiers when labels exist. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0439

Obligation: Activity: Chronological business and audit timeline with actor, action, time, and safe delta or comment. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0440

Obligation: Attachments / Evidence: Preview or download subject to permission and scan status. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0441

Obligation: Related: Linked task, request, work order, asset, meeting, or employee records. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0442

Obligation: Workflow History: State changes, approvals, verification, rework, and cancel reasons. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0443

Obligation: Technical Metadata: Only for admin or developer roles: external identifiers, integration source, and request trace where useful. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section List, detail, and interface states.
Limitation: Interface behavior is specified for review.

## ORG-0444

Obligation: Metadata-generated forms carry key, title, endpoint, permission, sections, field name, label, type, description, and rules for React and Flutter. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Metadata contracts.
Limitation: Interface behavior is specified for review.

## ORG-0445

Obligation: Every non-obvious field has a description. Remote fields declare apiOptions and dependencies such as site, department, team. Actor: All. Owning module rule: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. Refusal leaves state unchanged. Acceptance: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Metadata contracts.
Limitation: Interface behavior is specified for review.

## ORG-0446

Obligation: visibleWhen and requiredWhen express conditional fields. The backend repeats the same business condition. Actor: All. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Metadata contracts.
Limitation: Interface behavior is specified for review.

## ORG-0447

Obligation: Mark a field sensitive only when the server contract supports protected handling. Do not invent client-side secrets. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Metadata contracts.
Limitation: Interface behavior is specified for review.

## ORG-0448

Obligation: Keep workflow actions outside ordinary edit forms. Actor: All. Owning module rule: Transitions use explicit actions and the current state. An invalid state returns a conflict. Approval and execution are different authorities. Refusal leaves state unchanged. Acceptance: A running instance continues on the version it started with after a later publication. An approver cannot use execution permission as approval authority. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Metadata contracts.
Limitation: Interface behavior is specified for review.

## ORG-0449

Obligation: List metadata carries key, endpoint, permission, quickSearch, columns, and filters. Example permission facility.work_order.view. Actor: All. Permission: facility.work_order.view. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 05_SCREEN_AND_FIELD_SPECIFICATIONS/SCREEN_AND_FIELD_SPECIFICATIONS.md section Metadata contracts.
Limitation: Interface behavior is specified for review.

## ORG-0450

Obligation: Actor and permission documented. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0451

Obligation: Data scope enforced and tested. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0452

Obligation: Entry point and navigation implemented. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0453

Obligation: Every input has label, description, type, required rule, and backend validation. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0454

Obligation: Create or edit form, or dedicated workflow screen, implemented. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0455

Obligation: List, search, filter, sort, and pagination implemented. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0456

Obligation: Detail page and activity history implemented where applicable. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0457

Obligation: Dashboard widget and drill-down implemented if the activity contributes to a dashboard. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0458

Obligation: Workflow transitions and invalid transition tests implemented. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0459

Obligation: Audit and notifications implemented. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0460

Obligation: Cache invalidation implemented. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0461

Obligation: Responsive web and mobile behavior tested. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0462

Obligation: Offline and idempotency implemented for supported mobile actions. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0463

Obligation: Loading, empty, validation, forbidden, conflict, and error states implemented. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0464

Obligation: No secret or sensitive data leaked to logs or client bundles. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0465

Obligation: API tests cover success, validation, forbidden, cross-tenant access, and state conflict. Actor: All. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 14_ACCEPTANCE_TEST_SPECIFICATIONS/ACCEPTANCE_SPECIFICATIONS.md section Original acceptance obligations.
Limitation: Acceptance is specified. It has not been executed against production software.

## ORG-0466

Obligation: Preserve permission code core.user.create. Actor: Company Admin. Permission: core.user.create. Owning module rule: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. Refusal leaves state unchanged. Acceptance: An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0466.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0467

Obligation: Preserve permission code core.role.manage. Actor: Company Admin. Permission: core.role.manage. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0467.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0468

Obligation: Preserve permission code core.tenant.configure. Actor: Company Admin. Permission: core.tenant.configure. Owning module rule: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. Refusal leaves state unchanged. Acceptance: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0468.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0469

Obligation: Preserve permission code workforce.employee.create. Actor: HR / Workforce Admin. Permission: workforce.employee.create. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0469.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0470

Obligation: Preserve permission code workforce.employee.update. Actor: HR / Workforce Admin. Permission: workforce.employee.update. Owning module rule: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. Refusal leaves state unchanged. Acceptance: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0470.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0471

Obligation: Preserve permission code attendance.correction.approve. Actor: HR / Workforce Admin. Permission: attendance.correction.approve. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0471.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0472

Obligation: Preserve permission code attendance.clock.execute. Actor: Employee. Permission: attendance.clock.execute. Owning module rule: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. Refusal leaves state unchanged. Acceptance: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0472.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0473

Obligation: Preserve permission code tasks.task.create. Actor: Employee. Permission: tasks.task.create. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0473.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0474

Obligation: Preserve permission code tasks.task.execute. Actor: Employee. Permission: tasks.task.execute. Owning module rule: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. Refusal leaves state unchanged. Acceptance: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0474.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0475

Obligation: Preserve permission code facility.request.create. Actor: Employee. Permission: facility.request.create. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0475.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0476

Obligation: Preserve permission code housekeeping.cleaning.execute. Actor: Housekeeping Staff. Permission: housekeeping.cleaning.execute. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0476.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0477

Obligation: Preserve permission code housekeeping.lost_found.create. Actor: Housekeeping Staff. Permission: housekeeping.lost_found.create. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0477.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0478

Obligation: Preserve permission code housekeeping.assignment.assign. Actor: Housekeeping Supervisor. Permission: housekeeping.assignment.assign. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0478.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0479

Obligation: Preserve permission code housekeeping.inspection.verify. Actor: Housekeeping Supervisor. Permission: housekeeping.inspection.verify. Owning module rule: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. Refusal leaves state unchanged. Acceptance: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0479.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0480

Obligation: Preserve permission code facility.work_order.execute. Actor: Facility Technician. Permission: facility.work_order.execute. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0480.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0481

Obligation: Preserve permission code assets.asset.view. Actor: Facility Technician. Permission: assets.asset.view. Owning module rule: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters. Refusal leaves state unchanged. Acceptance: A retired asset is refused on a new work order. A scan outside the site is refused. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0481.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0482

Obligation: Preserve permission code facility.request.manage. Actor: Facility Supervisor / Manager. Permission: facility.request.manage. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0482.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0483

Obligation: Preserve permission code facility.work_order.assign. Actor: Facility Supervisor / Manager. Permission: facility.work_order.assign. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0483.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0484

Obligation: Preserve permission code facility.work_order.verify. Actor: Facility Supervisor / Manager. Permission: facility.work_order.verify. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0484.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0485

Obligation: Preserve permission code facility.work_order.view. Actor: Facility Supervisor / Manager. Permission: facility.work_order.view. Owning module rule: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. Refusal leaves state unchanged. Acceptance: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0485.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0486

Obligation: Preserve permission code meetings.meeting.create. Actor: Meeting Organizer / Manager. Permission: meetings.meeting.create. A failed check returns an error and does not change the stored record.

Stage 14 status: Decision-dependent.
Specification: 04_ACTOR_WISE_SPECIFICATIONS/ACTOR_SPECIFICATIONS.md section Meeting organizer.
Limitation: Tabulated meeting fields are specified. Canonical ownership remains AR-DEC-005.

## ORG-0487

Obligation: Preserve permission code *.approve. Actor: Approver / Verifier. Permission: *.approve. Owning module rule: Transitions use explicit actions and the current state. An invalid state returns a conflict. Approval and execution are different authorities. Refusal leaves state unchanged. Acceptance: A running instance continues on the version it started with after a later publication. An approver cannot use execution permission as approval authority. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0487.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0488

Obligation: Preserve permission code connect.integration.configure. Actor: Integration Admin / Developer. Permission: connect.integration.configure. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0488.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0489

Obligation: Preserve permission code connect.webhook.manage. Actor: Integration Admin / Developer. Permission: connect.webhook.manage. Owning module rule: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. Refusal leaves state unchanged. Acceptance: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0489.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0490

Obligation: Preserve permission code audit.view. Actor: Security / Audit Admin. Permission: audit.view. Owning module rule: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. Refusal leaves state unchanged. Acceptance: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0490.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0491

Obligation: Preserve data scope SYSTEM and its actor meaning. Actor: All. Data scope: SYSTEM. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0491.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0492

Obligation: Preserve data scope COMPANY and its actor meaning. Actor: All. Data scope: COMPANY. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0492.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0493

Obligation: Preserve data scope SITE and its actor meaning. Actor: All. Data scope: SITE. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0493.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0494

Obligation: Preserve data scope OWN and its actor meaning. Actor: All. Data scope: OWN. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0494.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0495

Obligation: Preserve data scope TEAM/DEPARTMENT and its actor meaning. Actor: All. Data scope: TEAM/DEPARTMENT. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0495.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0496

Obligation: Preserve data scope OWN/ASSIGNED and its actor meaning. Actor: All. Data scope: OWN/ASSIGNED. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0496.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0497

Obligation: Preserve data scope CONFIGURED and its actor meaning. Actor: All. Data scope: CONFIGURED. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0497.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0498

Obligation: Preserve data scope COMPANY/SITE and its actor meaning. Actor: All. Data scope: COMPANY/SITE. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0498.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0499

Obligation: Preserve data scope COMPANY/SYSTEM and its actor meaning. Actor: All. Data scope: COMPANY/SYSTEM. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Specified with open limitation.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0499.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.

## ORG-0500

Obligation: Preserve data scope OWN/TEAM and its actor meaning. Actor: All. Data scope: OWN/TEAM. Owning module rule: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. Refusal leaves state unchanged. Acceptance: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action. A failed check returns an error and does not change the stored record.

Stage 14 status: Functionally specified for review.
Specification: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/REQUIREMENT_OPERATING_RULES.md section ORG-0500.
Limitation: Original code and scope are preserved in the permission matrix. COMPANY meaning remains AR-DEC-003 where that scope is used.
