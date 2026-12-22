# SUB-0003 Room allocation

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-002 Room management

## Feature inventory

- FEAT-00005 View the room diary and assign rooms (PARTIALLY VERIFIED). FR-000129: The system shall allow an authorized user to view the room diary and assign a room to a reservation.
- FEAT-00164 Place a room on hold (VERIFIED). FR-000175: The system shall allow an authorized user to place a room on hold.
- FEAT-00165 Swap or shift assigned rooms (VERIFIED). FR-000176: The system shall allow an authorized user to swap or shift assigned rooms.
- FEAT-00166 Move an in-house guest to another room (VERIFIED). FR-000177: The system shall allow an authorized user to move an in-house guest to another room.
- FEAT-00167 Batch-assign rooms to arrivals (VERIFIED). FR-000178: The system shall allow an authorized user to batch-assign rooms to arrivals.
- FEAT-00271 Allocate a room type to a reservation (PROPOSED). FR-000208: The system shall allow a reservation to hold a room type before a physical room is assigned.
- FEAT-00272 Change an assigned room (PROPOSED). FR-000209: The system shall allow an authorized user to change an assigned room.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000129 (PARTIALLY VERIFIED): The system shall allow an authorized user to view the room diary and assign a room to a reservation.
- FR-000175 (VERIFIED): The system shall allow an authorized user to place a room on hold.
- FR-000176 (VERIFIED): The system shall allow an authorized user to swap or shift assigned rooms.
- FR-000177 (VERIFIED): The system shall allow an authorized user to move an in-house guest to another room.
- FR-000178 (VERIFIED): The system shall allow an authorized user to batch-assign rooms to arrivals.
- FR-000208 (PROPOSED): The system shall allow a reservation to hold a room type before a physical room is assigned.
- FR-000209 (PROPOSED): The system shall allow an authorized user to change an assigned room.

## Operational behavior

Front-desk or rooms controller views the diary, holds rooms, allocates a room type, assigns a physical room, swaps or changes rooms, moves an in-house guest, and batch-assigns arrivals.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00134 (confirmed_constraint): A room assignment must use a room in the same property as the reservation and must not assign a room that is blocked for those dates.
- BR-00180 (configurable_policy): A held room is withheld from ordinary assignment until the hold is released. Hold duration is property configuration.
- BR-00181 (confirmed_constraint): A room swap exchanges assignments only when both rooms belong to the same property and both reservations can occupy the target room.
- BR-00182 (confirmed_constraint): An in-house room move releases the previous room for the remaining stay and assigns the new room only inside the same property.
- BR-00183 (confirmed_constraint): Batch assignment assigns only arrivals that still lack a room and skips an arrival that fails room eligibility.
- BR-00213 (confirmed_constraint): Room-type allocation and physical room assignment are distinct. Allocation does not occupy a physical room.
- BR-00214 (confirmed_constraint): A room change replaces the assigned physical room and keeps the reservation identity.

## Acceptance criteria

- AC-000139: FR-000129 / FEAT-00005: Reservation R-100 at Harbor needs a king room for two illustrative nights. The front-desk agent opens the Harbor room diary and assigns room 204. The assignment is stored on R-100. Room 204 at Quay cannot be assigned to the Harbor reservation. This is a draft acceptance criterion, not an executed software test.
- AC-000185: FR-000175 / FEAT-00164: Supervisor places Harbor room 205 on hold for an arriving VIP. The room diary shows the hold. Ordinary assignment of room 205 is refused while the hold is active. Releasing the hold returns the room to assignment. The hold length in this example is illustrative. This is a draft acceptance criterion, not an executed software test.
- AC-000186: FR-000176 / FEAT-00165: R-100 is assigned room 204 and R-101 is assigned room 206. The agent swaps the assignments. R-100 receives 206 and R-101 receives 204. A swap involving a room blocked for those dates is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000187: FR-000177 / FEAT-00166: Guest of R-100 is in-house in room 204. The agent moves the stay to room 208. Room 204 is no longer the occupied room for the remaining stay. The folio remains on R-100. A move to a room in another property is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000188: FR-000178 / FEAT-00167: Harbor has three unassigned arrivals. The agent runs batch assignment. Two arrivals receive eligible rooms. The third remains unassigned because no eligible room is free. The failed arrival is listed and is not silently assigned. This is a draft acceptance criterion, not an executed software test.
- AC-000218: FR-000208 / FEAT-00271: R-100 is allocated room type King and has no physical room yet. Inventory shows one King allocated. Room 204 remains unassigned. This is a draft acceptance criterion, not an executed software test.
- AC-000219: FR-000209 / FEAT-00272: R-100 changes from room 204 to room 208. The reservation remains R-100. Room 204 is released from that assignment. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Room Management may operate with minimum property and room master data. Reservation, housekeeping, and maintenance integrations are optional. Commercial standalone viability still requires additional evidence.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.

## Entity states

A room assignment is unassigned, held, assigned, or changed. An in-house move ends the previous assignment and creates the new assignment. A refused assignment leaves the reservation unassigned.
