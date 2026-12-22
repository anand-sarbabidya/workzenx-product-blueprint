# MOD-005 Guest folio and billing

Status: Tranche 3 draft. Not stakeholder-approved and not implementation-ready.
Standalone assessment preserved: dependent component. This assessment is not commercial packaging approval.

## Module overview

- Business purpose: Post, adjust, settle, and invoice guest charges.
- Functional ownership stays with this module. Related lodging modules are coordinated, not absorbed.
- Hotel operation is property-scoped. A tenant may also operate a non-hospitality business.
- Out of scope: database design, technical stack, pricing, and invented jurisdiction rules.

## Submodule inventory

- [SUB-0010 Folio charges and adjustments](submodules/SUB-0010-folio-charges-and-adjustments.md)
- [SUB-0011 Folio settlement and invoicing](submodules/SUB-0011-folio-settlement-and-invoicing.md)

Draft workflow: WF-00063.

## Dependencies and standalone operation

Guest folio depends on a stay context. It records payments and refunds. Accounting, payment management, and payment integration are separate and are not specified here.

Minimum shared services: identity, roles, tenant and business context, notifications, audit, and reporting. Import and export are used where records must be loaded or returned.

## Unresolved decisions

MBD decisions, research gaps, and mandate seeds remain open. This draft is not approved for implementation.
