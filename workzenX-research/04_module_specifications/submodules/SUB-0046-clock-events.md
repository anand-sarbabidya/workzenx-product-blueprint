# SUB-0046 Clock events

Status: Phase 4 submodule specification draft.
Parent module: MOD-031
Purpose: Register attendance employees, configure clock policy, and record clock events.

## Feature inventory

- FEAT-00023 Clock in and clock out (VERIFIED)
- FEAT-00024 Apply location controls to clock events (VERIFIED)
- FEAT-00196 Register or import the minimum employee data required for attendance (PROPOSED)
- FEAT-00197 Configure attendance policies (PROPOSED)
- FEAT-00198 Record mobile attendance (PROPOSED)

## Functional requirements

- FR-000021
- FR-000022
- FR-000023
- FR-000024
- FR-000025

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
