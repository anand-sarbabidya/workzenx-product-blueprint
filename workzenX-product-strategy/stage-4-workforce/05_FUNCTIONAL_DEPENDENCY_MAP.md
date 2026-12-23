# Functional dependency map

Date: 2026-12-23
Status: Provisional workforce dependency view. Existing DEP records are cited and not rewritten.

## Dependency types used here

- Required: the operation cannot finish without it.
- Optional handoff: the operation finishes, and the handoff runs only when both sides are active.
- Platform service: required for operation, and not a workforce module purchase.
- Blocked by open decision: the relationship cannot be approved yet.

## Map

| From | To | Type | Condition | Baseline | If the other side is absent |
| --- | --- | --- | --- | --- | --- |
| MOD-031 | MOD-048, MOD-049, MOD-050, MOD-057 | Platform service | Always | DEP-0001 to DEP-0004 | Block the operation. |
| MOD-031 | MOD-052, MOD-053, MOD-055, MOD-056 | Platform service | Always, with the fallbacks already recorded | DEP-0013 to DEP-0016 | Follow the existing fallback. Approval still requires audit. |
| MOD-031 | MOD-029 | Optional | Full HR active | DEP-0005 | Use the minimum local employee record. |
| MOD-031 | MOD-033 | Optional handoff | Scheduling active | Standalone analysis | Attendance can complete without a published schedule. |
| MOD-031 | MOD-032 | Optional | Leave active | Not a required attendance dependency | Attendance does not create leave. |
| MOD-032 | MOD-029 | Optional | Full HR active | DEP-0030 | Use the minimum employee record. |
| MOD-032 | MOD-034 | Optional | Payroll active | DEP-0031 | Leave operates without a payroll run. |
| MOD-032 | MOD-033 | Optional handoff | Both active | DEP-0032 | Approved leave is stored. No shift decision is required. |
| MOD-033 | MOD-032 | Optional handoff | Both active | DEP-0034 | Shifts publish without leave records. |
| MOD-033 | MOD-031 | Optional handoff | Attendance active | Stage 4 scenario | A published shift does not require a clock record to exist. |
| MOD-034 | MOD-031 | Optional | Attendance active | DEP-0037 | Payroll can run from imported time. |
| MOD-034 | MOD-032 | Optional | Leave active | DEP-0036 | Payroll can run from imported time. |
| MOD-034 | MOD-055 | Required for import path | Payroll active | DEP-0035 | Manual time entry remains available. |
| External payroll | MOD-031 or imported time | Optional integration | Customer uses external payroll | DEP-0037 principle, MOD-054, MOD-055 | Attendance remains usable. Handoff is simply not activated. |
| MOD-023 | MOD-031 or MOD-033 | Optional, deferred | Later task tranche | WFM-PRB-009 | Tasks continue without attendance. |
| MOD-025 | MOD-051 | Required only if MOD-025 is used | Configurable workflow activated | DEP-0010 | Default workforce approval paths remain available. |
| Any workforce module | MOD-059 | Optional | Mobile use | DEP-0017 for attendance | Web operation remains available. |
| Cross-business employee or replacement | MOD-050 and permissions | Blocked by open decision | More than one business | MBD-004, MBD-006 | Keep the operation inside one business context. |
| Module activation scope | Commercial and tenant rules | Blocked by open decision | Any packaging statement | MBD-009 | Record functional independence only. |

## Handoff release conditions

| Handoff | Releases the next step when | Stays blocked when |
| --- | --- | --- |
| Clock to timesheet approval | The time record is complete, or the exception has an approved correction | A blocking exception remains open |
| Timesheet approval to payroll handoff | Time is approved, not disputed, and pay identity matches | Unapproved time, dispute, or identity mismatch remains |
| Leave approval to schedule | Scheduling is inactive, or every overlapping shift has a recorded decision | An overlapping shift has no decision |
| Absence or opened shift to coverage complete | A replacement is confirmed | The shift is only offered, accepted without approval, or still assigned to the absent person |
| Location close to period ready | Every included location has no blocking item | One location remains unapproved |

## Diagram

```text
Minimum employee record
        |
        +--> MOD-031 Attendance ----+--> MOD-034 Payroll
        |         ^                 |         ^
        |         | optional        |         | or external payroll
        |         |                 |         |    via MOD-054 / MOD-055
        +--> MOD-033 Scheduling ----+         |
        |         ^                           |
        |         | optional leave handoff    |
        +--> MOD-032 Leave -------------------+
        
MOD-023 Tasks and MOD-025 workflows remain optional side connections.
MOD-029 full HR is optional. Shared services sit under every active module.
```

## What this map does not add

It does not create new DEP identifiers in the research baseline. It does not define APIs, data stores, or runtime services.
