# Interactive HTML information architecture

Date: 2026-12-23
Status: Plan only. The HTML prototype is not built in this tranche.
The stakeholder reference was re-examined for principles. Its design, code, labels, sample workflows, and manager-can-do-everything rule are not adopted.

## Principles retained, with an original treatment

- A scenario starts from a visible trigger and ends with a business outcome.
- The current state, next actor, and next action stay visible.
- A block names the reason and the recovery.
- Role switching and business switching change what the reviewer can do.
- Sources open on demand.
- Daily operation stays separate from administration.
- The workspace changes when the business configuration changes.
- Simulation limits stay visible.

## What the prototype is

A simulated workzenX application. The reviewer configures a customer, activates a workspace, switches role and business, and completes operating cycles. It is not a slide deck and not the research portal.

Fictional records only. No live system is contacted.

## Primary areas

### 1. Platform administration

For Platform Superadmin.

- Catalog of management systems, modules, submodules, and feature eligibility.
- Dependency rules.
- Industry and workspace templates, with draft and published versions.
- Customer register, entitlement, and tenant lifecycle.
- Audit of catalog and entitlement changes.

### 2. Customer setup

For tenant administrator.

- Company profile.
- Tenant status.
- Legal entity record, shown as distinct and not finalized.
- Business units and business types.
- Branches and locations.
- User invitations and activation.
- Membership and roles.

### 3. Solution builder

- Template selection and preview.
- Empty start.
- System, module, and eligible submodule selection.
- Entitlement and dependency validation.
- Shared-service confirmation.
- Master data, workflow templates, roles, and policies.
- Readiness checks and activation.

### 4. Business workspace

Generated from the activated configuration.

- Home attention list for the current role.
- Only activated modules appear as operations.
- Role-specific actions.
- Scenario execution with state, block, and recovery.
- Business switcher.
- Reports and audit for the current business.

### 5. Catalog and explanation

Available from any capability, not as the home screen.

- Wider functional catalog, including modules that are not simulated.
- Specification status: interactive, navigable, future, backlog, or open decision.
- Research-backed business problem, on demand.
- Source reference, on demand.
- Open decision and provisional assumption labels.

## Navigation rules

- The header always names the current area, tenant, business, workspace, and role.
- Platform administration is unavailable to a business employee.
- A workspace that is not Active has no operating actions.
- Switching business replaces the operational modules with that business’s activated set.
- Inactive modules are absent from operational navigation. They may appear in the catalog browser as not activated.
- Mobile layout keeps the current business, role, and next action reachable. Setup tables may scroll. Operating actions remain on the first screen.

## Generated workspace rule

The workspace is produced from the customer’s selection.

Example: attendance-only shows clock, exceptions, and timesheet approval. It does not show rooms, checks, payroll, or projects.

Example: a hotel workspace shows the lodging modules selected for that property. Restaurant actions appear only if that hotel business activated them.

Example: switching from the hotel business to the software-company business removes lodging actions and shows tasks.

## Role views

Planned roles for switching: Platform Superadmin, tenant administrator, business administrator, manager, supervisor, employee, and approver. A role sees only permitted actions. Role switching is a simulation control. It is not authentication.

## State and recovery presentation

Each interactive record shows state, owner, block reason, and recovery action. Audit lines are available for invitation, activation, dependency block, refused access, and completed operation.

## Original interface direction

Clear structure, readable type, restrained color, and short operational language. Management can follow the journey. Analysts and QA can open identifiers and expected outcomes. Developers can open ownership and dependency notes. The visual system is new. It does not reuse the reference layout, colors, or sample data.

## Out of scope for the information architecture

Pricing, live integrations, production navigation, and database structure.
