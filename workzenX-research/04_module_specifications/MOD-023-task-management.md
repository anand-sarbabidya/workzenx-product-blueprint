# MOD-023 Task management

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: business_module
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-023 Task management
- Business purpose: Create, assign, execute, approve, and report tasks for one business or, with a grant, across businesses.
- Problems addressed: Teams need task types, templates, assignees, deadlines, checklists, dependencies, and approvals. A hotel and a software company may use the same task module with different rules.
- Target industries and users: Task managers, employees, approvers, and parent-level reviewers. Hospitality and software operations are both in scope.
- Functional scope: Task types, templates, creation, assignment, multiple assignees, priority, deadlines, subtasks, checklists, statuses, dependencies, recurrence, comments, attachments, approval, reassignment, escalation, completion, reopening, cross-business assignment, and reporting.
- Out-of-scope items: Project portfolio management, hotel service-request catalogs, and implementation design.
- Standalone product applicability: Task management can operate without Hotel PMS, attendance, payroll, or HRM if the minimum assignee identity is available.
- Integrated ecosystem applicability: Optional workflow approval and optional employee records from HR.

## Submodule inventory

- [SUB-0032 Work items and assignment](submodules/SUB-0032-work-items-and-assignment.md)
- [SUB-0033 Task templates and recurring work](submodules/SUB-0033-task-templates-and-recurring-work.md)

Feature count in this draft: 24.

## Dependencies and standalone operation

- Minimum shared services: Identity, roles, tenant context, module activation, notifications, audit, and reporting.
- Required master data: Task type, task, assignee identity, template, and business context.
- Necessary internal dependencies: Attendance and Hotel PMS are not required. HRM is optional; a minimum person record is enough to assign work.
- Optional integrations: Configurable workflow, HR employee records, and time tracking against work items.
- Default workflow behaviour when Configurable Workflow Management is absent: Task Management uses its own business task types, statuses, assignment, and the task-type approval flag. Completion waits for approval or rejection only when that task type requires approval. Purchase or activation of Configurable Workflow Management is not required for this default path. When Configurable Workflow Management is activated, a published workflow may replace the default path for the configured task type.
- Shared platform services required for standalone task operation are identity, roles, tenant and business context, module activation, notifications, audit, and reporting. Those services are not the separately sold Configurable Workflow Management product.
- Operation without Hotel PMS: permitted. Examples in this specification include hospitality and software operations.
- Operation without unrelated workzenX modules: permitted when this module is entitled and activated, subject to the fallbacks above.
- Data import and export: Spreadsheet import of work items is required. Task export and report export are required.
- Minimum standalone provisioning and administration: Tenant, business, task administrator, task types, and task management activated for that business.

A dependency on employee or person records does not require purchase of the complete HRM product.

## Multi-business rules

One tenant can operate distinct business types and multiple configurable workflows. This specification does not impose a one-workflow-per-tenant restriction.

MBD-001 through MBD-010 remain proposed directions. Working assumptions are identified in the submodule specifications and are not approved architecture decisions.

## Unresolved decisions

- Whether a business is always a legal entity remains unconfirmed.
- Shared versus business-specific master data remains subject to MBD-005.
- Cross-business grants are specified as explicit permissions. The grant model is not approved architecture.
- All 26 research gaps remain open.
