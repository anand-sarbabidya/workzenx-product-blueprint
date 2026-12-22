# SUB-0074 Tenant and business structure

Status: Phase 4 submodule specification draft.
Parent module: MOD-050
Purpose: Create tenants, businesses, and organization structure, and keep business context explicit.

## Feature inventory

- FEAT-00100 Switch or separate organizational accounts (VERIFIED)
- FEAT-00103 Create a legal entity and organization hierarchy (VERIFIED)
- FEAT-00119 Enable organization structure inside one account (VERIFIED)
- FEAT-00152 Operate multiple businesses inside one tenant (PROPOSED)
- FEAT-00184 Add another business to an account (VERIFIED)
- FEAT-00186 Share or restrict a record by company (VERIFIED)
- FEAT-00187 Configure inter-company transactions (VERIFIED)
- FEAT-00216 Onboard a tenant (PROPOSED)
- FEAT-00217 Create a business inside an existing tenant (PROPOSED)
- FEAT-00218 Invite a user into a tenant and business (PROPOSED)

## Functional requirements

- FR-000001
- FR-000002
- FR-000003
- FR-000004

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
