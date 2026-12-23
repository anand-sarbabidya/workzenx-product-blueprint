# Standalone and integrated module assessment

Date: 2026-12-23
Status: Functional configuration examples. Not commercial packages and not pricing.
Shared services in every configuration: MOD-048, MOD-049, MOD-050, MOD-052, MOD-053, and MOD-057. Other shared services are used when the selected modules need them.

A configuration is usable only if the customer can finish its first operational cycle without opening an inactive module.

## Classification of proposed capabilities

| Capability | Classification | Reason |
| --- | --- | --- |
| Platform catalog and tenant lifecycle | Shared platform service | MOD-050 and MOD-057 |
| Identity, roles, audit, notifications | Shared platform service | MOD-048, MOD-049, MOD-053, MOD-052 |
| Industry template | Configurable industry bundle input | Starting selection, not the live workspace |
| Workspace instance | Business-specific configuration | Customer-specific operating record |
| Attendance MOD-031 | Independent module | Can operate without hotel, payroll, tasks, or full HRM |
| Restaurant MOD-017 and POS MOD-018 | Independent or dependent as already classified | Restaurant needs business context. DEP-0095 |
| Hotel stay modules | Industry solution and dependent components as already classified | MOD-001 coordinates lodging modules |
| Task Management MOD-023 | Independent module | Can operate without attendance or hotel |
| Project Management MOD-024 | Independent module | Can operate without Hotel PMS |
| Configurable Workflow MOD-025 | Independent module | Optional for basic tasks |
| Shared workflow runtime MOD-051 | Shared platform service | Used after publication |
| Inventory MOD-042 | Independent module | Can operate without procurement |
| Procurement MOD-041 | Independent module | Receipt into stock needs inventory if stock is tracked |
| Accounting MOD-036 | Independent module | Can operate without Hotel PMS |
| Payment MOD-039 | Dependent module | Records business payments |
| Payment integration MOD-058 | Shared platform service | Connects a provider |
| CRM MOD-013 | Independent module | Not required for first operation |
| Maintenance MOD-027 | Independent module | Work order does not own hotel room state |
| Asset MOD-028 | Candidate requiring additional evidence | Register not fully examined |
| Reporting MOD-056 | Shared platform service | Business-scoped by default |
| External payment, channel, or identity provider | External integration | Result must be recorded |

## Configuration 1. Attendance-only

| Field | Record |
| --- | --- |
| Selected systems | Workforce attendance |
| Modules | MOD-031. Minimum local employee record if MOD-029 is inactive |
| Mandatory dependencies | DEP-0001 through DEP-0004 |
| Optional | MOD-029, MOD-032, MOD-033, MOD-034, MOD-023 |
| First operation | Active employee clocks time |
| Inactive | Hotel, restaurant, project, inventory |

## Configuration 2. Standalone restaurant

| Field | Record |
| --- | --- |
| Selected systems | Restaurant service |
| Modules | MOD-017 and MOD-018 |
| Mandatory dependencies | Business and outlet context. DEP-0095 |
| Optional | MOD-019, MOD-042, MOD-041, MOD-039, workforce |
| First operation | Open, send if used, and settle a check |
| Inactive | Hotel modules |

## Configuration 3. Hotel

| Field | Record |
| --- | --- |
| Selected systems | Lodging stay operations |
| Modules | MOD-002, MOD-003, MOD-004, MOD-005, MOD-006 |
| Mandatory dependencies | Property, room, and reservation guest identity |
| Optional | Channel, restaurant, maintenance, workforce |
| First operation | Create a reservation or check in an arriving guest under the property readiness rule |
| Inactive | Restaurant modules unless selected |

## Configuration 4. Software company

| Field | Record |
| --- | --- |
| Selected systems | Work management |
| Modules | MOD-023. MOD-024 and MOD-025 if selected |
| Mandatory dependencies | DEP-0006 through DEP-0008. DEP-0010 if workflows are published |
| Optional | CRM, attendance |
| First operation | Create and assign a task to an eligible member |
| Inactive | Hotel and restaurant modules |

## Configuration 5. One tenant with hotel, restaurant, and software company

| Field | Record |
| --- | --- |
| Selected systems | Three business units |
| Modules | Each business activates only its own modules |
| Mandatory dependencies | Separate business context for each workspace |
| Optional | Shared CRM or inventory, only if MBD-005 later allows the shared record |
| First operation | Each business completes its own first operation |
| Open | MBD-002, MBD-003, MBD-004, MBD-005, MBD-009, HRS-DEC-008 |

## Configuration 6. Existing customer adding a business or module

| Field | Record |
| --- | --- |
| Selected systems | Existing active tenant |
| Change | New business unit, or an additional module on an existing workspace |
| Mandatory dependencies | Entitlement, dependency check, and readiness for the new scope |
| First operation | The new business or module completes its first cycle |
| Unchanged | Existing workspaces keep their current template version and records |

## Integrated handoffs

Integration is optional. When both sides are active:

- Restaurant room charge still requires an eligible in-house stay. Accepted hospitality finding.
- Purchase receipt can increase inventory. PX-SRC-007.
- Maintenance completion does not release a hotel room.
- A workflow or task can carry a handoff notice. The owning module completes the business record.
