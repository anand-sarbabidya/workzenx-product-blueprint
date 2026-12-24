# Workforce and attendance contracts

Date: 2026-12-24
Status: Developer-level specification for review. Not implementation.
Shared rules: `00_SHARED_RULES.md`.
Employee master contracts: `01_SHARED_FOUNDATION.md`, FEAT-00224, FEAT-00225, FEAT-00226, FEAT-00148.

Attendance can operate without payroll, hotel modules, tasks, or full HRM. Jurisdiction break, overtime, and leave accrual rules are not invented. WFM-DEC-008.

## FEAT-00196 Register or import the minimum employee data required for attendance

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-031

1. Business objective: Provide the minimum person record attendance needs when HRM is absent, and import that record without creating a login.
2. Actor: Attendance administrator.
3. Permission and scope: Controlled recommendation `attendance.employee.manage`. Original employee codes apply when MOD-029 is active.
4. Entry point: Attendance employee setup. Proposed operation `POST /attendance/employees` and `POST /attendance/employees/import`.
5. Inputs: employee identifier, display name, business membership, active state.
6. Preconditions: MOD-031 active. If MOD-029 is active, attendance uses the HR employee record and this fallback create is refused.
7. Business rules: Minimum fields remain provisional. WFM-DEC-002. Import rejects a row with a missing identifier and does not create a partial employee. Import does not invite the user.
8. Validation: Identifier unique in the business. Inactive employee cannot clock.
9. Success: Minimum employee record stored.
10. State change: Employee attendance eligibility active or inactive.
11. Records: Minimum employee record owned by MOD-031 when MOD-029 is inactive.
12. Cross-module effects: Clock commands can resolve the employee.
13. Notification and audit: Import result audited, including rejected row count.
14. API: `POST /attendance/employees/import`.
15. Failure: Duplicate identifier 409. HRM active 409 for fallback create.
16. Recovery: Correct rejected rows and import again. Accepted rows are not duplicated when the same identifier is retried.
17. Acceptance: Attendance clocks with the minimum record while HRM is inactive. Import does not create a user account.
18. Sources: DEP-0005; MOD-031 draft; WFM-DEC-002.
19. Unresolved: WFM-DEC-002.
20. Dependencies: FEAT-00220 for MOD-031, FEAT-00217.

## FEAT-00197 Configure attendance policies

- Classification: Specified with open limitation
- Operation class: Configuration change
- Module: MOD-031

1. Business objective: Store the attendance policy a business uses for clock sequence, location requirement, and correction approval.
2. Actor: Attendance administrator.
3. Permission and scope: Controlled recommendation `attendance.policy.manage`.
4. Entry point: Attendance policies. Proposed operation `PUT /businesses/{id}/attendance-policy`.
5. Inputs: require location, allow correction, expected sequence rules, timezone of the site.
6. Preconditions: MOD-031 active.
7. Business rules: Policy does not invent statutory break or overtime law. A policy change applies to later clock events. It does not rewrite accepted clock events.
8. Validation: Unknown policy key 422.
9. Success: Policy stored.
10. State change: Configuration only.
11. Records: Attendance policy owned by MOD-031.
12. Cross-module effects: Clock validation reads the current policy.
13. Notification and audit: Policy change audited.
14. API: `PUT /businesses/{id}/attendance-policy`.
15. Failure: Prior policy remains.
16. Recovery: Resubmit the policy.
17. Acceptance: Turning location requirement on does not alter yesterday's accepted clock event.
18. Sources: MOD-031 draft; WFM-DEC-008.
19. Unresolved: WFM-DEC-008.
20. Dependencies: FEAT-00196 or HR employee records.

## FEAT-00023 Clock in and clock out

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-031

1. Business objective: Record the employee's next attendance event in server-controlled sequence.
2. Actor: Employee.
3. Permission and scope: `attendance.clock.execute`, OWN.
4. Entry point: Clock in or out. Proposed operation `POST /attendance/clock-events`.
5. Inputs: event intent clock-in or clock-out, idempotency key, location fields only when policy requires them.
6. Preconditions: Account Active. Employee active. MOD-031 active. `attendance.clock.execute`. Current sequence allows the event.
7. Business rules: The server decides the next allowed event. Clock-out without an open clock-in is refused. The employee cannot clock for another employee. Scheduling is not required. DEP-0005 path remains valid.
8. Validation: Sequence violation 409. Missing required location 422.
9. Success: Clock event stored. Attendance state becomes clocked in or clocked out.
10. State change: Clocked out to clocked in, or clocked in to clocked out. Break states apply only when break recording is enabled by policy; statutory break rules are not invented.
11. Records: Clock event and attendance record owned by MOD-031.
12. Cross-module effects: None required. Payroll is not updated.
13. Notification and audit: Clock event audited.
14. API: `POST /attendance/clock-events`. Repeated key creates one event.
15. Failure: 403, 422, or 409. Prior attendance state remains.
16. Recovery: Retry with the same key. Offline queue uses the same key when connectivity returns.
17. Acceptance: A duplicate retry creates one event. An invited user cannot clock.
18. Sources: Priority journey attendance; original clock permission; MOD-031 draft.
19. Unresolved: Offline storage design is architecture. Jurisdiction sequence rules are not invented.
20. Dependencies: FEAT-00196 or FEAT-00224, FEAT-00197.

## FEAT-00236 Record web attendance

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-031

1. Business objective: Accept a clock event from the web client under the same server rules as any other clock source.
2. Actor: Employee.
3. Permission and scope: `attendance.clock.execute`, OWN.
4. Entry point: Web clock screen.
5. Inputs: Same as FEAT-00023, plus source WEB.
6. Preconditions: Same as FEAT-00023.
7. Business rules: Web source does not bypass sequence, permission, or location policy. The client time is not authoritative. The server stores server time and the source.
8. Validation: Source must be WEB for this feature.
9. Success: Clock event stored with source WEB.
10. State change: Same as FEAT-00023.
11. Records: Clock event owned by MOD-031.
12. Cross-module effects: None.
13. Notification and audit: Event audited with source.
14. API: `POST /attendance/clock-events`.
15. Failure: Same as FEAT-00023.
16. Recovery: Same idempotency rule.
17. Acceptance: A web clock-out with no open clock-in is refused.
18. Sources: MOD-031 feature inventory.
19. Unresolved: None beyond FEAT-00023.
20. Dependencies: FEAT-00023.

## FEAT-00198 Record mobile attendance

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-031

1. Business objective: Accept a clock event from a mobile client, including a queued offline event, under the same attendance rules.
2. Actor: Employee.
3. Permission and scope: `attendance.clock.execute`, OWN.
4. Entry point: Mobile clock. Same proposed clock operation.
5. Inputs: Clock fields, source MOBILE, idempotency key, device capture time as evidence only.
6. Preconditions: Same as FEAT-00023.
7. Business rules: Mobile does not create a separate attendance lifecycle. Offline events keep the original idempotency key. Server receipt time and captured time are both stored. Captured time does not override sequence validation. Flutter is not an approved client architecture. AR-DEC-004.
8. Validation: Same sequence and policy checks after reconnect.
9. Success: One clock event stored.
10. State change: Same as FEAT-00023.
11. Records: Clock event owned by MOD-031.
12. Cross-module effects: None.
13. Notification and audit: Event audited with source MOBILE.
14. API: `POST /attendance/clock-events`.
15. Failure: A queued event that fails validation is returned as failed and is not silently accepted.
16. Recovery: Employee or administrator resolves the failed queued event. Accepted events are not duplicated.
17. Acceptance: Replaying the queued key after reconnect creates one event.
18. Sources: Original offline requirement; mobile attendance feature.
19. Unresolved: AR-DEC-004. Offline conflict presentation is specified; storage mechanism is not.
20. Dependencies: FEAT-00023.

## FEAT-00024 Apply location controls to clock events

- Classification: Specified with open limitation
- Operation class: Validation on a state-changing command
- Module: MOD-031

1. Business objective: Refuse a clock event that fails the business location policy, and accept one that meets it.
2. Actor: Employee submitting the clock. Server applies the control.
3. Permission and scope: `attendance.clock.execute`, OWN.
4. Entry point: Clock command.
5. Inputs: latitude, longitude, or site evidence, only when policy requires location.
6. Preconditions: Attendance policy requires location. FEAT-00197.
7. Business rules: Location is not required when policy does not require it. A failed location check refuses the clock and does not store an accepted event. The permitted radius or site method is a business policy value. No statutory location rule is invented.
8. Validation: Missing location when required 422. Location outside the configured site rule 422.
9. Success: Clock event proceeds under FEAT-00023.
10. State change: None by itself. The clock command changes state only if this check passes.
11. Records: Location evidence stored on the clock event.
12. Cross-module effects: None.
13. Notification and audit: Refusal audited.
14. API: Part of `POST /attendance/clock-events`.
15. Failure: 422. Attendance state unchanged.
16. Recovery: Employee retries with acceptable location evidence.
17. Acceptance: With location required, a clock without location evidence is refused.
18. Sources: Original location clock requirement; attendance policy.
19. Unresolved: Exact geofence method is a business configuration, not a jurisdiction invention.
20. Dependencies: FEAT-00197, FEAT-00023.

## FEAT-00227 Apply shift rules to attendance without requiring workforce scheduling

- Classification: Developer contract for review
- Operation class: Validation and derived attendance result
- Module: MOD-031

1. Business objective: Compare attendance with a shift rule stored in attendance when workforce scheduling is inactive.
2. Actor: System after a clock event. Administrator configures the shift rule.
3. Permission and scope: Policy configuration uses attendance policy authority. Evaluation is system-owned.
4. Entry point: Attendance shift rule. Proposed operation `PUT /businesses/{id}/attendance-shift-rules`.
5. Inputs: shift start, shift end, site, applicable employee group.
6. Preconditions: MOD-031 active. MOD-033 may be inactive.
7. Business rules: Attendance remains operable without MOD-033. When MOD-033 is active and a published shift exists, attendance may read that shift instead of the local rule. The local rule does not create a schedule. Late result is recorded by FEAT-00199.
8. Validation: Shift end after shift start.
9. Success: Shift rule stored.
10. State change: Configuration. Clock events later reference the rule used.
11. Records: Attendance shift rule owned by MOD-031.
12. Cross-module effects: None required from MOD-033.
13. Notification and audit: Rule change audited.
14. API: `PUT /businesses/{id}/attendance-shift-rules`.
15. Failure: Prior rule remains.
16. Recovery: Resubmit the rule.
17. Acceptance: An employee can clock when scheduling is inactive and a local shift rule exists.
18. Sources: MOD-031 standalone rule; DEP related scheduling optional.
19. Unresolved: WFM-DEC-003 coverage ownership.
20. Dependencies: FEAT-00197.

## FEAT-00199 Record late arrival and early departure

- Classification: Developer contract for review
- Operation class: Derived result after a clock command. Not a separate user state change.
- Module: MOD-031

1. Business objective: Record late arrival or early departure when a clock event falls outside the applicable shift rule.
2. Actor: System.
3. Permission and scope: Derived from the accepted clock event.
4. Entry point: None. Evaluated after clock acceptance.
5. Inputs: accepted clock time, applicable shift start or end.
6. Preconditions: A shift rule or published shift applies.
7. Business rules: Late and early results do not reject the clock. They mark the attendance record. Grace minutes are a business policy value, not a statutory rule. If no shift applies, late and early are not calculated.
8. Validation: Not a user submission.
9. Success: Attendance record shows late or early when the rule says so.
10. State change: Attendance exception flags updated. Clock state remains the accepted clock state.
11. Records: Attendance exception owned by MOD-031.
12. Cross-module effects: Reports may count the exception.
13. Notification and audit: Exception recorded with the clock audit.
14. API: Visible on time-card read.
15. Failure: If evaluation fails, the clock event remains and the exception is marked unevaluated.
16. Recovery: Recalculate the exception. Do not delete the clock event.
17. Acceptance: A clock-in after shift start plus grace is accepted and marked late.
18. Sources: MOD-031 functional scope.
19. Unresolved: WFM-DEC-008. Grace is not a legal default.
20. Dependencies: FEAT-00023, FEAT-00227.

## FEAT-00056 Review a time card

- Classification: Developer contract for review
- Operation class: Read-only query
- Module: MOD-031

1. Business objective: Show an authorized reviewer the clock events, exceptions, and correction status for a time card.
2. Actor: Employee for own card. Attendance approver for cards in scope.
3. Permission and scope: Employee OWN. Approver uses attendance review scope. Original correction approval code applies when deciding, not when only reading.
4. Entry point: Time card. Proposed operation `GET /attendance/time-cards/{id}`.
5. Inputs: time card identifier, date range.
6. Preconditions: Caller authorized for the employee.
7. Business rules: The query does not change clock events. It shows original events and approved corrections separately.
8. Validation: Card outside scope 403.
9. Success: Time card returned.
10. State change: None.
11. Records: Read of MOD-031 records.
12. Cross-module effects: None.
13. Notification and audit: Denied read audited.
14. API: `GET /attendance/time-cards/{id}`.
15. Failure: 403.
16. Recovery: None required.
17. Acceptance: An employee cannot read another employee's time card.
18. Sources: MOD-031 submodule time-card review.
19. Unresolved: AR-DEC-003 where COMPANY scope is used.
20. Dependencies: FEAT-00023.

## FEAT-00201 Correct attendance with approval

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-031

1. Business objective: Let an employee request a correction and keep the original event unchanged until an authorized approver decides.
2. Actor: Employee requests. Approver decides.
3. Permission and scope: Request uses OWN. Decision uses `attendance.correction.approve`.
4. Entry point: Correction request and correction review. Proposed operations `POST /attendance/corrections` and `POST /attendance/corrections/{id}/decision`.
5. Inputs: correction identifier, original event, requested value, decision APPROVE or REJECT, comment required on rejection, approved value when policy permits.
6. Preconditions: Correction pending for a decision. Approver is not deciding outside scope.
7. Business rules: Original event remains. Approval writes the approved value and before-and-after audit. Rejection leaves the original event unchanged. A second decision returns 409. Payable time stays blocked until approval where payroll export is later used. WFM-DEC-005 remains open and this feature does not export payroll.
8. Validation: Rejection without comment 422. Requested value missing 422.
9. Success: Correction approved or rejected.
10. State change: Pending to approved, or pending to rejected.
11. Records: Correction request owned by MOD-031. Attendance record updated only on approval.
12. Cross-module effects: None required.
13. Notification and audit: Decision notice queued. Before-and-after audit on approval.
14. API: Decision endpoint above.
15. Failure: 422, 403, or 409.
16. Recovery: A failed decision leaves the correction pending.
17. Acceptance: A rejected correction leaves the original event unchanged. Rejection without a comment is refused.
18. Sources: Original correction fields ORG-0154 through ORG-0157; priority journey.
19. Unresolved: WFM-DEC-005.
20. Dependencies: FEAT-00023, FEAT-00056.

## FEAT-00200 Resolve missing attendance entries

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-031

1. Business objective: Identify a missing clock-out or missing clock-in and resolve it through the correction path.
2. Actor: Attendance approver, or employee request followed by approval.
3. Permission and scope: `attendance.correction.approve` for resolution.
4. Entry point: Missing attendance queue. Proposed operation `GET /attendance/missing` and correction decision.
5. Inputs: attendance record, missing event type, proposed value.
6. Preconditions: Expected end exists or policy marks the entry missing.
7. Business rules: A missing entry is not filled silently. Resolution uses the correction approval path. The original incomplete record remains visible in history.
8. Validation: Proposed value required. Resolver authorized.
9. Success: Missing entry resolved through an approved correction, or left open.
10. State change: Missing to resolved only after approval.
11. Records: Missing-entry marker and correction owned by MOD-031.
12. Cross-module effects: Time card shows the resolution.
13. Notification and audit: Resolution audited.
14. API: Query plus correction decision.
15. Failure: Unapproved resolution 403.
16. Recovery: Leave the entry missing and retry approval.
17. Acceptance: A missing clock-out is not closed by a report query.
18. Sources: MOD-031 missing entry scope; reporting missing checkout count.
19. Unresolved: Expected end when no shift exists remains a policy choice.
20. Dependencies: FEAT-00201, FEAT-00056.

## FEAT-00105 Approve a timesheet

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-031

1. Business objective: Approve a timesheet period after exceptions that require approval are resolved.
2. Actor: Attendance approver.
3. Permission and scope: Controlled recommendation `attendance.timesheet.approve`. Approval does not grant clock execution.
4. Entry point: Timesheet approval. Proposed operation `POST /attendance/timesheets/{id}/approve`.
5. Inputs: timesheet identifier, decision, comment on rejection.
6. Preconditions: Timesheet submitted. Pending corrections for that period are decided.
7. Business rules: Approval locks the timesheet against ordinary edits. A pending correction blocks approval. Approval does not calculate payroll. WFM-DEC-005.
8. Validation: Pending correction 409. Rejection without comment 422.
9. Success: Timesheet approved or rejected.
10. State change: Submitted to approved, or submitted to rejected.
11. Records: Timesheet owned by MOD-031.
12. Cross-module effects: Export may read an approved timesheet. FEAT-00203.
13. Notification and audit: Decision audited and notified.
14. API: `POST /attendance/timesheets/{id}/approve`.
15. Failure: 409 or 422. Timesheet remains submitted.
16. Recovery: Resolve the blocking correction and approve again.
17. Acceptance: Approving a timesheet with a pending correction is refused.
18. Sources: MOD-031 approval scope; WFM-DEC-005.
19. Unresolved: WFM-DEC-005.
20. Dependencies: FEAT-00201, FEAT-00056.

## FEAT-00228 Record overtime against attendance

- Classification: Jurisdiction-dependent
- Operation class: Derived or recorded attendance result
- Module: MOD-031

1. Business objective: Record overtime only when a business rule or jurisdiction rule defines it.
2. Actor: System or attendance administrator.
3. Permission and scope: Attendance review scope.
4. Entry point: Time card.
5. Inputs: attendance duration and the applicable overtime rule, when one exists.
6. Preconditions: Attendance record exists.
7. Business rules: Stage 14A does not invent a daily or weekly overtime threshold. If no approved rule exists, overtime is shown as unavailable. A business may record an overtime note only as an unapproved annotation, and that annotation is not a payable calculation.
8. Validation: A statutory overtime calculation request returns 409 naming WFM-DEC-008.
9. Success: No statutory overtime amount is produced.
10. State change: None.
11. Records: No overtime payable record is created.
12. Cross-module effects: Payroll does not receive an invented overtime amount.
13. Notification and audit: Refusal of statutory calculation audited when requested.
14. API: Time card read returns overtime unavailable.
15. Failure: 409 for invented calculation.
16. Recovery: None until a jurisdiction rule is approved.
17. Acceptance: The time card does not display a calculated overtime amount without an approved rule.
18. Sources: WFM-DEC-008; MOD-031 draft out of scope for payroll.
19. Unresolved: WFM-DEC-008.
20. Dependencies: Jurisdiction decision.

## FEAT-00202 Produce attendance reports

- Classification: Developer contract for review
- Operation class: Reporting operation
- Module: MOD-031

1. Business objective: Produce attendance counts and lists for the caller's scope.
2. Actor: Attendance administrator or employee for own records.
3. Permission and scope: Same scope as the attendance records being reported.
4. Entry point: Attendance reports. Proposed operation `GET /reports/attendance`.
5. Inputs: date range, site, employee filters inside scope.
6. Preconditions: Caller authorized.
7. Business rules: The report reads committed records and does not change them. Filters cannot widen scope. Missing checkout count uses records with clock-in and no clock-out after an expected end, when an expected end exists.
8. Validation: Range outside allowed maximum 422. Scope widening 403.
9. Success: Report returned.
10. State change: None.
11. Records: Read only.
12. Cross-module effects: None.
13. Notification and audit: Report access audited when the report contains other employees' records.
14. API: `GET /reports/attendance`.
15. Failure: 403.
16. Recovery: Narrow filters.
17. Acceptance: A site-scoped attendance report excludes other sites.
18. Sources: Reporting specification; MOD-031 reports.
19. Unresolved: MBD-008 consolidated reporting.
20. Dependencies: FEAT-00023.

## FEAT-00203 Export approved time for optional payroll integration

- Classification: Specified with open limitation
- Operation class: Reporting and export operation
- Module: MOD-031

1. Business objective: Export approved time for an optional payroll consumer without calculating pay.
2. Actor: Attendance administrator.
3. Permission and scope: Export authority. Audit export permission is a separate open decision and does not authorize this export by itself.
4. Entry point: Attendance export. Proposed operation `POST /attendance/exports`.
5. Inputs: approved timesheet period, business.
6. Preconditions: Timesheets approved. Payroll module is not required.
7. Business rules: Export includes approved time only. Pending corrections are excluded and listed. Export does not mark payroll paid. WFM-DEC-005 remains open, so export is a file or handoff of approved time, not a payroll posting.
8. Validation: Unapproved period 409.
9. Success: Export produced.
10. State change: Export requested to completed or failed. Attendance records unchanged.
11. Records: Export job owned by MOD-031 or reporting services. Time records unchanged.
12. Cross-module effects: MOD-034 may later consume the export if payroll is active. That consumption is not specified as a calculation here.
13. Notification and audit: Export audited.
14. API: `POST /attendance/exports`.
15. Failure: Failed export leaves attendance unchanged.
16. Recovery: Retry export.
17. Acceptance: Exporting time does not require payroll to be active and does not calculate tax.
18. Sources: MOD-031 optional payroll integration; WFM-DEC-005.
19. Unresolved: WFM-DEC-005, WFM-DEC-008.
20. Dependencies: FEAT-00105.

## FEAT-00053 Request time off

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-032

1. Business objective: Let an employee request leave for a date range.
2. Actor: Employee.
3. Permission and scope: Controlled recommendation `leave.request`, OWN.
4. Entry point: Leave request. Proposed operation `POST /leave/requests`.
5. Inputs: leave type, start, end, reason.
6. Preconditions: MOD-032 active. Employee active. End not before start.
7. Business rules: Request starts pending. Overlap with an existing approved leave is refused. Accrual amounts are not invented. WFM-DEC-008. Payroll is not required. FEAT-00246.
8. Validation: Missing dates 422. Overlap 409.
9. Success: Leave request pending.
10. State change: None to pending.
11. Records: Leave request owned by MOD-032.
12. Cross-module effects: Schedule display may show pending leave. FEAT-00026.
13. Notification and audit: Approver notified. Request audited.
14. API: `POST /leave/requests`. Same key returns the original request.
15. Failure: 422 or 409.
16. Recovery: Correct dates and submit a new request if the first was refused.
17. Acceptance: A leave request with end before start is refused.
18. Sources: Leave field contract; MOD-032 scope.
19. Unresolved: WFM-DEC-004, WFM-DEC-008.
20. Dependencies: FEAT-00220 for MOD-032, employee record.

## FEAT-00054 Approve or decline time off

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-032

1. Business objective: Approve or decline a pending leave request.
2. Actor: Leave approver.
3. Permission and scope: `*.approve` only where the original requirement uses that pattern. Leave decision remains separate from leave request. Controlled recommendation `leave.approve`.
4. Entry point: Leave decision. Proposed operation `POST /leave/requests/{id}/decision`.
5. Inputs: decision APPROVE or DECLINE, comment required on decline.
6. Preconditions: Request pending. Approver authorized. Approver is not the requester when self-approval is forbidden by policy.
7. Business rules: Approval records the leave. Decline requires a comment and leaves balances unchanged. A second decision returns 409. Whether leave approval changes a shift remains optional policy. WFM-DEC-004.
8. Validation: Decline without comment 422.
9. Success: Request approved or declined.
10. State change: Pending to approved, or pending to declined.
11. Records: Leave request owned by MOD-032.
12. Cross-module effects: Approved leave can appear on the schedule. It does not calculate payroll.
13. Notification and audit: Decision audited and notified.
14. API: `POST /leave/requests/{id}/decision`.
15. Failure: Prior pending state remains.
16. Recovery: Retry decision.
17. Acceptance: Declining without a comment is refused.
18. Sources: Leave journey; WFM-DEC-004.
19. Unresolved: WFM-DEC-004, WFM-DEC-008.
20. Dependencies: FEAT-00053.

## FEAT-00245 Cancel a leave request

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-032

1. Business objective: Cancel a leave request that has not started, under the business cancellation rule.
2. Actor: Employee for own pending or approved future leave. Approver when policy requires approver cancellation.
3. Permission and scope: OWN for the requester. Approver scope when cancelling another employee's leave.
4. Entry point: Leave request. Proposed operation `POST /leave/requests/{id}/cancel`.
5. Inputs: leave request, reason.
6. Preconditions: Leave is pending, or approved and not yet started.
7. Business rules: Cancellation of started leave is refused. Cancelled leave is not treated as approved absence. Balance restoration, if balances are maintained, restores only the amount this request held. Accrual law is not invented.
8. Validation: Reason required. Started leave 409.
9. Success: Request cancelled.
10. State change: Pending or approved to cancelled.
11. Records: Leave request owned by MOD-032.
12. Cross-module effects: Schedule no longer shows the cancelled leave as approved.
13. Notification and audit: Cancellation audited.
14. API: `POST /leave/requests/{id}/cancel`.
15. Failure: 409. Prior state remains.
16. Recovery: None that rewrites a started leave through this command.
17. Acceptance: Cancelling leave that already started is refused.
18. Sources: MOD-032 feature inventory.
19. Unresolved: WFM-DEC-008.
20. Dependencies: FEAT-00053.

## FEAT-00055 Maintain leave balances and policies

- Classification: Jurisdiction-dependent
- Operation class: Configuration change
- Module: MOD-032

1. Business objective: Store leave types and business policy values without inventing statutory accrual.
2. Actor: HR or leave administrator.
3. Permission and scope: Leave policy authority.
4. Entry point: Leave policies.
5. Inputs: leave type name, whether approval is required, whether a balance is tracked.
6. Preconditions: MOD-032 active.
7. Business rules: A business may define leave types. Statutory accrual rates, carry-over law, and paid-leave entitlements are not invented. If no balance rule is approved, balance is shown as unavailable and a request can still be submitted for approval.
8. Validation: Duplicate leave type 409.
9. Success: Leave type stored.
10. State change: Configuration.
11. Records: Leave policy owned by MOD-032.
12. Cross-module effects: Request validation reads the leave type.
13. Notification and audit: Policy change audited.
14. API: `PUT /leave/policies`.
15. Failure: Prior policy remains.
16. Recovery: Resubmit.
17. Acceptance: Saving a leave type does not create a statutory balance.
18. Sources: WFM-DEC-008; MOD-032 scope.
19. Unresolved: WFM-DEC-008.
20. Dependencies: FEAT-00220 for MOD-032.

## FEAT-00026 Record time off on the schedule

- Classification: Developer contract for review
- Operation class: Read model update after leave approval. The leave decision is the state change.
- Module: MOD-032

1. Business objective: Show approved leave on the schedule view used by workforce operations.
2. Actor: Scheduler or manager reading the schedule. System writes the display marker after approval.
3. Permission and scope: Schedule read scope.
4. Entry point: Schedule view.
5. Inputs: approved leave reference.
6. Preconditions: Leave approved. Scheduling or attendance schedule view available.
7. Business rules: Pending leave may be shown as pending and is not treated as approved absence. The schedule marker does not approve leave.
8. Validation: Marker cannot be created for declined leave.
9. Success: Approved leave visible on the schedule.
10. State change: None on the leave request. Display marker follows the leave state.
11. Records: Leave remains owned by MOD-032. Schedule display reads it.
12. Cross-module effects: MOD-033 reads approved leave when scheduling is active.
13. Notification and audit: None beyond the leave decision.
14. API: Schedule read includes leave markers.
15. Failure: If the marker update fails, leave approval remains and the marker is retried.
16. Recovery: Rebuild the schedule display from approved leave.
17. Acceptance: Declined leave does not appear as approved time off.
18. Sources: MOD-032 feature inventory.
19. Unresolved: WFM-DEC-004.
20. Dependencies: FEAT-00054.

## FEAT-00246 Operate leave without payroll

- Classification: Developer contract for review
- Operation class: Standalone operating rule
- Module: MOD-032

1. Business objective: Allow leave request, decision, and cancellation when payroll is inactive.
2. Actor: Employee and leave approver.
3. Permission and scope: Leave request and approval scope.
4. Entry point: Leave screens.
5. Inputs: Same as the leave commands.
6. Preconditions: MOD-032 active. MOD-034 may be inactive.
7. Business rules: Leave does not require payroll. Approval does not create a pay result.
8. Validation: Same as the leave commands.
9. Success: Leave lifecycle completes without payroll.
10. State change: As the leave commands.
11. Records: Leave records owned by MOD-032.
12. Cross-module effects: None required to MOD-034.
13. Notification and audit: As the leave commands.
14. API: Leave operations remain available when payroll is inactive.
15. Failure: Payroll inactivity is not a refusal reason.
16. Recovery: Same as the leave commands.
17. Acceptance: Approving leave succeeds while payroll is inactive.
18. Sources: MOD-032 feature inventory; standalone assessment.
19. Unresolved: WFM-DEC-005 if a later payroll handoff is requested.
20. Dependencies: FEAT-00053, FEAT-00054.

## FEAT-00247 Configure a business-specific shift policy

- Classification: Developer contract for review
- Operation class: Configuration change
- Module: MOD-033

1. Business objective: Store shift policy values for one business.
2. Actor: Workforce scheduler.
3. Permission and scope: Controlled recommendation `schedule.policy.manage`.
4. Entry point: Shift policy. Proposed operation `PUT /businesses/{id}/shift-policy`.
5. Inputs: shift templates, overlap rule, publish requirement.
6. Preconditions: MOD-033 active.
7. Business rules: Policy is business-specific. It does not invent statutory rest periods. WFM-DEC-008.
8. Validation: Overlap rule required.
9. Success: Policy stored.
10. State change: Configuration.
11. Records: Shift policy owned by MOD-033.
12. Cross-module effects: Attendance may read published shifts when both modules are active.
13. Notification and audit: Policy change audited.
14. API: `PUT /businesses/{id}/shift-policy`.
15. Failure: Prior policy remains.
16. Recovery: Resubmit.
17. Acceptance: A shift policy in one business does not apply to another business.
18. Sources: MOD-033 feature inventory.
19. Unresolved: WFM-DEC-008.
20. Dependencies: FEAT-00220 for MOD-033.

## FEAT-00025 Create and publish shifts

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-033

1. Business objective: Create draft shifts and publish them so employees can see the schedule.
2. Actor: Workforce scheduler.
3. Permission and scope: Controlled recommendation `schedule.publish`.
4. Entry point: Schedule. Proposed operation `POST /schedules/{id}/publish`.
5. Inputs: shift date, start, end, site, employee when assigned.
6. Preconditions: MOD-033 active. Shift end after start. Employee active when assigned.
7. Business rules: Draft shifts are not visible as the published schedule. Publication makes the schedule visible. Overlapping published shifts for the same employee are refused.
8. Validation: Overlap 409. End before start 422.
9. Success: Shifts published.
10. State change: Draft to published.
11. Records: Shift and schedule owned by MOD-033.
12. Cross-module effects: Attendance may compare clock events with the published shift.
13. Notification and audit: Publication audited. Assigned employees notified.
14. API: `POST /schedules/{id}/publish`.
15. Failure: Draft remains unpublished.
16. Recovery: Correct overlap and publish again.
17. Acceptance: An employee does not see a draft shift as the published assignment.
18. Sources: MOD-033 scope; API contract publish shifts.
19. Unresolved: WFM-DEC-003.
20. Dependencies: FEAT-00247, employee record.

## FEAT-00248 Assign an employee to a shift

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-033

1. Business objective: Assign an active employee to a shift in the same business.
2. Actor: Workforce scheduler.
3. Permission and scope: Schedule assignment authority, business scope.
4. Entry point: Schedule. Proposed operation `POST /shifts/{id}/assignment`.
5. Inputs: shift, employee.
6. Preconditions: Employee active and onboarded. Shift belongs to the business.
7. Business rules: Assignment across businesses is refused while MBD-004 is open. An offboarded employee cannot be assigned. Approved leave blocks assignment when the business policy says leave blocks the shift. WFM-DEC-004 remains optional policy and must be configured before it blocks.
8. Validation: Inactive employee 422. Overlap 409.
9. Success: Employee assigned.
10. State change: Shift unassigned to assigned.
11. Records: Shift assignment owned by MOD-033.
12. Cross-module effects: Employee schedule read shows the assignment after publication.
13. Notification and audit: Assignment audited and notified.
14. API: `POST /shifts/{id}/assignment`.
15. Failure: Prior assignment remains.
16. Recovery: Reassign through a new assignment command that records the previous employee.
17. Acceptance: Assigning an offboarded employee is refused.
18. Sources: MOD-033 feature inventory; FEAT-00226.
19. Unresolved: MBD-004, WFM-DEC-004.
20. Dependencies: FEAT-00025, FEAT-00224 or minimum employee record.
