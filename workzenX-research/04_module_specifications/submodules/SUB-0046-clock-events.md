# SUB-0046 Clock events

Status: Phase 4 submodule specification draft. Not implementation-ready.
Parent module: MOD-031 Attendance and time management

## Feature inventory

- FEAT-00023 Clock in and clock out (VERIFIED). FR-000003: The system shall allow an employee to clock in and clock out for the business in which the attendance is attributed.
- FEAT-00024 Apply location controls to clock events (VERIFIED). FR-000004: The system shall apply the configured location control before accepting a clock event that is subject to that control.
- FEAT-00196 Register or import the minimum employee data required for attendance (PROPOSED). FR-000044: The system shall allow an attendance subscriber to register or import the minimum employee data required to operate attendance when the full HRM module is not purchased.
- FEAT-00197 Configure attendance policies (PROPOSED). FR-000045: The system shall allow an authorized administrator to configure attendance policies for a business.
- FEAT-00198 Record mobile attendance (PROPOSED). FR-000046: The system shall allow an employee to record attendance from a mobile channel when mobile attendance is enabled.
- FEAT-00227 Apply shift rules to attendance without requiring workforce scheduling (PROPOSED). FR-000075: The system shall evaluate attendance against a shift when a shift definition is available, and attendance shall not require purchase of the workforce scheduling module.
- FEAT-00236 Record web attendance (PROPOSED). FR-000084: The system shall allow an employee to record attendance from the web channel when web attendance is enabled.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000003 (VERIFIED): The system shall allow an employee to clock in and clock out for the business in which the attendance is attributed.
- FR-000004 (VERIFIED): The system shall apply the configured location control before accepting a clock event that is subject to that control.
- FR-000044 (PROPOSED): The system shall allow an attendance subscriber to register or import the minimum employee data required to operate attendance when the full HRM module is not purchased.
- FR-000045 (PROPOSED): The system shall allow an authorized administrator to configure attendance policies for a business.
- FR-000046 (PROPOSED): The system shall allow an employee to record attendance from a mobile channel when mobile attendance is enabled.
- FR-000075 (PROPOSED): The system shall evaluate attendance against a shift when a shift definition is available, and attendance shall not require purchase of the workforce scheduling module.
- FR-000084 (PROPOSED): The system shall allow an employee to record attendance from the web channel when web attendance is enabled.

## User roles and actors

Employee clocks attendance. Attendance administrator configures policy and imports minimum employee data. Attendance manager reviews exceptions created at clock time.

## Required master data

Minimum employee record, attendance policy, location, shift definition, and clock event.

## Preconditions and triggers

- Preconditions: Attendance is entitled and activated. The employee record exists. The user is signed in to the business.
- Trigger: Employee setup, policy configuration, or a clock-in or clock-out on web or mobile.

## Inputs and outputs

- Inputs: Employee identity, business, channel, time, location where required, and applicable shift.
- Outputs: Accepted or refused clock event, late or location exception, and audit entry.

## Processing rules

Confirm the employee and business. Apply policy, location control, and shift rules when a shift is available. Record the clock. Do not require Hotel PMS, payroll, tasks, or full HRM.

## Statuses and transitions

Clock accepted, refused, or accepted with an exception.

## Validation requirements

Clock-out requires an open clock-in unless the policy allows a missing-entry correction later. Location failure is refused or flagged according to policy. Mobile and web channels follow the same business policy.

## Configuration requirements

Web and mobile enablement, location policy, grace period, and whether a minimum shift definition is maintained in attendance or supplied by scheduling.

## Permissions

Employees record their own attendance. Administrators configure policy. Managers review exceptions.

## Approval and rejection rules

A refused location event does not become accepted without a later correction approval.

## Notifications

Notify the employee when a clock is refused. Notify the manager when a location or shift exception is created.

## Business rules

- BR-00003 (configurable_policy): A clock-out is accepted only when the same employee has an open clock-in in the same business, unless the business attendance policy allows a missing clock-out to be corrected later.
- BR-00004 (configurable_policy): When location control is enabled for a business, a clock event that fails the configured location check is refused or flagged according to that business policy. The policy value is configurable and is not a fixed approved distance.
- BR-00044 (confirmed_constraint): Attendance may use a minimum employee record when HRM is not purchased. Purchase of HRM is not an eligibility condition for attendance.
- BR-00045 (configurable_policy): Late, early, location, and missing-entry thresholds are business configuration. No sponsor-approved numeric threshold is fixed by this draft.
- BR-00046 (configurable_policy): Mobile attendance is accepted only when mobile attendance is enabled for the business and the same business policy used for other channels is applied.
- BR-00075 (confirmed_constraint): When no scheduling module is purchased, attendance may evaluate a minimum shift definition held for attendance. Purchase of workforce scheduling is not required.
- BR-00084 (configurable_policy): Web attendance is accepted only when web attendance is enabled for the business. Disabling web attendance does not by itself disable mobile attendance.
- BR-00087 (confirmed_constraint): Purchase of HRM is not required for attendance when the minimum employee record can be maintained or imported.
- BR-00090 (unresolved_decision): Privacy, retention, and regional attendance rules remain unresolved under GAP-0018 and GAP-0020 and are not fixed by this draft.

## Exceptions and error scenarios

Missing employee record, inactive module, failed location control, and clock outside the selected business.

## Audit requirements

Record setup, policy changes, and every clock attempt.

## Reporting requirements

Clock events feed attendance reports for the permitted business.

## Acceptance criteria

- AC-000003: FR-000003 / FEAT-00023: An open clock is stored, then closed. This is a draft acceptance criterion, not an executed software test. Initial data and state: Employee E-100 is active in Hotel-A and has no open clock. Configuration: Web attendance enabled. Location control off. Illustrative employee id only. Actor and permission scope: Employee E-100. Action or trigger: Clock in, then clock out, in Hotel-A. Expected result: An open clock is stored, then closed. Expected state transition or data change: Not started to clocked in to clocked out. Alternative outcome: Employee cancels before submit and no event is stored. Failure and exception behavior: Clock-out with no open clock-in is refused. Example values are illustrative.
- AC-000004: FR-000004 / FEAT-00024: The clock is refused or flagged according to the Hotel-A policy. This is a draft acceptance criterion, not an executed software test. Initial data and state: E-100 is clocking in for Hotel-A. Configuration: Location control enabled. Illustrative policy: outside the configured site is refused. The distance is an example, not an approved threshold. Actor and permission scope: Employee E-100. Action or trigger: Clock in from outside the configured location. Expected result: The clock is refused or flagged according to the Hotel-A policy. Expected state transition or data change: Clock attempt stored as refused or exception. Alternative outcome: A clock inside the configured location is accepted. Failure and exception behavior: Missing location data when the policy requires it is refused. Example values are illustrative.
- AC-000044: FR-000044 / FEAT-00196: E-100 can be used for attendance. This is a draft acceptance criterion, not an executed software test. Initial data and state: Attendance is active. HRM is not purchased. Employee E-100 is not yet present. Configuration: Minimum employee fields configured. Illustrative fields: employee identifier, name, and business membership. Actor and permission scope: Attendance administrator. Action or trigger: Import E-100. Expected result: E-100 can be used for attendance. Expected state transition or data change: Employee record created for attendance. Alternative outcome: Administrator enters the record manually. Failure and exception behavior: Import without a business membership is rejected. Example values are illustrative.
- AC-000045: FR-000045 / FEAT-00197: Later clock events use that policy. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A has no attendance policy. Configuration: Attendance active. Actor and permission scope: Attendance administrator. Action or trigger: Configure grace, location, and missing-entry handling. Expected result: Later clock events use that policy. Expected state transition or data change: Policy stored for Hotel-A. Alternative outcome: Administrator changes the grace period. The new value is configuration, not a sponsor-fixed threshold. Failure and exception behavior: A Software-B administrator cannot change the Hotel-A policy. Example values are illustrative.
- AC-000046: FR-000046 / FEAT-00198: The mobile clock is stored for Hotel-A. This is a draft acceptance criterion, not an executed software test. Initial data and state: Mobile attendance is enabled for Hotel-A. Configuration: Same attendance policy as web. Actor and permission scope: Employee E-100. Action or trigger: Clock in from mobile. Expected result: The mobile clock is stored for Hotel-A. Expected state transition or data change: Not started to clocked in. Alternative outcome: Employee uses web instead. Failure and exception behavior: Mobile clock is refused when mobile attendance is disabled. Example values are illustrative.
- AC-000075: FR-000075 / FEAT-00227: Attendance evaluates the clock against the minimum shift. This is a draft acceptance criterion, not an executed software test. Initial data and state: Scheduling module is not purchased. Attendance holds a minimum shift for E-100. Configuration: Shift start configured. Illustrative time only. Actor and permission scope: Employee E-100. Action or trigger: Clock in against that shift. Expected result: Attendance evaluates the clock against the minimum shift. Expected state transition or data change: Clock stored with shift reference. Alternative outcome: No shift is present and policy-only evaluation is used. Failure and exception behavior: Purchase of scheduling is not required for this evaluation. Example values are illustrative.
- AC-000084: FR-000084 / FEAT-00236: The web clock is stored. This is a draft acceptance criterion, not an executed software test. Initial data and state: Web attendance is enabled for Hotel-A. Configuration: Mobile attendance may be separately enabled. Actor and permission scope: Employee E-100. Action or trigger: Clock in from the web channel. Expected result: The web clock is stored. Expected state transition or data change: Not started to clocked in. Alternative outcome: Employee uses mobile if that channel is enabled. Failure and exception behavior: Web clock is refused when web attendance is disabled. Example values are illustrative.
- AC-000089: Concrete attendance case: clock in and clock out. This is a draft acceptance criterion, not an executed software test. Initial data and state: E-100 is active in Hotel-A with no open clock. Configuration: web attendance enabled and location control off. Actor and permission scope: E-100 may record own attendance in Hotel-A. Action or trigger: clock in, then clock out. Expected result: both events stored for Hotel-A. Expected state transition or data change: not started to clocked in to clocked out. Alternative outcome: cancel before submit stores nothing. Failure and exception behavior: clock-out without an open clock-in is refused. Example values are illustrative.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
