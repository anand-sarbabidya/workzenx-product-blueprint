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

- BR-00022 (confirmed_constraint): Business data remains hidden until sign-in succeeds. A failed sign-in does not reveal whether a business record exists.
- BR-00030 (confirmed_constraint): An access realm belongs to one tenant. A user outside that tenant cannot use the realm.
- BR-00069 (confirmed_constraint): An inactive account cannot sign in or open business data. Provisioning from an expired invitation is refused.
- BR-00083 (unresolved_decision): A user with more than one business membership must select an authorized business before a business-scoped action is accepted. The selection method is not approved architecture.

## Exceptions and error scenarios

Expired invitation, inactive account, failed sign-in, and selection of an unauthorized business.

## Audit requirements

Record provisioning, sign-in success or failure, deactivation, and business-context selection.

## Reporting requirements

Administrators can list account state and last business context for permitted users.

## Acceptance criteria

- AC-000022: FR-000022 / FEAT-00096: The page stays hidden until sign-in succeeds. This is a draft acceptance criterion, not an executed software test. Initial data and state: User U-1 has an active account and is not signed in. Configuration: Identity service available. Actor and permission scope: User U-1. Action or trigger: Open a Hotel-A attendance page, then sign in. Expected result: The page stays hidden until sign-in succeeds. Expected state transition or data change: Session moves from anonymous to authenticated. Alternative outcome: User signs out and business data is hidden again. Failure and exception behavior: A failed sign-in does not show business data. Example values are illustrative.
- AC-000030: FR-000030 / FEAT-00115: R-1 belongs to T-1. This is a draft acceptance criterion, not an executed software test. Initial data and state: Tenant T-1 has no access realm. Configuration: Identity administration permitted. Actor and permission scope: Tenant administrator. Action or trigger: Create access realm R-1 for T-1. Expected result: R-1 belongs to T-1. Expected state transition or data change: Realm created. Alternative outcome: Administrator renames the realm. Failure and exception behavior: A user from another tenant cannot use R-1. Example values are illustrative.
- AC-000069: FR-000069 / FEAT-00221: An active account is provisioned. This is a draft acceptance criterion, not an executed software test. Initial data and state: Invitation for U-5 is valid. Configuration: Identity service available. Actor and permission scope: Invited person U-5. Action or trigger: Accept the invitation. Expected result: An active account is provisioned. Expected state transition or data change: Invitation accepted. Account active. Alternative outcome: Administrator deactivates the account. Failure and exception behavior: An expired invitation cannot provision an account. An inactive account cannot sign in. Example values are illustrative.
- AC-000083: FR-000083 / FEAT-00235: The first attempt is refused. The second is accepted for Hotel-A. This is a draft acceptance criterion, not an executed software test. Initial data and state: U-5 belongs to Hotel-A and Software-B and has not selected a business. Configuration: Sign-in succeeded. Actor and permission scope: User U-5. Action or trigger: Attempt a Hotel-A clock-in before selecting a business, then select Hotel-A and clock in. Expected result: The first attempt is refused. The second is accepted for Hotel-A. Expected state transition or data change: Context unset to Hotel-A selected. Alternative outcome: U-5 switches to Software-B for a later action. Failure and exception behavior: Selecting a business U-5 does not belong to is refused. Example values are illustrative.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
