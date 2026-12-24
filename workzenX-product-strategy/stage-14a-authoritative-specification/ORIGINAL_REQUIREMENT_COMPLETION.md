# Original requirement completion

Date: 2026-12-24

These sections specify independently resolvable original requirements. They do not approve stakeholder decisions or architecture.

## ORG-0009

Each activity records the actor, action, time, and record changed. A denied attempt is audited. Export and retention remain unresolved.

Classification: Specified with a precisely identified limitation.

## ORG-0011

Functional field behavior: text: Short free text. Web Ant Design Input. Mobile TextFormField. The functional type, required handling, and server-side validation are specified. Named widget libraries remain architecture-dependent under AR-DEC-004 and do not block the functional field rule.

Classification: Fully specified at functional level.

## ORG-0012

Functional field behavior: textarea: Descriptions, notes, and reasons. Web TextArea. Mobile multiline field. The functional type, required handling, and server-side validation are specified. Named widget libraries remain architecture-dependent under AR-DEC-004 and do not block the functional field rule.

Classification: Fully specified at functional level.

## ORG-0013

Functional field behavior: number/decimal: Quantity, score, or reading. Decimal rules are server-side. The functional type, required handling, and server-side validation are specified. Named widget libraries remain architecture-dependent under AR-DEC-004 and do not block the functional field rule.

Classification: Fully specified at functional level.

## ORG-0014

Functional field behavior: select: Controlled enumeration or reference. The functional type, required handling, and server-side validation are specified. Named widget libraries remain architecture-dependent under AR-DEC-004 and do not block the functional field rule.

Classification: Fully specified at functional level.

## ORG-0015

Functional field behavior: remote select: Server-filtered site, employee, asset, or reference data. The functional type, required handling, and server-side validation are specified. Named widget libraries remain architecture-dependent under AR-DEC-004 and do not block the functional field rule.

Classification: Fully specified at functional level.

## ORG-0016

Functional field behavior: multi-select: Assignees, roles, scopes, or participants. The functional type, required handling, and server-side validation are specified. Named widget libraries remain architecture-dependent under AR-DEC-004 and do not block the functional field rule.

Classification: Fully specified at functional level.

## ORG-0017

Functional field behavior: date/datetime: Store UTC. Display the user or site timezone. The functional type, required handling, and server-side validation are specified. Named widget libraries remain architecture-dependent under AR-DEC-004 and do not block the functional field rule.

Classification: Fully specified at functional level.

## ORG-0018

Functional field behavior: switch: Boolean configuration. The functional type, required handling, and server-side validation are specified. Named widget libraries remain architecture-dependent under AR-DEC-004 and do not block the functional field rule.

Classification: Fully specified at functional level.

## ORG-0019

Functional field behavior: upload: Evidence or document. File policy applies. Mobile camera, gallery, or file picker. The functional type, required handling, and server-side validation are specified. Named widget libraries remain architecture-dependent under AR-DEC-004 and do not block the functional field rule.

Classification: Fully specified at functional level.

## ORG-0020

Functional field behavior: scanner: Resolve public asset or location identifiers. Mobile QR or barcode scanner. The functional type, required handling, and server-side validation are specified. Named widget libraries remain architecture-dependent under AR-DEC-004 and do not block the functional field rule.

Classification: Fully specified at functional level.

## ORG-0021

Functional field behavior: workflow action: Never an editable arbitrary status dropdown. Web button or modal. Mobile bottom action sheet. The functional type, required handling, and server-side validation are specified. Named widget libraries remain architecture-dependent under AR-DEC-004 and do not block the functional field rule.

Classification: Fully specified at functional level.

## ORG-0022

Functional field behavior: dynamic checklist: Required responses are enforced before the transition. The functional type, required handling, and server-side validation are specified. Named widget libraries remain architecture-dependent under AR-DEC-004 and do not block the functional field rule.

Classification: Fully specified at functional level.

## ORG-0023

System Super Admin: Platform owner. Default scope SYSTEM. Primary activities: Tenant and company provisioning, plans and subscriptions, module catalog, platform users, system health, feature flags, global integration monitoring, and security or audit. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope SYSTEM remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0024

Company Admin: Customer administrator. Default scope COMPANY. Primary activities: Company setup, sites and location hierarchy, users, roles and permissions, employees, module configuration, approval rules, integrations, reports, and audit. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope COMPANY remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0025

Property / Site Manager: Operational manager. Default scope SITE. Primary activities: Site dashboard, workforce overview, attendance exceptions, task oversight, housekeeping readiness, facility SLA, meetings, approvals, and reports. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope SITE remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0026

HR / Workforce Admin: Workforce administrator. Default scope COMPANY/SITE. Primary activities: Employees, departments, teams, shifts and rosters, attendance policies, attendance corrections, leave, and workforce reports. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope COMPANY/SITE remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0027

Employee: General workforce user. Default scope OWN. Primary activities: My Day, clock in or out, my attendance, my schedule, my tasks, meetings, requests, inbox, and profile. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope OWN remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0028

Team Leader / Department Manager: People and work manager. Default scope TEAM/DEPARTMENT. Primary activities: Team dashboard, team attendance, task assignment, task verification, approvals, meetings, workload, and reports. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope TEAM/DEPARTMENT remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0029

Housekeeping Staff: Operational worker. Default scope OWN/ASSIGNED. Primary activities: Today's rooms, accept assignment, start cleaning, checklist, amenities and linen, report issue, lost and found, submit for inspection, and shift handover. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope OWN/ASSIGNED remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0030

Housekeeping Supervisor: Housekeeping controller. Default scope DEPARTMENT/SITE. Primary activities: Room board, assign rooms, workload, inspection queue, inspect room, rework, consumables and linen, lost and found, handover, and reports. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope DEPARTMENT/SITE remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0031

Facility Technician: Maintenance worker. Default scope OWN/ASSIGNED. Primary activities: My work orders, accept, arrive, start, checklist, time log, parts, photos, asset scan, hold or pending parts, and complete work. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope OWN/ASSIGNED remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0032

Facility Supervisor / Manager: Facility controller. Default scope DEPARTMENT/SITE. Primary activities: Service request triage, dispatch board, work order assignment, SLA monitor, verification, assets, preventive maintenance, technician workload, and reports. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope DEPARTMENT/SITE remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0033

Meeting Organizer / Manager: Collaboration user. Default scope OWN/TEAM. Primary activities: Calendar, create meeting, participants, resource booking, agenda, minutes, action items, and convert to task. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope OWN/TEAM remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0034

Approver / Verifier: Workflow decision maker. Default scope CONFIGURED. Primary activities: My approvals, review request, approve or reject, verification, rework, and decision history. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope CONFIGURED remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0035

Integration Admin / Developer: Integration operator. Default scope COMPANY. Primary activities: Connected apps, API clients, scopes, webhooks, mappings, sync rules, test connection, event logs, retry and dead-letter, and API usage. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope COMPANY remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0036

Security / Audit Admin: Security reviewer. Default scope COMPANY/SYSTEM. Primary activities: Audit trail, sessions, devices, denied actions, mobile sync conflicts, security events, and export audit. The detailed actor specification states the activities, fields, refusals, and audit for this actor. Default scope COMPANY/SYSTEM remains subject to AR-DEC-003 where the scope is COMPANY.

Classification: Fully specified at functional level.

## ORG-0037

System Super Admin opens Tenant/company provisioning from the actor workspace. The screen lists only records in scope SYSTEM. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0038

System Super Admin opens Plans and subscriptions from the actor workspace. The screen lists only records in scope SYSTEM. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0039

System Super Admin opens Module catalog from the actor workspace. The screen lists only records in scope SYSTEM. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0041

System Super Admin opens System health from the actor workspace. The screen lists only records in scope SYSTEM. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0042

System Super Admin opens Feature flags from the actor workspace. The screen lists only records in scope SYSTEM. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0043

System Super Admin opens Global integration monitoring from the actor workspace. The screen lists only records in scope SYSTEM. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0044

System Super Admin opens Security/audit from the actor workspace. The screen lists only records in scope SYSTEM. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0046

System Super Admin sees dashboard item Subscriptions/plans for scope SYSTEM. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0048

System Super Admin sees dashboard item Platform/API usage for scope SYSTEM. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0050

System Super Admin sees dashboard item System/security alerts for scope SYSTEM. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0052

Company Admin opens Sites and location hierarchy from the actor workspace. The screen lists only records in scope COMPANY. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0054

Company Admin opens Roles and permissions from the actor workspace. The screen lists only records in scope COMPANY. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0061

Company Admin sees dashboard item Sites/properties for scope COMPANY. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0062

Company Admin sees dashboard item Active users/employees for scope COMPANY. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0063

Company Admin sees dashboard item Enabled modules for scope COMPANY. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0064

Company Admin sees dashboard item Pending approvals for scope COMPANY. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0066

Company Admin sees dashboard item Audit/security exceptions for scope COMPANY. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0086

Quick search uses the primary reference, title, name, code, and relevant actor or entity. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0087

Advanced filters include status, site, department, team, assignee, date range, and activity-specific filters. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0088

Default sort is urgent, overdue, or SLA first for operational work, and newest first for requests and audit. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0090

Detail shows overview, activity, attachments or evidence, and module-specific related records. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0091

After a committed mutation, invalidate the activity list, detail, and affected dashboard widgets. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0099

Loading: Skeleton or loader without layout jump. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0100

Empty: Explain that there are no records and show the permitted next action. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0101

Validation: Inline field error and summary. Keep entered values. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0102

Forbidden: Show an access message and safe navigation. Do not create a destructive redirect loop. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0103

Conflict: Tell the user the record changed. Refresh authoritative server state before retry. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0104

Offline Mobile: Queue only supported actions, mark Pending Sync, and preserve the idempotency key. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0105

Success: Show the server-returned status or reference and refresh dependent interface. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0112

Property / Site Manager opens Facility SLA from the actor workspace. The screen lists only records in scope SITE. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0117

Property / Site Manager sees dashboard item Overdue/exceptions for scope SITE. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0120

Property / Site Manager sees dashboard item Relevant team/site workload for scope SITE. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0124

HR / Workforce Admin opens Shifts and rosters from the actor workspace. The screen lists only records in scope COMPANY/SITE. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0125

HR / Workforce Admin opens Attendance policies from the actor workspace. The screen lists only records in scope COMPANY/SITE. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0128

HR / Workforce Admin opens Workforce reports from the actor workspace. The screen lists only records in scope COMPANY/SITE. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0130

HR / Workforce Admin sees dashboard item Present/absent for scope COMPANY/SITE. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0132

HR / Workforce Admin sees dashboard item On leave for scope COMPANY/SITE. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0135

HR / Workforce Admin sees dashboard item Upcoming shifts for scope COMPANY/SITE. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0136

Create or update an employee. Permission workforce.employee.create/update. The activity specification states entry, permission, fields, validation, success, refusal, and audit. This row is closed against that activity specification, not against a restatement of the original sentence.

Classification: Fully specified at functional level.

## ORG-0152

Workforce, Employees, Add, sections, validate, save, assign shift or role if needed. The activity specification states entry, permission, fields, validation, success, refusal, and audit. This row is closed against that activity specification, not against a restatement of the original sentence.

Classification: Fully specified at functional level.

## ORG-0153

Review an employee correction request. Permission attendance.correction.approve. The activity specification states entry, permission, fields, validation, success, refusal, and audit. This row is closed against that activity specification, not against a restatement of the original sentence.

Classification: Fully specified at functional level.

## ORG-0158

Correction queue, compare original and requested, approve or reject, recalculate attendance, audit. The activity specification states entry, permission, fields, validation, success, refusal, and audit. This row is closed against that activity specification, not against a restatement of the original sentence.

Classification: Fully specified at functional level.

## ORG-0160

Employee opens Clock in/out from the actor workspace. The screen lists only records in scope OWN. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0161

Employee opens My attendance from the actor workspace. The screen lists only records in scope OWN. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0162

Employee opens My schedule from the actor workspace. The screen lists only records in scope OWN. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0167

Employee opens Profile from the actor workspace. The screen lists only records in scope OWN. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0168

Employee sees dashboard item Clock status / shift for scope OWN. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0170

Employee sees dashboard item Next meeting for scope OWN. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0172

Employee sees dashboard item Unread notifications for scope OWN. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0182

Create or execute a task. Permission tasks.task.create / execute. The activity specification states entry, permission, fields, validation, success, refusal, and audit. This row is closed against that activity specification, not against a restatement of the original sentence.

Classification: Fully specified at functional level.

## ORG-0215

Team Leader / Department Manager sees dashboard item Overdue/exceptions for scope TEAM/DEPARTMENT. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0218

Team Leader / Department Manager sees dashboard item Relevant team/site workload for scope TEAM/DEPARTMENT. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0220

Housekeeping Staff opens Accept assignment from the actor workspace. The screen lists only records in scope OWN/ASSIGNED. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0221

Housekeeping Staff opens Start cleaning from the actor workspace. The screen lists only records in scope OWN/ASSIGNED. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0223

Housekeeping Staff opens Amenities/linen from the actor workspace. The screen lists only records in scope OWN/ASSIGNED. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0226

Housekeeping Staff opens Submit for inspection from the actor workspace. The screen lists only records in scope OWN/ASSIGNED. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0227

Housekeeping Staff opens Shift handover from the actor workspace. The screen lists only records in scope OWN/ASSIGNED. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0240

Record a found item. Permission housekeeping.lost_found.create. The activity specification states entry, permission, fields, validation, success, refusal, and audit. This row is closed against that activity specification, not against a restatement of the original sentence.

Classification: Fully specified at functional level.

## ORG-0249

Quick action, lost and found, record, supervisor custody, claim or return workflow. The activity specification states entry, permission, fields, validation, success, refusal, and audit. This row is closed against that activity specification, not against a restatement of the original sentence.

Classification: Fully specified at functional level.

## ORG-0250

Housekeeping Supervisor opens Room board from the actor workspace. The screen lists only records in scope DEPARTMENT/SITE. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0256

Housekeeping Supervisor opens Consumables/linen from the actor workspace. The screen lists only records in scope DEPARTMENT/SITE. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0269

Assign rooms to a housekeeper or team. Permission housekeeping.assignment.assign. The activity specification states entry, permission, fields, validation, success, refusal, and audit. This row is closed against that activity specification, not against a restatement of the original sentence.

Classification: Fully specified at functional level.

## ORG-0286

Facility Technician opens My work orders from the actor workspace. The screen lists only records in scope OWN/ASSIGNED. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0287

Facility Technician opens Accept/arrive/start from the actor workspace. The screen lists only records in scope OWN/ASSIGNED. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0293

Facility Technician opens Hold/pending parts from the actor workspace. The screen lists only records in scope OWN/ASSIGNED. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0294

Facility Technician opens Complete work from the actor workspace. The screen lists only records in scope OWN/ASSIGNED. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0295

Facility Technician sees dashboard item Assigned today for scope OWN/ASSIGNED. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0297

Facility Technician sees dashboard item SLA due soon for scope OWN/ASSIGNED. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Specified with a precisely identified limitation.

## ORG-0310

Scan a QR or barcode and resolve the asset. Permission assets.asset.view. The activity specification states entry, permission, fields, validation, success, refusal, and audit. This row is closed against that activity specification, not against a restatement of the original sentence.

Classification: Fully specified at functional level.

## ORG-0314

Facility Supervisor / Manager opens Service request triage from the actor workspace. The screen lists only records in scope DEPARTMENT/SITE. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0316

Facility Supervisor / Manager opens Work order assignment from the actor workspace. The screen lists only records in scope DEPARTMENT/SITE. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0317

Facility Supervisor / Manager opens SLA monitor from the actor workspace. The screen lists only records in scope DEPARTMENT/SITE. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0326

Facility Supervisor / Manager sees dashboard item SLA risk for scope DEPARTMENT/SITE. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Specified with a precisely identified limitation.

## ORG-0331

Triage a service request. Permission facility.request.manage. Decisions APPROVE, REJECT, CONVERT. The activity specification states entry, permission, fields, validation, success, refusal, and audit. This row is closed against that activity specification, not against a restatement of the original sentence.

Classification: Fully specified at functional level.

## ORG-0335

sla_policy_id is an optional derived reference to the applicable response and resolution policy. The field does not calculate SLA by itself.

Classification: Specified with a precisely identified limitation.

## ORG-0339

Assign and verify a work order. Permission facility.work_order.assign / verify. The activity specification states entry, permission, fields, validation, success, refusal, and audit. This row is closed against that activity specification, not against a restatement of the original sentence.

Classification: Fully specified at functional level.

## ORG-0349

Meeting Organizer / Manager opens Resource booking from the actor workspace. The screen lists only records in scope OWN/TEAM. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0367

Approve or reject a workflow request. Permission *.approve. The activity specification states entry, permission, fields, validation, success, refusal, and audit. This row is closed against that activity specification, not against a restatement of the original sentence.

Classification: Fully specified at functional level.

## ORG-0372

Integration Admin / Developer opens Connected apps from the actor workspace. The screen lists only records in scope COMPANY. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0373

Integration Admin / Developer opens API clients from the actor workspace. The screen lists only records in scope COMPANY. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0378

Integration Admin / Developer opens Test connection from the actor workspace. The screen lists only records in scope COMPANY. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0380

Integration Admin / Developer opens Retry/dead-letter from the actor workspace. The screen lists only records in scope COMPANY. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0383

Integration Admin / Developer sees dashboard item Healthy/warning/error for scope COMPANY. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0384

Integration Admin / Developer sees dashboard item Events today for scope COMPANY. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0389

Configure a connected system. Permission connect.integration.configure. Enable only after a successful test. The activity specification states entry, permission, fields, validation, success, refusal, and audit. This row is closed against that activity specification, not against a restatement of the original sentence.

Classification: Fully specified at functional level.

## ORG-0407

Security / Audit Admin opens Sessions from the actor workspace. The screen lists only records in scope COMPANY/SYSTEM. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0408

Security / Audit Admin opens Devices from the actor workspace. The screen lists only records in scope COMPANY/SYSTEM. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0410

Security / Audit Admin opens Mobile sync conflicts from the actor workspace. The screen lists only records in scope COMPANY/SYSTEM. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0412

Security / Audit Admin opens Export audit from the actor workspace. The screen lists only records in scope COMPANY/SYSTEM. The caller can search by identifier and name, open a permitted record, and see only actions allowed by the screen permission. A caller outside that scope is refused. This navigation specification is a proposed product requirement derived from the original guide. It is not approved.

Classification: Fully specified at functional level.

## ORG-0413

Security / Audit Admin sees dashboard item Active sessions for scope COMPANY/SYSTEM. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0414

Security / Audit Admin sees dashboard item Registered devices for scope COMPANY/SYSTEM. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0416

Security / Audit Admin sees dashboard item Recent privileged changes for scope COMPANY/SYSTEM. The item reads the owning operational records. A missing formula is displayed as unavailable. No formula is invented.

Classification: Fully specified at functional level.

## ORG-0427

Workforce: Dashboard, Employees, Employee Details, Departments, Teams, Shifts/Rosters, Leave, Reports. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0428

Attendance: Today, Records, Corrections, Policies, Sources/Devices, Reports. Forms: clock action, correction request and decision, policy. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0429

Tasks: My Tasks, Team Tasks, All Tasks, Overdue, Verification, Templates, Reports. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0430

Housekeeping: Board, Room Queue, Assignments, Inspections, Lost and Found, Linen/Consumables, Handover, Reports. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0431

Facility: Requests, Triage, Work Orders, Dispatch, SLA, PM, Reports. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0432

Assets: Register, Categories, QR/Barcode, Meters, History, Documents, Reports. Forms: asset, meter reading, document, retirement. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0433

Meetings: My Calendar, Team Calendar, Meetings, Resources, Action Items, Reports. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0434

Communications: Inbox, Announcements, Templates, Delivery Logs, Preferences. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0435

Connect: Connected Apps, Connectors, API Access, Webhooks, Mapping, Sync Rules, Event Logs, Failed/Retry, Usage. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0436

Administration: Organization, Sites/Locations, Users, Roles/Permissions, Approval Rules, Checklists, Security/Audit. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0437

Header: Reference or name, status, site or context, owner or assignee, key SLA or date, and state-aware primary actions. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0438

Overview: Main business fields grouped into readable sections. Do not show raw identifiers when labels exist. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0439

Activity: Chronological business and audit timeline with actor, action, time, and safe delta or comment. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0440

Attachments / Evidence: Preview or download subject to permission and scan status. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0441

Related: Linked task, request, work order, asset, meeting, or employee records. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0442

Workflow History: State changes, approvals, verification, rework, and cancel reasons. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.

## ORG-0443

Technical Metadata: Only for admin or developer roles: external identifiers, integration source, and request trace where useful. This interface rule applies to the operational screens in the actor workspace. Loading, empty, validation, forbidden, conflict, offline, and success behavior follow the original obligation. Widget libraries remain AR-DEC-004.

Classification: Fully specified at functional level.
