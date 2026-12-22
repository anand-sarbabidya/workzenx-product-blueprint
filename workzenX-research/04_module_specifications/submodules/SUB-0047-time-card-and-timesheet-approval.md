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

- BR-00012 (confirmed_constraint): A reviewer may open a time card only for a business included in that reviewer's permission scope.
- BR-00029 (confirmed_constraint): A timesheet rejection requires a reason and returns the timesheet to a correctable state. Approval records the approver and time.
- BR-00047 (configurable_policy): Late arrival and early departure are calculated against the applicable shift when a shift exists, otherwise against the business attendance policy.
- BR-00048 (configurable_policy): A missing attendance entry remains an open exception until it is corrected, excused by an authorized reviewer, or closed by the business review rule.
- BR-00049 (confirmed_constraint): An attendance correction changes accepted time only after approval. A rejection leaves the previous time card unchanged and records the reason.
- BR-00050 (confirmed_constraint): An attendance report includes only businesses the requester is permitted to see. Consolidated attendance reporting requires a parent-level grant.
- BR-00051 (confirmed_constraint): Payroll export is refused when payroll integration is disabled. Refusal of export does not block attendance review or timesheet approval.
- BR-00076 (configurable_policy): Overtime is identified only when the business policy requires it. Identification does not calculate pay. FSEED-046 remains open.

## Exceptions and error scenarios

Correction without reason, approval by an unauthorized user, and payroll export when integration is disabled.

## Audit requirements

Record review, correction, approval, rejection, timesheet state, and export.

## Reporting requirements

Attendance reports cover presence, exceptions, corrections, and approved time for the permitted business. Consolidated reports require a parent-level grant.

## Acceptance criteria

- AC-000012: FR-000012 / FEAT-00056: The time card and its exceptions are shown. This is a draft acceptance criterion, not an executed software test. Initial data and state: Time card TC-22 belongs to Hotel-A. Configuration: Attendance active. Actor and permission scope: Attendance manager of Hotel-A. Action or trigger: Open TC-22. Expected result: The time card and its exceptions are shown. Expected state transition or data change: No state change required for review. Alternative outcome: Reviewer leaves without changing the card. Failure and exception behavior: A Software-B manager cannot open TC-22. Example values are illustrative.
- AC-000029: FR-000029 / FEAT-00105: Rejection returns the timesheet. Later approval closes it. This is a draft acceptance criterion, not an executed software test. Initial data and state: Timesheet TS-9 is submitted for Hotel-A. Configuration: Attendance active. Actor and permission scope: Timesheet approver for Hotel-A. Action or trigger: Reject TS-9 with a reason, then approve a corrected resubmission. Expected result: Rejection returns the timesheet. Later approval closes it. Expected state transition or data change: Submitted to rejected to submitted to approved. Alternative outcome: Approver approves the first submission. Failure and exception behavior: Rejection without a reason is refused. Example values are illustrative.
- AC-000047: FR-000047 / FEAT-00199: The time card shows late arrival. This is a draft acceptance criterion, not an executed software test. Initial data and state: E-100 clocks in after the configured start. Illustrative late threshold only. Configuration: Shift or policy start time configured. Actor and permission scope: System evaluation after clock-in. Action or trigger: Clock-in time is compared with the applicable start. Expected result: The time card shows late arrival. Expected state transition or data change: Clock accepted with late exception. Alternative outcome: A clock within the configured grace is not late. Failure and exception behavior: No lateness is calculated when neither shift nor policy defines a start. Example values are illustrative.
- AC-000048: FR-000048 / FEAT-00200: An exception is opened for E-100. This is a draft acceptance criterion, not an executed software test. Initial data and state: E-100 was expected to clock in and has no clock event. Configuration: Missing-entry rule enabled. Actor and permission scope: Period review. Action or trigger: The review identifies the missing entry. Expected result: An exception is opened for E-100. Expected state transition or data change: Missing entry moves to open exception. Alternative outcome: Reviewer excuses the exception with a reason. Failure and exception behavior: The exception remains open until corrected, excused, or closed by the review rule. Example values are illustrative.
- AC-000049: FR-000049 / FEAT-00201: Accepted time changes only after approval. This is a draft acceptance criterion, not an executed software test. Initial data and state: Time card TC-22 has a missing clock-out. Configuration: Correction approval required. Actor and permission scope: Employee submits. Approver decides. Action or trigger: Submit a correction, then approve it. Expected result: Accepted time changes only after approval. Expected state transition or data change: Correction submitted to approved. Time card updated. Alternative outcome: Approver rejects with a reason and TC-22 stays unchanged. Failure and exception behavior: A correction without a reason is refused. Example values are illustrative.
- AC-000050: FR-000050 / FEAT-00202: Only Hotel-A rows are returned. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A and Software-B both have attendance records. Configuration: Requester is Hotel-A attendance manager without consolidated grant. Actor and permission scope: Hotel-A attendance manager. Action or trigger: Run the attendance report. Expected result: Only Hotel-A rows are returned. Expected state transition or data change: No data change. Alternative outcome: Parent-level manager with the grant runs a consolidated report. Failure and exception behavior: Hotel-A manager request for Software-B is refused. Example values are illustrative.
- AC-000051: FR-000051 / FEAT-00203: Export is refused. The approved timesheet remains available. This is a draft acceptance criterion, not an executed software test. Initial data and state: Timesheet TS-9 is approved. Payroll integration is disabled. Configuration: Attendance remains active. Actor and permission scope: Attendance manager. Action or trigger: Request payroll export, then open the approved timesheet. Expected result: Export is refused. The approved timesheet remains available. Expected state transition or data change: No export file created. Alternative outcome: Export succeeds only after integration is enabled. Failure and exception behavior: Export refusal does not reopen the timesheet. Example values are illustrative.
- AC-000076: FR-000076 / FEAT-00228: Overtime is identified on the time card. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A policy requires overtime identification. E-100 worked beyond the configured threshold. Illustrative threshold only. Configuration: Attendance active. Payroll not required. Actor and permission scope: Period review. Action or trigger: Review the time card. Expected result: Overtime is identified on the time card. Expected state transition or data change: Time card gains an overtime marker. Alternative outcome: Policy does not require overtime identification and no marker is added. Failure and exception behavior: Overtime identification does not calculate pay. Example values are illustrative.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
