# Proposed interactive demonstration catalog

Date: 2026-12-23
Status: Provisional list for a future prototype. The HTML prototype is not built in this stage.
Reference use: [../reference-materials/OZ_Workforce_Integrated.html](../reference-materials/OZ_Workforce_Integrated.html) was used only for explanatory principles already recorded in Stage 1: a visible trigger, role perspective, state change, block, recovery, and a stated business outcome. No screen, label, or sample workflow is copied.

Each demonstration uses fictional data. Simulation limits must stay visible when a prototype is later authorized.

## WFM-DEM-001 Missed clock-out before approval

- Problem: WFM-PRB-001, shown as a required control rather than a unique feature.
- Configuration: attendance-only.
- Roles: employee, approving manager.
- Actions: employee submits the missed clock-out and a reason; manager accepts or edits; manager tries to approve the timesheet before the correction.
- Visible state: needs review; correction submitted; approved.
- Exception: approval is refused while the clock-out is still missing.
- Outcome: the timesheet becomes approvable only after the exception is decided. WFM-VAL-001.

## WFM-DEM-002 Leave approval with an overlapping shift

- Problem: WFM-PRB-003.
- Configuration: leave and scheduling active. A second run can show leave-and-attendance without scheduling, where no shift decision appears.
- Roles: employee, leave approver, scheduling manager.
- Actions: approve leave; choose open, cancel, or audited override for the overlapping shift; attempt to finish without a choice.
- Visible state: leave approved; schedule unresolved; schedule decided.
- Exception: the overlap remains unresolved if no shift decision is made. An override requires a reason.
- Outcome: the published plan no longer silently depends on the person on leave. WFM-VAL-004.

## WFM-DEM-003 Coverage that is not finished by a request

- Problem: WFM-PRB-004.
- Configuration: scheduling-only.
- Roles: scheduling manager, replacement employee.
- Actions: open the shift; offer it; leave the offer unanswered; accept; manager confirms or rejects.
- Visible state: uncovered; offered; accepted pending approval; confirmed.
- Exception: an unanswered offer does not mark the shift filled.
- Outcome: the manager can see a shift that will start uncovered. WFM-VAL-005.

## WFM-DEM-004 Payroll handoff blocked, then reopened by a dispute

- Problem: WFM-PRB-002.
- Configuration: attendance connected to external payroll. A second run can use internal payroll if that module is shown as active.
- Roles: manager, payroll operator, employee.
- Actions: attempt handoff with one disputed punch and one missing pay identity; resolve both; complete handoff; employee disputes a punch after close.
- Visible state: blocked; ready; handed off; reopened.
- Exception: handoff cannot be marked complete while a blocking item remains. The later dispute returns readiness to blocked.
- Outcome: excluded time stays visible. WFM-VAL-003 and WFM-VAL-009.

## WFM-DEM-005 Standalone attendance without the rest of the set

- Problem: forced-suite risk. WFM-HYP-006.
- Configuration: attendance-only. Scheduling, leave, and payroll inactive.
- Roles: employee, manager.
- Actions: clock in and out; approve the period; open the inactive modules and see that they are not required.
- Visible state: period in progress; approved.
- Exception: an unresolved clock exception still blocks approval.
- Outcome: the attendance cycle finishes alone. WFM-VAL-008.

## WFM-DEM-006 Multi-location close with one location unfinished

- Problem: WFM-PRB-005.
- Configuration: integrated attendance across two locations in one business context. Tenant hierarchy is not simulated as decided.
- Roles: location manager, payroll operator.
- Actions: finish location A; leave location B unapproved; attempt period handoff.
- Visible state: location ready; location blocked; period blocked.
- Exception: the period cannot be shown as ready.
- Outcome: the unfinished location stays named. WFM-VAL-006.

## Demonstrations not proposed now

- Task visibility, auto-scheduling, shift handover, and jurisdiction rules.
- Hotel room or restaurant service demonstrations.
- A connector marketplace or live payroll integration.
- Pricing or package selection.

Six demonstrations are enough to review the proposed workforce response. More screens would not add a separate decision.
