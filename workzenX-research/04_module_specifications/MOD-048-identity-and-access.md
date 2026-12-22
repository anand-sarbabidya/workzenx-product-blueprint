# MOD-048 Identity and access

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: shared_platform_service
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-048 Identity and access
- Business purpose: Authenticate people and provision accounts so that only an active, invited user can enter a tenant.
- Problems addressed: Business data must not be shown before sign-in, and an invited employee must receive an account without buying an unrelated module.
- Target industries and users: All workzenX users. Administrators provision accounts. Employees and managers sign in.
- Functional scope: Invitation acceptance, account provisioning, sign-in, inactive-account denial, access realm, and selection of an authorized business context.
- Out-of-scope items: Final identity-provider architecture, password policy design, and device management.
- Standalone product applicability: Required platform service for any module a customer purchases.
- Integrated ecosystem applicability: Attendance, tasks, workflow, and HR all require an authenticated user.

## Submodule inventory

- [SUB-0072 Identity and access operations](submodules/SUB-0072-identity-and-access-operations.md)

Feature count in this draft: 4.

## Dependencies and standalone operation

- Minimum shared services: Tenant structure, roles, notifications for invitations, and audit.
- Required master data: User account, invitation, and business membership.
- Necessary internal dependencies: A purchased business module is not required to sign in. Business data appears only after a module is activated and the user is authorized.
- Optional integrations: External identity integration remains optional and unspecified as architecture.
- Operation without Hotel PMS: permitted. Examples in this specification include hospitality and software operations.
- Operation without unrelated workzenX modules: permitted when this module is entitled and activated, subject to the fallbacks above.
- Data import and export: Accounts may be provisioned from an invitation or from an authorized employee import. Account export is limited to administrative identity fields.
- Minimum standalone provisioning and administration: Tenant administrator, invitation path, and at least one active account.

A dependency on employee or person records does not require purchase of the complete HRM product.

## Multi-business rules

One tenant can operate distinct business types and multiple configurable workflows. This specification does not impose a one-workflow-per-tenant restriction.

MBD-001 through MBD-010 remain proposed directions. Working assumptions are identified in the submodule specifications and are not approved architecture decisions.

## Unresolved decisions

- Whether a business is always a legal entity remains unconfirmed.
- Shared versus business-specific master data remains subject to MBD-005.
- Cross-business grants are specified as explicit permissions. The grant model is not approved architecture.
- All 26 research gaps remain open.
