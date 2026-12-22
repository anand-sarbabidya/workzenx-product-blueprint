# Role and permission requirements

Status: Draft for the priority tranche. Not an approved permission architecture.

## Roles

- ROLE-001 Tenant administrator: tenant lifecycle, businesses, invitations, and tenant grants.
- ROLE-002 Business administrator: one business, including module activation where entitled.
- ROLE-003 Attendance manager: review attendance and approve corrections and timesheets for permitted businesses.
- ROLE-004 Employee: clock attendance and complete assigned tasks in permitted businesses.
- ROLE-005 Task manager: create, assign, reassign, and report tasks in permitted businesses.
- ROLE-006 Workflow designer: create, version, publish, and deactivate workflows for a permitted business.
- ROLE-007 Approver: approve or reject assigned workflow, attendance, or task decisions.
- ROLE-008 Parent-level manager: view consolidated reports only with an explicit grant.

## Permission rules

- Business-specific roles are required.
- Tenant-level and business-level authorization are both enforced.
- A business-level manager cannot access another business without a separate grant.
- Module deactivation removes the ability to perform that module's operations in the business.
- A user in two businesses receives the role for the selected business only.

Canonical role, permission, and assignment records are in the role and permission datasets.
