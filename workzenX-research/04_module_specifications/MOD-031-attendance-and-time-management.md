# MOD-031 Attendance and time management

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: business_module
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-031 Attendance and time management
- Business purpose: Record attendance, apply attendance policy, review exceptions, and approve time.
- Problems addressed: Employers need clock events, late and missing attendance, corrections, and reports. A customer must be able to do this without Hotel PMS, payroll, or task management.
- Target industries and users: Employees, attendance managers, and approvers in hospitality, software companies, and other shift or office employers.
- Functional scope: Minimum employee setup, policy, web and mobile clocks, location policy, shifts, late arrival, early departure, missing entries, corrections, overtime identification, timesheets, reports, and optional payroll export.
- Out-of-scope items: Payroll calculation, full workforce scheduling, leave accrual, and hotel operations.
- Standalone product applicability: Viable standalone candidate. The customer maintains or imports the minimum employee record when HRM is not purchased.
- Integrated ecosystem applicability: Optional schedule context from workforce scheduling and optional export to payroll.

## Submodule inventory

- [SUB-0046 Clock events](submodules/SUB-0046-clock-events.md)
- [SUB-0047 Time-card and timesheet approval](submodules/SUB-0047-time-card-and-timesheet-approval.md)

Feature count in this draft: 15.

## Dependencies and standalone operation

- Minimum shared services: Identity, roles, tenant and business context, module activation, notifications, audit, and reporting.
- Required master data: Minimum employee record, attendance policy, location, shift definition when used, and clock events.
- Necessary internal dependencies: HRM is optional. If absent, attendance uses the minimum employee record. Tasks and Hotel PMS are not required.
- Optional integrations: Payroll export, workforce scheduling, and workflow approval.
- Standalone clarification: Attendance can clock, correct, and report time without Hotel PMS, payroll, tasks, or Configurable Workflow Management. A minimum employee record is required when HRM is not purchased. Shared identity, roles, business context, notifications, audit, and reporting remain necessary platform services. This draft does not prove commercial standalone viability.
- Operation without Hotel PMS: permitted. Examples in this specification include hospitality and software operations.
- Operation without unrelated workzenX modules: permitted when this module is entitled and activated, subject to the fallbacks above.
- Data import and export: Employee import is required when HRM is absent. Attendance and timesheet export are required.
- Minimum standalone provisioning and administration: Tenant, one business, attendance administrator, employee records, attendance policy, and attendance activated for that business.

A dependency on employee or person records does not require purchase of the complete HRM product.

## Multi-business rules

One tenant can operate distinct business types and multiple configurable workflows. This specification does not impose a one-workflow-per-tenant restriction.

MBD-001 through MBD-010 remain proposed directions. Working assumptions are identified in the submodule specifications and are not approved architecture decisions.

## Unresolved decisions

- Whether a business is always a legal entity remains unconfirmed.
- Shared versus business-specific master data remains subject to MBD-005.
- Cross-business grants are specified as explicit permissions. The grant model is not approved architecture.
- All 26 research gaps remain open.
