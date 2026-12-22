# SUB-0030 Event booking

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-022 Sales and event management

## Feature inventory

- FEAT-00133 Create an event (PARTIALLY VERIFIED). FR-000390: The system shall create an event.
- FEAT-00424 Hold function space for an event (PROPOSED). FR-000424: The system shall hold function space for an event.
- FEAT-00425 Confirm an event (PROPOSED). FR-000425: The system shall confirm an event.
- FEAT-00426 Record an intended event contract reference (PROPOSED). FR-000426: The system shall record an intended contract reference on an event.
- FEAT-00427 Record an intended catering request (PROPOSED). FR-000427: The system shall record an intended catering request for an event.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000390 (PARTIALLY VERIFIED): The system shall create an event.
- FR-000424 (PROPOSED): The system shall hold function space for an event.
- FR-000425 (PROPOSED): The system shall confirm an event.
- FR-000426 (PROPOSED): The system shall record an intended contract reference on an event.
- FR-000427 (PROPOSED): The system shall record an intended catering request for an event.

## Actors and responsibilities

Event manager creates an event, holds function space, and changes event status.

## Master data requirements

Business, event, date, function space, and expected attendance.

## Preconditions and triggers

Event management is active. Trigger is event create, space hold, confirm, or cancel.

## Inputs and outputs

Inputs are event name, dates, space, and attendance. Outputs are event and space state.

## Business processing logic

Create the event in one business. A space hold prevents a conflicting hold. Confirmation records the event as definite. Cancellation releases the space.

## Validation requirements

Name, date, and space are required. Overlapping confirmed space use is refused.

## Configuration options

Hold expiry and definite-booking rules are business configuration.

## Statuses and state transitions

Inquiry, tentative, definite, completed, or cancelled.

## Approval and rejection mechanisms

Confirmation may require manager authority.

## Permissions and data visibility

Event managers see events for authorized businesses only.

## Notifications and escalations

Notify the manager when a space hold expires.

## Exception handling

Space conflict, missing date, and wrong business are refused.

## Audit requirements

Record create, hold, confirm, and cancel.

## Reporting requirements

Definite and tentative events are reported for the permitted business.

## Business rules

- BR-00395 (confirmed_constraint): An event belongs to one business and records date and location or function space.
- BR-00429 (confirmed_constraint): A space hold belongs to one event. A conflicting hold on the same space and time is refused.
- BR-00430 (configurable_policy): Confirmation records the event as definite. Whether confirmation requires approval is business configuration.
- BR-00431 (unresolved_decision): Contract management remains an unresolved mandate seed. A reference does not close FSEED-080.
- BR-00432 (unresolved_decision): Catering management remains an unresolved mandate seed. The request does not close FSEED-095.

## Acceptance criteria

- AC-000400: FR-000390 / FEAT-00133: Manager creates Harbor event EV-10 for an illustrative date in salon A. EV-10 is stored. This is a draft acceptance criterion, not an executed software test.
- AC-000434: FR-000424 / FEAT-00424: Manager holds salon A for EV-10. A second hold for the same time is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000435: FR-000425 / FEAT-00425: Manager confirms EV-10. EV-10 becomes definite. This is a draft acceptance criterion, not an executed software test.
- AC-000436: FR-000426 / FEAT-00426: Manager records contract reference CT-10 on EV-10. FSEED-080 remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000437: FR-000427 / FEAT-00427: Manager records catering request CA-10 for EV-10. FSEED-095 remains unresolved. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Event management can operate without Hotel PMS.

## Unresolved decisions

FSEED-080 and FSEED-095 remain unresolved. Contract and catering records are intended only as references.
