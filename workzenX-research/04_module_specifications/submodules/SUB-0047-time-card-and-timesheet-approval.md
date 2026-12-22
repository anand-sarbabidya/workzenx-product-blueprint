# SUB-0047 Time-card and timesheet approval

Status: Phase 4 submodule specification draft.
Parent module: MOD-031
Purpose: Review, correct, approve, and report attendance.

## Feature inventory

- FEAT-00056 Review a time card (VERIFIED)
- FEAT-00105 Approve a timesheet (VERIFIED)
- FEAT-00199 Record late arrival and early departure (PROPOSED)
- FEAT-00200 Resolve missing attendance entries (PROPOSED)
- FEAT-00201 Correct attendance with approval (PROPOSED)
- FEAT-00202 Produce attendance reports (PROPOSED)
- FEAT-00203 Export approved time for optional payroll integration (PROPOSED)

## Functional requirements

- FR-000026
- FR-000027
- FR-000028
- FR-000029
- FR-000030
- FR-000031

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
