# Refined end-to-end operational scenario catalog

Date: 2026-12-23
Status: Provisional functional journeys for review. Not approved workzenX behavior and not a prototype script.
Actors are roles. The stakeholder reference HTML was not used as a workflow source.

Only journeys that show a challenged problem or a standalone boundary are included. Stage 3 scenarios that are preconditions, rather than separate customer problems, are folded into these journeys.

## WFM-JRN-001 Attendance exception to approved time

| Field | Record |
| --- | --- |
| Starting system and module | MOD-031, SUB-0046, then SUB-0047 |
| Trigger | Clock-out is missing at shift end, or a no-show appears |
| Actors | Employee, approving manager |
| Preconditions | Employee record exists. Pay period is open. Scheduling is optional. |
| Steps | Exception opens. Employee or manager supplies the missing time and a reason. Manager accepts, edits, or records that the person did not work. Timesheet approval is attempted. |
| Decisions | Worked but forgot to clock; did not work; correction accepted or returned |
| Status transitions | In progress; needs review; correction submitted; approved; returned |
| Required information | Employee, date, missing event, proposed time, reason, approver |
| Cross-module handoffs | None required. Optional later handoff to payroll readiness. |
| Blocking conditions | Approval is refused while the blocking exception is unresolved. |
| Exception and recovery | Employee cannot submit; manager records the correction. Failed clock attempt enters the same exception path. |
| Successful end | Time is approved and auditable. |
| Alternative end | No-show is recorded, and no payable time is created. |
| Business outcome | The timesheet can be trusted for that shift. |
| Reporting and audit | Exception, correction, decision, actor, and time. WFM-VAL-001, WFM-VAL-002. |
| Trace | WFM-SCN-003, WFM-SCN-004, WFM-SOL-001, WFM-SRC-007, WFM-SRC-013, WFM-SRC-090 |

## WFM-JRN-002 Approved time to payroll handoff

| Field | Record |
| --- | --- |
| Starting system and module | MOD-031 SUB-0047. Receiving side is MOD-034, or external payroll through MOD-054 and MOD-055. |
| Trigger | Pay period is ready for handoff, or a dispute arrives after close |
| Actors | Approving manager, payroll operator, employee |
| Preconditions | Time records exist. Internal payroll or external payroll is connected. |
| Steps | Readiness shows approved time, blocked time, and identity mismatches. Operator resolves or excludes. Handoff is marked complete only when no blocking item remains. A later dispute returns the punch to unapproved. |
| Decisions | Re-approve, correct identity, or hold the handoff |
| Status transitions | Open; blocked; ready; handed off; reopened |
| Required information | Approved hours, dispute state, employee pay identity, destination |
| Cross-module handoffs | MOD-031 to MOD-034 or to external payroll. MOD-029 if full pay identity is held there. |
| Blocking conditions | Unapproved time, dispute, missing identity, mismatched identity |
| Exception and recovery | Correct and re-approve, then hand off again. |
| Successful end | Destination receives the approved set, and the handoff record lists what was sent. |
| Alternative end | Handoff stays blocked, with the reason visible. |
| Business outcome | Pay preparation uses only ready time. |
| Reporting and audit | Readiness snapshot, excluded items, handoff result. WFM-VAL-003, WFM-VAL-009. |
| Trace | WFM-SCN-008, WFM-SOL-002, WFM-SRC-014, WFM-SRC-043, WFM-SRC-044 |

## WFM-JRN-003 Leave approval and shift decision

| Field | Record |
| --- | --- |
| Starting system and module | MOD-032 SUB-0049. Receiving module MOD-033 SUB-0050 when scheduling is active. |
| Trigger | Employee requests leave that overlaps an assigned shift |
| Actors | Employee, leave approver, scheduling manager, replacement if the shift is opened |
| Preconditions | Leave is active. For the full handoff, scheduling is also active and the shift is published. |
| Steps | Request is submitted. Approver sees the overlap. Leave is approved or declined with a reason. If approved and scheduling is active, each overlapping shift is kept with an override reason, opened, or cancelled. Coverage starts if the shift is opened. |
| Decisions | Approve or decline. Keep, open, or cancel each overlap. |
| Status transitions | Pending; declined; approved and schedule unresolved; approved and schedule decided |
| Required information | Dates, overlap, current assignee, decision, reason |
| Cross-module handoffs | MOD-032 to MOD-033. If scheduling is inactive, the journey ends at approved leave. |
| Blocking conditions | Leave approval cannot be treated as schedule-complete while an overlap has no decision. |
| Exception and recovery | Decline returns the request. An opened shift moves to WFM-JRN-004. |
| Successful end | Leave is approved and the published plan no longer silently depends on the absent person. |
| Alternative end | Leave is declined, and the shift stays assigned. |
| Business outcome | Absence and schedule agree. |
| Reporting and audit | Leave decision and each shift decision. WFM-VAL-004. |
| Trace | WFM-SCN-005, WFM-SOL-003, WFM-SRC-012, WFM-SRC-042, WFM-SRC-091, WFM-SRC-092 |

## WFM-JRN-004 Uncovered shift to confirmed replacement

| Field | Record |
| --- | --- |
| Starting system and module | MOD-033 SUB-0050 |
| Trigger | Absence, drop, or a shift opened by WFM-JRN-003 |
| Actors | Scheduling manager, eligible replacement, original employee where a trade applies |
| Preconditions | Shift is published. Eligibility can be checked inside the same business. |
| Steps | Shift becomes uncovered. It is offered or reassigned. A replacement accepts. Manager confirms or rejects. |
| Decisions | Offer, reassign directly, confirm, or reject and keep looking |
| Status transitions | Assigned; uncovered; offered; accepted pending approval; confirmed |
| Required information | Shift, eligibility, pending request, manager decision |
| Cross-module handoffs | Optional later effect on MOD-031 when the replacement clocks in. |
| Blocking conditions | No acceptance; no manager confirmation; replacement ineligible |
| Exception and recovery | Decline returns the shift to uncovered. Manager reassigns. |
| Successful end | A confirmed assignee exists. |
| Alternative end | Shift remains visibly uncovered. |
| Business outcome | The operating plan names the person expected to work. |
| Reporting and audit | Coverage offers, decisions, and final assignee. WFM-VAL-005. |
| Trace | WFM-SCN-006, WFM-SOL-004, WFM-SRC-004, WFM-SRC-032, WFM-SRC-045 |

## WFM-JRN-005 Standalone attendance cycle

| Field | Record |
| --- | --- |
| Starting system and module | MOD-031 |
| Trigger | Attendance-only customer starts a pay period |
| Actors | Employee, manager |
| Preconditions | Minimum employee record. Scheduling, leave, and payroll are inactive. |
| Steps | Clock, correct any exception, approve the timesheet. Export only if the customer separately connects payroll. |
| Decisions | Approve or return the timesheet |
| Status transitions | In progress; open for approval; approved |
| Required information | Employee, clock events, exceptions |
| Cross-module handoffs | None |
| Blocking conditions | Unresolved blocking exception |
| Exception and recovery | WFM-JRN-001 |
| Successful end | Approved attendance exists without schedule publication. |
| Alternative end | Timesheet remains open. |
| Business outcome | The customer completes attendance without the rest of the workforce set. |
| Reporting and audit | Approved timesheet and exception history. WFM-VAL-008. |
| Trace | WFM-SCN-010, WFM-SRC-020, WFM-SRC-023, DEP-0005 |

## WFM-JRN-006 Multi-location period readiness

| Field | Record |
| --- | --- |
| Starting system and module | MOD-031, with MOD-034 or external payroll if handoff is active |
| Trigger | Intended close for a period that includes more than one location |
| Actors | Location manager, payroll operator |
| Preconditions | Locations exist. Cross-business rules are not assumed. |
| Steps | Each location shows ready or blocked. Period readiness stays blocked while any included location is blocked. |
| Decisions | Close the ready location’s time; hold the period handoff |
| Status transitions | Location ready; location blocked; period blocked; period ready |
| Required information | Location, approval state, blocking items |
| Cross-module handoffs | Optional payroll handoff after period ready |
| Blocking conditions | Any included location still has unapproved or disputed time |
| Exception and recovery | Finish the remaining location, then recheck readiness. |
| Successful end | Every included location is ready. |
| Alternative end | Period remains blocked, and the unfinished location is named. |
| Business outcome | A partial close is visible. |
| Reporting and audit | Location readiness and period readiness. WFM-VAL-006. |
| Trace | WFM-SCN-009, WFM-SOL-005, WFM-SRC-009, WFM-SRC-044 |

## Journeys not refined in this stage

- WFM-SCN-001 and WFM-SCN-002 remain setup preconditions.
- WFM-SCN-007 task completion stays deferred.
- Scheduling-only publication is covered as a precondition of WFM-JRN-004, not as a separate problem journey.
- Hospitality and restaurant operating journeys are not written.
