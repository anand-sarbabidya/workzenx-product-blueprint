# Cross-industry workflow and dependency map

Date: 2026-12-24
Status: Representative journeys for technical review. Not mandatory customer sequences.
Canonical dependencies remain DEP-0001 through DEP-0095. This map does not change that register.

Each journey states the connected path and the standalone alternative when an optional module is inactive.

## Hospitality

Connected path: reservation, arrival, check-in, guest stay, checkout, housekeeping, inspection, room release.

| Step | Owner | Required if connected | If optional module is inactive |
| --- | --- | --- | --- |
| Reservation | MOD-003 | Availability basis | DEP-0044 uses a local availability view when room management is inactive |
| Check-in | MOD-004 | Reservation or walk-in context, and an assignable room | Check-in is blocked without those records |
| Stay and folio | MOD-005 | Stay context | Folio is not opened without a stay |
| Checkout | MOD-004 | Stay | DEP-0047 allows checkout without folio settlement when folio is inactive |
| Cleaning | MOD-006 | Room list | DEP-0052 uses a minimum room list when room management is inactive |
| Inspection | MOD-006 | Cleaning assignment | Inspection remains a housekeeping action |
| Room release | MOD-002 and MOD-006 | Ready-state rule | HRS-DEC-003 remains open. Inspection PASS does not silently release the room |

## Restaurant

Connected path requested for review: order creation, kitchen preparation, service, settlement, inventory adjustment, daily close.

The canonical restaurant workflow opens service, seats a table, sends a kitchen ticket, and marks the ticket prepared. Settlement belongs to point of sale. A restaurant daily-close workflow is not named in the canonical catalog and remains a technical gap.

| Step | Owner | If optional module is inactive |
| --- | --- | --- |
| Order and check | MOD-018 | Point of sale can operate without hotel modules |
| Kitchen ticket | MOD-017 | DEP-0083 keeps the ticket and leaves settlement pending when POS is inactive |
| Settlement | MOD-018 | DEP-0084 records local payment when payment management is inactive. A failed payment keeps the check open |
| Inventory adjustment | MOD-042 | Stock issue and count are inventory operations. POS settlement does not require inventory |
| Daily close | Not a named canonical restaurant workflow | Further technical investigation. Hotel business-date closing is a separate front-desk workflow |

## Project and task management

Connected path: project creation, task definition, assignment, execution, review, verification, completion.

| Step | Owner | If optional module is inactive |
| --- | --- | --- |
| Project | MOD-024 | Minimum work record when task management is inactive |
| Task | MOD-023 | Basic task path when configurable workflow is inactive |
| Assignment and execution | MOD-023 | Requires identity, role, and business context |
| Review and verification | MOD-023 and MOD-025 | Default task approval flag when configurable workflow is inactive |

## Workforce

Connected path: employee registration, schedule, attendance, exception correction, approval, payroll handoff.

| Step | Owner | If optional module is inactive |
| --- | --- | --- |
| Employee registration | MOD-029 | DEP-0005 uses a minimum local employee record. WFM-DEC-002 remains open |
| Schedule | MOD-033 | Attendance does not require scheduling |
| Attendance | MOD-031 | Clocks locally when a device integration is inactive |
| Correction and approval | MOD-031 | Original event stays unchanged if the correction is rejected |
| Payroll handoff | MOD-034 | DEP-0035 allows imported or manual time when attendance is inactive. DEP-0038 keeps jurisdiction unresolved. Statutory formulas are not invented |

## Inventory

Connected path: purchase request, purchase order, goods receipt, stock update, consumption, stock reconciliation.

| Step | Owner | If optional module is inactive |
| --- | --- | --- |
| Request and order | MOD-041 | Procurement can confirm an order without inventory |
| Goods receipt | MOD-041 | DEP-0061 records receipt without increasing stock when inventory is inactive |
| Stock update | MOD-042 | Confirmation alone does not change stock |
| Consumption and reconciliation | MOD-042 | Draft issue, transfer, count, and variance workflows exist. The deferred-functionality register still marks consumption and reconciliation as evidence-dependent. Developer contracts are not written |

## Maintenance

Connected path: service request, triage, work order, assignment, execution, verification, closure.

| Step | Owner | If optional module is inactive |
| --- | --- | --- |
| Request and triage | MOD-027 | Request can be entered directly when housekeeping or hotel requests are inactive |
| Work order and assignment | MOD-027 | DEP-0058 records asset identity on the work order when the asset register is inactive |
| Execution | MOD-027 | DEP-0059 records parts without reducing stock when inventory is inactive |
| Verification and closure | MOD-027 | Room availability changes only after any restriction is cleared and other commitments are checked |

## Configurable SaaS

Connected path: tenant provisioning, company setup, user activation, workspace configuration, module selection, employee permissions, operational readiness.

| Step | Owner | Rule |
| --- | --- | --- |
| Tenant and company | MOD-050 | Tenant, company, legal entity, business, site, and workspace stay distinct while MBD decisions are open |
| User activation | MOD-048 | An invited user cannot operate |
| Workspace and modules | MOD-057 | Entitlement and dependencies are checked before activation |
| Permissions | MOD-049 | Role permission does not repair a missing entitlement or inactive module |
| Readiness | Activated business module | The first operation uses only the selected modules and their minimum records |

A new business does not inherit another business's modules. Multi-business membership remains MBD-004.
