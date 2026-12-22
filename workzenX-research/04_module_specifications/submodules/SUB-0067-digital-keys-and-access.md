# SUB-0067 Digital keys and access

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-045 Guest technology and access

## Feature inventory

- FEAT-00068 Encode or issue a room key (PARTIALLY VERIFIED). FR-000385: The system shall encode or issue a room key.
- FEAT-00130 Manage guest and staff access (PARTIALLY VERIFIED). FR-000388: The system shall manage guest and staff access.
- FEAT-00438 Revoke an access credential (PROPOSED). FR-000438: The system shall revoke an access credential.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000385 (PARTIALLY VERIFIED): The system shall encode or issue a room key.
- FR-000388 (PARTIALLY VERIFIED): The system shall manage guest and staff access.
- FR-000438 (PROPOSED): The system shall revoke an access credential.

## Actors and responsibilities

Front-desk or access clerk encodes a key and grants access. Security supervisor revokes access.

## Master data requirements

Business, access point, credential, holder, and validity period.

## Preconditions and triggers

Access control is active. Trigger is encode, grant, extend, or revoke.

## Inputs and outputs

Inputs are holder, access point, and validity. Outputs are credential state.

## Business processing logic

Issue the credential for the authorized access points. Revocation stops later use. Staff and guest credentials remain distinct.

## Validation requirements

Holder, access point, and validity are required. A revoked credential cannot be used.

## Configuration options

Default validity and zone mapping are business configuration.

## Statuses and state transitions

Issued, active, expired, or revoked.

## Approval and rejection mechanisms

Revocation of staff access may require supervisor authority.

## Permissions and data visibility

Clerks see credentials for authorized businesses. Credential secrets are not shown in reports.

## Notifications and escalations

Notify security when a credential is revoked.

## Exception handling

Missing holder, expired validity, and wrong business are refused.

## Audit requirements

Record issue, extension, and revocation.

## Reporting requirements

Active and revoked credentials are reported for the permitted business.

## Business rules

- BR-00390 (confirmed_constraint): A room key credential belongs to one business and one room or access point.
- BR-00393 (confirmed_constraint): Guest and staff access grants are distinct. A grant applies only to configured access points.
- BR-00443 (confirmed_constraint): A revoked credential is refused on later access checks.

## Acceptance criteria

- AC-000395: FR-000385 / FEAT-00068: Clerk issues Harbor key KY-10 for room 210. KY-10 is active for that room. This is a draft acceptance criterion, not an executed software test.
- AC-000398: FR-000388 / FEAT-00130: Clerk grants staff access for Harbor engineering doors. The grant does not open guest room 210. This is a draft acceptance criterion, not an executed software test.
- AC-000448: FR-000438 / FEAT-00438: Supervisor revokes KY-10. Later use of KY-10 is refused. The issue history remains. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Access control can operate without Hotel PMS using a local door or room reference.

## Unresolved decisions

FSEED-109 remains unresolved. Hardware protocol is not selected.
