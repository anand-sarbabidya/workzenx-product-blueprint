# workzenX Tranche 1 development handover

Date: 2026-12-22
Status: Handover for developer discussion and backlog preparation. Not implementation approval.

This handover covers the corrected Tranche 1 functional drafts. Unresolved requirements are not approved for implementation. Tranche 2 drafts are recorded separately and are not part of this handover's authorized discussion scope except where a Tranche 1 dependency names them.

## Approved functional scope and proposed assumptions

The canonical taxonomy remains the functional scope baseline. Tranche 1 drafts cover:

- MOD-050 Tenant and organization structure
- MOD-048 Identity and access
- MOD-049 Roles and permissions
- MOD-057 Master data, entitlement, and activation
- MOD-029 Human resource and employee management
- MOD-031 Attendance and time management
- MOD-025 Configurable workflow management
- MOD-023 Task management
- MOD-051 Shared workflow execution

Approved stakeholder direction used by these drafts:

- One tenant must support distinct business types and multiple configurable workflows.
- A one-workflow-per-tenant restriction is not imposed.
- Attendance can operate without Hotel PMS, payroll, tasks, or full HRM.
- Task management can operate without attendance, payroll, Hotel PMS, or full HRM.
- The five multi-business demonstration scenarios represent the fundamental stakeholder requirement.

Proposed assumptions, not approved architecture:

- MBD-001 through MBD-010 remain proposed.
- Minimum employee fields for attendance without HRM are proposed pending stakeholder confirmation.
- Minimum assignee fields for tasks without Attendance Management are proposed pending stakeholder confirmation.
- Numeric attendance, approval, and escalation thresholds in examples are illustrative.

## Module and submodule breakdown

| Module | Submodules | Draft workflows |
| --- | --- | --- |
| MOD-050 | SUB-0074 | WF-00001, WF-00002 |
| MOD-048 | SUB-0072 | WF-00003, WF-00004 |
| MOD-049 | SUB-0073 | WF-00005, WF-00006 |
| MOD-057 | SUB-0081 | WF-00007, WF-00008 |
| MOD-029 | SUB-0043, SUB-0044 | WF-00009, WF-00010, WF-00011 |
| MOD-031 | SUB-0046, SUB-0047 | WF-00012, WF-00013, WF-00014, WF-00023 |
| MOD-025 | SUB-0036, SUB-0037 | WF-00015, WF-00016, WF-00017 |
| MOD-023 | SUB-0032, SUB-0033 | WF-00018, WF-00019, WF-00020, WF-00024 |
| MOD-051 | SUB-0075 | WF-00021, WF-00022 |

Cross-module drafts: XWF-0001 through XWF-0004.

Specifications: [04_module_specifications/](04_module_specifications/README.md). Workflows: [05_workflows/](05_workflows/README.md).

## Prioritized functional requirements

Requirements FR-000001 through FR-000085 are the Tranche 1 set. Evidence status remains distinguishable. A proposed requirement is not verified competitor behavior.

Discussion order for backlog preparation:

1. Tenant, business context, identity, and business-scoped roles.
2. Module entitlement and activation per business.
3. Minimum employee record and attendance clocking, correction, and timesheet approval.
4. Task creation, assignment, completion, and optional approval.
5. Workflow definition publication, versioning, and instance execution.
6. Business-level and consolidated reporting grants.

Canonical list: [FUNCTIONAL_REQUIREMENTS_REGISTER.md](04_module_specifications/FUNCTIONAL_REQUIREMENTS_REGISTER.md).

## User journeys and workflows

Use cases UC-00001 through UC-00025 cover the Tranche 1 journeys, including the five demonstration scenarios. Six supporting features are justified without a dedicated use case in [USE_CASE_COVERAGE_RECONCILIATION.md](06_use_cases/USE_CASE_COVERAGE_RECONCILIATION.md).

Workflow definition lifecycle remains distinct from workflow instance lifecycle in WF-00015, WF-00016, WF-00017, WF-00021, WF-00022, and XWF-0003.

Approval appears only where the workflow requires a decision. Tenant setup, sign-in, role configuration, and module activation do not add an approval step.

## Role and permission requirements

Functional permissions cover tenant administration, business administration, employee administration, attendance policy, attendance recording and correction, timesheet approval, entitlement and activation, workflow design and publication, workflow execution and approval, task creation and assignment, employee task execution, cross-business task assignment, and business-level and consolidated reporting.

Data visibility and approval authority are recorded on each assignment in `data/role_permission_assignments.csv`. The Approver role holds timesheet, correction, and workflow approval assignments.

Unresolved access decisions remain open, including parent-level visibility under MBD-008. This handover does not select a technical permission architecture.

See [ROLE_AND_PERMISSION_REQUIREMENTS.md](08_roles_and_permissions/ROLE_AND_PERMISSION_REQUIREMENTS.md).

## Core business data requirements

Minimum records for Tranche 1 discussion:

- Tenant, business, unit, and location.
- User account, invitation, and business membership.
- Role assignment scoped to a business.
- Module entitlement and business activation.
- Employee or minimum person record.
- Attendance policy, clock event, correction, and timesheet.
- Task, assignment, status, and optional dependency.
- Workflow definition, published version, and workflow instance.

These are functional data requirements. They are not a database design.

## Dependency requirements

Shared-service minimum contracts:

- Identity authenticates the user and provides the selected business context.
- Notifications deliver assignment, refusal, approval, rejection, and escalation notices. Delivery failure does not reverse a completed transaction unless that action requires delivery.
- Audit records actor, time, business, action, before state, and after state.
- Import and export accept validated rows into one business, reject invalid rows, and export permitted records.
- Reporting returns business-scoped results by default. Consolidated results require an explicit grant.
- Localization and mobile access leave web operation available when mobile access is unavailable.

See [DEPENDENCY_AND_STANDALONE_OPERATION_ANALYSIS.md](04_module_specifications/DEPENDENCY_AND_STANDALONE_OPERATION_ANALYSIS.md).

## Standalone operation requirements

- Attendance does not require Hotel PMS, payroll, tasks, or full HRM.
- Tasks do not require attendance, payroll, Hotel PMS, or full HRM.
- Proposed minimum employee fields without HRM: employee identifier, display name, business membership, and active or inactive state.
- Proposed minimum assignee fields without Attendance Management: person identifier, display name, business membership, and active state.
- A shared master-data need does not force purchase of another business module.

## Acceptance scenarios

Draft acceptance criteria AC-000001 through AC-000095 are not executed software tests. Reusable authorization refusals are supplemented by feature-specific criteria.

Concrete discussion cases include:

- Attendance clock-in and clock-out, location refusal, and correction approval.
- Tenant activation, suspension, and refusal of business creation on a suspended tenant.
- Workflow publication, versioning, and refusal to start an unpublished definition.
- Employee membership in one or more businesses.
- Business-specific permission refusal for another business.
- Task assignment, completion, and blocking dependency.
- Task completion and reopen.

Example values and unapproved policies are labeled illustrative or proposed in the criteria.

## Open stakeholder decisions

- MBD-001 through MBD-010.
- Minimum employee and assignee field lists.
- Whether a parent company relationship implies consolidated visibility.
- Cross-business sharing rules beyond an explicit grant.
- Privacy, retention, biometric attendance, and regional workforce rules under GAP-0018, GAP-0020, and GAP-0022.
- All 26 research gaps remain open.
- 38 unresolved mandate seed items remain in the backlog.

## Implementation blockers

- Sponsor confirmation of proposed minimum master-data fields.
- Stakeholder decisions on MBD items that affect visibility and sharing.
- Privacy, retention, and regional rules before any compliance claim.
- No module in this handover is fully specified or implementation-ready.
- Technical architecture, database design, stack selection, and pricing are not authorized.

## Recommended development sequencing

For discussion only, after stakeholder confirmation of the blockers above:

1. Tenant, business context, identity, and business-scoped authorization.
2. Entitlement and per-business module activation.
3. Minimum person record and audit.
4. Standalone attendance.
5. Standalone tasks.
6. Workflow definition, publication, versioning, and runtime.
7. Notifications, import and export, and business reporting.
8. Consolidated reporting only after the visibility decision is confirmed.

Do not treat this sequence as an approved implementation plan.
