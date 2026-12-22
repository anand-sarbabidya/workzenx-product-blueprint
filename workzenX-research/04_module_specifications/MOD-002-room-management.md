# MOD-002 Room management

Status: Tranche 3 draft. Not stakeholder-approved and not implementation-ready.
Standalone assessment preserved: candidate requiring additional evidence. This assessment is not commercial packaging approval.

## Module overview

- Business purpose: Control physical room inventory, sellable availability, assignment, and room conditions.
- Functional ownership stays with this module. Related lodging modules are coordinated, not absorbed.
- Hotel operation is property-scoped. A tenant may also operate a non-hospitality business.
- Out of scope: database design, technical stack, pricing, and invented jurisdiction rules.

## Submodule inventory

- [SUB-0002 Room inventory and status](submodules/SUB-0002-room-inventory-and-status.md)
- [SUB-0003 Room allocation](submodules/SUB-0003-room-allocation.md)
- [SUB-0004 Room availability and restrictions](submodules/SUB-0004-room-availability-and-restrictions.md)

Draft workflow: WF-00050.

## Dependencies and standalone operation

Room Management may operate with minimum property and room master data. Reservation, housekeeping, and maintenance integrations are optional. Commercial standalone viability still requires additional evidence. Room release after housekeeping still depends on inspection and any active maintenance restriction when those modules are used. Shared identity, roles, business context, audit, and reporting remain necessary platform services.

Minimum shared services: identity, roles, tenant and business context, notifications, audit, and reporting. Import and export are used where records must be loaded or returned.

## Unresolved decisions

MBD decisions, research gaps, and mandate seeds remain open. This draft is not approved for implementation.
