# SUB-0036 Workflow design and execution

Status: Phase 4 submodule specification draft.
Parent module: MOD-025
Purpose: Define, publish, run, and deactivate workflows.

## Feature inventory

- FEAT-00033 Automate a workflow from a trigger (VERIFIED)
- FEAT-00097 Run a workflow instance (VERIFIED)
- FEAT-00099 Configure conditional workflow logic (VERIFIED)
- FEAT-00210 Define workflow stages, statuses, and transitions (PROPOSED)
- FEAT-00211 Publish a workflow definition (PROPOSED)
- FEAT-00212 Deactivate a workflow definition (PROPOSED)
- FEAT-00213 Run different workflows in the same business (PROPOSED)

## Functional requirements

- FR-000032
- FR-000033
- FR-000034
- FR-000035
- FR-000036
- FR-000037
- FR-000038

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
