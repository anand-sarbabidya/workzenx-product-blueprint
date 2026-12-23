# SaaS platform configuration blueprint

Date: 2026-12-23
Status: Functional blueprint for stakeholder review. Not architecture, schema, API, or pricing.
Track: A1. Highest-priority journey.
Canonical placement: shared platform services MOD-048 through MOD-059, especially MOD-050, MOD-057, MOD-048, MOD-049, and MOD-053. No new canonical module is added.

## Purpose

Platform Superadmin configures what a customer may later select. This blueprint describes the functional catalog, eligibility, dependencies, shared services, tenant lifecycle, and customer account status.

It does not decide commercial packaging or prices. Entitlement is recorded as a functional control: a customer is or is not allowed to select a system, module, or feature. How that allowance is sold is a later decision.

## Actors

| Actor | Function in this blueprint |
| --- | --- |
| Platform Superadmin | Maintains the global catalog, templates, dependency rules, shared services, tenant lifecycle, and customer account status |
| Platform configuration reviewer | Reviews a catalog or template change before it is published, if the later stakeholder policy requires review |
| Tenant administrator | Receives the configured result. Does not edit the global catalog |
| Customer | Uses only what the tenant is entitled to and the workspace has activated |

## Working terms

These terms are functional labels for this blueprint. They do not settle MBD-001, MBD-002, or MBD-003.

| Term | Working meaning | Not the same as |
| --- | --- | --- |
| Platform catalog | The global set of management systems, modules, submodules, features, industry templates, and workspace templates | A customer workspace |
| Management system | A selectable business solution, such as Workforce, Hospitality, Restaurant, or an enterprise system | A single feature |
| Module | A canonical business module, such as MOD-031 or MOD-018 | Commercial packaging |
| Submodule | A canonical part of a module, such as SUB-0046 | A permission |
| Feature | A named capability under a submodule, such as FEAT-00216 | A role |
| Industry template | A reusable starting selection for an industry or business type | The customer's live workspace |
| Workspace template | A reusable starting configuration of modules, master data, roles, and workflows | A running workspace instance |
| Commercial entitlement | The recorded allowance for a customer to select a system, module, or feature | Account activation, module activation, or role permission |
| Tenant | The customer isolation and membership boundary used by MOD-050 | A company, legal entity, branch, or workspace |
| Customer account status | Whether the customer relationship may continue onboarding and operation | Whether one user is active |

## A1 functional areas

### Global management system catalog

The Platform Superadmin maintains the list of management systems that can be offered. Each entry names the system, the modules it may include, and whether the system can be selected without another business system.

Attendance can be offered without Hotel PMS, payroll, tasks, or full HRM. Task Management can be offered without attendance. These standalone rules are already recorded in the dependency analysis and remain in force here.

A system that is withdrawn from the catalog cannot be newly selected. Existing customer workspaces keep their records until a later removal procedure is authorized.

### Module and submodule catalog

The catalog reuses canonical identifiers. A module entry lists eligible submodules. A workspace cannot activate a submodule whose parent module is not available.

Historical modules and features remain in the catalog for later reconciliation. This blueprint does not retire any of them.

### Feature eligibility

Feature eligibility is separate from module availability. A module can be available while a feature stays ineligible for a given industry template, customer, or workspace. Ineligible features are not offered during workspace setup.

Whether eligibility is set by industry, customer entitlement, or workspace policy is not decided here.

### Industry template management

An industry template is a reusable global record. It proposes a starting set of systems, modules, eligible submodules, master-data types, role templates, and workflow templates for a business type.

The template is not the customer's workspace. Applying it creates or fills a customer-specific workspace instance.

Whether an industry template is a required default or an optional starting point remains MBD-010.

### Workspace template management

A workspace template stores a reusable configuration: selected systems, modules, submodules, shared services, role templates, workflow template references, and readiness checks.

monday.com saves a workspace as a template and later creates a new workspace from the Template Center. Only Main boards are carried over. PX-SRC-013. That is evidence that a template and the live workspace are different records.

A published template has a version. A draft template cannot be selected by a customer.

### Customer commercial entitlement

Entitlement answers whether this customer may select a catalog item. It is recorded before or during onboarding. It does not activate the module, invite a user, or grant a role.

Salesforce shows a related commercial control at user level: only licenses with remaining seats can be selected, and the license determines available profiles. PX-SRC-008. workzenX records the principle that a commercial allowance is a separate control. It does not adopt Salesforce license packaging.

Odoo warns that adding or removing apps can change subscription costs. PX-SRC-001. That note is retained only as a documented commercial side effect. It is not a pricing decision.

### Module availability and dependency rules

A module is available only if it is in the catalog, the customer is entitled to it, and its mandatory dependencies can be satisfied.

Odoo documents that installing an app can install technically required dependencies, and that uninstalling one app can uninstall dependent apps and delete their records. Restaurant requires Point of Sale. PX-SRC-001.

workzenX response: before activation, show each mandatory dependency and block activation if a required dependency is unavailable. Removing a module must name dependent modules and must not silently delete historical operational records. Record retention is a functional invariant. The technical retention design is out of scope.

Optional dependencies stay optional. DEP-0009 keeps basic Task Management available when Configurable Workflow Management is absent. DEP-0005 lets attendance use a minimum local employee record when HRM is absent.

### Shared platform service configuration

Shared services are provisioned for every operating tenant. They are not optional business modules.

| Service | Required function at configuration time |
| --- | --- |
| MOD-048 Identity and access | A tenant administrator can later authenticate |
| MOD-049 Roles and permissions | Tenant and business roles can later be assigned |
| MOD-050 Tenant and organization structure | Tenant, organization, and business membership can be represented |
| MOD-052 Notifications | Invitation and activation notices can be sent |
| MOD-053 Audit and change history | Catalog, entitlement, and lifecycle changes are recorded |
| MOD-057 Master data and configuration | Entitlement and activation configuration can be stored |
| MOD-051 Shared workflow execution | Available when a workspace later publishes workflows |
| MOD-054, MOD-055, MOD-056, MOD-058, MOD-059 | Available when the selected modules need them |

A notification failure does not reverse a completed configuration change unless the change cannot be audited. Audit failure blocks a protected configuration change.

### Tenant lifecycle management

Proposed tenant states, pending stakeholder confirmation:

| State | Meaning |
| --- | --- |
| Draft | Customer record started. No administrator has been activated |
| Provisioning | Tenant created. Required shared services are being prepared |
| Onboarding | Administrator is active. Company, business, and workspace setup is incomplete |
| Active | At least one workspace has been activated for operation |
| Suspended | New operational use is blocked. Records are retained |
| Closed | The customer relationship has ended. Records are retained under the later retention policy |

Valid movement is Draft to Provisioning to Onboarding to Active. Active may move to Suspended and back to Active. Active or Suspended may move to Closed only after open operational blockers are resolved or explicitly accepted. Closed is not silently deleted.

MBD-001 remains open. These states describe the customer operating boundary used by FEAT-00229. They do not decide whether tenant means contracting party, customer organization, or technical isolation only.

### Customer account status management

Customer account status is separate from user account status.

| Customer status | Effect |
| --- | --- |
| Pending | Onboarding may continue. Operational modules stay closed |
| Enabled | The customer may complete setup and operate activated workspaces |
| Restricted | New setup or new module activation is blocked. Existing activated work may continue or stop, according to the later policy |
| Disabled | Operational use is blocked. Users cannot start new business operations |

A user can be Active while the customer is Suspended. In that case the user authenticates and is told that the customer account cannot operate. The reverse is also true: an Enabled customer cannot be operated by a Suspended user.

## Mandatory functional invariants

- Catalog items keep their canonical identifiers.
- A customer cannot select a module that is not entitled.
- Mandatory dependencies are resolved or the activation is blocked.
- Removing a module does not silently remove dependent modules or historical records.
- A global template is not edited by changing a customer workspace.
- Tenant lifecycle and user lifecycle are recorded separately.
- Every protected configuration change has an audit record.

## Configurable business policies

- Whether catalog publication requires a second reviewer.
- Whether entitlement is granted at tenant, business, or a later commercial-package level. MBD-009 remains open.
- Whether industry templates are required defaults. MBD-010 remains open.
- How long Closed records are retained. Retention policy is not decided here.
- Whether a Restricted customer may finish work already in progress.

## What this blueprint does not do

It does not set prices, packages, database tables, APIs, or infrastructure. It does not activate a customer workspace. Workspace activation is covered in the template and solution-builder blueprints.
