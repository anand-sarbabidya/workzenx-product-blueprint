# Site, workforce, employee, and team actors

## Property / Site Manager

Scope SITE. Sidebar: site dashboard, workforce overview, attendance exceptions, task oversight, housekeeping readiness, facility SLA, meetings, approvals, reports. Dashboard: pending work, overdue exceptions, items requiring decision, completed today, team or site workload. The original guide does not give this actor a separate field table. The actor supervises the activities owned by HR, housekeeping, facility, meetings, and approvals, limited to assigned sites. Facility SLA and meetings remain original requirements even though their detailed procedures were incomplete or missing in later research.

## HR / Workforce Admin.1 Create or update employee

1. Actor: HR / Workforce Admin.
2. Workspace: workforce workspace for the assigned company or site.
3. Objective: create a workforce record that attendance and assignment can use.
4. Trigger: hire, transfer, or correction of employee details.
5. Preconditions: `workforce.employee.create` or `workforce.employee.update`; site and department in scope.
6. Module: MOD-029. Attendance depends on a minimum employee record, DEP-0005.
7. Permission: `workforce.employee.create/update`.
8. Screen: employee JSON form.
9. Fields: the PDF employee fields listed in the screen specification.
10. Types: text, email, phone, select, remote select, date, switch, workflow for status.
11. Required: employee number, first name, employment type, employment status.
12. Defaults: attendance required defaults to true.
13. Validation: unique employee number; name maximum 100; no manager cycle; termination not before hire; team belongs to department when configured.
14. Actions: save, and status action where status change requires it.
15. Transitions: PENDING, ACTIVE, ON_LEAVE, SUSPENDED, TERMINATED.
16. Rules: employee can exist before user invitation. WFM-DEC-002 does not remove the PDF fields.
17. Approval: not specified for ordinary save.
18. Exceptions: duplicate number, out-of-scope site, cyclic manager.
19. Recovery: correct fields. Do not create a second employee to fix a validation error.
20. Handoffs: optional shift or role assignment after save, as the PDF workflow states.
21. Success: employee is searchable in the authorized scope.
22. Audit: employment and organization changes.
23. Reporting: active headcount.
24. API: employee contract.
25. Acceptance: cross-site reference refused; duplicate number refused.
26. Traceability: PDF pages 10–11; MOD-029; SUB-0043.
27. Research: draft minimum record was narrower. Original fields restored.

## HR / Workforce Admin.2 Attendance correction review

1. Actor: HR / Workforce Admin, or Approver when configured.
2. Workspace: attendance corrections.
3. Objective: decide a correction without silently editing the clock event.
4. Trigger: employee or manager submits a missing or wrong time.
5. Preconditions: request pending; pay or approval period still open where that policy exists.
6. Module: MOD-031, SUB-0047.
7. Permission: `attendance.correction.approve`.
8. Screen: approval action.
9. Fields: correction, decision, comment, approved value.
10. Types: reference, segmented decision, textarea, datetime action.
11. Required: correction and decision. Comment required on rejection. Approved value conditional.
12. Defaults: none.
13. Validation: request in scope and still pending.
14. Actions: approve, reject.
15. Transitions: pending to approved or rejected, then recalculation on approval.
16. Rules: compare original and requested values. Payable time stays blocked until approval.
17. Approval: this activity is the approval.
18. Exceptions: already decided, incomplete attendance still open after rejection.
19. Recovery: employee may submit a new request if policy allows. The rejected request stays in history.
20. Handoffs: attendance record, and payroll readiness only if payroll is active.
21. Success: decision recorded and attendance recalculated or left unchanged.
22. Audit: before and after values.
23. Reporting: pending corrections.
24. API: correction contract.
25. Acceptance: rejection without comment refused; second decision returns conflict.
26. Traceability: PDF pages 12–13; WFM-SCN-004; FEAT-00105 is timesheet approval and is not this activity.
27. Research: controlled correction added. PDF fields and permission restored.

## Employee.1 Clock in or out

Scenario: Sohana arrives at the Gulshan property, opens My Day, and clocks in. The server checks her permission, the permitted site, and location policy. If the phone is offline, the supported action stays Pending Sync with the same idempotency key.

1. Actor: Employee.
2. Workspace: employee My Day.
3. Objective: record the attendance event that actually happened.
4. Trigger: start of work, break, or end of work.
5. Preconditions: active employee, attendance required, module active, `attendance.clock.execute`.
6. Module: MOD-031, SUB-0046.
7. Permission: `attendance.clock.execute`, scope OWN.
8. Screen: dedicated clock action, mobile and web.
9. Fields: event type, occurred at, source, site, latitude, longitude, device.
10. Types: enum, datetime, select, decimal, string.
11. Required: event type, occurred at, source. Location and device conditional.
12. Defaults: server time preferred.
13. Validation: sequence, drift, permitted site, coordinate ranges, device not sole identity.
14. Actions: clock in, clock out, break start, break end.
15. Transitions: only the next allowed attendance state.
16. Rules: employee records only own attendance.
17. Approval: none for a normal clock. Exceptions go to correction.
18. Exceptions: outside site, denied location, duplicate, offline delay.
19. Recovery: correction request. Do not overwrite the event.
20. Handoffs: My Day and attendance lists refresh.
21. Success: server status shown and dashboard updated.
22. Audit: accepted or rejected event.
23. Reporting: present, late, missing checkout.
24. API: clock contract.
25. Acceptance: another employee's clock is refused; repeated key does not create a second event.
26. Traceability: PDF pages 14–15; FEAT-00023; FEAT-00024.
27. Research: standalone attendance cycle. PDF source, break, device, and offline rules restored.

## Employee.2 Create or execute task

Scenario: a software-business employee starts an assigned task, completes required checklist items, attaches evidence, and submits. If verification is required, the task waits for the team leader.

1. Actor: Employee, and Team Leader for assignment and verification.
2. Workspace: My Tasks or Team Tasks.
3. Objective: complete assigned work with evidence.
4. Trigger: a task is created or assigned.
5. Preconditions: task module active; actor may create or execute; assignees are active and in scope.
6. Module: MOD-023, SUB-0032.
7. Permission: `tasks.task.create` / `tasks.task.execute`.
8. Screen: JSON form and dedicated execution.
9. Fields: title, description, site, department, priority, assignees, start, due, verification flag, checklist, attachments.
10. Types: text, textarea, remote select, multi-select, datetime, switch, dynamic checklist, upload.
11. Required: title and priority. Other fields conditional.
12. Defaults: priority MEDIUM. Verification false.
13. Validation: title maximum 220; due not before start; required checklist items pass before completion.
14. Actions: create, start, complete, verify.
15. Transitions: start, complete, verification if required, done.
16. Rules: workflow actions are not a status dropdown. Configurable workflow is optional. DEP-0009.
17. Approval: verification when the flag is set.
18. Exceptions: assignee out of scope, overdue, missing evidence.
19. Recovery: return to the task after conflict refresh. Do not create a duplicate on retry.
20. Handoffs: verification queue and notifications.
21. Success: task is done, or pending verification.
22. Audit: assignment, checklist, evidence, verification.
23. Reporting: open tasks, overdue, completed today.
24. API: task contract.
25. Acceptance: completion without required checklist items is refused; title over 220 is refused.
26. Traceability: PDF pages 15–17; MOD-023; FEAT-00156.
27. Research: task cycle retained. PDF field rules restored.

## Employee.3 Create service request

Scenario: an employee reports a leaking pipe in a hotel plant room. The request records category, site, location, optional asset, and requested priority. Triage may change priority.

1. Actor: Employee.
2. Workspace: My Requests.
3. Objective: report a facility issue for triage.
4. Trigger: quick action Report Issue, or a housekeeping issue handoff.
5. Preconditions: `facility.request.create`; site and location in scope.
6. Module: MOD-027. Hotel guest requests remain MOD-026 and are a different record.
7. Permission: `facility.request.create`.
8. Screen: JSON form, web and mobile.
9. Fields: category, title, description, site, location, asset, priority, attachments, preferred contact.
10. Types: remote select, text, textarea, tree select, upload.
11. Required: category, title, description, site, location, priority.
12. Defaults: requested priority. Triage may recalculate it.
13. Validation: title maximum 220; category active; location belongs to site; asset compatible with site or location.
14. Actions: submit.
15. Transitions: submitted, then triage.
16. Rules: contact text avoids unnecessary personal information.
17. Approval: supervisor triage is separate.
18. Exceptions: location outside site, inactive category.
19. Recovery: correct the form. Offline submit only if the action is supported.
20. Handoffs: triage queue, then linked work order.
21. Success: request is visible to the supervisor and the requester.
22. Audit: submission and later triage.
23. Reporting: new requests.
24. API: facility request contract.
25. Acceptance: location from another site is refused.
26. Traceability: PDF pages 17–18; FEAT-00019.
27. Research: maintenance request feature retained. PDF request fields restored.

## Team Leader / Department Manager

Scope TEAM/DEPARTMENT. Sidebar: team dashboard, team attendance, task assignment, task verification, approvals, meetings, workload, reports. The actor assigns in-scope work, verifies tasks that require verification, and approves only within configured approval scope. Meetings remain an original requirement for this actor.
