# Dependency and standalone-operation analysis

Status: Draft for the priority tranche. Not a technical architecture.

Attendance Management can be entitled and activated without Hotel PMS, Payroll, or Task Management. It requires identity, roles, tenant context, and module activation. Employee identity is required as data. Purchase of the full HRM module is not required. If HRM is absent, attendance maintains or imports the minimum employee record.

Task Management can operate without hotel service requests or project management. Cross-business assignment requires an explicit grant.

Configurable workflow management uses the shared workflow execution service. A tenant and a business may run more than one workflow.

Payment, hotel stay, and unrelated modules are outside this tranche.
