# MOD-048 Identity and access

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: shared platform service

## Module overview

- Module identifier and name: MOD-048 Identity and access
- Business purpose: Authenticate users and provision access to the tenant.
- Problems addressed: Users must sign in and receive access without each module inventing its own identity store.
- Target industries and users: All industries using workzenX. Users: All users, tenant administrators.
- Functional scope: Sign-in, account provisioning, invitation acceptance, and application access.
- Out-of-scope items: Business-role design, which is owned by roles and permissions.
- Standalone product applicability: Required platform service.
- Integrated ecosystem applicability: Attendance, tasks, and workflow all consume authenticated identity.

## Submodule inventory

- SUB-0072 Identity and access operations

## Feature inventory

- - FEAT-00096 Sign in through the shared access service (PARTIALLY VERIFIED)
- - FEAT-00115 Assign an application and create an access realm (VERIFIED)
- - FEAT-00221 Provision a user account for an invited person (PROPOSED)

## Dependencies and standalone operation

- Minimum shared services: identity, roles, tenant context, and module activation.
- Required master data: tenant, business, user, and, where the module needs people, a minimum employee record.
- Necessary internal dependencies: see the dependency analysis.
- Optional integrations: payroll export for attendance; workflow approval for tasks.
- Operation without Hotel PMS: permitted. This tranche is not hospitality-only.
- Operation without unrelated modules: permitted when the module is entitled and activated.
- Data import and export: employee or task import is required where the customer does not use the related master module.
- Minimum standalone provisioning: tenant, at least one business, administrator, activated module, and business-scoped roles.

A dependency on employee records does not require purchase of the complete HRM product.

## Multi-business rules

One tenant can operate distinct business types and multiple configurable workflows. This specification does not impose a one-workflow-per-tenant restriction.

MBD-001 through MBD-010 remain proposed directions. Assumptions used here are working assumptions only.

## Unresolved decisions

- Whether a business is always a legal entity remains unconfirmed.
- Cross-business task assignment requires an explicit grant; the grant model is not approved architecture.
- Shared versus business-specific master data remains subject to MBD-005.
