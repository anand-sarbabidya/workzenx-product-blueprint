# Provisional Hospitality Management hierarchy

Date: 2026-12-23
Status: Provisional research hierarchy. Canonical IDs are referenced, not changed.
No new canonical module or submodule is introduced.
MOD-001 remains an industry solution bundle. It is not a substitute for the lodging modules.

## Bundle and modules

| Layer | ID | Name | Role in this tranche | Standalone reading |
| --- | --- | --- | --- | --- |
| Solution bundle | MOD-001 | Hotel property management | Coordinates activated lodging modules for one property. DEP-0039 to DEP-0043. | A customer does not need every lodging module because the bundle exists. |
| Module | MOD-002 | Room management | Room inventory, condition context, allocation, availability, restrictions. | Required for check-in room context. DEP-0046. |
| Module | MOD-003 | Reservation management | Create, change, cancel, group and split stays. | Can use a local availability view if room management is absent. DEP-0044. |
| Module | MOD-004 | Front desk and night audit | Check-in, checkout, business-date close. | Check-in requires reservation and room context. DEP-0045, DEP-0046. Checkout can finish without folio. DEP-0047. |
| Module | MOD-005 | Guest folio and billing | Charges, adjustments, settlement, invoices. | Requires a stay. DEP-0048. Accounting, payment, and gateway are optional. DEP-0049 to DEP-0051. |
| Module | MOD-006 | Housekeeping management | Cleaning assignment, condition, inspection. | Can use a minimum room list. DEP-0052. Maintenance referral can stay local. DEP-0053. |
| Module | MOD-026 | Hotel service requests | Guest and internal requests, handover, lost items. | Can assign without a generic task. DEP-0054. |
| Optional extension | MOD-007 | Channel management | Publish availability, rates, and restrictions. | Not required for direct stay operation. |
| Optional extension | MOD-008 | Direct booking | Own-channel booking. | Can remain pending if reservations are absent. DEP-0074. |
| Optional extension | MOD-009 | Central reservations | Inventory above one property. | Not examined as a procedure in this pass. |
| Optional extension | MOD-010 | Revenue management | Selling prices. | Not required to complete a stay. |
| Optional extension | MOD-015 | Guest communication and concierge | Guest messaging. | Not the staff housekeeping schedule channel. |
| Shared or adjacent | MOD-027 | Maintenance management | Work orders that can restrict a room. | Optional to housekeeping and rooms. DEP-0057, DEP-0060. |
| Shared or adjacent | MOD-017, MOD-018 | Restaurant and POS | Hotel restaurant and room charge. | Not part of a hotel without a restaurant. |

## Submodules already in the baseline

| Submodule | Module | Use in the hierarchy |
| --- | --- | --- |
| SUB-0001 | MOD-001 | Property operating controls |
| SUB-0002 | MOD-002 | Room inventory and status |
| SUB-0003 | MOD-002 | Room allocation |
| SUB-0004 | MOD-002 | Room availability and restrictions |
| SUB-0005 | MOD-003 | Individual reservations |
| SUB-0006 | MOD-003 | Group and block reservations |
| SUB-0007 | MOD-003 | Rates and packages |
| SUB-0008 | MOD-004 | Check-in and check-out |
| SUB-0009 | MOD-004 | Night audit and cashier close |
| SUB-0010 | MOD-005 | Folio charges and adjustments |
| SUB-0011 | MOD-005 | Folio settlement and invoicing |
| SUB-0012 | MOD-006 | Cleaning assignment and status |
| SUB-0013 | MOD-006 | Housekeeping inspection and exceptions |
| SUB-0038 | MOD-026 | Guest and internal requests |
| SUB-0039 | MOD-026 | Shift handover and item tracking |
| SUB-0040 | MOD-027 | Work orders |

## Features that stay inside existing records

These are operating distinctions found in the research. They are not new modules.

- Clean, dirty, inspected, pickup, out of service, and out of order are room or housekeeping states, held by MOD-002 and MOD-006.
- Arrival queue is a front-desk state on MOD-004, used when the room is not ready.
- Split stay and in-house room move are reservation and allocation changes on MOD-003 and MOD-002.
- Channel closeout is distinct from a room restriction.
- Room charge is a folio tender that uses an in-house stay. It is not a new billing module.

## What this hierarchy does not decide

- Whether MOD-002 remains a separate module or is later folded into a stay bundle.
- Whether inspection is mandatory for every property.
- Whether Out of Service is sellable.
- Multi-property mastership, which remains partly MBD and partly unexamined Cloudbeds administration.
- Canonical reconciliation, which is not authorized in this tranche.
