# MOD-006 Housekeeping management

Status: Tranche 3 draft. Not stakeholder-approved and not implementation-ready.
Standalone assessment preserved: viable standalone candidate. This assessment is not commercial packaging approval.

## Module overview

- Business purpose: Assign, inspect, and release room cleaning.
- Functional ownership stays with this module. Related lodging modules are coordinated, not absorbed.
- Hotel operation is property-scoped. A tenant may also operate a non-hospitality business.
- Out of scope: database design, technical stack, pricing, and invented jurisdiction rules.

## Submodule inventory

- [SUB-0012 Cleaning assignment and status](submodules/SUB-0012-cleaning-assignment-and-status.md)
- [SUB-0013 Housekeeping inspection and exceptions](submodules/SUB-0013-housekeeping-inspection-and-exceptions.md)

Draft workflow: WF-00066.

## Dependencies and standalone operation

Housekeeping can operate standalone with minimum room, person, and task records. PMS synchronization is optional.

Room release follows cleaning and, when required, inspection. Inspection is decided after cleaning. Failed inspection opens rework. An active maintenance restriction blocks release until an authorized release. These workflow rules do not prove commercial standalone viability.

Minimum shared services: identity, roles, tenant and business context, notifications, audit, and reporting. Import and export are used where records must be loaded or returned.

## Unresolved decisions

MBD decisions, research gaps, and mandate seeds remain open. This draft is not approved for implementation.
