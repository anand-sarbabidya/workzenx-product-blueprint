# MOD-049 Roles and permissions

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: shared_platform_service
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-049 Roles and permissions
- Business purpose: Assign roles and enforce permissions at tenant level and at business level.
- Problems addressed: One employee may manage attendance in a hotel and contribute to tasks in a software company. Those roles must not leak across businesses.
- Target industries and users: Tenant administrators, business administrators, managers, employees, and auditors.
- Functional scope: Role configuration, business-specific role assignment, permission checks, custom-field configuration restriction, and refusal of unauthorized cross-business access.
- Out-of-scope items: Final permission-model architecture and commercial role packaging.
- Standalone product applicability: Required platform service. A customer who buys only attendance still needs business-scoped roles.
- Integrated ecosystem applicability: Every priority module checks these permissions.

## Submodule inventory

- [SUB-0073 Roles and permissions operations](submodules/SUB-0073-roles-and-permissions-operations.md)

Feature count in this draft: 4.

## Dependencies and standalone operation

- Minimum shared services: Identity, tenant and business context, and audit.
- Required master data: Role, permission, role assignment, and business membership.
- Necessary internal dependencies: No business module must be purchased before roles can be assigned.
- Optional integrations: Module-specific permissions become active only when that module is activated.
- Operation without Hotel PMS: permitted. Examples in this specification include hospitality and software operations.
- Operation without unrelated workzenX modules: permitted when this module is entitled and activated, subject to the fallbacks above.
- Data import and export: Role assignments may be imported by an authorized administrator. Permission decisions are exportable for audit review.
- Minimum standalone provisioning and administration: At least one tenant administrator role and one business administrator role.

A dependency on employee or person records does not require purchase of the complete HRM product.

## Multi-business rules

One tenant can operate distinct business types and multiple configurable workflows. This specification does not impose a one-workflow-per-tenant restriction.

MBD-001 through MBD-010 remain proposed directions. Working assumptions are identified in the submodule specifications and are not approved architecture decisions.

## Unresolved decisions

- Whether a business is always a legal entity remains unconfirmed.
- Shared versus business-specific master data remains subject to MBD-005.
- Cross-business grants are specified as explicit permissions. The grant model is not approved architecture.
- All 26 research gaps remain open.
