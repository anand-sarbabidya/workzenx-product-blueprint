# Shared platform services catalog

Date: 2026-12-22
Status: Provisional. Not approved.

Shared services are functional platform capabilities. They are not omitted because they may not be sold alone.

| Provisional service | Purpose | Used by | Evidence | Open question |
| --- | --- | --- | --- | --- |
| P3S-045 Organization structure | Represent tenant, business, legal entity, and unit membership. | All modules | Competitor hierarchies differ. Stakeholder requirement. | MBD-001 to MBD-003 |
| P3S-046 Workflow definition and execution | Hold multiple workflow definitions and instances. | Tasks, approvals, outlet and property processes | Process Street, Jira, HubSpot | MBD-006, MBD-007 |
| P3S-047 Approvals, escalation, and SLA | Route approvals and overdue work. | Expenses, purchasing, tasks | Expense send-back; Quore escalation | SLA configuration not fully examined |
| P3S-048 Roles and permissions | Scope access by role and business. | All modules | ALICE, Quore, HubSpot, MaintainX | MBD-004 |
| P3S-049 Notifications | Deliver task and escalation notices. | Service operations, workflow | Quore and ALICE | Staff-alert devices remain specialist |
| P3S-050 Audit and version history | Record changes and workflow versions. | Workflow, finance, configuration | Process Street version control | Which records require versioning |
| P3S-051 Integration gateway | Connect external systems. | Distribution, payments, RMS, guest technology | OHIP sequence; Boomi | Tenant versus environment isolation |
| P3S-052 Reporting | Produce business and consolidated reports. | Finance, operations, portfolio users | ProfitSword; portfolio overviews | MBD-008 |
| P3S-012 Customer profiles | Share or isolate customer master data. Listed here because other modules depend on it. It remains a guest-relationship submodule in the functional hierarchy. | Stay, CRM, loyalty, outlets | OPERA, Revinate, SevenRooms | MBD-005 |
| P3V-001 Payment service | Authorize and record payment. This provisional service identifier is not a module or feature ID. | Folio, POS, booking | Apaleo Pay | Whether payment is only a shared service |

Proposed innovation: business-specific module activation on top of these shared services. Stakeholder-requested. Not approved. MBD-009.
