# SUB-0032 Work items and assignment

Status: Phase 4 submodule specification draft.
Parent module: MOD-023
Purpose: Create, assign, approve, and complete tasks.

## Feature inventory

- FEAT-00030 Create and update a work item (VERIFIED)
- FEAT-00031 Break work into subtasks and checklists (VERIFIED)
- FEAT-00034 Configure custom fields and task types (VERIFIED)
- FEAT-00036 Share a work item (VERIFIED)
- FEAT-00049 Send internal team messages (VERIFIED)
- FEAT-00058 Attach files and comments to a work item (VERIFIED)
- FEAT-00059 Follow a work item (VERIFIED)
- FEAT-00061 Import work items from a spreadsheet (VERIFIED)
- FEAT-00079 Assign a shift task list (VERIFIED)
- FEAT-00085 Track time against work items (VERIFIED)
- FEAT-00155 Define custom task types (VERIFIED)
- FEAT-00156 Use a task checklist (VERIFIED)
- FEAT-00157 Comment on a work item (VERIFIED)
- FEAT-00185 Assign a work item to one or more people (VERIFIED)
- FEAT-00204 Set task priority and deadline (PROPOSED)
- FEAT-00205 Approve or reject a task (PROPOSED)
- FEAT-00206 Reassign a task (PROPOSED)
- FEAT-00207 Escalate an overdue task (PROPOSED)
- FEAT-00208 Complete and reopen a task (PROPOSED)
- FEAT-00209 Assign a task across authorized businesses (PROPOSED)

## Functional requirements

- FR-000043
- FR-000044
- FR-000045
- FR-000046
- FR-000047
- FR-000048
- FR-000049
- FR-000050
- FR-000051

## Actors

Primary actors are the roles listed in the role register for this module. Supporting actors include tenant administrators and auditors.

## Master data, preconditions, and triggers

Required master data includes the tenant, the business, and the acting user. The module must be entitled and activated for the business. The trigger is an authorized user or scheduled action in that business context.

## Inputs and outputs

Inputs are the business-scoped request and the configured policy. Outputs are the stored record, status change, audit entry, and any required notification.

## Processing, statuses, and validation

The system validates business context, permission, module activation, and required fields before changing status. Invalid context is rejected. Status names remain configurable where the approved workflow or task features require configuration.

## Configuration, permissions, and approvals

Configuration is business-specific unless a confirmed tenant policy says otherwise. Permissions are checked at tenant and business level. Approval and rejection are recorded with actor, time, and reason.

## Notifications, rules, exceptions, and audit

Affected users are notified of assignment, approval, rejection, and escalation. Exceptions include inactive module, missing business context, unauthorized cross-business action, and failed validation. Audit records retain the before and after state.

## Reporting and acceptance

Reports respect business-level restrictions. Parent-level consolidated reporting requires an explicit grant. Acceptance criteria are recorded against the requirements of this submodule.

## Evidence basis

Verified features remain distinguishable from proposed and stakeholder-requested features. A canonical identifier does not mean the feature is fully specified.
