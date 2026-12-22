# SUB-0031 Group opportunity intelligence

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-022 Sales and event management

## Feature inventory

- FEAT-00140 Identify group meeting opportunities (PARTIALLY VERIFIED). FR-000393: The system shall identify a group meeting opportunity.
- FEAT-00428 Convert a group opportunity to an event (PROPOSED). FR-000428: The system shall convert a group opportunity into an event.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000393 (PARTIALLY VERIFIED): The system shall identify a group meeting opportunity.
- FR-000428 (PROPOSED): The system shall convert a group opportunity into an event.

## Actors and responsibilities

Sales user reviews group opportunity signals and records a follow-up.

## Master data requirements

Business, opportunity signal, source, and follow-up.

## Preconditions and triggers

Event sales is active. Trigger is opportunity identification or follow-up.

## Inputs and outputs

Inputs are source, dates, and estimated size. Outputs are opportunity record.

## Business processing logic

Record the opportunity for one business. Follow-up may create or link an event. Identification does not itself confirm an event.

## Validation requirements

Source and business are required.

## Configuration options

Which signals are reviewed is business configuration.

## Statuses and state transitions

Opportunity open, converted, or dismissed.

## Approval and rejection mechanisms

Dismissal may require sales authority.

## Permissions and data visibility

Sales users see opportunities for authorized businesses only.

## Notifications and escalations

Notify the owner when an opportunity is assigned.

## Exception handling

Missing source and wrong business are refused.

## Audit requirements

Record identification, assignment, conversion, and dismissal.

## Reporting requirements

Open group opportunities are reported for the permitted business.

## Business rules

- BR-00398 (configurable_policy): An identified opportunity is a sales record. It does not create a definite event by itself.
- BR-00433 (confirmed_constraint): Conversion creates or links an event and marks the opportunity converted.

## Acceptance criteria

- AC-000403: FR-000393 / FEAT-00140: Sales user records Harbor group opportunity GO-10 for an illustrative date range. GO-10 is open. No event is confirmed by identification alone. This is a draft acceptance criterion, not an executed software test.
- AC-000438: FR-000428 / FEAT-00428: Sales user converts GO-10 to event EV-11. GO-10 becomes converted and EV-11 is stored. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Opportunity review can operate without Hotel PMS.

## Unresolved decisions

No lead-scoring formula is approved.
