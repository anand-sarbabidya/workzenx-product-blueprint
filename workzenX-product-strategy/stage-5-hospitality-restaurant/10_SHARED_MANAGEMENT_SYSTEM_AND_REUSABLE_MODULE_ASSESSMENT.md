# Shared management system and reusable module assessment

Date: 2026-12-23
Status: Provisional. No new canonical module is introduced.
A management solution bundle, an operational module, a submodule, a feature, and a shared platform service are different layers.

## Layer rule

| Layer | Meaning in this tranche | Example |
| --- | --- | --- |
| Management solution bundle | A coordinated industry set. Not a single operating record. | MOD-001 hotel property management |
| Operational module | Owns a business record and can often operate within its dependency rules. | MOD-018 point of sale, MOD-006 housekeeping |
| Submodule | A controlled part of one module. | SUB-0008 check-in and check-out |
| Feature | A state or action inside a submodule. | Hold, No Post, Inspected |
| Shared platform service | Required operating support. Not a business module purchase. | MOD-048 identity, MOD-052 notifications |

## Shared capability assessment

| Capability | Existing canonical ownership | Industry-specific extensions | Common reusable functions | Required dependencies | Optional dependencies | Standalone boundary | Cross-module handoffs | Configuration requirements |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Workforce Management | MOD-029 to MOD-034 | Hotel or restaurant shift demand; Square close can require clock-out | Employee context, attendance, leave, scheduling, payroll handoff | Platform identity, roles, organization, audit | Hotel or restaurant modules | Attendance can operate without hotel or restaurant modules. Stage 4. | Leave to schedule; time to payroll; close-of-day clock-out only if configured | Per-business shift and approval policy remains open under MBD decisions |
| Task Management | MOD-023 | Housekeeping assignment and hotel requests can create work | Assign, complete, and hand over work | Platform services | MOD-006, MOD-026, MOD-027 | Tasks can operate without hotel or restaurant modules | Checkout to cleaning task; request to assignee | Whether housekeeping uses MOD-023 or its own assignment |
| Configurable Workflow Management | MOD-025, runtime MOD-051 | Approval of waste, voids, or room release if later configured | Configurable approval path | MOD-051 | Any business module | Not required for the default operating path | Escalation only when activated | Approval research is not authorized in this tranche |
| Inventory Management | MOD-042; SUB-0064, SUB-0084 | Hotel minibar or restaurant ingredients; recipe link on SUB-0086 | Storeroom, count, movement, waste | Business context. DEP-0062. | MOD-018, MOD-017, MOD-041, MOD-027 | Inventory can operate without POS, with manual movements | Sale or hold to stock; waste to stock; receipt to stock | Consumption timing; waste ownership |
| Procurement | MOD-041; SUB-0062, SUB-0063 | Restaurant vendor items by location | Requisition, purchase order, approval | Business context | MOD-042 receipt. DEP-0061. | Purchase order can be recorded without increasing stock | Low stock to purchase order; receipt to inventory | Location, vendor, template requirement |
| Point of Sale | MOD-018; SUB-0026 | Table service, quick order, hotel room charge | Check, item, tender, void, refund | Business or outlet context | MOD-017, MOD-039, MOD-005, MOD-042 | POS can record payment on the check. DEP-0084. | Check to kitchen; check to folio; check to inventory | Operating mode; void permission; room-charge eligibility |
| Finance and Billing | MOD-005 for guest folio; MOD-036 for accounting | Hotel folio; restaurant check is not a folio | Charge, adjust, settle, invoice | Folio requires a stay. DEP-0048. Accounting needs business context. | MOD-039, MOD-036 | Checkout can finish without folio. DEP-0047. | Stay to folio; room charge to folio; folio to accounting | Which charges post automatically |
| Payment Management | MOD-039; gateway MOD-058 | Card capture timing differs by country on Toast | Capture, refund, pending state | Gateway requires a business payment. DEP-0070. | MOD-005, MOD-018 | Folio or POS can record tender without gateway execution. DEP-0050, DEP-0084. | Settlement to payment; refund after capture | Capture and refund window |
| Maintenance and Asset Management | MOD-027; MOD-028 | Room restriction and restoration | Work order, optional asset identity | Business context | MOD-002, MOD-006, MOD-042 | Maintenance can accept a direct request. DEP-0057. | Housekeeping finding to work order; work order to room restriction | Whether restriction removes sellable inventory |
| Customer Relationship Management | MOD-013 | Hotel guest profile; restaurant guest profile | Customer record | Business context. DEP-0079. | MOD-003, MOD-015, MOD-019 | Stay or reservation can store guest contact without full CRM | Repeat guest suggestion; dining guest history | Whether CRM is required for a first stay or visit |
| Reporting and Analytics | MOD-056; MOD-040 optional | Night audit, close of day, occupancy, sales, waste variance | Business-scoped reports | Reporting fallback if the service is unavailable | Industry modules | Each active module can keep its operating list | Close to report | Which reports a role may open |
| Notifications | MOD-052 | Arrival queue alert; kitchen or housekeeping notice | Deliver operational notices | Delivery failure does not reverse the business transaction | SMS or channel providers | Web operation remains available | Queue to housekeeping; ready room to guest, when configured | Which notices a business sends |
| Identity and Access Management | MOD-048, MOD-049, MOD-050 | Front desk, housekeeping, server, kitchen, manager roles | Sign-in, role, business context | Required for business actions | None of the industry modules | A housekeeper name is not system access | Every protected action | Role rights for inspection, void, override, and night audit |

## Reuse conclusion

The reusable systems are already in the canonical baseline. Hospitality and restaurant operations add industry records and handoffs. They do not justify a second inventory, payment, maintenance, or workforce system.

Hotel property management remains a bundle over lodging modules. Restaurant operations remain a set of existing modules. Shared services stay outside the commercial module count.

Workforce reuse follows Stage 4. This tranche does not move coverage out of MOD-033 or timesheets out of MOD-031.
