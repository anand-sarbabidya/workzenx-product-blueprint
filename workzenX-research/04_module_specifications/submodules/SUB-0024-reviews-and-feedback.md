# SUB-0024 Reviews and feedback

Status: tranche_6 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-016 Reputation and guest feedback

## Feature inventory

- FEAT-00129 Collect reviews and guest feedback (PARTIALLY VERIFIED). FR-000352: The system shall collect reviews and guest feedback.
- FEAT-00400 Respond to guest feedback (PROPOSED). FR-000382: The system shall allow an authorized user to record a response to guest feedback.
- FEAT-00401 Escalate a guest complaint (PROPOSED). FR-000383: The system shall escalate a guest complaint for follow-up.
- FEAT-00402 Close reviewed feedback (PROPOSED). FR-000384: The system shall allow an authorized user to close reviewed guest feedback.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000352 (PARTIALLY VERIFIED): The system shall collect reviews and guest feedback.
- FR-000382 (PROPOSED): The system shall allow an authorized user to record a response to guest feedback.
- FR-000383 (PROPOSED): The system shall escalate a guest complaint for follow-up.
- FR-000384 (PROPOSED): The system shall allow an authorized user to close reviewed guest feedback.

## Actors and responsibilities

Feedback clerk records a review or survey response. Manager responds and escalates a complaint.

## Master data requirements

Business, feedback item, source, rating or comment, response, and escalation.

## Preconditions and triggers

Reputation management is active. Trigger is feedback capture, response, or escalation.

## Inputs and outputs

Inputs are source, comment, rating, and response. Outputs are feedback state and escalation record.

## Business processing logic

Store the feedback for one business. A response is recorded against that item. Escalation creates a follow-up and does not close the feedback by itself.

## Validation requirements

Source and comment or rating are required. A response to another business item is refused.

## Configuration options

Escalation timing and whether a public response needs approval are business configuration.

## Statuses and state transitions

Feedback open, responded, escalated, or closed.

## Approval and rejection mechanisms

Closing an escalated complaint may require manager authority.

## Permissions and data visibility

Clerks see feedback for authorized businesses only.

## Notifications and escalations

Notify the manager when feedback is escalated.

## Exception handling

Missing source, empty feedback, and wrong business are refused.

## Audit requirements

Record capture, response, escalation, and close.

## Reporting requirements

Open and escalated feedback is reported for the permitted business.

## Business rules

- BR-00357 (confirmed_constraint): A feedback item belongs to one business and retains its source.
- BR-00387 (confirmed_constraint): A response belongs to one feedback item and does not delete the original comment.
- BR-00388 (configurable_policy): Escalation creates a follow-up record. Escalation timing is business configuration.
- BR-00389 (confirmed_constraint): Closing feedback retains the response and escalation history.

## Acceptance criteria

- AC-000362: FR-000352 / FEAT-00129: Clerk records Harbor feedback FB-10 from a post-stay survey. FB-10 is stored for Harbor. Quay users cannot open FB-10. This is a draft acceptance criterion, not an executed software test.
- AC-000392: FR-000382 / FEAT-00400: Manager records a response on FB-10. The response is stored. The original comment remains. This is a draft acceptance criterion, not an executed software test.
- AC-000393: FR-000383 / FEAT-00401: Manager escalates FB-10 to guest services. The escalation is recorded. FB-10 remains open until closed. This is a draft acceptance criterion, not an executed software test.
- AC-000394: FR-000384 / FEAT-00402: Manager closes FB-10 after the response. FB-10 becomes closed. Closing an unknown item is refused. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Feedback collection can operate without Hotel PMS.

## Unresolved decisions

Public review-platform obligations are not invented.
