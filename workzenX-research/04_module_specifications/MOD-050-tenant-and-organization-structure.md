# MOD-050 Tenant and organization structure

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: shared_platform_service
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-050 Tenant and organization structure
- Business purpose: Create a tenant, keep that tenant through its lifecycle, and let the tenant operate more than one business, including businesses of different types.
- Problems addressed: A customer may run a hotel, a software company, or both. Those businesses need one customer boundary, separate operating contexts, and shared administration where the customer chooses it.
- Target industries and users: Hospitality groups, software companies, and other multi-business operators. Users include tenant administrators, business administrators, and auditors.
- Functional scope: Tenant onboarding and lifecycle, business creation, organization hierarchy, business units and locations, multi-business membership, and business context.
- Out-of-scope items: Commercial pricing, final legal-entity rules, database design, and inter-company accounting implementation.
- Standalone product applicability: Required platform service. It is not a hospitality product and is not sold as Hotel PMS.
- Integrated ecosystem applicability: Every business module uses tenant and business context.

## Submodule inventory

- [SUB-0074 Tenant and organization structure operations](submodules/SUB-0074-tenant-and-organization-structure-operations.md)

Feature count in this draft: 13.

## Dependencies and standalone operation

- Minimum shared services: Identity, roles and permissions, and audit history.
- Required master data: Tenant, business, organization unit, location, and user membership.
- Necessary internal dependencies: None of Hotel PMS, payroll, attendance, or tasks is required to create a tenant or a business.
- Optional integrations: Later business modules consume the structure. Inter-company transaction configuration is recorded only as a functional requirement, not as approved accounting design.
- Operation without Hotel PMS: permitted. Examples in this specification include hospitality and software operations.
- Operation without unrelated workzenX modules: permitted when this module is entitled and activated, subject to the fallbacks above.
- Data import and export: Administrator may import an initial business and location list. Export of the organization structure is required for customer administration.
- Minimum standalone provisioning and administration: Create the tenant, create the first business, invite the tenant administrator, and record the active business context.

A dependency on employee or person records does not require purchase of the complete HRM product.

## Multi-business rules

One tenant can operate distinct business types and multiple configurable workflows. This specification does not impose a one-workflow-per-tenant restriction.

MBD-001 through MBD-010 remain proposed directions. Working assumptions are identified in the submodule specifications and are not approved architecture decisions.

## Unresolved decisions

- Whether a business is always a legal entity remains unconfirmed.
- Shared versus business-specific master data remains subject to MBD-005.
- Cross-business grants are specified as explicit permissions. The grant model is not approved architecture.
- All 26 research gaps remain open.
