# Platform and company administration

## System Super Admin

Purpose: platform owner. Scope: SYSTEM. The actor provisions tenants, reviews plans, catalog, platform users, system health, feature flags, global integration monitoring, and security or audit.

Dashboard metrics: tenants by status, subscriptions and plans, module adoption, platform and API usage, integration health, system and security alerts.

Journey: sign in, resolve platform context, open the exception, perform the permitted action, server validates, commit, audit, refresh.

Research addition: platform catalog publication and customer activation are specified in Stage 6. Plans, feature flags, and system health remain original requirements without field tables.

## Company Admin.1 Create user and access

1. Actor: Company Admin.
2. Workspace: customer administration workspace.
3. Objective: give a person a login, roles, and a data scope, and invite that person.
4. Trigger: a new starter or a role change.
5. Preconditions: actor is active; actor holds `core.user.create` and, for roles, `core.role.manage`; target tenant is the actor's tenant.
6. Modules: MOD-048, MOD-049.
7. Permission: `core.user.create`, `core.role.manage`, plus scope.
8. Screen: Users, JSON form.
9. Fields: email, display name, employee link, roles, scope type, scope targets, status, send invite.
10. Types: email, text, remote select, multi-select, select, workflow, switch.
11. Required: email, display name, roles, scope type, status. Scope targets required when scope is not company-wide.
12. Defaults: send invite may be off. Status follows the invitation path.
13. Validation: normalize email; employee belongs to tenant; only grantable roles; SYSTEM scope rejected for this actor.
14. Actions: create, invite, suspend where authorized.
15. Transitions: Created to Invited to Active. Direct Active without activation is invalid.
16. Rules: employee and user stay separate. Five access controls remain separate.
17. Approval: none for ordinary invitation unless a later policy requires it.
18. Exceptions: duplicate email, ungrantable role, employee in another tenant.
19. Recovery: correct the field, or resend an expired invitation as a distinct action.
20. Handoffs: invitation notice through MOD-052. Delivery failure does not activate the user.
21. Success: user exists in Invited or the authorized created state, with roles and scope recorded.
22. Audit: creator, roles, scope, invitation.
23. Reporting: active users count.
24. API: [../08_API_FUNCTIONAL_CONTRACTS/01_USER_ACCESS.md](../08_API_FUNCTIONAL_CONTRACTS/01_USER_ACCESS.md).
25. Acceptance: unauthorized role grant is refused; cross-tenant employee link is refused; invitation is audited.
26. Traceability: PDF pages 5–6; ORG rows for Company Admin.1; MOD-048 and MOD-049.
27. Research: Stage 6 invitation lifecycle; Stage 7 five controls. Original permission codes and scope fields added back.

## Company Admin.2 Configure site and location

1. Actor: Company Admin.
2. Workspace: organization settings.
3. Objective: create a site that attendance, housekeeping, and facility can use, with a location tree.
4. Trigger: a new property, branch, or location.
5. Preconditions: `core.tenant.configure`; business exists.
6. Modules: MOD-050.
7. Permission: `core.tenant.configure`.
8. Screen: JSON form and tree.
9. Fields: site code, name, timezone, currency, address, parent location, location type, active.
10. Types: text, select, textarea, tree select, switch.
11. Required: site code, name, timezone, active. Location fields conditional when building the tree.
12. Defaults: active on.
13. Validation: unique site code; IANA timezone; no location cycle.
14. Actions: create site, add child location, deactivate.
15. Transitions: active to inactive. Inactive rejects new transactions.
16. Rules: site belongs to one business. MBD-003 nesting remains open.
17. Approval: none specified.
18. Exceptions: duplicate code, cycle, timezone invalid.
19. Recovery: correct and resubmit. Conflict requires refresh.
20. Handoffs: departments and teams, then module configuration, as the PDF workflow states.
21. Success: site is available to permitted operational modules.
22. Audit: site and hierarchy changes.
23. Reporting: sites and properties count.
24. API: site contract.
25. Acceptance: duplicate code refused; inactive site cannot receive a new clock event.
26. Traceability: PDF pages 6–7; MOD-050.
27. Research: organization structure distinguished business and branch. PDF site fields restored.

## Company Admin supervision

Sidebar preserved: company setup, sites, users, roles, employees, module configuration, approval rules, integrations, reports, audit. Module configuration must keep entitlement, activation, membership, and permission separate. See the solution builder specification.
