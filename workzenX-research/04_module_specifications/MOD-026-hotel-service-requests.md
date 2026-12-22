# MOD-026 Hotel service requests

Status: Tranche 3 draft. Not stakeholder-approved and not implementation-ready.
Standalone assessment preserved: dependent component. This assessment is not commercial packaging approval.

## Module overview

- Business purpose: Record, assign, and complete hotel guest and internal requests.
- Functional ownership stays with this module. Related lodging modules are coordinated, not absorbed.
- Hotel operation is property-scoped. A tenant may also operate a non-hospitality business.
- Out of scope: database design, technical stack, pricing, and invented jurisdiction rules.

## Submodule inventory

- [SUB-0038 Guest and internal requests](submodules/SUB-0038-guest-and-internal-requests.md)
- [SUB-0039 Shift handover and item tracking](submodules/SUB-0039-shift-handover-and-item-tracking.md)

Draft workflow: WF-00069.

## Dependencies and standalone operation

Hotel service requests depend on property context. They may reuse task and workflow services without transferring ownership of the hotel request.

Minimum shared services: identity, roles, tenant and business context, notifications, audit, and reporting. Import and export are used where records must be loaded or returned.

## Unresolved decisions

MBD decisions, research gaps, and mandate seeds remain open. This draft is not approved for implementation.
