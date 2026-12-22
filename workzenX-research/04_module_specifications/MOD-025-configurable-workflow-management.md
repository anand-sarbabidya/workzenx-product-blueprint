# MOD-025 Configurable workflow management

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: business module

## Module overview

- Module identifier and name: MOD-025 Configurable workflow management
- Business purpose: Define, version, publish, and run configurable workflows.
- Problems addressed: A hotel and a software company in one tenant need different workflows.
- Target industries and users: Hospitality, software delivery, and other operations. Users: Workflow designers, approvers, operators.
- Functional scope: Templates, definitions, stages, transitions, conditions, approvals, instances, versions, escalation, and deactivation.
- Out-of-scope items: A mandatory single workflow for a tenant.
- Standalone product applicability: Viable standalone candidate, not approved packaging.
- Integrated ecosystem applicability: Tasks and other modules may start workflow instances. Shared runtime is MOD-051.

## Submodule inventory

- SUB-0036 Workflow design and execution
- SUB-0037 Workflow versioning and approvals

## Feature inventory

- - FEAT-00033 Automate a workflow from a trigger (VERIFIED)
- - FEAT-00097 Run a workflow instance (VERIFIED)
- - FEAT-00099 Configure conditional workflow logic (VERIFIED)
- - FEAT-00210 Define workflow stages, statuses, and transitions (PROPOSED)
- - FEAT-00211 Publish a workflow definition (PROPOSED)
- - FEAT-00212 Deactivate a workflow definition (PROPOSED)
- - FEAT-00213 Run different workflows in the same business (PROPOSED)
- - FEAT-00098 Add an approval step to a workflow (VERIFIED)
- - FEAT-00123 Enable workflow version control (VERIFIED)
- - FEAT-00214 Escalate a workflow step when a deadline passes (PROPOSED)
- - FEAT-00215 Restrict workflow access by role (PROPOSED)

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
