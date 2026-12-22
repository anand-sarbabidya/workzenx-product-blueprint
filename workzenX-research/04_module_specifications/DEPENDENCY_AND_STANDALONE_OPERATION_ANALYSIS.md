# Dependency and standalone-operation analysis

Status: Corrected draft. Not a technical architecture.

## Minimum shared-service contracts

- Identity: authenticate the user and provide the selected business context before a business action.
- Notifications: deliver assignment, refusal, approval, rejection, and escalation notices. A delivery failure does not reverse a completed business transaction unless the specification for that action says otherwise.
- Audit: record actor, time, business, action, before state, and after state for protected changes.
- Import and export: accept a validated employee or task file into one business, reject invalid rows, and export the permitted business records.
- Reporting: return business-scoped results by default. Consolidated results require an explicit grant.
- Localization and mobile access: web operation remains available if mobile access is unavailable. Language support is optional for standalone attendance and tasks. Jurisdiction rules are not invented here.

## Minimum employee record without HRM

Proposed minimum fields, pending stakeholder confirmation: employee identifier, display name, business membership, and active or inactive state. Optional contact fields are not required to clock attendance. Privacy and retention rules remain open under GAP-0018 and GAP-0020.

## Minimum assignee record without Attendance Management

Proposed minimum fields, pending stakeholder confirmation: person identifier, display name, business membership, and active state. Attendance history is not required to assign a task.

## Standalone rules

- Attendance can operate without Hotel PMS, payroll, tasks, or full HRM.
- Task Management can operate without attendance, payroll, Hotel PMS, or full HRM.
- Leave must not automatically require payroll.
- Project management can operate without Hotel PMS.
- Workforce scheduling can use a different shift policy in each business.
- Payroll can use imported time when leave or attendance is not purchased.
- Recruitment can operate for a non-hospitality organization without Hotel PMS.
- A shared master-data need does not force purchase of another business module.

## Unresolved privacy, retention, security, and regional requirements

- GAP-0018 workforce leave, holidays, biometric attendance, and contractor rules.
- GAP-0020 data residency, cross-border transfer, and retention.
- GAP-0022 specialist legal verification before any compliance claim.
- GAP-0003 PCI DSS text remains unretrieved. Payment handling is outside this tranche.
