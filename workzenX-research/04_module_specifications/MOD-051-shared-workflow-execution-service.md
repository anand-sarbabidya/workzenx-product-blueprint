# MOD-051 Shared workflow execution service

Status: Phase 4 priority-tranche draft. Not implementation-ready.
Placement: shared_platform_service
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-051 Shared workflow execution service
- Business purpose: Execute a published workflow instance for a business module.
- Problems addressed: Business modules need a common way to start an instance, move it through stages, and record approval without each module inventing a separate runtime.
- Target industries and users: Business modules act as callers. Employees and approvers act inside the instance.
- Functional scope: Start an instance from a published definition, keep execution distinct from workflow design, and return the instance outcome to the calling module.
- Out-of-scope items: Workflow template design, which belongs to configurable workflow management, and technical runtime architecture.
- Standalone product applicability: Platform execution service. It is used by modules that run workflows.
- Integrated ecosystem applicability: Configurable workflow management publishes the definition that this service executes.

## Submodule inventory

- [SUB-0075 Shared workflow execution service operations](submodules/SUB-0075-shared-workflow-execution-service-operations.md)

Feature count in this draft: 1.

## Dependencies and standalone operation

- Minimum shared services: Identity, roles, tenant context, notifications, and audit.
- Required master data: Published workflow version and workflow instance.
- Necessary internal dependencies: A published definition from configurable workflow management is required before a new instance starts.
- Optional integrations: Calling modules include tasks, HR, and attendance corrections.
- Operation without Hotel PMS: permitted. Examples in this specification include hospitality and software operations.
- Operation without unrelated workzenX modules: permitted when this module is entitled and activated, subject to the fallbacks above.
- Data import and export: Instance history must be exportable for audit. Design import belongs to workflow management.
- Minimum standalone provisioning and administration: The shared service is available when a business activates a module that runs workflows.

A dependency on employee or person records does not require purchase of the complete HRM product.

## Multi-business rules

One tenant can operate distinct business types and multiple configurable workflows. This specification does not impose a one-workflow-per-tenant restriction.

MBD-001 through MBD-010 remain proposed directions. Working assumptions are identified in the submodule specifications and are not approved architecture decisions.

## Unresolved decisions

- Whether a business is always a legal entity remains unconfirmed.
- Shared versus business-specific master data remains subject to MBD-005.
- Cross-business grants are specified as explicit permissions. The grant model is not approved architecture.
- All 26 research gaps remain open.
