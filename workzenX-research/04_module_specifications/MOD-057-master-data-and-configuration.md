# MOD-057 Master data and configuration

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: shared_platform_service
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-057 Master data and configuration
- Business purpose: Record module entitlement, activate or deactivate a module for one business, and classify master data as shared or business-specific.
- Problems addressed: A customer may buy attendance for one business and tasks for another. Deactivation must stop the module without deleting history.
- Target industries and users: Tenant administrators and business administrators.
- Functional scope: Entitlement recording, per-business activation and deactivation, screen and property controls, operational recalculation, and master-data classification.
- Out-of-scope items: Pricing, package design, and final master-data architecture.
- Standalone product applicability: Required platform service for module activation. Not a commercial catalog.
- Integrated ecosystem applicability: Attendance, tasks, workflow, and HR start only after entitlement and activation.
- Operating distinctions: Tenant commercial entitlement records what the tenant may use. Business module activation decides whether an entitled module runs in one business. Business configuration stores that business's settings. Business context is the business selected for the current action. Authorization decides whether the actor's role in that business permits the action. These checks are separate. Shared versus business-specific master data remains subject to proposed MBD-005.

## Submodule inventory

- [SUB-0081 Master data and configuration operations](submodules/SUB-0081-master-data-and-configuration-operations.md)

Feature count in this draft: 5.

## Dependencies and standalone operation

- Minimum shared services: Tenant context, roles, and audit.
- Required master data: Entitlement, business module activation, configuration controls, and master-data classification.
- Necessary internal dependencies: Activation of attendance does not require Hotel PMS, payroll, or task management.
- Optional integrations: Reporting and import services consume the activated module set.
- Operation without Hotel PMS: permitted. Examples in this specification include hospitality and software operations.
- Operation without unrelated workzenX modules: permitted when this module is entitled and activated, subject to the fallbacks above.
- Data import and export: Entitlement changes are administrative actions. Configuration export is required for review.
- Minimum standalone provisioning and administration: Record the purchased entitlement, activate the module for the intended business, and assign the administrator who can change activation.

A dependency on employee or person records does not require purchase of the complete HRM product.

## Multi-business rules

One tenant can operate distinct business types and multiple configurable workflows. This specification does not impose a one-workflow-per-tenant restriction.

MBD-001 through MBD-010 remain proposed directions. Working assumptions are identified in the submodule specifications and are not approved architecture decisions.

## Unresolved decisions

- Whether a business is always a legal entity remains unconfirmed.
- Shared versus business-specific master data remains subject to MBD-005.
- Cross-business grants are specified as explicit permissions. The grant model is not approved architecture.
- All 26 research gaps remain open.
