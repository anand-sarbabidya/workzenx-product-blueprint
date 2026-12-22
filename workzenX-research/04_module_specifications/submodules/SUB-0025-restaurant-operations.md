# SUB-0025 Restaurant operations

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-017 Restaurant management

## Feature inventory

- FEAT-00149 Represent restaurant management beyond the register (PROPOSED). FR-000399: The system shall represent restaurant management beyond the register.
- FEAT-00403 Open a restaurant service period (PROPOSED). FR-000403: The system shall open a restaurant service period for an outlet.
- FEAT-00404 Seat a restaurant table (PROPOSED). FR-000404: The system shall seat a party at a restaurant table.
- FEAT-00405 Send a kitchen ticket (PROPOSED). FR-000405: The system shall send ordered items to the kitchen as a ticket.
- FEAT-00406 Mark a kitchen ticket prepared (PROPOSED). FR-000406: The system shall mark a kitchen ticket prepared.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000399 (PROPOSED): The system shall represent restaurant management beyond the register.
- FR-000403 (PROPOSED): The system shall open a restaurant service period for an outlet.
- FR-000404 (PROPOSED): The system shall seat a party at a restaurant table.
- FR-000405 (PROPOSED): The system shall send ordered items to the kitchen as a ticket.
- FR-000406 (PROPOSED): The system shall mark a kitchen ticket prepared.

## Actors and responsibilities

Outlet manager opens a service period. Server seats a table and sends items to the kitchen. Kitchen staff mark a ticket prepared.

## Master data requirements

Business, outlet, table, service period, order ticket, and menu item.

## Preconditions and triggers

Restaurant management is active. Trigger is service opening, seating, ticket send, or ticket completion.

## Inputs and outputs

Inputs are outlet, table, items, and quantities. Outputs are ticket state and table state.

## Business processing logic

Open the service period for one outlet. Seat the table. Send ordered items as a kitchen ticket. Mark the ticket prepared when kitchen work is done. Settlement remains in point of sale when that module is active.

## Validation requirements

Outlet, table, and at least one item are required. A ticket for a closed service period is refused.

## Configuration options

Table layout and whether a ticket may be sent before seating are business configuration.

## Statuses and state transitions

Table free, seated, or closed. Ticket sent, prepared, or cancelled.

## Approval and rejection mechanisms

Voiding a sent ticket may require manager authority.

## Permissions and data visibility

Servers see tickets for their authorized outlet. Kitchen staff see tickets for that outlet.

## Notifications and escalations

Notify the kitchen when a ticket is sent. Notify the server when a ticket is prepared.

## Exception handling

Closed service, missing item, and wrong outlet are refused.

## Audit requirements

Record service open, seat, ticket send, preparation, and void.

## Reporting requirements

Open tables and open kitchen tickets are reported for the permitted outlet.

## Business rules

- BR-00404 (unresolved_decision): Restaurant management covers service and kitchen coordination. The baseline feature remains proposed because competitor procedure evidence was incomplete. Missing documentation does not exclude the function.
- BR-00408 (confirmed_constraint): A service period belongs to one outlet and one business. Tickets are accepted only while the period is open.
- BR-00409 (confirmed_constraint): A seated table belongs to one outlet. A table already seated cannot be seated again.
- BR-00410 (unresolved_decision): Kitchen management remains an unresolved mandate seed. A sent ticket is the intended kitchen handoff and does not close FSEED-085.
- BR-00411 (unresolved_decision): Kitchen completion remains part of unresolved FSEED-085. Prepared status does not settle the check.

## Acceptance criteria

- AC-000409: FR-000399 / FEAT-00149: Outlet manager opens Harbor restaurant service and server seats table T-4. The service record exists without a point-of-sale payment. The feature remains proposed. This is a draft acceptance criterion, not an executed software test.
- AC-000413: FR-000403 / FEAT-00403: Manager opens Harbor dinner service. Table seating is allowed. A ticket after the service is closed is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000414: FR-000404 / FEAT-00404: Server seats table T-4 for 2 illustrative guests. T-4 becomes seated. Seating T-4 again is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000415: FR-000405 / FEAT-00405: Server sends soup and rice for table T-4. Kitchen ticket KT-10 is created. FSEED-085 remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000416: FR-000406 / FEAT-00406: Kitchen marks KT-10 prepared. The ticket shows prepared. The restaurant check remains open for point of sale. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Restaurant service can operate without Hotel PMS. Payment settlement can wait for point of sale.

## Unresolved decisions

FSEED-085 kitchen workflow remains unresolved. This draft specifies intended ticket handling and does not close the seed.
