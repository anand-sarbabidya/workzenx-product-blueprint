# Multi-business and configurable workflow capability research

Date: 2026-12-22
Tranche: B-2.XD
Status: Partial research. No technical architecture, database schema, or canonical taxonomy is selected.

Related records:

- [Stakeholder requirement addendum](../00_governance/mandates/STAKEHOLDER_REQUIREMENT_ADDENDUM_MULTI_BUSINESS.md)
- [Unresolved hierarchy decisions](../00_governance/mandates/MULTI_BUSINESS_UNRESOLVED_DECISIONS.md)
- [Phase 3 readiness matrix](B2_PHASE3_READINESS_MATRIX.md)

## Distinctions preserved

The examined products use these terms differently. This research keeps them separate.

| Concept | What the examined evidence supports | What remains unresolved |
| --- | --- | --- |
| Workflow template | Process Street and Jira documentation describe reusable process or workflow definitions that can be copied or run repeatedly. | Whether a template is platform-supplied, business-supplied, or both. See MBD-007. |
| Workflow definition | Process Street calls a workflow the master blueprint. Jira defines a workflow as statuses and transitions. | Whether one business may hold several definitions of the same type. See MBD-006. |
| Workflow instance | Process Street calls a workflow run a single execution of a workflow. | How an instance is owned when a task crosses businesses. |
| Task | Process Street approval tasks sit inside a workflow. Jira transitions move a work item between statuses. | Cross-business task assignment rules. See MBD-004. |
| Module | BirchStreet inventory documentation says inventory depends on the purchase-order module. Okta application assignment controls which applications a user can open. | Whether module activation is per business, tenant, or package. See MBD-009. |
| Business unit | Dynamics 365 names legal entities, operating units, departments, business units, and teams. Odoo uses companies inside one database. | Which of these corresponds to a workzenX business. See MBD-002 and MBD-003. |
| Tenant boundary | Revinate marketing copy says guest data is kept in an isolated tenant. Competitor products also use organization, company, workspace, and account. | Whether tenant means customer, contracting party, or technical isolation boundary. See MBD-001. |

## Requirement-by-requirement findings

| Requirement | Examined competitor evidence | Evidence limit |
| --- | --- | --- |
| Multi-tenant and multi-business management | Process Street documents switching organizations. Odoo documents multiple companies in one database. Dynamics 365 documents legal entities. | These are separate product models. None is adopted as the workzenX model. |
| Parent companies and business units | Dynamics 365 overview defines organization types and hierarchy purposes. | The hierarchy-creation click path was not retrieved. Overview only. |
| Legal entities, branches, and departments | Dynamics 365 documents creating a legal entity. Zoho People documents legal entities, business units, and divisions. Eatec documents sites that keep separate data and share one database. BirchStreet requisitions record a department. | Branch administration was not fully examined. These competitor objects are not a workzenX hierarchy decision. |
| Employees in multiple business units | Zoho People documents tagging an employee to a legal entity, business unit, and division, and states that an employee in one entity can report to a manager in another. The same help also states that one employee can have active accounts in more than one separate organization. | The workzenX assignment rule remains undecided. See MBD-004. |
| Business-unit role-based access | Odoo documentation states that users are granted access to one or more companies. Dynamics overview states that a company is a data-security boundary. | Full role matrices were not examined. |
| Multiple workflows in one business unit | Jira workflow schemes associate workflows with work types. Process Street runs many workflows and many runs. | Product workspace and project models are not the same as a business unit. |
| Configurable workflow templates | Jira documentation states that built-in workflows cannot be edited and can be copied. | Template libraries were not fully examined. |
| Industry-specific and custom workflows | Process Street marketing pages name industry use cases. Examined help documents custom workflows, approvals, and conditional logic. | Marketing use-case pages were not treated as verified procedures. |
| Custom task types and statuses | Jira documents creating a transition between statuses. monday.com documents custom automations. | Custom status administration beyond the examined articles was not reviewed. |
| Conditional workflow transitions | Process Street documents conditional logic that hides tasks or fields. monday.com automations include a condition step. | Jira transition conditions were not extracted as a separate capability. |
| Approval chains | Process Street documents an approval task. Zoho People documents an approval process. BirchStreet requisitions can move to Approval Pending. | Multi-level chain configuration was not fully examined. |
| Workflow dependencies | Not established as a documented dependency model in the examined pages. | Remains a research gap for later workflow documentation. |
| Triggers and automation | monday.com documents trigger, condition, and action. Zoho People documents workflow automation triggers. Process Street help names automations and integrations. | Process Street automation procedure pages were not extracted as capabilities in this tranche. |
| Escalations and SLA management | Not established in the examined tranche pages. | Remains open. |
| Workflow versioning | Not recorded as a capability in this tranche. | A Process Street version-control page was identified earlier and was not used as capability evidence. |
| Cross-business task assignment | Not established in the examined pages. | See MBD-004. |
| Business-specific module activation | Okta documents assigning applications to a user. | Business-level module activation was not established. See MBD-009. |
| Shared organizational master data | Dynamics 365 overview states that products and address books apply to the whole organization. Odoo documents leaving the Company field blank to share a record. | The shared-versus-isolated boundary for workzenX is undecided. See MBD-005. |
| Consolidated reporting | Odoo multi-company documentation states that aggregated reports can be generated without switching interfaces. Dynamics legal-entity procedure mentions a consolidation company. | Reporting access rules across isolated businesses were not examined. See MBD-008. |
| Business-level and tenant-level isolation | Odoo documents restricting a record to selected companies. Dynamics overview treats the legal entity as a security boundary. Zoho People documents separate organizations with separate data, URLs, and subscriptions, and no cross-organization reporting. Revinate product copy mentions an isolated tenant. | Revinate statement is marketing overview, not a verified isolation procedure. |

## Products examined for this requirement

Primary multi-business or workflow evidence came from Process Street, Jira, monday.com, Microsoft Dynamics 365, Odoo, Zoho People, Okta, BirchStreet, SiteMinder multi-property rate plans, Deputy additional businesses, Eatec sites, and the Revinate product page.

Distribution, workforce, payments, and guest products contributed narrower findings: SiteMinder channel inventory can be overridden by a connected PMS, CRS, or RMS; Deputy location settings are location-specific; SynXis reservation creation requires chain and hotel identifiers; Canary check-in depends on PMS synchronization.

## What this research does not decide

- Final workzenX organization hierarchy
- Tenant and business-unit data model
- Whether workflows may span businesses
- Canonical module, submodule, or feature IDs
- Commercial packaging
- Implementation architecture

Unresolved questions remain in [MULTI_BUSINESS_UNRESOLVED_DECISIONS.md](../00_governance/mandates/MULTI_BUSINESS_UNRESOLVED_DECISIONS.md).
