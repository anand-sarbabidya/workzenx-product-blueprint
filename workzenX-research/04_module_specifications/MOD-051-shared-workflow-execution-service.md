# MOD-051 Shared workflow execution service

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: shared platform service

## Module overview

- Module identifier and name: MOD-051 Shared workflow execution service
- Business purpose: Provide the common runtime used when a business module starts a workflow instance.
- Problems addressed: Modules need shared execution without becoming the same product as configurable workflow management.
- Target industries and users: All industries using workzenX workflows. Users: Calling modules and workflow operators.
- Functional scope: Instance execution support for published workflow definitions.
- Out-of-scope items: Workflow product design, which remains MOD-025.
- Standalone product applicability: Shared service, not a standalone product.
- Integrated ecosystem applicability: Used by configurable workflow management and optionally by task management.

## Submodule inventory

- SUB-0075 Shared workflow execution service operations

## Feature inventory

- - FEAT-00153 Use a shared workflow runtime inside business modules (PROPOSED)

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
