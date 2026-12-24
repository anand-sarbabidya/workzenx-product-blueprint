# Configurable solution builder specification

Date: 2026-12-24
Status: Functional specification for review. Not a commercial package and not an application design.
Canonical placement: MOD-057, MOD-050, MOD-048, MOD-049, MOD-025.

## Separation that must remain visible

| Control | Question | Record |
| --- | --- | --- |
| Platform catalog availability | Does the platform publish this module, submodule, or feature? | Platform catalog |
| Customer commercial entitlement | May this customer use it? | Commercial entitlement |
| Account activation | May this person sign in? | User account |
| Business-level module activation | Is the module turned on for this operating context? | Module activation. MBD-009 open |
| Workspace membership | Is this person a member of this workspace? | Workspace membership |
| Role permission | May this member perform this action in this scope? | Role grant and PDF permission code |
| Submodule and feature configuration | Which eligible parts and settings are on? | Customer configuration |

A later control cannot repair an earlier failure. A role cannot grant an inactive module. A membership cannot grant an unentitled module.

## Stage 1. SaaS configuration

Actor: System Super Admin. Scope SYSTEM.
Screens: module catalog, template publication, platform users.
Fields: catalog identifier, name, parent, publication state, dependency declarations.
Rules: publish a submodule only with its module. Retire without deleting customer history.
Status: draft, published, retired.
Authorization: platform authority only. PX-DEC-004 second reviewer remains open.

## Stage 2. Company setup

Actor: System Super Admin provisions the tenant. Company Admin completes company setup.
Screens: tenant provisioning, company setup, sites and location hierarchy.
Fields: tenant name and status; company name; site code, name, timezone, currency, address, location tree, active.
Rules: tenant, company, legal entity, business, branch, and workspace stay distinct while MBD-001 to MBD-003 are open.
Validation: site code unique in the tenant. Location tree has no cycles.
One tenant may create more than one business. Each business can later receive a different configuration.

## Stage 3. User activation

Actor: Company Admin, then the invited person.
Screens: users, invitation, activation.
Fields: the user access fields.
States: Created, Invited, Invitation expired, Active, Recovery, Locked, Suspended, Deactivated.
Rules: invited users cannot operate. Employee record may exist before invitation.
Authorization: `core.user.create` and `core.role.manage`.

## Stage 4. Workspace template setup

Actor: business administrator.
Screens: template preview, empty start, readiness.
Fields: industry template, workspace template, template version, business type.
Rules: templates are optional starting points. MBD-010. A template does not skip entitlement. Preview does not create operational records.
One tenant example: Northline may run an attendance-only business and a hotel business. The hotel workspace can activate rooms and housekeeping. The attendance workspace can activate MOD-031 without hotel modules.

## Stage 5. Module and submodule configuration

Screens: module configuration, submodule selection, feature configuration, policies.
Rules: unentitled modules cannot be selected. A submodule requires its module. Optional modules stay off until selected. Dependencies are resolved explicitly. An inactive optional module does not block a standalone path.
Eligible standalone examples preserved from Stage 7: attendance, leave, scheduling, tasks, housekeeping with a minimum room list, maintenance with an optional asset register, inventory, and point of sale.
Housekeeping PDF activities that need rooms still need a room list. They do not need payroll or meetings.

## Stage 6. Employee and role assignment

Screens: employees, roles and permissions, workspace membership.
Fields: employee fields, role, scope type, scope targets.
Rules: assign only grantable roles. Scope targets required for TEAM, DEPARTMENT, or SITE. Approval authority is separate from execution.
Authorization: workforce and role permissions. Five controls evaluated before the first operational action.

## Stage 7. Business operation

Screens: the actor dashboards and activities in the actor catalog.
Rules: inactive modules are absent from navigation and refused by the server. Historical records remain visible to authorized reviewers. PX-DEC-007 remains open for the full retention set.
Example: the attendance-only business clocks, corrects, and approves without enabling housekeeping. The hotel business assigns rooms, records linen and amenities, inspects, and raises facility issues.

## Stage 8. Reporting and audit

Screens: actor reports, audit review, export.
Rules: reports follow business and site scope. Consolidated reporting needs an explicit grant. MBD-008. Configuration changes, activation, role grants, and operational decisions are auditable.

## Validation across stages

- Cannot activate a workspace with a missing mandatory dependency.
- Cannot enable an integration before a successful test.
- Cannot treat an industry template as a locked package.
- Cannot hide the difference between catalog availability and customer entitlement.
