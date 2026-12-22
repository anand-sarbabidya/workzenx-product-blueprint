# SUB-0066 Parking access

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-044 Parking and valet

## Feature inventory

- FEAT-00142 Control parking access and payment (PARTIALLY VERIFIED). FR-000395: The system shall control parking access and payment.
- FEAT-00435 Record parking entry (PROPOSED). FR-000435: The system shall record parking entry and create a ticket.
- FEAT-00436 Record parking exit (PROPOSED). FR-000436: The system shall record parking exit for an eligible ticket.
- FEAT-00437 Record parking payment (PROPOSED). FR-000437: The system shall record payment against a parking ticket.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000395 (PARTIALLY VERIFIED): The system shall control parking access and payment.
- FR-000435 (PROPOSED): The system shall record parking entry and create a ticket.
- FR-000436 (PROPOSED): The system shall record parking exit for an eligible ticket.
- FR-000437 (PROPOSED): The system shall record payment against a parking ticket.

## Actors and responsibilities

Valet records entry and exit. Cashier records parking payment.

## Master data requirements

Business, location, ticket, vehicle reference, entry time, and payment state.

## Preconditions and triggers

Parking is active. Trigger is entry, payment, or exit.

## Inputs and outputs

Inputs are vehicle reference, location, and payment reference. Outputs are ticket state.

## Business processing logic

Create a ticket on entry. Payment marks the ticket paid when required. Exit closes a paid or free ticket according to configuration.

## Validation requirements

Location and ticket reference are required. Exit of an unpaid ticket is refused when payment is required.

## Configuration options

Whether payment is required before exit is business configuration.

## Statuses and state transitions

Open, paid, or exited.

## Approval and rejection mechanisms

Fee waiver may require supervisor authority.

## Permissions and data visibility

Valet staff see tickets for authorized locations only.

## Notifications and escalations

Notify the supervisor when an exit is attempted on an unpaid ticket.

## Exception handling

Unknown ticket, unpaid exit, and wrong business are refused.

## Audit requirements

Record entry, payment, waiver, and exit.

## Reporting requirements

Open tickets and unpaid tickets are reported for the permitted location.

## Business rules

- BR-00400 (confirmed_constraint): A parking ticket belongs to one location. Exit follows the configured payment rule.
- BR-00440 (confirmed_constraint): An entry ticket belongs to one parking location.
- BR-00441 (confirmed_constraint): Exit closes the ticket. An unpaid ticket cannot exit when payment is required.
- BR-00442 (confirmed_constraint): Payment belongs to one ticket. Recording payment does not itself open a hotel folio.

## Acceptance criteria

- AC-000405: FR-000395 / FEAT-00142: Valet records Harbor ticket PK-10 on entry. Exit before required payment is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000445: FR-000435 / FEAT-00435: Valet records entry for vehicle illustrative plate H-10. Ticket PK-10 is open. This is a draft acceptance criterion, not an executed software test.
- AC-000446: FR-000436 / FEAT-00436: Valet records exit for paid ticket PK-10. PK-10 becomes exited. This is a draft acceptance criterion, not an executed software test.
- AC-000447: FR-000437 / FEAT-00437: Cashier records payment for PK-10. PK-10 becomes paid. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Parking can operate without Hotel PMS.

## Unresolved decisions

Municipal parking rules are not invented.
