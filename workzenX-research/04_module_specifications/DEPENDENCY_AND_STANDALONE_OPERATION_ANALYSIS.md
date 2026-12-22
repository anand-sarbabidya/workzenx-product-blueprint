# Dependency and standalone-operation analysis

Status: Draft for the priority tranche. Not a technical architecture.

## Attendance Management

Attendance can be entitled and activated without Hotel PMS, Payroll, Task Management, or the full HRM product. It requires identity, roles, tenant context, module activation, audit, and reporting. If HRM is absent, attendance maintains or imports the minimum employee record. Shift-based attendance can use a minimum shift definition without purchasing workforce scheduling. Payroll export is optional.

## Task Management

Task Management can operate without Hotel PMS, attendance, payroll, or HRM when the minimum assignee identity is available. Workflow approval is optional. Cross-business assignment requires an explicit grant.

## Configurable workflow management

Workflow management uses the shared workflow execution service. A tenant and a business may run more than one workflow. Hotel PMS is not required.

## Human resource and employee management

HR maintains the fuller employee record when purchased. Other modules may consume employee identity without requiring the customer to buy HRM for every dependent function.

## Platform services

Tenant structure, identity, roles, and module activation are required shared services for the priority modules. Notifications, audit, import and export, reporting, and mobile access are dependencies identified here and are not fully specified in this tranche.

## Import and export

Attendance requires employee import when HRM is absent, and attendance export for review. Tasks require work-item import and task export. Workflow templates require import and export for reuse.
