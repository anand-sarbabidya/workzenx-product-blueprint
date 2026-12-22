# MOD-031 Attendance and time management

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: business module

## Module overview

- Module identifier and name: MOD-031 Attendance and time management
- Business purpose: Record attendance, apply attendance policies, review time, and approve timesheets.
- Problems addressed: Managers need reliable attendance without requiring hotel PMS, payroll, or task management.
- Target industries and users: Hospitality, software companies, and other shift or office employers. Users: Employees, attendance managers, payroll consumers.
- Functional scope: Employee setup for attendance, clock events, location policy, exceptions, corrections, timesheets, and reports.
- Out-of-scope items: Payroll calculation and hotel room operations.
- Standalone product applicability: Viable standalone candidate. Minimum employee data must be maintainable or importable.
- Integrated ecosystem applicability: Optional payroll export and optional schedule context.

## Submodule inventory

- SUB-0046 Clock events
- SUB-0047 Time-card and timesheet approval

## Feature inventory

- - FEAT-00023 Clock in and clock out (VERIFIED)
- - FEAT-00024 Apply location controls to clock events (VERIFIED)
- - FEAT-00196 Register or import the minimum employee data required for attendance (PROPOSED)
- - FEAT-00197 Configure attendance policies (PROPOSED)
- - FEAT-00198 Record mobile attendance (PROPOSED)
- - FEAT-00056 Review a time card (VERIFIED)
- - FEAT-00105 Approve a timesheet (VERIFIED)
- - FEAT-00199 Record late arrival and early departure (PROPOSED)
- - FEAT-00200 Resolve missing attendance entries (PROPOSED)
- - FEAT-00201 Correct attendance with approval (PROPOSED)
- - FEAT-00202 Produce attendance reports (PROPOSED)
- - FEAT-00203 Export approved time for optional payroll integration (PROPOSED)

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
