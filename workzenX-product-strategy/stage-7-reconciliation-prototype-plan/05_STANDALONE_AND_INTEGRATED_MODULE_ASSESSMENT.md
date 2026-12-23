# Standalone and integrated module assessment

Date: 2026-12-23
Status: Functional assessment. Not commercial packaging and not pricing.
A customer must be able to finish a standalone cycle without activating an unrelated management system.
Shared services are platform capabilities. They are not a reason to require another business module.

Historical viability, verified from `modules.csv`: 24 viable standalone candidates, 18 candidates requiring additional evidence, 12 shared platform services, 4 dependent components, and 1 industry solution bundle.

## Independently selectable modules in the priority scope

Minimum employee record, pending WFM-DEC-002: employee identifier, display name, business membership, and active or inactive state.
Minimum assignee record, pending confirmation: person identifier, display name, business membership, and active state.

| Module | Minimum records | Required dependencies | Shared services | Optional connections | Operational boundary | Must stay inactive unless chosen |
| --- | --- | --- | --- | --- | --- | --- |
| MOD-031 Attendance | Minimum employee record. Business context. | DEP-0001 to DEP-0004. DEP-0013 to DEP-0016 as recorded fallbacks. | MOD-048, MOD-049, MOD-050, MOD-052, MOD-053, MOD-055, MOD-056, MOD-057 | MOD-029, MOD-032, MOD-033, MOD-034, MOD-023 | Clock, correct, and approve time | Hotel, restaurant, payroll, projects, full HR |
| MOD-032 Leave | Minimum employee record. Leave request. | Identity, roles, business context. DEP-0030 optional HR. | Same platform services | MOD-033, MOD-034 | Request and approve leave. Schedule handoff only if scheduling is active | Payroll |
| MOD-033 Scheduling | Eligible person. Shift. | DEP-0033. DEP-0034 allows publication without leave | Same platform services | MOD-032, MOD-031, SUB-0051 | Publish a shift and confirm coverage | Attendance and payroll |
| MOD-023 Tasks | Task. Active business member. | DEP-0006 to DEP-0008, DEP-0018 to DEP-0021. DEP-0009 optional workflow | Identity, roles, tenant, notifications, audit, configuration | MOD-024, MOD-025, MOD-026 | Create, assign, and complete work inside one business | Attendance, hotel, restaurant |
| MOD-024 Projects | Project. Project members. | Business context | Identity, roles, tenant | MOD-023, MOD-025 | Plan and close a project. Minimum work record if tasks are inactive | Hotel PMS |
| MOD-025 Configurable workflow | Published definition. | DEP-0010, DEP-0022 to DEP-0024 | MOD-051 and identity services | MOD-023 | Design and publish. Runtime executes | Required for basic tasks |
| MOD-018 Point of sale | Outlet. Menu item. Check. | Business context. DEP-0084 optional payment module | Identity, roles, tenant, configuration | MOD-017, MOD-039, MOD-042 | Open, hold or send if used, settle, void, refund | Hotel modules |
| MOD-017 Restaurant management | Outlet. Business context. | DEP-0095. DEP-0083 if POS absent | Same | MOD-018, MOD-019, MOD-042 | Kitchen ticket and restaurant exceptions | Hotel modules |
| MOD-019 Dining reservations | Outlet. Visit time. | Table optional. DEP-0085 | Same | MOD-017, MOD-018 | Book and seat | Hotel modules |
| MOD-003 Reservations | Guest. Stay dates. Availability basis. | DEP-0044 optional room management | Tenant and configuration | MOD-002, MOD-007 | Create a reservation | Channel and restaurant |
| MOD-006 Housekeeping | Room list. Cleaning assignment. | DEP-0052 optional room module | Tenant | MOD-002, MOD-027, MOD-023 | Clean and inspect. Release follows the ready-state rule | Front desk, if a minimum room list exists |
| MOD-042 Inventory | Storeroom or site. Stock record. | DEP-0062 | Tenant | MOD-041, MOD-018, MOD-027 | Count, move, receive, and record waste once | Procurement |
| MOD-041 Procurement | Supplier. Purchase order. | Business context. DEP-0061 optional inventory update | Tenant | MOD-042 | Confirm an order. Receipt is a later event | Inventory, unless stock must increase |
| MOD-027 Maintenance | Work-order title. | Business context. DEP-0058 optional asset | Tenant | MOD-002, MOD-006, MOD-028, MOD-042 | Open, complete, and verify restoration | Asset register and hotel modules |
| MOD-013 CRM | Customer name or email. | Business context | Tenant | Operational modules | Hold a customer profile | First attendance, stay, check, or task |
| MOD-029 HR | Employee record. | Business context | Identity and tenant | MOD-031 to MOD-034 | Maintain employee membership | Attendance, if the minimum local record is used |
| MOD-007 Channel | Property and publishable offer. | Hospitality context | Tenant and MOD-054 | MOD-003 | Publish and record the external result | Required for a local reservation |
| MOD-036 Accounting | Business accounting context. | Business context | Tenant | Folio, POS, payment, procurement | Record accounting documents | Operational modules. Detailed procedure is on the backlog |
| MOD-034 Payroll | Approved or imported time. Pay identity once known. | Time source. DEP-0035 import fallback. DEP-0038 jurisdiction remains unresolved | Tenant. MOD-054 and MOD-055 for external payroll | MOD-031, MOD-029 | Prepare pay from ready time | Attendance activation |
| MOD-037 Expenses | Claimant. Expense report. | Business context. DEP-0067 optional task | Tenant | MOD-023 | Submit and record an expense | Tasks and accounting |
| MOD-038 Budgeting | Budget record. | Business context. DEP-0068 optional accounting | Tenant | MOD-036 | Store a budget. Variance can remain unavailable | Accounting |

## Remaining historical standalone candidates

These modules are recorded in the baseline as viable standalone candidates. Focused research did not complete their operating cycles. They are retained. Their detailed minimum records are deferred. None of them is required for attendance-only operation.

| Module | Known boundary | Must not force |
| --- | --- | --- |
| MOD-008 Direct booking | SUB-0015. DEP-0074 keeps a booking request pending if reservations are absent | Channel or hotel bundle for an unrelated business |
| MOD-009 Central reservations | SUB-0016. DEP-0075 keeps the reservation at the central office if local reservations are absent | A single property’s other modules |
| MOD-010 Revenue management | SUB-0017. DEP-0076 stores released prices without channel publication | Channel management |
| MOD-022 Sales and events | SUB-0030 and SUB-0031. DEP-0088 stores the event contact on the event if CRM is absent | CRM or hotel modules |

Candidates requiring additional evidence, including MOD-002, MOD-011, MOD-012, MOD-014 through MOD-017, MOD-020, MOD-021, MOD-028, MOD-030, MOD-035, MOD-040, and MOD-043 through MOD-047, are not confirmed as independently selectable. They remain in the catalog. Incomplete evidence does not remove them.

## Dependent modules

| Module | Required business dependency | Effect if the dependency is absent |
| --- | --- | --- |
| MOD-004 Front desk | MOD-003 and MOD-002. DEP-0045, DEP-0046 | Check-in is blocked |
| MOD-005 Folio | In-house stay. DEP-0048 | Folio opening is blocked. Checkout can proceed without folio when DEP-0047 applies |
| MOD-026 Hotel service request | Property context | Request is blocked. MOD-023 may carry assignment only if HRS-DEC-010 later allows it |
| MOD-039 Payment management | Business payment context | Outlet may record payment locally. DEP-0084 |
| MOD-001 Hotel property management | The lodging modules that are activated | Coordinates only those modules. It is not a standalone replacement for them |

## Shared platform services

MOD-048 through MOD-059 are provisioned for an operating tenant. A business module does not replace them. MOD-051 is required only when published workflows run. MOD-054, MOD-055, MOD-056, MOD-058, and MOD-059 are used when the selected operation needs them.

## Integrated operation

Integration is optional. When both sides are active, the owning module completes the record and the receiving module reads the result.

| Handoff | Owner completes | Receiver reads | Block if receiver is inactive |
| --- | --- | --- | --- |
| Leave to schedule | MOD-032 leave decision | MOD-033 shift decision, only if scheduling is active and the later rule is accepted | Leave can finish alone |
| Checkout to cleaning | MOD-004 checkout | MOD-006 cleaning need | Room condition still needs an owner. Checkout is not room release |
| Restaurant hold or send | MOD-018 check | MOD-017 kitchen ticket | Settlement can remain pending if kitchen is inactive. DEP-0083 |
| Restaurant room charge | MOD-018 check | Hotel folio, only for an eligible in-house stay. No Post blocks it | Cross-business charge stays blocked while HRS-DEC-008 is open |
| Purchase receipt | MOD-041 receipt | MOD-042 stock | Receipt is recorded without increasing stock. DEP-0061 |
| Maintenance restoration | MOD-027 work order | MOD-002 room restriction | Work-order completion does not by itself release the room |
| Approved time to payroll | MOD-031 approved time | MOD-034 or external payroll | Attendance cycle can finish without payroll |

## Standalone usability test

- Attendance-only: an active employee clocks in and out, a correction is approved, and no hotel, restaurant, payroll, or project screen is required.
- Leave without scheduling: leave is approved and stored. No shift decision is required.
- Tasks without attendance: an eligible member completes an assigned task.
- Restaurant without hotel: a check is settled locally.
- Inventory without procurement: a count updates on-hand quantity.

## Configurations that must remain possible

1. Attendance-only workspace.
2. Standalone restaurant workspace.
3. Hotel workspace without restaurant modules.
4. Software-company workspace with tasks.
5. One tenant with separately configured businesses.
6. Existing customer adding a business or module without rewriting an active workspace.

MBD-009 and HRS-DEC-009 remain open. This assessment describes functional independence. It does not decide whether activation is commercialized per business, per tenant, or per package.
