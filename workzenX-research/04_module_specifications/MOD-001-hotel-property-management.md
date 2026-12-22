# MOD-001 Hotel property management

Status: Tranche 3 draft. Not stakeholder-approved and not implementation-ready.
Standalone assessment preserved: industry solution bundle. This assessment is not commercial packaging approval.

## Module overview

- Business purpose: Coordinate a lodging stay without taking over the primary records of reservations, rooms, front desk, folios, or housekeeping.
- Functional ownership stays with this module. Related lodging modules are coordinated, not absorbed.
- Hotel operation is property-scoped. A tenant may also operate a non-hospitality business.
- Out of scope: database design, technical stack, pricing, and invented jurisdiction rules.

## Submodule inventory

- [SUB-0001 Property operating controls](submodules/SUB-0001-property-operating-controls.md)

Draft workflow: WF-00048.

## Dependencies and standalone operation

Hotel Property Management is an industry solution bundle. It coordinates activated lodging modules and does not replace their ownership.

Minimum shared services: identity, roles, tenant and business context, notifications, audit, and reporting. Import and export are used where records must be loaded or returned.

## Unresolved decisions

MBD decisions, research gaps, and mandate seeds remain open. This draft is not approved for implementation.
