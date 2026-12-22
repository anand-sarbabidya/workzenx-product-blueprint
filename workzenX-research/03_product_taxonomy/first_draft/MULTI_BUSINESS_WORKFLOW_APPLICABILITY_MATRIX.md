# Multi-business and workflow applicability matrix

Date: 2026-12-22
Status: Provisional. Does not resolve MBD-001 through MBD-010.

| Module | Applies inside one business | May differ by business type | Needs shared tenant service | Evidence limit |
| --- | --- | --- | --- | --- |
| P3M-001 Property operations | Yes, for lodging | Yes. Not applicable to a non-lodging business by default. | Profiles, permissions, payments | Hierarchy undecided |
| P3M-002 Distribution and booking | Yes | Yes | Integration, content | Chain versus tenant undecided |
| P3M-003 Revenue and market intelligence | Yes | Yes | Reporting | Property versus chain control open |
| P3M-004 Guest relationship and loyalty | Yes | Partly. Customer record may be shared. | Master data | MBD-005 |
| P3M-005 Service operations and tasks | Yes | Yes. Task types and statuses should be configurable. | Workflow, SLA, permissions | Cross-business assignment open |
| P3M-006 Outlet operations | Yes | Yes | Payments, reporting | Outlet versus business undecided |
| P3M-007 Sales, events, and groups | Yes | Yes | Documents, approvals | Group ownership open |
| P3M-008 Payments and settlement | Yes | Settlement rules may differ | Payment service, audit | Legal entity open |
| P3M-009 Finance, planning, and expense | Yes | Yes | Approvals, reporting | Consolidation versus isolation open |
| P3M-010 Procurement and inventory | Yes | Yes | Master data, workflow | Stock isolation open |
| P3M-011 Workforce | Yes | Roles may differ | Identity, permissions | MBD-004 |
| P3M-012 Learning and standards | Yes | Content may differ | Identity, reporting | Overview only |
| P3M-013 Guest technology and access | Yes, for lodging | Yes | Integration | Overview only |
| P3M-014 Facilities, energy, and sustainability | Yes | Partly | Tasks, reporting | Portfolio rules open |
| P3M-015 Demand generation | Yes | Yes | Content, integration | Overview only |
| P3M-016 Membership and specialist operations | Yes | Yes | Payments, integration | Casino evidence missing |
| Shared platform | No. Shared across businesses. | Configuration may differ. | Is the shared service | Tenant definition open |

Switching accounts or organizations is recorded as a different behavior from operating several businesses in one tenant.
