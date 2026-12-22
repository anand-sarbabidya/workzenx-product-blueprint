# SUB-0065 Membership operations

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-043 Membership and club management

## Feature inventory

- FEAT-00134 Manage club membership operations (PARTIALLY VERIFIED). FR-000391: The system shall manage club membership operations.
- FEAT-00432 Renew a membership (PROPOSED). FR-000432: The system shall renew an eligible membership.
- FEAT-00433 Suspend a membership (PROPOSED). FR-000433: The system shall suspend a membership.
- FEAT-00434 Check membership access (PROPOSED). FR-000434: The system shall check whether a membership is active for access.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000391 (PARTIALLY VERIFIED): The system shall manage club membership operations.
- FR-000432 (PROPOSED): The system shall renew an eligible membership.
- FR-000433 (PROPOSED): The system shall suspend a membership.
- FR-000434 (PROPOSED): The system shall check whether a membership is active for access.

## Actors and responsibilities

Membership clerk enrolls and renews members. Manager suspends membership. Access point checks active membership.

## Master data requirements

Business, member, membership type, term, and access result.

## Preconditions and triggers

Membership is active. Trigger is enroll, renew, suspend, reinstate, or access check.

## Inputs and outputs

Inputs are member, type, and term. Outputs are membership state and access result.

## Business processing logic

Enroll the member for a term. Renewal extends the term. Suspension blocks access. Access check allows entry only for an active membership.

## Validation requirements

Member and type are required. Access for a suspended membership is refused.

## Configuration options

Membership types and term length are business configuration.

## Statuses and state transitions

Active, expired, suspended, or cancelled.

## Approval and rejection mechanisms

Suspension and reinstatement require manager authority.

## Permissions and data visibility

Clerks see members for authorized businesses. Access staff see the access result, not unrelated profile detail.

## Notifications and escalations

Notify the clerk when a membership expires.

## Exception handling

Missing member, suspended access, and wrong business are refused.

## Audit requirements

Record enrollment, renewal, suspension, reinstatement, and access result.

## Reporting requirements

Active and suspended memberships are reported for the permitted business.

## Business rules

- BR-00396 (confirmed_constraint): A membership belongs to one club business and has an operational state.
- BR-00437 (confirmed_constraint): Renewal extends the membership term and keeps the membership identity.
- BR-00438 (confirmed_constraint): A suspended membership cannot pass an access check.
- BR-00439 (confirmed_constraint): Access is allowed only for an active membership in the same business.

## Acceptance criteria

- AC-000401: FR-000391 / FEAT-00134: Clerk enrolls member Asha in Harbor club. The membership is active. Quay staff cannot open the Harbor membership. This is a draft acceptance criterion, not an executed software test.
- AC-000442: FR-000432 / FEAT-00432: Clerk renews Asha's Harbor membership for an illustrative term. The term end date is updated. This is a draft acceptance criterion, not an executed software test.
- AC-000443: FR-000433 / FEAT-00433: Manager suspends Asha's membership. An access check is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000444: FR-000434 / FEAT-00434: Access check for active member Asha is allowed. Access for a suspended membership is refused. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Membership can operate without Hotel PMS.

## Unresolved decisions

Dues and licensing rules are not invented.
