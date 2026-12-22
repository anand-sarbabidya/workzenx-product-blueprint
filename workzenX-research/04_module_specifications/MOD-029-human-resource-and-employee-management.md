# MOD-029 Human resource and employee management

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: business module

## Module overview

- Module identifier and name: MOD-029 Human resource and employee management
- Business purpose: Maintain employee records, organization membership, and HR self-service.
- Problems addressed: Workforce modules need employee identity, but a customer must not be forced to buy a full HRM product to use attendance.
- Target industries and users: Hospitality, software companies, and other employers. Users: HR administrators, managers, employees.
- Functional scope: Employee records, membership in businesses, HR approvals, and announcements.
- Out-of-scope items: Payroll calculation, recruitment operations beyond the approved baseline, and unresolved onboarding seeds.
- Standalone product applicability: Viable standalone candidate, not an approved commercial product.
- Integrated ecosystem applicability: Attendance and tasks consume employee identity. Attendance may keep a minimum employee record if HRM is not purchased.

## Submodule inventory

- SUB-0043 Employee records and organization membership
- SUB-0044 HR approvals and self-service

## Feature inventory

- - FEAT-00148 Configure location and workforce settings (VERIFIED)
- - FEAT-00082 Send a team announcement (VERIFIED)
- - FEAT-00104 Configure an HR approval process (VERIFIED)
- - FEAT-00183 Automate an HR workflow (VERIFIED)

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
