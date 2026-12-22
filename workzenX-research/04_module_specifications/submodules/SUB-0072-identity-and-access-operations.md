# SUB-0072 Identity and access operations

Status: Phase 4 submodule specification draft. Not implementation-ready.
Parent module: MOD-048 Identity and access

## Feature inventory

- FEAT-00096 Sign in through the shared access service (PARTIALLY VERIFIED). FR-000022: The system shall require a user to sign in through the shared access service before business data is shown.
- FEAT-00115 Assign an application and create an access realm (VERIFIED). FR-000030: The system shall allow an authorized administrator to assign an application and create an access realm for the tenant.
- FEAT-00221 Provision a user account for an invited person (PROPOSED). FR-000069: The system shall provision a user account for an invited person and shall deny access while the account is inactive.
- FEAT-00235 Select an authorized business context after sign-in (PROPOSED). FR-000083: The system shall require a user who belongs to more than one business to select an authorized business context before business-scoped actions are accepted.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000022 (PARTIALLY VERIFIED): The system shall require a user to sign in through the shared access service before business data is shown.
- FR-000030 (VERIFIED): The system shall allow an authorized administrator to assign an application and create an access realm for the tenant.
- FR-000069 (PROPOSED): The system shall provision a user account for an invited person and shall deny access while the account is inactive.
- FR-000083 (PROPOSED): The system shall require a user who belongs to more than one business to select an authorized business context before business-scoped actions are accepted.

## User roles and actors

Invited person accepts an invitation. Identity administrator provisions the account. Any user signs in and selects a business context.

## Required master data

Invitation, user account, access realm, and business membership.

## Preconditions and triggers

- Preconditions: The tenant is active. The invitation names at least one business the user may enter.
- Trigger: An administrator invites a person, the person accepts, or the user signs in.

## Inputs and outputs

- Inputs: Invitation, sign-in credentials, selected business, and account state.
- Outputs: Active account, authenticated session, selected business context, or refusal.

## Processing rules

Provision the account from the invitation. Authenticate before showing business data. Refuse an inactive account. Require a selected authorized business before business-scoped actions.

## Statuses and transitions

Invitation pending, accepted, or expired. Account invited, active, or inactive.

## Validation requirements

An expired invitation cannot provision an account. Sign-in fails closed. A business outside the user's membership cannot be selected.

## Configuration requirements

Access realm and which channels may be used to accept an invitation. Identity-provider architecture is not decided here.

## Permissions

Only an authorized administrator provisions accounts. A user selects only businesses already granted.

## Approval and rejection rules

Account provisioning follows the invitation. Deactivation is an administrator action and is audited.

## Notifications

Notify the invited person. Notify the administrator when an invitation is accepted or expires.

## Business rules

Business data is hidden until sign-in succeeds. Membership in two businesses does not merge their permissions.

- BR-00022 (PARTIALLY VERIFIED): The system shall require a user to sign in through the shared access service before business data is shown.
- BR-00030 (VERIFIED): The system shall allow an authorized administrator to assign an application and create an access realm for the tenant.
- BR-00069 (PROPOSED): The system shall provision a user account for an invited person and shall deny access while the account is inactive.
- BR-00083 (PROPOSED): The system shall require a user who belongs to more than one business to select an authorized business context before business-scoped actions are accepted.

## Exceptions and error scenarios

Expired invitation, inactive account, failed sign-in, and selection of an unauthorized business.

## Audit requirements

Record provisioning, sign-in success or failure, deactivation, and business-context selection.

## Reporting requirements

Administrators can list account state and last business context for permitted users.

## Acceptance criteria

- AC-000022: An authorized actor can complete the behavior in FR-000022, and an unauthorized actor or wrong business context is refused. Given Sign in through the shared access service is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000030: An authorized actor can complete the behavior in FR-000030, and an unauthorized actor or wrong business context is refused. Given Assign an application and create an access realm is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000069: An authorized actor can complete the behavior in FR-000069, and an unauthorized actor or wrong business context is refused. Given Provision a user account for an invited person is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000083: An authorized actor can complete the behavior in FR-000083, and an unauthorized actor or wrong business context is refused. Given Select an authorized business context after sign-in is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
