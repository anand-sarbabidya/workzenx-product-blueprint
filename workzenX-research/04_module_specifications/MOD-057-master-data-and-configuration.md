# MOD-057 Master data and configuration

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: shared platform service

## Module overview

- Module identifier and name: MOD-057 Master data and configuration
- Business purpose: Hold configuration and the entitlement and activation controls used by businesses.
- Problems addressed: A customer may purchase attendance without purchasing hotel PMS, payroll, or tasks.
- Target industries and users: All industries using workzenX. Users: Tenant administrators, business administrators.
- Functional scope: Module entitlement records, business-level activation and deactivation, and shared configuration.
- Out-of-scope items: Approved commercial packages and prices.
- Standalone product applicability: Required platform service.
- Integrated ecosystem applicability: Activation determines which modules a business may use.

## Submodule inventory

- SUB-0081 Master data and configuration operations

## Feature inventory

- - FEAT-00012 Configure screens and property controls (VERIFIED)
- - FEAT-00077 Recalculate synchronized operational data (VERIFIED)
- - FEAT-00219 Record customer module entitlement (PROPOSED)
- - FEAT-00220 Activate or deactivate a module for a business (PROPOSED)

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
