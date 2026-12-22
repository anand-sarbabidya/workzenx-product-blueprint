# SUB-0071 Casino and hotel data exchange

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-047 Casino hospitality integration

## Feature inventory

- FEAT-00151 Exchange casino and hotel guest data (PROPOSED). FR-000400: The system shall exchange casino and hotel guest data.
- FEAT-00442 Match a casino guest to a hospitality guest (PROPOSED). FR-000442: The system shall match a casino guest reference to a hospitality guest reference.
- FEAT-00443 Record a failed casino guest match (PROPOSED). FR-000443: The system shall record a failed casino and hospitality guest match.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000400 (PROPOSED): The system shall exchange casino and hotel guest data.
- FR-000442 (PROPOSED): The system shall match a casino guest reference to a hospitality guest reference.
- FR-000443 (PROPOSED): The system shall record a failed casino and hospitality guest match.

## Actors and responsibilities

Integration clerk matches casino and hospitality guest references and records an exchange. Supervisor reviews a failed match.

## Master data requirements

Business, casino guest reference, hospitality guest reference, and exchange record.

## Preconditions and triggers

Casino hospitality integration is active. Trigger is match, exchange, or failed-match review.

## Inputs and outputs

Inputs are both guest references and the data fields allowed for exchange. Outputs are match and exchange state.

## Business processing logic

Match the references inside the authorized business. Exchange only configured fields. A failed match is stored and does not create a hospitality stay.

## Validation requirements

Both references are required for a match. Exchange of an unmatched guest is refused.

## Configuration options

Allowed exchange fields are business configuration. No gaming rule is defined.

## Statuses and state transitions

Match proposed, confirmed, or failed. Exchange pending, succeeded, or failed.

## Approval and rejection mechanisms

Confirming a disputed match may require supervisor authority.

## Permissions and data visibility

Clerks see exchange records for authorized businesses. Sensitive fields follow the configured visibility.

## Notifications and escalations

Notify the supervisor when a match fails.

## Exception handling

Missing reference, unmatched exchange, and wrong business are refused.

## Audit requirements

Record match, exchange, and failure.

## Reporting requirements

Failed matches and pending exchanges are reported for the permitted business.

## Business rules

- BR-00405 (unresolved_decision): Casino and hotel guest exchange is proposed functionality. Licensing and privacy constraints remain unresolved. The exchange does not operate gaming.
- BR-00447 (confirmed_constraint): A match belongs to one business. An unmatched reference cannot be exchanged.
- BR-00448 (confirmed_constraint): A failed match does not create a hospitality profile or stay.

## Acceptance criteria

- AC-000410: FR-000400 / FEAT-00151: Clerk exchanges configured Harbor guest fields for matched guest Asha. The exchange is recorded. Gaming activity is not created. This is a draft acceptance criterion, not an executed software test.
- AC-000452: FR-000442 / FEAT-00442: Clerk matches casino reference C-10 to Harbor guest G-10. The match is stored. Exchange without a match is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000453: FR-000443 / FEAT-00443: Match for casino reference C-11 fails. The failure is recorded. No Harbor stay is created. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

The integration can run without full PMS if hospitality guest references exist. It does not replace casino gaming systems.

## Unresolved decisions

Licensing, privacy, and comp posting remain unresolved. No gaming obligation is invented.
