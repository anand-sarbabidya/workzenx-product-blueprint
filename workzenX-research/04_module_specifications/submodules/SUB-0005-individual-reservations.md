# SUB-0005 Individual reservations

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-003 Reservation management

## Feature inventory

- FEAT-00002 Search availability and create a reservation (PARTIALLY VERIFIED). FR-000126: The system shall allow an authorized user to search availability and create a reservation.
- FEAT-00003 Cancel or reinstate a reservation (VERIFIED). FR-000127: The system shall allow an authorized user to cancel or reinstate a reservation.
- FEAT-00037 Book a member rate or multi-leg stay (VERIFIED). FR-000139: The system shall allow an authorized user to book a member rate or a multi-leg stay.
- FEAT-00063 Create a walk-in reservation (PARTIALLY VERIFIED). FR-000151: The system shall allow an authorized user to create a walk-in reservation.
- FEAT-00091 Create a split-stay reservation (VERIFIED). FR-000163: The system shall allow an authorized user to create a split-stay reservation.
- FEAT-00093 Issue a booking confirmation (PARTIALLY VERIFIED). FR-000165: The system shall allow an authorized user to issue a booking confirmation.
- FEAT-00176 Book a multi-leg stay (VERIFIED). FR-000179: The system shall allow an authorized user to book a multi-leg stay.
- FEAT-00275 Create a corporate reservation (PROPOSED). FR-000212: The system shall allow an authorized user to create a corporate reservation.
- FEAT-00276 Modify a reservation (PROPOSED). FR-000213: The system shall allow an authorized user to modify a reservation.
- FEAT-00277 Record a reservation deposit or guarantee (PROPOSED). FR-000214: The system shall allow an authorized user to record a reservation deposit or guarantee.
- FEAT-00278 Process a no-show (PROPOSED). FR-000215: The system shall allow an authorized user to process a reservation no-show.
- FEAT-00279 Place a reservation on a waiting list (PROPOSED). FR-000216: The system shall allow an authorized user to place a request on a waiting list when availability is absent.
- FEAT-00280 Schedule arrival and departure (PROPOSED). FR-000217: The system shall store scheduled arrival and departure for a reservation.
- FEAT-00281 Record booking source and guest details (PROPOSED). FR-000218: The system shall record booking source and guest details on a reservation.
- FEAT-00282 Select a room type during booking (PROPOSED). FR-000219: The system shall allow an authorized user to select a room type during booking.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000126 (PARTIALLY VERIFIED): The system shall allow an authorized user to search availability and create a reservation.
- FR-000127 (VERIFIED): The system shall allow an authorized user to cancel or reinstate a reservation.
- FR-000139 (VERIFIED): The system shall allow an authorized user to book a member rate or a multi-leg stay.
- FR-000151 (PARTIALLY VERIFIED): The system shall allow an authorized user to create a walk-in reservation.
- FR-000163 (VERIFIED): The system shall allow an authorized user to create a split-stay reservation.
- FR-000165 (PARTIALLY VERIFIED): The system shall allow an authorized user to issue a booking confirmation.
- FR-000179 (VERIFIED): The system shall allow an authorized user to book a multi-leg stay.
- FR-000212 (PROPOSED): The system shall allow an authorized user to create a corporate reservation.
- FR-000213 (PROPOSED): The system shall allow an authorized user to modify a reservation.
- FR-000214 (PROPOSED): The system shall allow an authorized user to record a reservation deposit or guarantee.
- FR-000215 (PROPOSED): The system shall allow an authorized user to process a reservation no-show.
- FR-000216 (PROPOSED): The system shall allow an authorized user to place a request on a waiting list when availability is absent.
- FR-000217 (PROPOSED): The system shall store scheduled arrival and departure for a reservation.
- FR-000218 (PROPOSED): The system shall record booking source and guest details on a reservation.
- FR-000219 (PROPOSED): The system shall allow an authorized user to select a room type during booking.

## Operational behavior

Reservation agent searches availability, selects a room type, records guest and source, creates individual, walk-in, corporate, split-stay, and multi-leg reservations, confirms, modifies, guarantees, cancels, reinstates, marks no-show, waitlists, and schedules arrival and departure.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00131 (confirmed_constraint): A reservation is created only when the search finds sellable availability for the requested property, dates, and room type.
- BR-00132 (configurable_policy): Cancellation releases the reservation's claim on availability. Whether a cancelled reservation may be reinstated, and until when, is property policy.
- BR-00144 (confirmed_constraint): A member rate applies only when the guest record carries the required membership. A multi-leg stay keeps each leg's dates and property.
- BR-00156 (confirmed_constraint): A walk-in reservation uses the current business date as the arrival date and still requires sellable availability.
- BR-00168 (confirmed_constraint): A split stay stores more than one room segment for the same reservation and keeps each segment's dates contiguous or explicitly separated.
- BR-00170 (confirmed_constraint): A confirmation is issued only for a stored reservation and identifies that reservation and property.
- BR-00184 (confirmed_constraint): Each leg of a multi-leg stay has its own dates. A later leg does not overwrite an earlier leg.
- BR-00217 (confirmed_constraint): A corporate reservation stores the company identity and still requires availability.
- BR-00218 (configurable_policy): A modification that changes dates or room type rechecks availability. Which fields may change after confirmation is property policy.
- BR-00219 (configurable_policy): Whether a reservation requires a deposit or guarantee is property policy. Payment capture remains outside reservation management.
- BR-00220 (configurable_policy): A no-show releases the room claim. Whether a no-show charge is posted is property policy and folio behavior.
- BR-00221 (configurable_policy): A waiting-list entry is not a confirmed reservation and does not consume sellable inventory.
- BR-00222 (confirmed_constraint): Scheduled arrival and departure dates determine the stay window used by availability and front desk.
- BR-00223 (confirmed_constraint): A reservation stores the booking source and the primary guest. Guest privacy and retention rules remain unresolved under GAP-0020.
- BR-00224 (confirmed_constraint): Booking selects a room type. Physical room assignment may happen later.

## Acceptance criteria

- AC-000136: FR-000126 / FEAT-00002: Agent searches Harbor for two illustrative nights and a king room. Availability exists. The agent creates reservation R-100 for guest Asha. The reservation belongs to Harbor. A search with no sellable king room does not create the reservation. This is a draft acceptance criterion, not an executed software test.
- AC-000137: FR-000127 / FEAT-00003: Agent cancels R-100. The reservation becomes cancelled and its room claim is released. An authorized reinstatement returns R-100 to active when the illustrative policy allows it. Reinstatement after the policy cutoff is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000149: FR-000139 / FEAT-00037: Member guest books a Harbor stay on the member rate. The rate is stored on the reservation. A non-member cannot receive that member rate. A multi-leg stay stores each leg separately. This is a draft acceptance criterion, not an executed software test.
- AC-000161: FR-000151 / FEAT-00063: Guest arrives without a booking. Agent creates walk-in reservation R-120 for Harbor on the current business date. The reservation is created because a room is sellable. If no room is sellable, the walk-in is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000173: FR-000163 / FEAT-00091: Agent creates R-130 with room 204 for the first illustrative night and room 208 for the second. Both segments belong to Harbor. The reservation shows both segments. A segment using a Quay room is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000175: FR-000165 / FEAT-00093: Agent issues a confirmation for R-100. The confirmation identifies Harbor and R-100. A confirmation cannot be issued for a reservation that was not stored. Delivery failure is recorded and does not delete the reservation. This is a draft acceptance criterion, not an executed software test.
- AC-000189: FR-000179 / FEAT-00176: Agent books a stay with a Harbor leg and a later Quay leg only when the user is authorized for both properties. Each leg keeps its own dates and property. An unauthorized user cannot add the Quay leg. This is a draft acceptance criterion, not an executed software test.
- AC-000222: FR-000212 / FEAT-00275: Agent creates corporate reservation R-140 for company Northwind at Harbor. The company is stored on the reservation. No availability means the reservation is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000223: FR-000213 / FEAT-00276: Agent changes R-100 departure by one illustrative night. Availability is rechecked and the new dates are stored. A date change with no availability is refused and the original dates remain. This is a draft acceptance criterion, not an executed software test.
- AC-000224: FR-000214 / FEAT-00277: Agent records a guarantee on R-100. The reservation shows guaranteed. No card authorization is performed by this module. Deposit amount in the example is illustrative. This is a draft acceptance criterion, not an executed software test.
- AC-000225: FR-000215 / FEAT-00278: R-100 did not arrive by the illustrative cutoff. Agent marks the reservation no-show. The room claim is released. Any no-show charge is posted only if folio policy and folio activation allow it. This is a draft acceptance criterion, not an executed software test.
- AC-000226: FR-000216 / FEAT-00279: No king room is sellable. Agent places guest Asha on the Harbor waiting list. No reservation confirmation is issued. When a room becomes sellable, an authorized user may convert the entry. This is a draft acceptance criterion, not an executed software test.
- AC-000227: FR-000217 / FEAT-00280: R-100 is scheduled to arrive on one illustrative date and depart two nights later. Front desk uses those dates for the arrival and departure lists. This is a draft acceptance criterion, not an executed software test.
- AC-000228: FR-000218 / FEAT-00281: Agent records source Direct and guest Asha on R-100. Both values are stored. The draft does not set a retention period. This is a draft acceptance criterion, not an executed software test.
- AC-000229: FR-000219 / FEAT-00282: Agent selects King for R-100. The reservation holds the King allocation. No physical room is required at booking. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Reservation Management is a viable standalone candidate when it holds its own availability view or receives availability from Room Management.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.
