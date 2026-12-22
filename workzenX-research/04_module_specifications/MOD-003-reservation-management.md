# MOD-003 Reservation management

Status: Tranche 3 draft. Not stakeholder-approved and not implementation-ready.
Standalone assessment preserved: viable standalone candidate. This assessment is not commercial packaging approval.

## Module overview

- Business purpose: Create, change, cancel, and report lodging reservations.
- Functional ownership stays with this module. Related lodging modules are coordinated, not absorbed.
- Hotel operation is property-scoped. A tenant may also operate a non-hospitality business.
- Out of scope: database design, technical stack, pricing, and invented jurisdiction rules.

## Submodule inventory

- [SUB-0005 Individual reservations](submodules/SUB-0005-individual-reservations.md)
- [SUB-0006 Group and block reservations](submodules/SUB-0006-group-and-block-reservations.md)
- [SUB-0007 Rates and packages](submodules/SUB-0007-rates-and-packages.md)

Draft workflow: WF-00054.

## Dependencies and standalone operation

Reservation Management is a viable standalone candidate when it holds its own availability view or receives availability from Room Management.

Minimum shared services: identity, roles, tenant and business context, notifications, audit, and reporting. Import and export are used where records must be loaded or returned.

## Unresolved decisions

MBD decisions, research gaps, and mandate seeds remain open. This draft is not approved for implementation.
