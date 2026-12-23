# Comparative operational workflow analysis

Date: 2026-12-23
Draft workzenX workflows referenced, not treated as approved implementation: WF-00033, XWF-0001, WF-00037, WF-00038.
Modules: MOD-029, MOD-031, MOD-032, MOD-033, MOD-034, and MOD-023 where task visibility depends on attendance.

## Common lifecycle

Across the products with procedure evidence, the operating cycle is:

1. Create a minimum employee record and assign location or role.
2. Build a schedule and publish it.
3. Employee clocks in, takes breaks, and clocks out.
4. Exceptions appear when the clock record does not match the shift or the required break.
5. A manager corrects or approves the time.
6. Leave, swaps, and absences change who is expected to work.
7. Approved time moves to payroll, either inside the same product or by export.

The business result is a staffed shift and a payable time record. The failure result is an uncovered shift, an unapproved punch, or a payroll handoff that cannot proceed.

## Comparison

| Workflow | Homebase | Deputy | Jibble | Unifocus | 7shifts | ADP | UKG |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Minimum employee record | First name can save the record. Invite is separate. WFM-SRC-002 | Name and main location required. WFM-SRC-011 | Name alone can support kiosk clock-in. WFM-SRC-021 | Not examined at procedure level | Name and email required. Location, department, and role control scheduling. WFM-SRC-041 | Employee data is described as flowing between HR, time, and payroll. WFM-SRC-050 | Single employee record described. WFM-SRC-060 |
| Publish schedule | Required before the team sees shifts. WFM-SRC-003 | Publish and notify described in manager guidance. Partially verified | Not evidenced | Unannounced shifts stay hidden until published. WFM-SRC-031 | Schedule publication is part of the manager sequence. Partially verified | Draft, then publish, where scheduling is included. WFM-SRC-051 | Scheduling described. Procedure not evidenced |
| Clock and breaks | Exceptions include missing clock-out and missed mandatory break. WFM-SRC-006 | Missing end time blocks simple approval. WFM-SRC-013 | Break and clock-out are explicit actions. WFM-SRC-022 | Late clock-in and late clock-out are manager alerts. WFM-SRC-031 | Punches must be approved. WFM-SRC-043 | Missed punches are exception alerts. WFM-SRC-050 | Missing-punch alerts described. WFM-SRC-060 |
| Correction and approval | Manager resolves needs-review cards before payroll. WFM-SRC-007 | Supervisor approves time. Missing end time requires edit. WFM-SRC-013 | Approver opens the period, then approves and locks. WFM-SRC-023 | Timecard approval can be enabled on mobile. Partially verified from mobile configuration search | Only approved punches enter labor reports. WFM-SRC-043 | Manager review and exception handling described. Procedure not evidenced | Approvals described. Procedure not evidenced |
| Leave and schedule | Approved or schedule-entered time off appears on the schedule. WFM-SRC-003, WFM-SRC-005 | Manager is warned of scheduled shifts and must open, empty, or leave a warning. WFM-SRC-012 | Pending leave can be requested. Effect on a shift schedule not evidenced. WFM-SRC-024 | Reviewer says time-off approval can conflict with schedule rules. WFM-SRC-085 | Approved time off can still be overridden by a scheduled shift. WFM-SRC-042 | Time-off entry described. Schedule effect not evidenced | Time-off requests described. Schedule effect not evidenced |
| Absence and replacement | Trade or cover needs teammate acceptance and manager approval. WFM-SRC-004 | Open shift can be claimed after leave approval. WFM-SRC-012 | Not evidenced | Drop, pickup, urgent pickup, swap, and reassign. WFM-SRC-032 | Shift pool approval, with conflict warnings. WFM-SRC-045 | Swap and coverage described for the scheduling product. WFM-SRC-050 | Open-shift filling described. WFM-SRC-061 |
| Payroll handoff | Reviewed hours flow into Homebase Payroll, with FEIN limits. WFM-SRC-009 | Approved time is exported, and mismatches block a clean export. WFM-SRC-014 | Export or integration claimed. Procedure not re-examined | Payroll partners named. Procedure not examined | Export follows closed timesheets. Disputed punches drop out until re-approved. WFM-SRC-044 | Time flows directly into ADP payroll. WFM-SRC-050 | Payroll calculation described on the Ready record. WFM-SRC-060 |
| Multi-location | Employee can be linked to several locations. Payroll across locations needs one FEIN. WFM-SRC-009 | Export can be limited to one location or all locations. WFM-SRC-014 | Not evidenced in this pass | Multi-property management claimed. Procedure not examined | Each location timesheet closes separately. WFM-SRC-044 | Multi-location tracking described. WFM-SRC-050 | Multi-location visibility described. WFM-SRC-061 |
| Standalone use | Free plan covers basic scheduling and time for one location. WFM-SRC-001 | Scheduling and time can be used with payroll export. WFM-SRC-014 | Positioned as time tracking without a full HR suite. WFM-SRC-020 | Can start with one module. WFM-SRC-030 | Free plan covers basic scheduling. WFM-SRC-040 | Timekeeping can be used without the fuller scheduling product. WFM-SRC-050 | Time and basic scheduling appear in Ready bundles. WFM-SRC-063 |

## What the comparison supports

Verified common pattern:

- A published schedule is the expected attendance plan.
- A missing clock-out or unapproved punch is a blocking exception before pay.
- Leave and shift changes are safe only when the schedule is explicitly updated.
- Payroll handoff depends on approval state and matching employee identity.

Verified differences:

- Homebase and ADP can keep time and payroll in one vendor path. Deputy and 7shifts document an export or integration handoff, and that handoff has matching rules.
- Jibble documents attendance and approval without establishing a full shift-swap lifecycle in this pass.
- Unifocus documents the richest shift-coverage actions among the examined help pages, including urgent pickup and violation display.
- 7shifts documents the clearest case where a later employee dispute reopens payroll readiness.

Not established:

- A common operational handover at clock-out.
- A common rule that task assignment checks live availability.
- Jurisdiction-specific overtime, break, or leave statutes.
- Current ADP or UKG screen procedures.
