# Module dependency and functional ownership matrix

Date: 2026-12-22
Status: Preliminary. Not a technical architecture.

Each discovered capability has one primary functional owner in the traceability dataset. Cross-references do not duplicate specifications.

| Module | Depends on | Ownership note |
| --- | --- | --- |
| R3M-001 | R3M-003, R3M-002, R3M-004, R3M-005 | PMS coordinates stay modules and does not erase their ownership. |
| R3M-003 | R3M-002, R3S-020, R3S-007 | A reservation needs availability, a customer record, and a rate. |
| R3M-004 | R3M-003, R3M-002, R3M-005 | Check-in and night audit depend on the reservation, room, and folio. |
| R3M-005 | R3M-039, R3V-011 | Folio settlement depends on payment management and payment integration. |
| R3M-006 | R3M-002, R3V-007 | Housekeeping uses room status and may depend on PMS synchronization. |
| R3M-007 | R3M-002, R3V-007 | Channel management depends on inventory and channel connections. |
| R3M-009 | R3M-002, R3M-010 | Central reservations depend on inventory and rates. |
| R3M-010 | R3M-002, R3V-007 | Price upload depends on a connected property or channel system. |
| R3M-013 | R3V-010, R3V-002 | CRM depends on master-data policy and permissions. |
| R3M-023 | R3V-002, R3V-005, R3V-004 | Task management uses permissions, notifications, and optional shared workflow runtime. |
| R3M-024 | R3M-023, R3M-025 | Projects use work items and may use configurable workflows. |
| R3M-025 | R3V-004, R3V-006 | Workflow management uses runtime and version history. |
| R3M-026 | R3M-023, R3M-002 | Hotel requests may reuse task concepts and room context. |
| R3M-027 | R3M-028, R3M-023 | Maintenance uses assets and work assignment. |
| R3M-031 | R3M-029 | Attendance depends on employee identity. |
| R3M-032 | R3M-029, R3M-033 | Leave depends on employees and affects schedules. |
| R3M-033 | R3M-029, R3M-032 | Scheduling depends on employees and leave. |
| R3M-034 | R3M-031, R3M-029 | Payroll depends on approved time and employee records. |
| R3M-036 | R3M-005, R3V-009 | Accounting may consume folio and operational feeds. |
| R3M-039 | R3V-011 | Payment management depends on payment integration. |
| R3M-041 | R3V-004, R3M-036 | Procurement uses approvals and accounting. |
| R3M-042 | R3M-041 | Inventory depends on purchasing and receiving where those processes exist. |

Primary ownership counts by module or shared service:

| Owner | Capabilities |
| --- | --- |
| R3M-001 | 1 |
| R3M-002 | 20 |
| R3M-003 | 22 |
| R3M-004 | 33 |
| R3M-005 | 22 |
| R3M-006 | 22 |
| R3M-007 | 5 |
| R3M-008 | 2 |
| R3M-009 | 2 |
| R3M-010 | 3 |
| R3M-011 | 2 |
| R3M-012 | 3 |
| R3M-013 | 4 |
| R3M-014 | 2 |
| R3M-015 | 4 |
| R3M-016 | 1 |
| R3M-018 | 2 |
| R3M-019 | 1 |
| R3M-020 | 1 |
| R3M-021 | 2 |
| R3M-022 | 2 |
| R3M-023 | 20 |
| R3M-024 | 7 |
| R3M-025 | 7 |
| R3M-026 | 8 |
| R3M-027 | 9 |
| R3M-028 | 1 |
| R3M-029 | 4 |
| R3M-030 | 1 |
| R3M-031 | 7 |
| R3M-032 | 4 |
| R3M-033 | 5 |
| R3M-034 | 4 |
| R3M-035 | 1 |
| R3M-036 | 3 |
| R3M-037 | 1 |
| R3M-038 | 2 |
| R3M-039 | 3 |
| R3M-040 | 4 |
| R3M-041 | 5 |
| R3M-042 | 2 |
| R3M-043 | 1 |
| R3M-044 | 1 |
| R3M-045 | 5 |
| R3M-046 | 2 |
| R3V-001 | 3 |
| R3V-002 | 4 |
| R3V-003 | 9 |
| R3V-006 | 1 |
| R3V-007 | 4 |
| R3V-008 | 2 |
| R3V-010 | 3 |
| R3V-012 | 2 |
