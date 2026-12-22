# MOD-023 Task management

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: business module

## Module overview

- Module identifier and name: MOD-023 Task management
- Business purpose: Create, assign, and complete user-facing work items.
- Problems addressed: Teams need tasks with types, assignment, and status without requiring hotel service-request or project products.
- Target industries and users: Hospitality operations and software companies, among others. Users: Employees, managers, business administrators.
- Functional scope: Task types, templates, creation, assignment, collaboration, status, dependencies, recurrence, approval, and reporting.
- Out-of-scope items: Hotel housekeeping boards and maintenance work orders, which remain separately owned.
- Standalone product applicability: Viable standalone candidate.
- Integrated ecosystem applicability: May use workflow management, notifications, and employee identity.

## Submodule inventory

- SUB-0032 Work items and assignment
- SUB-0033 Task templates and recurring work

## Feature inventory

- - FEAT-00030 Create and update a work item (VERIFIED)
- - FEAT-00031 Break work into subtasks and checklists (VERIFIED)
- - FEAT-00034 Configure custom fields and task types (VERIFIED)
- - FEAT-00036 Share a work item (VERIFIED)
- - FEAT-00049 Send internal team messages (VERIFIED)
- - FEAT-00058 Attach files and comments to a work item (VERIFIED)
- - FEAT-00059 Follow a work item (VERIFIED)
- - FEAT-00061 Import work items from a spreadsheet (VERIFIED)
- - FEAT-00079 Assign a shift task list (VERIFIED)
- - FEAT-00085 Track time against work items (VERIFIED)
- - FEAT-00155 Define custom task types (VERIFIED)
- - FEAT-00156 Use a task checklist (VERIFIED)
- - FEAT-00157 Comment on a work item (VERIFIED)
- - FEAT-00185 Assign a work item to one or more people (VERIFIED)
- - FEAT-00204 Set task priority and deadline (PROPOSED)
- - FEAT-00205 Approve or reject a task (PROPOSED)
- - FEAT-00206 Reassign a task (PROPOSED)
- - FEAT-00207 Escalate an overdue task (PROPOSED)
- - FEAT-00208 Complete and reopen a task (PROPOSED)
- - FEAT-00209 Assign a task across authorized businesses (PROPOSED)
- - FEAT-00035 Create recurring work (VERIFIED)
- - FEAT-00060 Save and apply a task template (VERIFIED)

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
