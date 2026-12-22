# MOD-049 Roles and permissions

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: shared platform service

## Module overview

- Module identifier and name: MOD-049 Roles and permissions
- Business purpose: Assign business-specific roles and enforce tenant and business authorization.
- Problems addressed: One employee may work in two businesses with different permissions.
- Target industries and users: All industries using workzenX. Users: Tenant administrators, business administrators, managers, employees.
- Functional scope: Role definition, business-scoped assignment, permission checks, and access denial.
- Out-of-scope items: Final segregation-of-duties policy for every future module.
- Standalone product applicability: Required platform service.
- Integrated ecosystem applicability: Module activation and business context constrain which permissions apply.

## Submodule inventory

- SUB-0073 Roles and permissions operations

## Feature inventory

- - FEAT-00013 Configure roles and permissions (VERIFIED)
- - FEAT-00062 Restrict who can configure custom fields (VERIFIED)
- - FEAT-00222 Assign a business-specific role (PROPOSED)
- - FEAT-00223 Enforce tenant-level and business-level authorization (PROPOSED)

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
