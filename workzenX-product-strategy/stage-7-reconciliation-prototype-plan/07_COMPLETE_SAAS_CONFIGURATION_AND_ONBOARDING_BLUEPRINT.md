# Complete SaaS configuration and onboarding blueprint

Date: 2026-12-23
Status: Foundational operational experience for review. Not architecture, pricing, or an approved organization hierarchy.
Sequence requested by management: SaaS Configuration, Company Setup, User Activation, Workspace Template Setup, then first business operation.
User activation detail is in [08_USER_ACTIVATION_AND_ACCESS_CONTROL_BLUEPRINT.md](08_USER_ACTIVATION_AND_ACCESS_CONTROL_BLUEPRINT.md).
Workspace configuration detail is in [09_WORKSPACE_TEMPLATE_AND_SOLUTION_BUILDER_BLUEPRINT.md](09_WORKSPACE_TEMPLATE_AND_SOLUTION_BUILDER_BLUEPRINT.md).

Working terms keep company, tenant, legal entity, business unit, branch, and workspace distinct. MBD-001, MBD-002, and MBD-003 remain open. These terms do not settle those decisions.

## End-to-end path

1. Platform Superadmin publishes the catalog, templates, eligibility, and dependency rules.
2. The customer is registered and entitled.
3. The tenant is created and the first administrator is invited.
4. The administrator activates and completes company setup.
5. Business units, and branches or locations where used, are created.
6. Users are invited, activated, and given business and workspace membership.
7. A template or empty start is configured, dependencies are resolved, and the workspace is activated.
8. The customer completes a first operation that uses only activated, authorized functionality.

A finished setup screen is not the first business operation.

## Platform Superadmin

### Global management system catalog

The Superadmin maintains management systems and the modules each system may include. Catalog entries keep canonical identifiers. A withdrawn system cannot be newly selected. Existing workspaces keep their records.

Attendance can be offered without Hotel PMS, payroll, tasks, or full HR. Task Management can be offered without attendance.

### Module and submodule availability

A module is available for selection only when it is in the catalog and the customer is entitled to it. A submodule is available only when its module is available and the submodule is eligible.

### Feature eligibility

A module can be available while a feature remains ineligible for a template, customer, or workspace. Ineligible features are not offered during setup. Whether eligibility is set by industry, entitlement, or workspace policy is not decided.

### Industry and workspace templates

An industry template proposes a starting selection for a business type. A workspace template stores systems, modules, submodules, role templates, workflow references, and readiness checks. Both are global records with versions. A draft template cannot be selected. MBD-007 and MBD-010 remain open: template authority and whether industry templates are required defaults are not decided.

### Customer entitlement

Entitlement records whether the customer may select a system, module, or feature. It does not activate a module, invite a user, or grant a role. Prices and packages are not set here. MBD-009 remains open for whether the grant is tenant, business, or package scoped.

### Dependency configuration

Each module lists mandatory and optional dependencies. Activation shows mandatory dependencies and blocks if one cannot be satisfied. An unentitled dependency is not installed silently.

### Tenant lifecycle

Proposed states, pending confirmation: Draft, Provisioning, Onboarding, Active, Suspended, Closed.

Customer account status is separate: Pending, Enabled, Restricted, Disabled. A user may be Active while the customer is Disabled. In that case the user cannot start business operations.

Closed and Disabled retain records. Deletion is not a lifecycle step.

## Company Setup

### Customer onboarding

Trigger: the customer is accepted for onboarding.
Inputs: customer name, primary contact, recorded entitlement.
Result: customer Pending and tenant Draft or Provisioning. No operational module is active.

### Company and tenant creation

The company profile holds the customer organization name and the organizational information needed to continue. Legal name and tax identity are collected when a legal entity is required. Jurisdiction fields are not invented.

The tenant receives shared platform services. A tenant may later hold more than one business type. FEAT-00152 remains a stakeholder decision.

### Tenant administrator assignment

The first administrator is invited. Proposed invariant: the tenant cannot invite other users until that administrator is Active. This bootstrap rule is a workzenX proposal. It is not a quoted competitor procedure.

If the invitation expires or is cancelled, the tenant stays in Provisioning or Onboarding and a new invitation can be sent.

### Organizational structure

The administrator completes required profile fields, then creates structure. Company, tenant, legal entity, business unit, branch, and workspace remain different record types until stakeholders decide otherwise.

### Business units

A business unit has a name and a business type. The business type offers templates. It does not activate modules. The business unit is not operational until its workspace is Active.

### Branches and locations

A branch or location belongs to a parent business. It is not an independent legal entity and it is not the workspace. Nesting rules remain MBD-003.

### Multiple business types under one tenant

One tenant may create an attendance business, a hotel, a restaurant, and a software company. Each business receives its own workspace. Modules activated for one business do not appear in another. Cross-business membership and cross-business charges remain open under MBD-004 and HRS-DEC-008.

## User Activation

Covered in the access blueprint. The onboarding path requires:

- The administrator creates or selects a person record.
- An invitation is sent. An invited person cannot operate.
- Acceptance activates the account.
- Tenant membership, business membership, and workspace membership are recorded separately.
- A role is assigned only for activated modules in that business.
- Suspension and deactivation stop new work and retain history.

## Workspace Template Setup

Covered in the solution-builder blueprint. The onboarding path requires template selection or an empty start, module and eligible submodule configuration, mandatory dependency resolution, shared-service provisioning, workspace master data, workflow and policy configuration, readiness checks, and activation.

Selecting a template does not activate the workspace. A later template version does not rewrite an existing workspace.

## First business operation

After activation, the workspace shows only entitled and activated functionality.

### Attendance-only demonstration default

PX-DEC-008 remains open. For planning, attendance-only is a provisional demonstration default, not a confirmed product default.

Provisional demonstration path:

1. Customer entitled to MOD-031 only, among business modules.
2. Workspace activates MOD-031 and required shared services.
3. Minimum employee record is present. Draft fields are provisional while WFM-DEC-002 is open.
4. Employee is Active, a member of that business, and holds a clocking role.
5. Employee clocks in and clocks out.
6. A missing clock-out can be corrected and approved if timesheet approval is part of the attendance cycle.
7. Hotel, restaurant, payroll, leave, scheduling, and project actions are absent.

The cycle is valid without those unrelated systems.

### Other first operations

- Restaurant: open and settle a check.
- Hotel: create a reservation, or check in under the property readiness rule. HRS-DEC-001 stays open.
- Software company: assign and complete a task.
- Multi-business tenant: each business completes its own first operation.

## Blocked onboarding outcomes

| Condition | Expected outcome |
| --- | --- |
| Customer Disabled | Setup and operation stop. Records remain |
| Administrator still Invited | Workspace configuration is unavailable |
| Business type missing | Workspace setup does not start |
| Module not entitled | Selection is refused and the missing entitlement is named |
| Required dependency missing | Activation is blocked and the dependency is named |
| Required master data missing | Workspace stays Blocked |
| Template still draft | Customer cannot select it |

## What this blueprint does not do

It does not choose a legal hierarchy, a commercial package, a database, or an identity architecture. It does not approve the provisional demonstration defaults as requirements.
