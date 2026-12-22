# SUB-0037 Workflow versioning and approvals

Status: Phase 4 submodule specification draft.
Parent module: MOD-025
Purpose: Version workflows, approve steps, and escalate overdue work.

## Feature inventory

- FEAT-00098 Add an approval step to a workflow (VERIFIED)
- FEAT-00123 Enable workflow version control (VERIFIED)
- FEAT-00214 Escalate a workflow step when a deadline passes (PROPOSED)
- FEAT-00215 Restrict workflow access by role (PROPOSED)

## Functional requirements

- FR-000039
- FR-000040
- FR-000041
- FR-000042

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
