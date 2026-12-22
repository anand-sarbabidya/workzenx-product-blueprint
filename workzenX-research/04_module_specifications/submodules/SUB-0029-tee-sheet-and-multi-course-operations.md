# SUB-0029 Tee sheet and multi-course operations

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-021 Golf and recreation

## Feature inventory

- FEAT-00141 Operate a golf tee sheet and multi-course operation (PARTIALLY VERIFIED). FR-000394: The system shall operate a golf tee sheet and multi-course operation.
- FEAT-00421 Book a tee time (PROPOSED). FR-000421: The system shall book an open tee time.
- FEAT-00422 Check in a tee time (PROPOSED). FR-000422: The system shall check in a booked tee time.
- FEAT-00423 Cancel a tee time (PROPOSED). FR-000423: The system shall cancel a booked tee time.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000394 (PARTIALLY VERIFIED): The system shall operate a golf tee sheet and multi-course operation.
- FR-000421 (PROPOSED): The system shall book an open tee time.
- FR-000422 (PROPOSED): The system shall check in a booked tee time.
- FR-000423 (PROPOSED): The system shall cancel a booked tee time.

## Actors and responsibilities

Starter books a tee time and checks players in. Course manager operates more than one course.

## Master data requirements

Business, course, tee time, player, and booking.

## Preconditions and triggers

Golf operations is active. Trigger is book, check-in, cancel, or course selection.

## Inputs and outputs

Inputs are course, time, players, and booking contact. Outputs are tee-sheet state.

## Business processing logic

Book an open tee time on one course. Check-in records arrival. Multi-course operation keeps each tee sheet separate. A player may be moved only by an authorized change.

## Validation requirements

Course, time, and at least one player are required. Booking a closed tee time is refused.

## Configuration options

Tee interval and maximum players are business configuration.

## Statuses and state transitions

Open, booked, checked in, completed, or cancelled.

## Approval and rejection mechanisms

Moving a booked group may require starter authority.

## Permissions and data visibility

Starters see tee sheets for authorized courses only.

## Notifications and escalations

Notify the starter when a booking is cancelled.

## Exception handling

Closed time, excess players, and wrong course are refused.

## Audit requirements

Record book, check-in, move, and cancel.

## Reporting requirements

Tee sheet by course and date is reported for the permitted business.

## Business rules

- BR-00399 (confirmed_constraint): Each course has its own tee sheet. A booking belongs to one course and one tee time.
- BR-00426 (confirmed_constraint): A booked tee time cannot be booked again for the same course and time.
- BR-00427 (confirmed_constraint): Check-in is allowed only for a booked tee time.
- BR-00428 (confirmed_constraint): Cancellation retains history and returns the tee time to open.

## Acceptance criteria

- AC-000404: FR-000394 / FEAT-00141: Starter views Harbor course tee sheet for an illustrative date. A booking on course 1 does not occupy course 2. This is a draft acceptance criterion, not an executed software test.
- AC-000431: FR-000421 / FEAT-00421: Starter books Harbor course 1 at an illustrative time for player Asha. The time becomes booked. A second booking of the same time is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000432: FR-000422 / FEAT-00422: Starter checks in Asha's tee time. The booking becomes checked in. Check-in of an open time is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000433: FR-000423 / FEAT-00423: Starter cancels the booking. The tee time becomes open again. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Golf operations can run without Hotel PMS.

## Unresolved decisions

Handicap and retail rules remain unresolved.
