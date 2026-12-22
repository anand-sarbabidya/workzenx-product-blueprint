# MOD-024 Project management

Status: Tranche 2 draft. Not implementation-ready.
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-024 Project management
- Business purpose: Plan and track projects in one business without Hotel PMS.
- Problems addressed: Project workspace, members, views, documents, dashboards, statuses, dependencies, delivery statuses, close, and reopen.
- Target industries and users: Employees, project managers, and project administrators in hospitality and non-hospitality organizations.
- Functional scope: Project workspace, members, views, documents, dashboards, statuses, dependencies, delivery statuses, close, and reopen.
- Out-of-scope items: Hotel operations, payroll, and software-delivery methods that the business has not configured. Technical architecture, pricing, and implementation are also out of scope.
- Standalone product applicability: Standalone candidate. Hotel PMS is not required.
- Integrated ecosystem applicability: May use tasks when task management is entitled. Otherwise the project holds its own work records.
- Standalone clarification: Project management can operate without Hotel PMS, attendance, or Configurable Workflow Management. Shared identity, roles, business context, audit, and reporting remain necessary. This draft does not prove commercial standalone viability.

## Submodule inventory

- [SUB-0034 Projects and workspaces](submodules/SUB-0034-projects-and-workspaces.md)
- [SUB-0035 Dependencies, statuses, and delivery](submodules/SUB-0035-dependencies-statuses-and-delivery.md)

Draft workflow: WF-00025.

## Dependencies and standalone operation

- Minimum shared services: identity, roles, tenant and business context, module activation, notifications, and audit.
- Import and export are required where the module accepts external records or must return results.
- Reporting is required for operational review inside the permitted business.
- Hotel PMS is not required.
- Purchase of another business module is not required merely because a minimum person record is needed.
- MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Jurisdiction, privacy, retention, and security requirements remain open. This draft is not approved for implementation.
