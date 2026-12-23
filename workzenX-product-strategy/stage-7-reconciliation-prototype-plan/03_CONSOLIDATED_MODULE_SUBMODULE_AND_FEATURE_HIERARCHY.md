# Consolidated module, submodule, and feature hierarchy

Date: 2026-12-23
Status: Proposed hierarchy. Historical identifiers are preserved.
Full feature list: [01_HISTORICAL_TO_REVISED_FUNCTIONAL_CROSSWALK.csv](01_HISTORICAL_TO_REVISED_FUNCTIONAL_CROSSWALK.csv)

## Hierarchy rules

- A submodule belongs to one canonical module.
- A feature belongs to one submodule and one owning module.
- A workspace activates modules and eligible submodules. It does not activate an unrelated management solution.
- Shared services are provisioned for the tenant. They are not selected as business modules.
- Proposed additions are listed separately and have no canonical identifier yet.

## Shared platform services

| Service | Submodule | Role |
| --- | --- | --- |
| MOD-048 Identity and access | SUB-0072 | Sign-in, invitation, account lifecycle |
| MOD-049 Roles and permissions | SUB-0073 | Tenant and business roles |
| MOD-050 Tenant and organization structure | SUB-0074 | Company, tenant, legal entity, business unit, branch, workspace |
| MOD-051 Shared workflow execution | SUB-0075 | Runs published workflows |
| MOD-052 Notifications | SUB-0076 | Operational and invitation notices |
| MOD-053 Audit and change history | SUB-0077 | Protected change history |
| MOD-054 Integration gateway | SUB-0078 | External exchange |
| MOD-055 Import and export | SUB-0079 | File exchange |
| MOD-056 Reporting services | SUB-0080 | Business-scoped reports |
| MOD-057 Master data and configuration | SUB-0081 | Entitlement, activation, templates, master data |
| MOD-058 Payment integration | SUB-0082 | Provider connection |
| MOD-059 Localization and mobile access | SUB-0083 | Language, currency, mobile |

## Independently selectable modules in the priority scope

| Module | Eligible submodules | Minimum records | Required shared services | Boundary |
| --- | --- | --- | --- | --- |
| MOD-031 Attendance | SUB-0046, SUB-0047 | Minimum employee record, pending confirmation | Identity, roles, tenant, notifications, audit, import, reporting, configuration | Clock, correct, approve. No payroll, hotel, restaurant, or project required |
| MOD-032 Leave | SUB-0048, SUB-0049 | Employee record, leave request | Same platform services | Approval can finish without scheduling. Shift decision is required only if scheduling is active and WFM-DEC-004 is accepted |
| MOD-033 Scheduling | SUB-0050, optional SUB-0051 | Employee eligibility, shift | Same platform services | Publish and cover shifts. Forecast stays optional |
| MOD-023 Tasks | SUB-0032, SUB-0033 | Task, business membership, active assignee | Identity, roles, tenant, notifications, audit, configuration | Assignment stays inside the owning business |
| MOD-024 Projects | SUB-0034, SUB-0035 | Project, members | Identity, tenant | Project can hold a minimum work record if tasks are inactive |
| MOD-018 Point of sale | SUB-0026 | Outlet, menu item, check | Identity, roles, tenant, configuration | Settle a check without hotel modules |
| MOD-017 Restaurant management | SUB-0025, SUB-0086 | Outlet, business context | Same | Kitchen path can remain unsettled if POS is inactive |
| MOD-003 Reservations | SUB-0005, SUB-0006, SUB-0007 | Guest, stay dates, availability basis | Tenant and configuration | Local availability if room management is absent |
| MOD-006 Housekeeping | SUB-0012, SUB-0013 | Room list, cleaning assignment | Tenant | Can use a minimum room list |
| MOD-042 Inventory | SUB-0064, SUB-0084 | Storeroom, stock record | Tenant | Counts and movements without procurement |
| MOD-041 Procurement | SUB-0062, SUB-0063 | Supplier, purchase order | Tenant | Receipt increases stock only if inventory is active |
| MOD-027 Maintenance | SUB-0040, SUB-0041 | Work order title | Tenant | Asset register optional |
| MOD-013 CRM | SUB-0020, SUB-0021 | Customer name or email | Tenant | Not required for first operation |
| MOD-036 Accounting | SUB-0055, SUB-0056, SUB-0085 | Business accounting context | Tenant | Operational charge does not post itself |

## Dependent modules in the priority scope

| Module | Depends on | Fallback if the dependency is absent |
| --- | --- | --- |
| MOD-004 Front desk | MOD-003 and MOD-002 | Check-in blocked |
| MOD-005 Folio | MOD-004 stay | Folio opening blocked |
| MOD-001 Hotel property management | Activated lodging modules only | Coordinates only what is active |
| MOD-025 Configurable workflow | MOD-051 | Published workflow execution blocked. Basic tasks still run |
| MOD-039 Payment management | Business payment context | Outlet can record local payment |
| MOD-026 Hotel service requests | Property context | Request blocked without property |

All 86 historical submodules, including those owned by backlog modules, remain attached to their canonical parent modules. The complete parent list is the submodule rows in the crosswalk register.

## Features

All 443 historical features remain. Their dispositions are in the crosswalk register. No feature is deleted because a neighboring module was not fully researched.

## Proposed additions, not yet canonical

| Proposal | Intended owner | Why it is not a new module |
| --- | --- | --- |
| Global management-system catalog | MOD-057 | Configuration, not a business module |
| Industry and workspace template versions | MOD-057 | Template records, not workspaces |
| Feature eligibility | MOD-057 | Eligibility is configuration |
| Five-control access evaluation | MOD-048, MOD-049, MOD-057 | Evaluation across existing services |
| Customer account status | MOD-050 | Customer status, separate from user status |
| Workspace instance and template version | MOD-050 and MOD-057 | Instance is customer-specific |
| Running workflow instance version | MOD-025 and MOD-051 | Instance stays on its started version |
