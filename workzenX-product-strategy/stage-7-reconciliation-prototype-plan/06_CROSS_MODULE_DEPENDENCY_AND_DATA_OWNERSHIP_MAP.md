# Cross-module dependency and data ownership map

Date: 2026-12-23
Status: Functional map. Not a database design.
Canonical dependencies remain DEP-0001 through DEP-0095. Proposed relationships are not added to the historical register.

Duplicated or synchronized information is not independently authoritative. The owning module holds the operational state. A connected module receives an output and does not rewrite the owner’s record.

## Management system to module

| Management system | Modules | Coordinator |
| --- | --- | --- |
| Platform administration | MOD-048 to MOD-059 | Shared services. Not a business solution |
| Workforce | MOD-029, MOD-031, MOD-032, MOD-033, MOD-034 | No bundle module. Each module can stand alone |
| Hospitality | MOD-001, MOD-002, MOD-003, MOD-004, MOD-005, MOD-006, MOD-026 | MOD-001 coordinates activated lodging modules |
| Restaurant | MOD-017, MOD-018, MOD-019 | No bundle module while HRS-DEC-011 is open |
| Work management | MOD-023, MOD-024, MOD-025 | No bundle module |
| Enterprise operations | MOD-013, MOD-027, MOD-036, MOD-037, MOD-038, MOD-041, MOD-042 | Selected independently |

## Module to submodule, priority scope

| Module | Submodules |
| --- | --- |
| MOD-031 | SUB-0046 clock events. SUB-0047 time-card and timesheet approval |
| MOD-032 | SUB-0048 leave requests. SUB-0049 leave approval |
| MOD-033 | SUB-0050 shift planning and publication. SUB-0051 labor forecast, optional |
| MOD-023 | SUB-0032 work items. SUB-0033 templates and recurring work |
| MOD-024 | SUB-0034 projects. SUB-0035 dependencies and delivery |
| MOD-025 | SUB-0036 design and execution. SUB-0037 versioning and approvals |
| MOD-002 | SUB-0002, SUB-0003, SUB-0004 |
| MOD-003 | SUB-0005, SUB-0006, SUB-0007 |
| MOD-004 | SUB-0008, SUB-0009 |
| MOD-005 | SUB-0010, SUB-0011 |
| MOD-006 | SUB-0012, SUB-0013 |
| MOD-017 | SUB-0025, SUB-0086 |
| MOD-018 | SUB-0026 |
| MOD-041 | SUB-0062, SUB-0063 |
| MOD-042 | SUB-0064, SUB-0084 |
| MOD-027 | SUB-0040, SUB-0041 |

A submodule cannot be activated unless its parent module is activated.

## Required functional dependencies

| ID | From | To | If absent |
| --- | --- | --- | --- |
| DEP-0001 to DEP-0004 | MOD-031 | MOD-048, MOD-049, MOD-050, MOD-057 | Clocking is blocked |
| DEP-0005 | MOD-031 | MOD-029 | Minimum local employee record |
| DEP-0006 to DEP-0008 | MOD-023 | MOD-048, MOD-049, MOD-050 | Assignment is blocked |
| DEP-0009 | MOD-023 | MOD-025 | Basic tasks still run |
| DEP-0010 | MOD-025 | MOD-051 | Published execution is blocked |
| DEP-0032 | MOD-032 | MOD-033 | Approved leave remains stored |
| DEP-0034 | MOD-033 | MOD-032 | Shifts can be published |
| DEP-0045, DEP-0046 | MOD-004 | MOD-003, MOD-002 | Check-in is blocked |
| DEP-0047 | MOD-004 | MOD-005 | Checkout can proceed without folio |
| DEP-0052 | MOD-006 | MOD-002 | Minimum room list |
| DEP-0061 | MOD-041 | MOD-042 | Receipt without stock increase |
| DEP-0062 | MOD-042 | MOD-050 | Stock operations blocked |
| DEP-0083 | MOD-017 | MOD-018 | Kitchen ticket remains. Settlement stays pending |
| DEP-0084 | MOD-018 | MOD-039 | Local payment on the check |
| DEP-0095 | MOD-017 | MOD-050 | Restaurant service blocked |

## Optional integrations and cross-module events

| Event | Sending owner | Receiving module | Condition |
| --- | --- | --- | --- |
| Leave approved and schedule active | MOD-032 | MOD-033 | Shift decision required only if WFM-DEC-004 is later accepted |
| Shift opened | MOD-033 | Replacement assignee | Confirmation required before the shift is covered |
| Approved time ready | MOD-031 | MOD-034 or external payroll | Handoff blocked while WFM-DEC-005 disputes remain, if that rule is later accepted |
| Guest checked out | MOD-004 | MOD-006 | Cleaning need. Room is not released |
| Room reaches ready state | MOD-006 | MOD-002 availability | Ready-state rule. HRS-DEC-003 remains open |
| Item held or sent | MOD-018 | MOD-017 | Kitchen prepares only fired items |
| Check settled | MOD-018 | MOD-039 or local payment | Failed payment keeps the check open |
| Eligible room charge | MOD-018 | MOD-005 | In-house stay required. No Post blocks the charge. Separate businesses do not charge while HRS-DEC-008 is open |
| Purchase received | MOD-041 | MOD-042 | Confirmation alone does not change stock |
| Maintenance restored | MOD-027 | MOD-002 | Availability changes only after the restriction is cleared and other commitments are checked |
| External channel result | MOD-054 | MOD-007 | Local change stays pending until the result is recorded |
| Workflow published | MOD-025 | MOD-051 | Running instance keeps its started version |

## Data ownership

| Record | Owner | Scope | Receiver may | Receiver must not |
| --- | --- | --- | --- | --- |
| Customer entitlement | MOD-057 | Customer | Read whether selection is allowed | Change entitlement |
| Customer account status | MOD-050 | Customer | Block operation when disabled | Treat it as a user status |
| Tenant | MOD-050 | Customer isolation boundary | Hold memberships | Serve as the workspace |
| Company profile | MOD-050 | Customer | Display identity | Activate modules |
| Legal entity | MOD-050, pending MBD-002 | Legal | Supply legal identity to accounting | Be created by a template |
| Business unit | MOD-050 | Operating business | Own its workspace | Use another business’s records |
| Branch or location | MOD-050, pending MBD-003 | Parent business | Locate operations | Act as a legal entity |
| Workspace instance | The business workspace | Business | Hold activated modules and policies | Be rewritten by a later global template |
| User account | MOD-048 | Person | Authenticate | Own business records |
| Employee record | MOD-029 or minimum local record | Business, pending MBD-004 | Support attendance and assignment | Be created by module activation |
| Role assignment | MOD-049 | Tenant or business | Authorize an action | Grant an unentitled module |
| Module activation | MOD-057 on the workspace | Workspace. MBD-009 open | Show operational functions | Be implied by a role |
| Attendance record | MOD-031 | Business | Payroll reads approved time | Payroll rewrite the punch |
| Leave request | MOD-032 | Business | Scheduling reads approval | Scheduling change the leave decision |
| Shift | MOD-033 | Business | Attendance may compare later | Leave rewrite the shift silently |
| Task | MOD-023 | Business | Assignee completes it | Hotel request transfer ownership unless later decided |
| Project | MOD-024 | Business | Members read progress | Task completion alone close the project |
| Reservation | MOD-003 | Business | Front desk checks in | Housekeeping change reservation state |
| Room state | MOD-002 | Property | Front desk and housekeeping read it | Checkout treat the room as released |
| Stay | MOD-004 | Property | Folio and housekeeping read it | Restaurant settle the stay |
| Folio | MOD-005 | Stay | Payment reads the balance | POS post a room charge without an eligible stay |
| Housekeeping assignment | MOD-006 | Property | Front desk reads readiness | Cleaning completion skip the ready-state rule |
| Check | MOD-018 | Outlet | Kitchen and payment read it | Inventory own the sale |
| Kitchen ticket | MOD-017 | Outlet | Service reads completion | Kitchen settle the check |
| Stock balance | MOD-042 | Storeroom | Restaurant and maintenance read it | Purchase confirmation change the balance |
| Purchase order | MOD-041 | Business | Inventory reads receipt | Inventory treat confirmation as receipt |
| Waste entry | Recorded once. Owner pending HRS-DEC-007 | Business | The other module reads the entry | A second independent waste authority |
| Work order | MOD-027 | Business | Room or outlet reads restoration | Work-order close change sellability by itself |
| Payment record | MOD-039, or local check payment when MOD-039 is inactive | Business | Folio and accounting read it | MOD-058 own the payment |
| Workflow definition | MOD-025 | Business | MOD-051 runs a published version | A running instance adopt a later edit automatically |
| Running workflow | MOD-051 and the owning module | Started version | Assignee advances the instance | An unpublished edit change the instance |
| Audit record | MOD-053 | Tenant | Reviewers read it | The original actor rewrite it |

## Shared organizational records and business-specific records

Approved as shared only in the limited sense that every business in a tenant uses the same platform services. Which master data is tenant-shared and which is business-isolated remains MBD-005. Until that decision, an operation uses one business context. FEAT-00232 remains a stakeholder decision.

Business-specific records include workspace activation, roles on that business, attendance, leave, shifts, tasks, reservations, rooms, checks, stock locations, and work orders.

## Standalone operational cycles

| Cycle | Owning module | Required records | Completes without |
| --- | --- | --- | --- |
| Attendance | MOD-031 | Minimum employee, clock events | Hotel, restaurant, payroll, projects |
| Leave | MOD-032 | Employee, leave request | Payroll and scheduling |
| Scheduling | MOD-033 | Eligible person, shift | Attendance |
| Task | MOD-023 | Task, eligible member | Attendance and hotel |
| Restaurant check | MOD-018 | Outlet, item, check | Hotel |
| Reservation | MOD-003 | Guest, dates, availability basis | Channel |
| Inventory count | MOD-042 | Storeroom, stock record | Procurement |
| Maintenance | MOD-027 | Work order | Asset register and hotel |

## Proposed relationships, not canonical

| ID | Relationship |
| --- | --- |
| PX-DEP-001 | Workspace setup requires an Active tenant administrator |
| PX-DEP-002 | Module activation requires entitlement and dependency resolution |
| PX-DEP-003 | An operational action requires account activation, workspace membership, module activation, and role permission, after entitlement |
| PX-DEP-004 | An order-based receipt requires a confirmed purchase order |
| PX-DEP-005 | A new business workspace does not inherit another workspace’s modules |

MBD-005 and MBD-008 remain open. This map names owners. It does not approve consolidated reporting access.
