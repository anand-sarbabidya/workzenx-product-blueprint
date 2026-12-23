# Configurable solution builder blueprint

Date: 2026-12-23
Status: Functional builder. Not a commercial package and not an application design.
Track: A4 and A5.
Canonical placement: MOD-057, MOD-050, MOD-049. Reuses canonical module identifiers. Does not add modules.

## Purpose

The solution builder is the functional path a tenant administrator uses to turn entitlement and templates into an activatable workspace. It sits between template selection and the first operational workflow.

## Builder steps

1. Show the customer entitlement.
2. Show the business unit and business type.
3. Offer an industry template, a workspace template, or an empty start.
4. Preview the proposed systems, modules, submodules, and features.
5. Let the administrator change selections that entitlement allows.
6. Resolve mandatory dependencies.
7. Provision or confirm shared services.
8. Collect required master data.
9. Select workflow templates and role templates.
10. Record business policies that the selected modules need.
11. Run readiness checks.
12. Activate the workspace.

## Selection rules

| Rule | Behavior |
| --- | --- |
| Entitlement | A module the customer is not entitled to is visible as unavailable, or hidden, according to later presentation policy. It cannot be selected |
| Module activation scope | Activation is recorded against the workspace and business. Whether the commercial grant is tenant-wide or business-specific remains MBD-009 |
| Dependency | A selected module lists required dependencies. Activation waits until each required dependency is selected or already active |
| Optional module | An optional module stays inactive and does not block the main cycle |
| Standalone | Attendance can be activated without Hotel PMS, payroll, tasks, or full HRM. Tasks can be activated without attendance |
| Shared master data | A shared master-data need does not force purchase of another business module |
| Inactive module | An operational screen does not offer actions that belong only to an inactive module |

## Representative builder results

| Customer configuration | Required selection | Must stay inactive unless chosen | First operation after activation |
| --- | --- | --- | --- |
| Attendance-only | MOD-031 and shared services | Hotel, restaurant, payroll, tasks | Employee clocks time. WF-00012, WF-00013 |
| Standalone restaurant | MOD-017 and MOD-018, outlet master data | Hotel modules | Open and settle a check |
| Hotel | MOD-002, MOD-003, MOD-004, MOD-005, MOD-006 | Restaurant modules | Create a reservation or check in an arriving guest |
| Software company | MOD-023, and MOD-024 or MOD-025 if selected | Hotel and restaurant modules | Create and assign a task |
| Hotel, restaurant, and software company in one tenant | Three business units, each with its own workspace | Modules of one business do not appear in another business workspace | Each business completes its own first operation |
| Existing customer adding a business or module | New business unit or additional module on an existing workspace | Existing workspaces stay on their current configuration | New business or module completes its own readiness check |

## Dependency validation examples

- Restaurant service needs business context. DEP-0095.
- Attendance needs identity, roles, tenant structure, and entitlement. DEP-0001 through DEP-0004.
- Task assignment needs identity, roles, and business context. DEP-0006 through DEP-0008.
- Configurable Workflow Management needs the shared execution service. DEP-0010.
- A guest folio needs a stay. DEP-0048. This applies only after hotel modules are active.

## Blocked builder states

- Entitlement missing.
- Mandatory dependency missing or not entitled.
- Required master data missing.
- No Active administrator for the workspace.
- Customer or tenant suspended.
- Template still in draft.

## Recovery

The administrator can return to selection, add the missing dependency, complete master data, or cancel the unactivated workspace. Canceling an unactivated workspace does not remove the tenant or the business unit.

## Outcome

The builder produces an Active workspace, or a Blocked workspace with a named reason. It does not start the operational workflow itself.
