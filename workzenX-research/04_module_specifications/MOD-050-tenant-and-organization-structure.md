# MOD-050 Tenant and organization structure

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: shared platform service

## Module overview

- Module identifier and name: MOD-050 Tenant and organization structure
- Business purpose: Create and operate a tenant that can contain multiple businesses, organization units, and locations.
- Problems addressed: A customer may operate a hotel, a software company, or both, and needs one account boundary without collapsing those businesses into one workflow.
- Target industries and users: Hospitality, software companies, and other multi-business operators. Users: Tenant administrators, business administrators, auditors.
- Functional scope: Tenant onboarding, business creation, organization hierarchy, business membership, and business context.
- Out-of-scope items: Commercial pricing, database design, and final legal-entity architecture.
- Standalone product applicability: Required platform service. Not sold as a hospitality module.
- Integrated ecosystem applicability: Every business module depends on tenant and business context.

## Submodule inventory

- SUB-0074 Tenant and business structure

## Feature inventory

- - FEAT-00100 Switch or separate organizational accounts (VERIFIED)
- - FEAT-00103 Create a legal entity and organization hierarchy (VERIFIED)
- - FEAT-00119 Enable organization structure inside one account (VERIFIED)
- - FEAT-00152 Operate multiple businesses inside one tenant (PROPOSED)
- - FEAT-00184 Add another business to an account (VERIFIED)
- - FEAT-00186 Share or restrict a record by company (VERIFIED)
- - FEAT-00187 Configure inter-company transactions (VERIFIED)
- - FEAT-00216 Onboard a tenant (PROPOSED)
- - FEAT-00217 Create a business inside an existing tenant (PROPOSED)
- - FEAT-00218 Invite a user into a tenant and business (PROPOSED)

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
