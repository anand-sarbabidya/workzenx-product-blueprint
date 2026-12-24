# Shared versus industry-specific capability map

Date: 2026-12-24
Status: Technical boundary map for review. Not an approved architecture.
Stage 13 is not started.

Shared services are reused. Industry modules keep their own records, rules, and workflows.

## Shared capabilities

| Capability | Shared owner | Used by | Must not be duplicated as |
| --- | --- | --- | --- |
| Identity and access | MOD-048 | Every operational module | A separate login system per industry |
| Commercial entitlement | MOD-057 | Every activated module | A license check hidden inside one business module |
| Module activation | MOD-057 | Every business | A hard-coded industry bundle as the only way to start |
| Workspace configuration | MOD-050 and MOD-057 | Every business | A fictional demonstration workspace as the product model |
| Employee and organization structure | MOD-050 and MOD-029 | Workforce and assignment modules | A separate person register inside each module, except a documented minimum local record |
| Configurable workflows | MOD-025 and MOD-051 | Modules that publish workflows | A second workflow engine inside each industry module |
| Approval and verification | MOD-051 and the owning module | Leave, attendance, procurement, tasks, maintenance, expenses | Approval permission treated as execution permission |
| Notifications | MOD-052 | Operational modules | A delivery failure reversing a committed transaction |
| Integration services | MOD-054 and MOD-058 | Modules that exchange external data | Each module calling external systems with its own unmanaged client |
| Data isolation | MOD-050 and the application boundary | Every tenant-owned record | A client-submitted company identifier used as authorization |
| Audit and reporting | MOD-053 and MOD-056 | Every protected change and scoped report | Reports that ignore business scope |
| Mobile and offline | MOD-059 | Modules with supported offline actions | Last-write-wins for corrections and approvals |
| Master data and configuration | MOD-057 | Catalog, templates, and customer settings | Customer edits of the platform catalog |

## Industry-specific capabilities

| Management system | Industry-owned logic | Record owner |
| --- | --- | --- |
| Hospitality | Stay, room status, folio, cleaning, inspection, room release | MOD-001 through MOD-006 |
| Restaurant and point of sale | Table service, kitchen ticket, check, settlement, daily close | MOD-017, MOD-018, MOD-019 |
| Project and task | Project delivery and work-item execution | MOD-024, MOD-023 |
| Workforce | Employee lifecycle, schedule, clock, leave, pay preparation | MOD-029 through MOD-034 |
| Inventory and procurement | Purchase, receipt, stock, consumption, reconciliation | MOD-041, MOD-042 |
| Facility and assets | Work order, verification, asset register | MOD-027, MOD-028 |
| Finance | Accounting documents, expenses, budgets, payments | MOD-036 through MOD-039 |
| Customer relationships | Profile, loyalty, communication, feedback | MOD-013 through MOD-016 |
| Other catalog systems | Channel, booking, spa, golf, events, membership, parking, access, sustainability, casino exchange | Their canonical modules |

## Boundary rule

A shared service may authorize, notify, audit, or transport a handoff. It does not become the owner of the industry record. Housekeeping does not own the room-release decision while HRS-DEC-003 is open. Point of sale does not own the kitchen ticket. Payroll does not own the clock event.

Minimum local records are allowed only where a canonical dependency already permits them, such as attendance without full HR, housekeeping without room management, or a work order without the asset register.
