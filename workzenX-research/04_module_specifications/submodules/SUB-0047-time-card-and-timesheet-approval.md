# SUB-0047 Time-card and timesheet approval

Status: Phase 4 submodule specification draft. Not implementation-ready.
Parent module: MOD-031 Attendance and time management

## Feature inventory

- FEAT-00056 Review a time card (VERIFIED). FR-000012: The system shall allow an authorized reviewer to review a time card for a permitted business.
- FEAT-00105 Approve a timesheet (VERIFIED). FR-000029: The system shall allow an authorized approver to approve or reject a timesheet.
- FEAT-00199 Record late arrival and early departure (PROPOSED). FR-000047: The system shall identify late arrival and early departure against the applicable attendance policy or shift.
- FEAT-00200 Resolve missing attendance entries (PROPOSED). FR-000048: The system shall identify a missing attendance entry and place it in a reviewable exception state.
- FEAT-00201 Correct attendance with approval (PROPOSED). FR-000049: The system shall allow an attendance correction to be submitted and then approved or rejected.
- FEAT-00202 Produce attendance reports (PROPOSED). FR-000050: The system shall produce attendance reports for the business context the requester is permitted to see.
- FEAT-00203 Export approved time for optional payroll integration (PROPOSED). FR-000051: The system shall export approved time only when optional payroll integration is enabled, and attendance shall remain operable when that integration is absent.
- FEAT-00228 Record overtime against attendance (PROPOSED). FR-000076: The system shall record overtime against attendance when the business policy requires overtime to be identified.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000012 (VERIFIED): The system shall allow an authorized reviewer to review a time card for a permitted business.
- FR-000029 (VERIFIED): The system shall allow an authorized approver to approve or reject a timesheet.
- FR-000047 (PROPOSED): The system shall identify late arrival and early departure against the applicable attendance policy or shift.
- FR-000048 (PROPOSED): The system shall identify a missing attendance entry and place it in a reviewable exception state.
- FR-000049 (PROPOSED): The system shall allow an attendance correction to be submitted and then approved or rejected.
- FR-000050 (PROPOSED): The system shall produce attendance reports for the business context the requester is permitted to see.
- FR-000051 (PROPOSED): The system shall export approved time only when optional payroll integration is enabled, and attendance shall remain operable when that integration is absent.
- FR-000076 (PROPOSED): The system shall record overtime against attendance when the business policy requires overtime to be identified.

## User roles and actors

Attendance manager reviews time cards. Approver approves corrections and timesheets. Payroll consumer receives an export only when integration is enabled.

## Required master data

Time card, exception, correction request, timesheet, and overtime record.

## Preconditions and triggers

- Preconditions: Clock events or a missing-entry exception exist. The reviewer is authorized for the business.
- Trigger: Period review, missing entry, correction request, timesheet submission, or payroll export request.

## Inputs and outputs

- Inputs: Time card, correction reason, approval decision, and export request.
- Outputs: Reviewed time card, approved or rejected correction, approved timesheet, attendance report, optional payroll export.

## Processing rules

Identify late arrival, early departure, missing entries, and overtime. Allow a correction to be submitted. Approve or reject it. Generate the timesheet from accepted time. Export only when payroll integration is enabled.

## Statuses and transitions

Time card open, under review, or closed. Correction submitted, approved, or rejected. Timesheet draft, submitted, approved, or rejected.

## Validation requirements

A correction requires a reason. A rejected timesheet returns to the employee or manager. Payroll export is blocked when integration is absent, and attendance remains usable.

## Configuration requirements

Late and early thresholds, missing-entry rules, overtime identification, and whether payroll export is enabled.

## Permissions

Managers review their business. Approvers decide corrections and timesheets. Employees see their own time.

## Approval and rejection rules

Correction and timesheet approval record actor, time, and reason. Rejection requires a reason.

## Notifications

Notify the employee of correction and timesheet outcomes. Notify the approver when a timesheet is submitted.

## Business rules

FSEED-046 remains open for competitor evidence. Overtime identification is specified as stakeholder-requested and does not calculate pay.

- BR-00012 (VERIFIED): The system shall allow an authorized reviewer to review a time card for a permitted business.
- BR-00029 (VERIFIED): The system shall allow an authorized approver to approve or reject a timesheet.
- BR-00047 (PROPOSED): The system shall identify late arrival and early departure against the applicable attendance policy or shift.
- BR-00048 (PROPOSED): The system shall identify a missing attendance entry and place it in a reviewable exception state.
- BR-00049 (PROPOSED): The system shall allow an attendance correction to be submitted and then approved or rejected.
- BR-00050 (PROPOSED): The system shall produce attendance reports for the business context the requester is permitted to see.
- BR-00051 (PROPOSED): The system shall export approved time only when optional payroll integration is enabled, and attendance shall remain operable when that integration is absent.
- BR-00076 (PROPOSED): The system shall record overtime against attendance when the business policy requires overtime to be identified.

## Exceptions and error scenarios

Correction without reason, approval by an unauthorized user, and payroll export when integration is disabled.

## Audit requirements

Record review, correction, approval, rejection, timesheet state, and export.

## Reporting requirements

Attendance reports cover presence, exceptions, corrections, and approved time for the permitted business. Consolidated reports require a parent-level grant.

## Acceptance criteria

- AC-000012: An authorized actor can complete the behavior in FR-000012, and an unauthorized actor or wrong business context is refused. Given Review a time card is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000029: An authorized actor can complete the behavior in FR-000029, and an unauthorized actor or wrong business context is refused. Given Approve a timesheet is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000047: An authorized actor can complete the behavior in FR-000047, and an unauthorized actor or wrong business context is refused. Given Record late arrival and early departure is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000048: An authorized actor can complete the behavior in FR-000048, and an unauthorized actor or wrong business context is refused. Given Resolve missing attendance entries is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000049: An authorized actor can complete the behavior in FR-000049, and an unauthorized actor or wrong business context is refused. Given Correct attendance with approval is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000050: An authorized actor can complete the behavior in FR-000050, and an unauthorized actor or wrong business context is refused. Given Produce attendance reports is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000051: An authorized actor can complete the behavior in FR-000051, and an unauthorized actor or wrong business context is refused. Given Export approved time for optional payroll integration is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000076: An authorized actor can complete the behavior in FR-000076, and an unauthorized actor or wrong business context is refused. Given Record overtime against attendance is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
