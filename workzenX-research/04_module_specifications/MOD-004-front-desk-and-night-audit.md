# MOD-004 Front desk and night audit

Status: Tranche 3 draft. Not stakeholder-approved and not implementation-ready.
Standalone assessment preserved: dependent component. This assessment is not commercial packaging approval.

## Module overview

- Business purpose: Check guests in and out, operate cashier shifts, and close the business date.
- Functional ownership stays with this module. Related lodging modules are coordinated, not absorbed.
- Hotel operation is property-scoped. A tenant may also operate a non-hospitality business.
- Out of scope: database design, technical stack, pricing, and invented jurisdiction rules.

## Submodule inventory

- [SUB-0008 Check-in and check-out](submodules/SUB-0008-check-in-and-check-out.md)
- [SUB-0009 Night audit and cashier close](submodules/SUB-0009-night-audit-and-cashier-close.md)

Draft workflow: WF-00058.

## Dependencies and standalone operation

Front desk and night audit depend on reservation and room context. Night audit is a business-date process inside this module, not a standalone product.

Minimum shared services: identity, roles, tenant and business context, notifications, audit, and reporting. Import and export are used where records must be loaded or returned.

## Unresolved decisions

MBD decisions, research gaps, and mandate seeds remain open. This draft is not approved for implementation.
