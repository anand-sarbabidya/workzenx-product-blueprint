# Core operational scenario catalog

Date: 2026-12-23
Purpose: representative workforce scenarios that later prototype work could demonstrate, after separate approval.
These scenarios are research structures. They are not approved workzenX behavior.
Actors are roles, not named people.

## WFM-SCN-001 Employee record to first assigned shift

- Actors: manager, employee
- Trigger: a new employee must be scheduled
- Preconditions: the location exists; the manager can add people
- Steps: create the minimum employee record; assign location and role; invite the employee if self-service is required; add a shift; publish the schedule
- Decisions: invite now or later; which location and role apply
- Status changes: record created; invite pending or accepted; shift unpublished; shift published
- Blocking conditions: missing required identity fields, as documented by Deputy and 7shifts; 7shifts location and role assignment
- Recovery: resend an expired invite; correct location or role
- Handoffs: MOD-029 to MOD-033
- Outcome: the employee can see a published shift
- Evidence: WFM-SRC-002, WFM-SRC-011, WFM-SRC-021, WFM-SRC-041
- Refinement: Homebase can save a record with only a first name. Jibble can create a kiosk-only name. The minimum record is product-specific. workzenX should not copy one vendor minimum.

## WFM-SCN-002 Schedule creation to publication

- Actors: manager, employee
- Trigger: a planning period needs coverage
- Preconditions: employees have schedule eligibility
- Steps: add or copy shifts; review hours or warnings; publish; notify employees
- Decisions: publish all changes or a subset; whether a conflict is resolved before publish
- Status changes: draft or unpublished; published
- Blocking conditions: Homebase keeps publish available while unpublished changes remain. Unifocus hides unannounced shifts.
- Recovery: edit and republish
- Handoffs: MOD-033
- Outcome: employees can see the shifts they are expected to work
- Evidence: WFM-SRC-003, WFM-SRC-031, WFM-SRC-051
- Refinement: publication is the operational start, not the act of saving a draft.

## WFM-SCN-003 Clock-in to shift completion

- Actors: employee, manager
- Trigger: a published shift starts
- Preconditions: the employee can use an approved clocking channel
- Steps: clock in; take and end breaks; clock out; manager sees attendance
- Decisions: whether a late or unscheduled clock-in is accepted for review
- Status changes: not started; clocked in; on break; clocked out; needs review if incomplete
- Blocking conditions: missing clock-out; missed mandatory break; clocked in but not scheduled
- Recovery: correction and approval in WFM-SCN-004
- Handoffs: MOD-033 to MOD-031
- Outcome: a complete attendance record for the shift
- Evidence: WFM-SRC-006, WFM-SRC-022, WFM-SRC-031
- Refinement: breaks are part of the shift lifecycle, not a separate report.

## WFM-SCN-004 Missing attendance record to correction and approval

- Actors: employee, manager
- Trigger: no-show, missing clock-out, or unscheduled punch
- Preconditions: the pay period is still open
- Steps: exception appears; manager or employee supplies the missing time; manager reviews; time is approved
- Decisions: employee worked but forgot to clock; employee did not work; manager edits the record
- Status changes: needs review; corrected; approved
- Blocking conditions: Deputy cannot approve a timesheet with no end time. 7shifts excludes unapproved punches from labor reports.
- Recovery: add the missing time, or record a no-show reason
- Handoffs: MOD-031 to MOD-034
- Outcome: the time record is complete enough to approve
- Evidence: WFM-SRC-006, WFM-SRC-007, WFM-SRC-013, WFM-SRC-043, WFM-SRC-080
- Refinement: correction is a controlled state change, not an informal edit.

## WFM-SCN-005 Leave request to approval and schedule adjustment

- Actors: employee, supervisor or manager
- Trigger: employee requests time off
- Preconditions: the employee has a leave path
- Steps: submit request; manager reviews overlap with scheduled shifts; approve or decline; adjust the schedule; notify the employee
- Decisions: approve dates; choose leave type where the product separates that step; open, empty, or leave the overlapping shift
- Status changes: pending; approved or declined; shift open, empty, warned, or removed
- Blocking conditions: Deputy warns of overlapping shifts. 7shifts allows a later schedule override.
- Recovery: decline with a reason where the product requires one; reopen coverage if the shift is emptied
- Handoffs: MOD-032 to MOD-033
- Outcome: approved leave and a schedule that no longer silently depends on the absent employee
- Evidence: WFM-SRC-005, WFM-SRC-012, WFM-SRC-042
- Refinement: approval of leave and clearance of the shift are separate decisions.

## WFM-SCN-006 Absence to replacement assignment

- Actors: absent employee, replacement employee, manager
- Trigger: call-in absence, trade, cover, or drop
- Preconditions: the shift is published
- Steps: absence or drop is recorded; eligible employees are offered the shift; a replacement accepts; manager approves; schedule updates
- Decisions: approve the replacement; reject and keep looking; reassign directly
- Status changes: covered; pending coverage; uncovered
- Blocking conditions: teammate has not accepted; manager has not approved; replacement is ineligible or would create a conflict
- Recovery: offer the shift again; manager reassigns; Unifocus urgent pickup
- Handoffs: MOD-033, with attendance impact in MOD-031
- Outcome: the shift has a confirmed assignee, or remains visibly uncovered
- Evidence: WFM-SRC-004, WFM-SRC-031, WFM-SRC-032, WFM-SRC-045
- Refinement: an unanswered request does not complete the scenario.

## WFM-SCN-007 Task assignment to completion and supervisor verification

- Actors: supervisor, employee
- Trigger: shift work includes an assigned task
- Preconditions: the employee is scheduled or clocked in, in the Homebase rule examined
- Steps: create the task; assign it to a person, role, or team; employee completes it; supervisor sees completion
- Decisions: require photo proof; accept a late completion note
- Status changes: assigned; visible; completed; late
- Blocking conditions: employee is not scheduled or clocked in, so the task is not shown
- Recovery: reassign, or record why the task was not done
- Handoffs: MOD-031 and MOD-033 to MOD-023
- Outcome: the supervisor can see whether the task was completed
- Evidence: WFM-SRC-070
- Refinement: this scenario is supported by one product's official help. It needs further validation before it is treated as a cross-market requirement. Full task-management research remains a later tranche.

## WFM-SCN-008 Approved timesheet to payroll handoff

- Actors: manager, payroll operator
- Trigger: pay period ends
- Preconditions: punches or timesheets have been reviewed
- Steps: resolve exceptions; approve time; close or lock the period where the product requires it; send or export approved time to payroll; check identity matches
- Decisions: approve with warnings or only clean records; reopen a locked timesheet
- Status changes: pending; approved; locked or closed; exported or sent to payroll
- Blocking conditions: missing end time; unapproved punch; disputed punch; missing payroll details; mismatched payroll ID
- Recovery: correct and re-approve; fix identity; re-export
- Handoffs: MOD-031 to MOD-034, with MOD-029 identity
- Outcome: payroll receives the approved time, or the handoff remains blocked
- Evidence: WFM-SRC-009, WFM-SRC-013, WFM-SRC-014, WFM-SRC-023, WFM-SRC-044, WFM-SRC-050
- Refinement: handoff success depends on approval state and identity match, not only on the presence of a payroll button.

## WFM-SCN-009 Multi-location workforce operation

- Actors: location manager, employee who works at more than one location, payroll operator
- Trigger: one employer runs more than one location
- Preconditions: the employee is linked to the relevant locations
- Steps: schedule and clock at the correct location; approve each location's time; close each location or the whole period; run or export payroll
- Decisions: whether locations share one payroll identity; whether one manager can close every location
- Status changes: location ready; location not ready; period closed
- Blocking conditions: Homebase combined payroll requires one FEIN. 7shifts closes timesheets by location.
- Recovery: close the remaining location; use a separate payroll account where the product requires it
- Handoffs: MOD-029, MOD-031, MOD-034
- Outcome: every location's approved time is included, or the incomplete location remains visible
- Evidence: WFM-SRC-009, WFM-SRC-014, WFM-SRC-044
- Refinement: multi-location operation is evidenced. Multi-business hierarchy is not decided. MBD-002 and MBD-004 stay open.

## WFM-SCN-010 Standalone attendance operation

- Actors: employee, manager
- Trigger: a customer needs attendance without a full scheduling suite
- Preconditions: an employee record exists; a clocking channel exists
- Steps: add the employee; clock in and out; review and approve the pay-period timesheet; export or hand off hours if payroll is separate
- Decisions: approve or reopen the timesheet
- Status changes: in progress; open; approved; locked
- Blocking conditions: pay period still in progress; timesheet not approved
- Recovery: reopen and correct
- Handoffs: MOD-029 to MOD-031, and optionally MOD-034
- Outcome: approved attendance exists without requiring schedule publication
- Evidence: WFM-SRC-020, WFM-SRC-021, WFM-SRC-022, WFM-SRC-023, WFM-SRC-050
- Refinement: Jibble supports the attendance cycle. Scheduling was not established for Jibble in this pass. ADP Timekeeping is described as narrower than Timekeeping Plus Scheduling.

## Scenarios deferred

Operational handover at clock-out remains a hypothesis. It is not catalogued as a verified scenario.
Hospitality room workflows and restaurant service workflows remain later tranches.
