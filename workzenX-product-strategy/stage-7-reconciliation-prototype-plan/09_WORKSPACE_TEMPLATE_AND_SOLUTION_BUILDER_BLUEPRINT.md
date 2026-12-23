# Workspace template and solution builder blueprint

Date: 2026-12-23
Status: Functional configuration experience for review. Not a commercial package and not an application design.
Canonical placement: MOD-057, MOD-050, MOD-049, MOD-025. MBD-007, MBD-009, and MBD-010 remain open.

## Records

| Record | Meaning |
| --- | --- |
| Industry template | Reusable starting selection for a business type |
| Workspace template | Reusable configuration of modules, roles, workflows, and readiness checks |
| Workspace instance | The live configuration of one business |
| Template version | The published edition used to create or last upgrade the instance |

A project workspace, FEAT-00102, is not this workspace instance.

## Builder sequence

1. Show customer entitlement.
2. Show the business unit and business type.
3. Offer an industry template, a workspace template, or an empty start.
4. Preview systems, modules, eligible submodules, features, dependencies, roles, workflows, and required master data.
5. Allow changes that entitlement permits.
6. Resolve mandatory dependencies. Do not activate an unentitled dependency silently.
7. Confirm shared services for the tenant.
8. Collect workspace master data.
9. Select workflow templates and role templates.
10. Record business policies required by the selected modules.
11. Run readiness checks.
12. Activate the workspace.

Preview does not create operational records. Activation is a separate action.

## Selection rules

- An unentitled module cannot be selected.
- A submodule cannot be selected without its module.
- An ineligible feature is not offered.
- An optional module stays off until selected.
- Attendance can be selected without hotel, restaurant, payroll, or project modules.
- A shared master-data need does not force another business module.
- Activation scope is shown as a workspace setting. Whether the commercial grant is tenant-wide or business-specific remains MBD-009.

## Master data by configuration

| Configuration | Required before activation |
| --- | --- |
| Attendance-only | Business context. Minimum employee record, pending WFM-DEC-002 |
| Restaurant | Outlet and at least one menu item for POS |
| Hotel | Property, room list, and guest identity basis |
| Software company | Business membership for at least one eligible assignee |
| Inventory | Storeroom or site |

## Policies

Policies are stored on the workspace instance. Open decisions stay visible as alternatives.

| Policy | Provisional demonstration treatment |
| --- | --- |
| Arrival readiness | Show both hard block and authorized continuation. Do not mark either as approved. HRS-DEC-001 |
| Inspection before release | Show inspection as a property setting. HRS-DEC-003 |
| Leave-to-shift decision | Show the decision only if scheduling is active, and label it provisional. WFM-DEC-004 |
| Stock reduction timing | Show the configured point. Do not approve one timing. HRS-DEC-006 |
| Restaurant close override | Show override as an optional policy. HRS-DEC-005 |
| Invitation window | Show expiry as configurable. Do not require a specific window. PX-DEC-001 |

## Readiness checks

Activation is blocked until:

- An Active administrator can manage the workspace.
- The business unit and business type exist.
- Selected modules are entitled and dependencies are resolved.
- Required master data is present.
- Required shared services are available.
- At least one Active user can administer the workspace.
- Blocking setup decisions are recorded. Open decisions that do not prevent a safe demonstration stay labeled open.

## Workspace states

Empty, Previewed, Configuring, Blocked, Ready, Active, Upgrading, Inactive.

Only Active allows the first operational workflow. Inactive stops new work and retains records.

## Activation result

The Active workspace lists only its activated modules. Navigation, dashboards, and actions are generated from that list. An inactive module does not appear as available operational functionality.

The catalog browser may still show the wider workzenX catalog as specification. Specification visibility is not operational availability.

## Change after activation

Adding a module repeats entitlement and dependency checks. Removing a module names dependents and retains history. A new global template version does not change the instance until an authorized upgrade is previewed and accepted. A running workflow stays on its started version.

## Generated workspace examples

| Selection | Operational workspace contains | Operational workspace does not contain |
| --- | --- | --- |
| Attendance-only | Clock, exceptions, timesheet approval | Hotel rooms, restaurant checks, payroll, projects |
| Restaurant | Outlet checks, and kitchen if MOD-017 is selected | Hotel front desk |
| Hotel | Reservation, rooms, front desk, housekeeping as selected | Restaurant, unless selected |
| Software company | Tasks, and projects or workflows if selected | Hotel and restaurant |
| Three businesses | Only the current business workspace | Modules belonging to the other businesses |
