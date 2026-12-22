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

Attendance is attributed to one business. An employee working in two businesses clocks against the selected business.

- BR-00003 (VERIFIED): The system shall allow an employee to clock in and clock out for the business in which the attendance is attributed.
- BR-00004 (VERIFIED): The system shall apply the configured location control before accepting a clock event that is subject to that control.
- BR-00044 (PROPOSED): The system shall allow an attendance subscriber to register or import the minimum employee data required to operate attendance when the full HRM module is not purchased.
- BR-00045 (PROPOSED): The system shall allow an authorized administrator to configure attendance policies for a business.
- BR-00046 (PROPOSED): The system shall allow an employee to record attendance from a mobile channel when mobile attendance is enabled.
- BR-00075 (PROPOSED): The system shall evaluate attendance against a shift when a shift definition is available, and attendance shall not require purchase of the workforce scheduling module.
- BR-00084 (PROPOSED): The system shall allow an employee to record attendance from the web channel when web attendance is enabled.

## Exceptions and error scenarios

Missing employee record, inactive module, failed location control, and clock outside the selected business.

## Audit requirements

Record setup, policy changes, and every clock attempt.

## Reporting requirements

Clock events feed attendance reports for the permitted business.

## Acceptance criteria

- AC-000003: An authorized actor can complete the behavior in FR-000003, and an unauthorized actor or wrong business context is refused. Given Clock in and clock out is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000004: An authorized actor can complete the behavior in FR-000004, and an unauthorized actor or wrong business context is refused. Given Apply location controls to clock events is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000044: An authorized actor can complete the behavior in FR-000044, and an unauthorized actor or wrong business context is refused. Given Register or import the minimum employee data required for attendance is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000045: An authorized actor can complete the behavior in FR-000045, and an unauthorized actor or wrong business context is refused. Given Configure attendance policies is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000046: An authorized actor can complete the behavior in FR-000046, and an unauthorized actor or wrong business context is refused. Given Record mobile attendance is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000075: An authorized actor can complete the behavior in FR-000075, and an unauthorized actor or wrong business context is refused. Given Apply shift rules to attendance without requiring workforce scheduling is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000084: An authorized actor can complete the behavior in FR-000084, and an unauthorized actor or wrong business context is refused. Given Record web attendance is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
