# SUB-0027 Dining booking

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-019 Dining reservations

## Feature inventory

- FEAT-00124 Book a dining reservation (PARTIALLY VERIFIED). FR-000387: The system shall book a dining reservation.
- FEAT-00415 Modify a dining reservation (PROPOSED). FR-000415: The system shall allow an authorized user to modify a dining reservation.
- FEAT-00416 Cancel a dining reservation (PROPOSED). FR-000416: The system shall allow cancellation of a dining reservation with a reason.
- FEAT-00417 Seat a dining reservation (PROPOSED). FR-000417: The system shall seat a booked dining reservation.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000387 (PARTIALLY VERIFIED): The system shall book a dining reservation.
- FR-000415 (PROPOSED): The system shall allow an authorized user to modify a dining reservation.
- FR-000416 (PROPOSED): The system shall allow cancellation of a dining reservation with a reason.
- FR-000417 (PROPOSED): The system shall seat a booked dining reservation.

## Actors and responsibilities

Host books and modifies reservations. Guest or host cancels. Host seats the party.

## Master data requirements

Business, outlet, reservation, date, time, party size, and guest contact.

## Preconditions and triggers

Dining reservations is active. Trigger is book, modify, cancel, or seat.

## Inputs and outputs

Inputs are outlet, time, party size, and contact. Outputs are reservation state.

## Business processing logic

Book the reservation if the configured capacity allows. Modification changes time or party size. Cancellation records a reason. Seating marks arrival and may notify restaurant service.

## Validation requirements

Outlet, time, party size, and contact are required. Party size must be positive. Seating a cancelled reservation is refused.

## Configuration options

Capacity and booking window are business configuration.

## Statuses and state transitions

Booked, modified, cancelled, seated, or no-show.

## Approval and rejection mechanisms

Cancellation does not require approval in this draft. Deposit handling remains unresolved.

## Permissions and data visibility

Hosts see reservations for authorized outlets only.

## Notifications and escalations

Notify the host when a reservation is cancelled.

## Exception handling

Over capacity, missing contact, and wrong outlet are refused.

## Audit requirements

Record book, modify, cancel, seat, and no-show.

## Reporting requirements

Reservations by service date are reported for the permitted outlet.

## Business rules

- BR-00392 (confirmed_constraint): A dining reservation belongs to one outlet and records date, time, party size, and contact.
- BR-00420 (confirmed_constraint): Modification keeps the reservation identity and records the new time or party size.
- BR-00421 (confirmed_constraint): Cancellation retains history and frees the held capacity.
- BR-00422 (confirmed_constraint): Seating is allowed only for a booked or modified reservation.

## Acceptance criteria

- AC-000397: FR-000387 / FEAT-00124: Host books Harbor reservation DN-10 for 2 guests at an illustrative time. DN-10 is stored. A booking with party size 0 is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000425: FR-000415 / FEAT-00415: Host changes DN-10 party size to 3. The new size is stored on DN-10. This is a draft acceptance criterion, not an executed software test.
- AC-000426: FR-000416 / FEAT-00416: Host cancels DN-10 with reason guest request. DN-10 becomes cancelled. Cancellation without a reason is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000427: FR-000417 / FEAT-00417: Host seats DN-11. DN-11 becomes seated. Seating cancelled DN-10 is refused. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Dining reservations can operate without Hotel PMS.

## Unresolved decisions

Deposit and cancellation fees remain unresolved.
