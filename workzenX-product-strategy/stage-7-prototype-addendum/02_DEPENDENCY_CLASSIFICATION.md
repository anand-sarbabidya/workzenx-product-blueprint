# Dependency classification for the prototype

Date: 2026-12-23
Status: Controlled correction. The canonical register remains authoritative.
Source register: `workzenX-research/data/module_dependencies.csv`
Source map: Stage 7 cross-module dependency and data ownership map.
The Stage 7 table titled “Required functional dependencies” is not treated as a statement that every listed row is mandatory.

## Classification used by the builder

| Class | Meaning | Prototype treatment |
| --- | --- | --- |
| Mandatory shared platform service | Identity, authorization, tenant and business context, or entitlement and activation | Required before the owning operation. Absence blocks the operation and names the service |
| Required business module dependency | Canonical type `required`, and the standalone cycle cannot complete without it | Activation or the dependent action is blocked and the dependency is named |
| Optional business module | Canonical type `optional` | May be selected. Absence uses the recorded fallback |
| Conditional dependency | Needed only when a named condition is true | Enforced only in that condition. Otherwise the standalone path continues |
| Operation-specific supporting service | Needed for one operation, not for every cycle of the module | Checked at that operation |
| Available standalone fallback | Canonical fallback when the optional module is absent | The owning cycle completes with the fallback visible |

## Rows the Stage 7 required table listed with optional canonical type

| ID | Canonical type | required_for_standalone | Fallback if absent | Class used by the prototype |
| --- | --- | --- | --- | --- |
| DEP-0005 | optional | no | Use the minimum local employee record | Optional business module, with standalone fallback. MOD-029 is not required for attendance |
| DEP-0009 | optional | no | Use the default Task Management path | Optional business module. Basic tasks still run without MOD-025 |
| DEP-0032 | optional | no | Approved leave remains stored when scheduling is absent | Optional business module. Leave completes without MOD-033 |
| DEP-0034 | optional | no | Publish shifts without leave records | Optional business module. Scheduling does not require leave |
| DEP-0084 | optional | no | Record the outlet payment locally on the check | Optional business module. A standalone check does not require MOD-039 |

## Required rows that remain required

| ID | From | To | Class |
| --- | --- | --- | --- |
| DEP-0001 | MOD-031 | MOD-048 | Mandatory shared platform service. Authenticated identity |
| DEP-0002 | MOD-031 | MOD-049 | Mandatory shared platform service. Business role |
| DEP-0003 | MOD-031 | MOD-050 | Mandatory shared platform service. Business inside a tenant |
| DEP-0004 | MOD-031 | MOD-057 | Mandatory shared platform service. Entitlement and activation |
| DEP-0006 | MOD-023 | MOD-048 | Mandatory shared platform service |
| DEP-0007 | MOD-023 | MOD-049 | Mandatory shared platform service |
| DEP-0008 | MOD-023 | MOD-050 | Mandatory shared platform service |
| DEP-0010 | MOD-025 | MOD-051 | Required only when published workflow execution is selected. Operation-specific for MOD-025 |
| DEP-0045 | MOD-004 | MOD-003 | Required business module dependency for check-in |
| DEP-0046 | MOD-004 | MOD-002 | Required business module dependency for room assignment |
| DEP-0062 | MOD-042 | MOD-050 | Mandatory shared platform service. Stock belongs to a business |
| DEP-0095 | MOD-017 | MOD-050 | Mandatory shared platform service. Outlet belongs to a business |

## Other optional rows used by priority scenarios

| ID | Class | Fallback |
| --- | --- | --- |
| DEP-0047 | Optional. Folio settlement only when folio is active and policy requires it | Checkout can proceed without folio |
| DEP-0052 | Optional | Housekeeping may use a minimum room list |
| DEP-0061 | Optional | Receipt can be recorded without increasing stock |
| DEP-0083 | Conditional. Kitchen preparation applies when MOD-017 is active | Kitchen ticket remains and settlement stays pending if POS is absent. A restaurant demonstration that settles a check activates MOD-018 |

## Standalone cycles confirmed

| Cycle | Completes with | Must not force |
| --- | --- | --- |
| Attendance | MOD-031, shared services DEP-0001 to DEP-0004, and the minimum local employee record | MOD-029, hotel, restaurant, payroll, leave, scheduling, projects |
| Task | MOD-023 and shared services DEP-0006 to DEP-0008 | MOD-025, attendance, hotel |
| Leave | MOD-032 and an employee record | MOD-033, payroll |
| POS | MOD-018, outlet context, and local payment on the check | MOD-039, hotel, MOD-017 unless the demonstration also shows kitchen firing |

The builder refuses to treat DEP-0005, DEP-0009, DEP-0032, or DEP-0084 as mandatory activation blocks. Those identifiers remain visible as optional relationships and fallbacks.

## RX-SCN dependency citations

RX-SCN-006 cites DEP-0001 to DEP-0005. The prototype requires DEP-0001 to DEP-0004. DEP-0005 is satisfied by the minimum local employee record when MOD-029 is inactive.

RX-SCN-007 cites DEP-0032 and DEP-0034. Both remain optional. Leave finishes when scheduling is inactive. A shift decision appears only when scheduling is active, and the rule stays labeled under open WFM-DEC-004.

RX-SCN-008 cites DEP-0006 to DEP-0009. Tasks require the shared services. DEP-0009 does not block basic task completion.

RX-SCN-011 cites DEP-0083, DEP-0084, and DEP-0095. DEP-0095 remains required. DEP-0084 uses local payment when MOD-039 is inactive.
