# Multi-business and workflow requirement coverage

Date: 2026-12-22
Tranche: B-2.XG
Status: Research coverage only. MBD-001 through MBD-010 remain unresolved.

The stakeholder requirement is that one tenant can operate multiple business types, and each business can have multiple independently configurable workflows. This matrix records what examined evidence supports and what it does not decide.

Switching between independent tenants, accounts, or subscriptions is not treated as multi-business operation inside one tenant.

| Requirement | Examined evidence | Limit | Decision status |
| --- | --- | --- | --- |
| Tenant and business-unit hierarchies | Dynamics 365, Odoo, Zoho People, Okta realms, and Deputy businesses were examined in earlier tranches. Revinate states group and property access in one guest-data product. | Competitor terms differ. No workzenX hierarchy is approved. | MBD-001, MBD-002, MBD-003 open |
| Multiple legal entities | Sage Intacct Planning describes a multi-entity company and Location dimension access. Dynamics legal entities were recorded earlier. | Planning access is not a workzenX legal-entity model. | MBD-002 and MBD-003 open |
| Employees in multiple business units | Quore assigns work by department, person, or Anyone, and visibility depends on title. Earlier workforce products document locations. | Cross-business employment rules were not established. | MBD-004 open |
| Cross-business task assignment | ALICE and Quore document assignment inside a hotel operation. No examined page established assignment across different business types in one tenant. | Absence of retrieved evidence is not evidence that competitors lack the function. | MBD-004 open |
| Business-specific module activation | Club Caddie says a course pays for selected modules. Okta application assignment was recorded earlier. | Module activation is not shown to be per business inside a multi-business tenant. | MBD-009 open |
| Multiple workflows in one business unit | HubSpot documents multiple pipelines and stages for the same object inside one account. Quore has work orders, requests, and tasks as separate To Do types. | HubSpot pipelines are CRM workflows, not proof of hotel and restaurant workflows in one tenant. | MBD-006 open |
| Workflow templates and instances | Process Street earlier evidence distinguishes a workflow from a workflow run. | Template authority is not decided. | MBD-007 open |
| Conditional transitions | Process Street conditional logic was recorded earlier. HubSpot documents conditional stage properties. | Cross-business conditions were not examined. | MBD-006 open |
| Custom task types and statuses | ALICE uses services on tickets. Quore uses issue and solution types. HubSpot stages are configurable. | A workzenX custom-status model is not selected. | Open research question |
| Workflow dependencies | RoomPriceGenie price upload depends on the PMS or channel manager. ProfitSword import depends on an accounting file. | These are integration dependencies, not cross-business workflow dependencies. | Open |
| Approval chains | Sage Expense Management documents submit, approver send-back, and resubmit. Deputy timesheet approval was recorded earlier. | Approval scope across businesses was not established. | Open |
| Escalations and SLA | Quore escalates guest-requested work orders. ALICE tickets have due dates. | SLA configuration steps were not retrieved. | Open |
| Workflow versioning | Process Street documents version control, material and non-material changes, restore, and compare. | Versioning across businesses was not examined. | Open |
| Scoped roles and permissions | ALICE ticket permissions, Quore visibility by title, HubSpot pipeline permissions, and MaintainX requester restriction were examined. | Scoped roles across business units were not established. | MBD-004 open |
| Shared master data | Revinate describes guest profiles rolling up to a corporate master profile. Club Caddie describes a shared customer database across courses. | Shared versus isolated master data is not decided. | MBD-005 open |
| Consolidated reporting | Revinate, FairPlanner, Greenview Portal, and Club Caddie describe portfolio or multi-property views. | Access rules for consolidated reporting were not fully examined. | MBD-008 open |
| Data isolation between business units | Revinate states property access controls alongside corporate roll-up. Eatec earlier evidence describes sites with separate data in one database. | Isolation rules for different business types remain undecided. | MBD-005 and MBD-008 open |

## Items not resolved

MBD-001 through MBD-010 remain open. No stakeholder confirmation was received in this execution. Competitor evidence was not treated as a design decision.
