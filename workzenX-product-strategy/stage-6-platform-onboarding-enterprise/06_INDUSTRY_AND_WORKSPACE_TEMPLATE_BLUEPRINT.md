# Industry and workspace template blueprint

Date: 2026-12-23
Status: Functional blueprint. Template authority is not finally decided.
Track: A4.
Canonical placement: MOD-057, MOD-050, MOD-025, MOD-049. Related open decisions: MBD-007, MBD-009, MBD-010.

## Purpose

A business unit starts from an industry template, a workspace template, or an empty workspace. The result is a customer-specific workspace instance. Later changes to a global template do not silently rewrite that instance.

## Global template and workspace instance

| Record | Owner | Changes affect |
| --- | --- | --- |
| Industry template | Platform | Future workspace setups that choose this template |
| Workspace template | Platform, or a customer if later allowed | Future workspaces created from this template |
| Workspace instance | The customer business | The live operation of that business |

monday.com saves a workspace as a template and creates a new workspace when the template is used. PX-SRC-013. Jira warns that a shared workflow change affects every space using that workflow. PX-SRC-019. Process Street keeps unpublished edits off live runs until Publish, and can leave active runs on the previous version. PX-SRC-020, PX-SRC-021.

workzenX applies the same separation: editing a global template does not change an existing workspace instance until an authorized upgrade is accepted.

Whether workflow templates are platform-supplied, business-supplied, or both remains MBD-007.

## A4 functional areas

### Industry template selection

The tenant administrator selects an industry template offered for the business type. The template shows the proposed systems and modules. Selection does not activate the workspace.

### Starting from an empty workspace

The administrator may start with no industry template. Shared platform services are still provisioned. Modules are selected explicitly. An empty workspace cannot be activated until readiness checks pass.

### Template preview

Preview shows modules, eligible submodules, mandatory dependencies, role templates, workflow templates, and required master data. Preview does not create operational records.

### Management system, module, and submodule selection

The administrator selects systems, modules, and eligible submodules that the customer is entitled to use. An ineligible submodule cannot be selected. A submodule cannot be selected without its module.

### Feature eligibility

Features that are not eligible for the selected template or customer remain unavailable. Eligibility is shown before activation.

### Mandatory dependency resolution

If a selected module requires another module or shared service, the builder adds or requests that dependency. If the dependency is not entitled, activation is blocked and the missing dependency is named.

Odoo may install technically required apps automatically. PX-SRC-001. workzenX shows the dependency and requires confirmation. Silent activation of an unentitled module is not allowed.

### Optional functionality

Optional modules and features stay off until selected. DEP-0009 is the example: Task Management can operate without Configurable Workflow Management.

### Shared service provisioning

Activating a workspace confirms that required shared services are available for that tenant. Business modules do not replace identity, roles, notifications, audit, or master-data configuration.

### Business-specific master data

The workspace records the master data required by the selected modules. Attendance needs a business context and a minimum employee record. A restaurant needs an outlet. A hotel needs property and room context. Standalone inventory needs a storeroom or site. WF-00151.

Which of those records are shared across businesses remains MBD-005.

### Workflow template selection

The workspace may select workflow templates for the modules that use them. A selected workflow template is not a running workflow instance. MBD-006 and MBD-007 remain open.

### Role template configuration

Role templates propose who may configure, approve, and operate. The tenant administrator adjusts assignments before activation. A role template does not activate a user.

### Business policies

Configurable policies, such as arrival readiness or restaurant close override, are set on the workspace instance. Open hospitality and restaurant policies HRS-DEC-001 through HRS-DEC-012 are not settled by applying a template.

### Workspace readiness checks

Activation is blocked until required checks pass:

- Tenant administrator is Active.
- Business unit exists and has a business type.
- Required modules and dependencies are entitled and selected.
- Required master data is present.
- At least one Active user has the administrator role for the workspace, or the tenant administrator holds that authority.
- Required shared services are available.
- Unresolved blocking decisions that the setup itself requires are recorded. Open stakeholder decisions that do not block a safe default stay visible as open.

### Workspace activation

Activation moves the workspace from Configured to Active. Only then can the first operational workflow start.

### Template versioning

Each published template has a version. A workspace instance records the template and version it was created from.

### Adding, removing, and upgrading functionality

Adding a module follows the same entitlement and dependency checks as first activation.

Removing a module names dependent modules and retains historical records. The module becomes inactive for new work.

Upgrading a workspace to a newer template version is an explicit action. The administrator sees what will change. Running records stay on the version they started with unless the upgrade procedure says otherwise.

### Effects of template changes on existing workspaces

A new global template version does not change existing workspaces. The workspace administrator may keep the current configuration, preview the upgrade, or apply it. Declining an upgrade leaves the current instance in place.

## Workspace states

| State | Meaning |
| --- | --- |
| Empty | Created with no template |
| Previewed | Template inspected. Not yet configured |
| Configuring | Selections and master data are being entered |
| Blocked | A readiness check has failed |
| Ready | Checks passed. Not yet activated |
| Active | Operational use is allowed |
| Upgrading | An accepted template upgrade is in progress |
| Inactive | New operational use is stopped. Records retained |

## Outcome

The business has an Active workspace whose modules, dependencies, master data, roles, and policies are known. The global template remains unchanged by later workspace edits.
