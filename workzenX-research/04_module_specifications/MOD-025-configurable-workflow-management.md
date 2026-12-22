# MOD-025 Configurable workflow management

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: business_module
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-025 Configurable workflow management
- Business purpose: Let a business design, publish, version, and run its own workflows.
- Problems addressed: A hotel and a software company in one tenant need different stages, statuses, and approvals. One business may also run more than one workflow.
- Target industries and users: Workflow designers, approvers, and the employees who perform workflow steps.
- Functional scope: Templates, definitions, stages, statuses, transitions, conditions, approvals, role restrictions, publication, instances, versions, deadlines, escalation, and deactivation.
- Out-of-scope items: Technical workflow-engine selection and a one-workflow-per-tenant restriction.
- Standalone product applicability: Configurable workflow management can be specified for business operations. Task approval may use it, but workflow design is not limited to tasks.
- Integrated ecosystem applicability: Tasks, HR approvals, and attendance corrections may start workflow instances.

## Submodule inventory

- [SUB-0036 Workflow design and execution](submodules/SUB-0036-workflow-design-and-execution.md)
- [SUB-0037 Workflow versioning and approvals](submodules/SUB-0037-workflow-versioning-and-approvals.md)

Feature count in this draft: 12.

## Dependencies and standalone operation

- Minimum shared services: Identity, roles, tenant context, module activation, shared workflow runtime, notifications, and audit.
- Required master data: Workflow template, definition, version, stage, status, and role access.
- Necessary internal dependencies: Hotel PMS and payroll are not required. The shared workflow runtime is required to execute a published workflow.
- Optional integrations: Task management and HR may consume published workflows.
- Commercial distinction: Configurable Workflow Management is a separately activated module. Task Management uses its own default task path when this module is absent. Shared workflow runtime services used after this module is activated are not a reason to require its purchase for ordinary task completion.
- Operation without Hotel PMS: permitted. Examples in this specification include hospitality and software operations.
- Operation without unrelated workzenX modules: permitted when this module is entitled and activated, subject to the fallbacks above.
- Data import and export: Template export and import are required so a business can reuse a customized template.
- Minimum standalone provisioning and administration: Workflow designer role, at least one business, and workflow management activated.

A dependency on employee or person records does not require purchase of the complete HRM product.

## Multi-business rules

One tenant can operate distinct business types and multiple configurable workflows. This specification does not impose a one-workflow-per-tenant restriction.

MBD-001 through MBD-010 remain proposed directions. Working assumptions are identified in the submodule specifications and are not approved architecture decisions.

## Unresolved decisions

- Whether a business is always a legal entity remains unconfirmed.
- Shared versus business-specific master data remains subject to MBD-005.
- Cross-business grants are specified as explicit permissions. The grant model is not approved architecture.
- All 26 research gaps remain open.
