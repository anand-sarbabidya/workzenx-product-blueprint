# MOD-029 Human resource and employee management

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: business_module
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-029 Human resource and employee management
- Business purpose: Maintain employee records, business membership, onboarding and offboarding, and HR approvals.
- Problems addressed: Workforce operations need a person record. Attendance and tasks need that person without forcing every customer to buy a full HR suite for every related function.
- Target industries and users: HR administrators, managers, and employees. Industries include hospitality, software companies, and other employers.
- Functional scope: Employee records, location and workforce settings, multi-business membership, onboarding and offboarding, announcements, HR approvals, and HR workflow automation.
- Out-of-scope items: Recruitment, payroll calculation, leave, learning, and performance management. Those remain later specification modules.
- Standalone product applicability: HR can be used as the employee master. Attendance may instead keep the minimum employee record when HRM is not purchased.
- Integrated ecosystem applicability: Attendance, scheduling, leave, and tasks may consume employee identity when those modules are entitled.

## Submodule inventory

- [SUB-0043 Employee records and organization membership](submodules/SUB-0043-employee-records-and-organization-membership.md)
- [SUB-0044 HR approvals and self-service](submodules/SUB-0044-hr-approvals-and-self-service.md)

Feature count in this draft: 7.

## Dependencies and standalone operation

- Minimum shared services: Identity, roles, tenant context, module activation, notifications, and audit.
- Required master data: Employee, business membership, location, and workforce settings.
- Necessary internal dependencies: Hotel PMS is not required. Payroll is not required to maintain an employee record.
- Optional integrations: Attendance, tasks, and payroll may consume the employee record.
- Standalone clarification: HR can maintain employee records without Hotel PMS, attendance, or payroll. Other modules may use a minimum person record when HR is not purchased. Configurable Workflow Management is optional for HR approval. This draft does not prove commercial standalone viability.
- Operation without Hotel PMS: permitted. Examples in this specification include hospitality and software operations.
- Operation without unrelated workzenX modules: permitted when this module is entitled and activated, subject to the fallbacks above.
- Data import and export: Employee import and export are required for standalone HR administration.
- Minimum standalone provisioning and administration: Tenant, business, HR administrator, and the HR module activated for that business.

A dependency on employee or person records does not require purchase of the complete HRM product.

## Multi-business rules

One tenant can operate distinct business types and multiple configurable workflows. This specification does not impose a one-workflow-per-tenant restriction.

MBD-001 through MBD-010 remain proposed directions. Working assumptions are identified in the submodule specifications and are not approved architecture decisions.

## Unresolved decisions

- Whether a business is always a legal entity remains unconfirmed.
- Shared versus business-specific master data remains subject to MBD-005.
- Cross-business grants are specified as explicit permissions. The grant model is not approved architecture.
- All 26 research gaps remain open.
