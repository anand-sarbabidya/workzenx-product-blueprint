# Outstanding research gaps and stakeholder decisions

Date: 2026-12-23
Status: Open items for consolidated review. This tranche does not close them.

## Evidence limitations

| ID | Limitation | Effect |
| --- | --- | --- |
| PX-LIM-001 | Customer reviews were not collected | No customer-reported limitation is used as a product rule |
| PX-LIM-002 | Salesforce org provisioning and commercial entitlement setup were not examined | Salesforce evidence is limited to user creation, license, profile, freeze, and deactivation |
| PX-LIM-003 | NetSuite user and role setup was not examined | NetSuite evidence is limited to subsidiary as legal entity |
| PX-LIM-004 | Asana task-assignment help returned only a video summary | Assignment detail is partial. PX-SRC-018 |
| PX-LIM-005 | Jira conditions, validators, and post-functions were described only at summary level | Advanced workflow controls stay high-level |
| PX-LIM-006 | Process Street SLA procedure was not opened | Escalation and SLA remain a required functional area without a verified competitor procedure |
| PX-LIM-007 | monday.com board task procedure was not separately opened | monday.com is used for account, workspace, and template evidence |
| PX-LIM-008 | Xero invoice posting was not opened | Accounting evidence is limited to organisation invitation |
| PX-LIM-009 | MaintainX completion and asset retirement were not examined | Maintenance evidence is limited to work-order creation |
| PX-LIM-010 | HubSpot evidence is limited to contact creation | CRM pipelines were not re-examined |
| PX-LIM-011 | Odoo multi-step receipt was seen in search results and not used as a verified procedure | Receipt evidence is the one-step procedure |
| PX-LIM-012 | Xero article was confirmed from official search text because direct render timed out | Invitation claims use that official text |
| PX-LIM-013 | Workforce, hospitality, and restaurant competitors were not reopened | Those conclusions remain the accepted earlier findings |
| PX-LIM-014 | Jurisdiction, tax, and payment-card rules were not researched | No compliance claim is made |

## Decisions that remain open

MBD-001 through MBD-010 remain open. HRS-DEC-001 through HRS-DEC-012 remain open. The minimum employee record and minimum assignee record remain pending confirmation.

| ID | Decision | Why it stays open |
| --- | --- | --- |
| PX-DEC-001 | What acceptance window applies to an invitation? | Competitors use different windows. The window is a policy |
| PX-DEC-002 | May a user join by authorized email domain without invitation? | monday.com documents this as an account setting |
| PX-DEC-003 | Does suspension of a customer stop in-progress work or only new work? | Customer status and user status are separate |
| PX-DEC-004 | Must catalog or template publication have a second reviewer? | Not required by the examined evidence |
| PX-DEC-005 | May a customer upgrade a workspace to a new template version automatically? | Process Street allows either bulk update or manual update |
| PX-DEC-006 | Is an empty workspace allowed for every business type? | MBD-010 remains open |
| PX-DEC-007 | When a module is removed, which historical records must remain visible? | Retention policy is not set. Silent deletion is already rejected |
| PX-DEC-008 | Does the first demonstration use attendance-only, restaurant, hotel, or software company as the default first operation? | All four are specified. The demonstration default is not chosen |

## Mandatory invariants proposed for later confirmation

These are functional invariants, not settled MBD decisions:

- An invited user cannot operate.
- Entitlement, module activation, account activation, workspace membership, and role permission are separate checks.
- A global template is not a workspace instance.
- Deactivation does not delete history.
- A missing mandatory dependency blocks activation.
- A purchase order confirmation is not a stock receipt.
- Company, tenant, legal entity, business unit, branch, and workspace are recorded as different concepts until stakeholders decide otherwise.

## Configurable policies

Invitation window, domain join, review of catalog publication, template upgrade timing, arrival readiness, restaurant close override, stock reduction timing, and cross-business membership remain policies or open decisions.
