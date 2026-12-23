# Consolidated proposed management system catalog

Date: 2026-12-23
Status: Proposed catalog for review. Not a commercial package and not a taxonomy change.
Canonical modules remain the historical identifiers.

## Layers

| Layer | Meaning |
| --- | --- |
| Industry template | A reusable starting selection for a business type. Not the live workspace. |
| Management solution | A customer-facing grouping of related modules. |
| Configurable solution bundle | A proposed bundle that can be selected as a set. MOD-001 is the only historical industry solution bundle. A restaurant bundle is not added while HRS-DEC-011 is open. |
| Independently selectable module | A module that can complete its main cycle without unrelated management systems. |
| Dependent module | A module that needs another business module for its main cycle. |
| Shared platform service | Required platform capability. Not a purchased business module. |
| External integration | A connection whose result must be recorded. |
| Business-specific configuration | Policies, roles, master data, and workflow choices on one workspace. |

## Proposed management solutions

| Solution | Modules | Standalone reading |
| --- | --- | --- |
| Platform administration | MOD-048 through MOD-059 | Always available as shared services after tenant provisioning. |
| Workforce | MOD-029, MOD-031, MOD-032, MOD-033, MOD-034 | Each workforce module can be selected on its own. Attendance does not require the others. |
| Hospitality | MOD-001 as coordinator, plus MOD-002, MOD-003, MOD-004, MOD-005, MOD-006, MOD-026 | A hotel stay needs the lodging modules required by the stay cycle. Restaurant modules stay optional. |
| Restaurant | MOD-017, MOD-018, MOD-019 | POS can settle a check without hotel modules. Restaurant management is not yet named as a bundle. |
| Work management | MOD-023, MOD-024, MOD-025 | Tasks can operate without projects or configurable workflows. |
| Enterprise operations | MOD-013, MOD-027, MOD-036, MOD-037, MOD-038, MOD-041, MOD-042 | Each can be selected without hospitality or restaurant modules. |
| Distribution and guest services | MOD-007 through MOD-012, MOD-014 through MOD-016 | Retained. Detailed specification is on the backlog. |
| Other retained modules | MOD-020, MOD-021, MOD-022, MOD-028, MOD-030, MOD-035, MOD-039, MOD-040, MOD-043 through MOD-047 | Retained. Not required for the priority prototype scenarios. |

## Proposed industry templates

These are starting selections, not required defaults. MBD-010 remains open.

| Template | Starting modules | Must not force |
| --- | --- | --- |
| Attendance-only | MOD-031 | Hospitality, restaurant, payroll, projects, full HR |
| Hotel | MOD-002, MOD-003, MOD-004, MOD-005, MOD-006 | Restaurant, channel, workforce |
| Restaurant | MOD-017, MOD-018 | Hotel, inventory, workforce |
| Software company | MOD-023, with MOD-024 optional | Hotel and restaurant |
| Empty workspace | Shared services only until modules are chosen | Any business module |

## Reuse rule

The same module is reused across industries. Attendance, tasks, inventory, maintenance, and accounting are not duplicated for hotels, restaurants, or software companies. Industry templates change the starting selection and the business policies. They do not create a second copy of the module.
