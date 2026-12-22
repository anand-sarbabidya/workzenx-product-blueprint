# SUB-0008 Check-in and check-out

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-004 Front desk and night audit

## Feature inventory

- FEAT-00006 Check a guest in (PARTIALLY VERIFIED). FR-000130: The system shall allow an authorized user to check a guest in.
- FEAT-00007 Queue an arrival (VERIFIED). FR-000131: The system shall allow an authorized user to queue an arrival.
- FEAT-00043 Check a guest out (PARTIALLY VERIFIED). FR-000145: The system shall allow an authorized user to check a guest out.
- FEAT-00087 Check out from a departure list or report (VERIFIED). FR-000160: The system shall allow an authorized user to check a guest out from a departure list.
- FEAT-00094 Add an accompanying guest (PARTIALLY VERIFIED). FR-000166: The system shall allow an authorized user to add an accompanying guest to a stay.
- FEAT-00110 Complete mobile or guest self check-in (PARTIALLY VERIFIED). FR-000168: The system shall allow a guest to complete mobile or self check-in when that channel is enabled.
- FEAT-00160 Flag an arrival for advance check-in (VERIFIED). FR-000171: The system shall allow an authorized user to flag an arrival for advance check-in.
- FEAT-00161 Check in multiple arrivals together (VERIFIED). FR-000172: The system shall allow an authorized user to check in multiple arrivals together.
- FEAT-00162 Reverse a same-day check-in (VERIFIED). FR-000173: The system shall allow an authorized user to reverse a same-day check-in.
- FEAT-00163 Reinstate a checked-out reservation (VERIFIED). FR-000174: The system shall allow an authorized user to reinstate a checked-out reservation.
- FEAT-00286 Register a guest at arrival (PROPOSED). FR-000223: The system shall allow an authorized user to register a guest at arrival.
- FEAT-00287 Record identity verification status (PROPOSED). FR-000224: The system shall record whether required identity verification was completed.
- FEAT-00288 Perform early check-in (PROPOSED). FR-000225: The system shall allow early check-in when property policy allows it.
- FEAT-00289 Check in a walk-in guest (PROPOSED). FR-000226: The system shall allow an authorized user to check in a walk-in guest.
- FEAT-00290 Operate an in-house stay (PROPOSED). FR-000227: The system shall allow an authorized user to operate an in-house stay.
- FEAT-00291 Perform late check-out (PROPOSED). FR-000228: The system shall allow late check-out when property policy allows it.
- FEAT-00292 Perform express checkout (PROPOSED). FR-000229: The system shall allow express checkout when the folio and stay meet the property checkout rules.
- FEAT-00293 Handle a check-out exception (PROPOSED). FR-000230: The system shall record a check-out exception when check-out cannot complete.
- FEAT-00294 Change a room during the stay (PROPOSED). FR-000231: The system shall allow an authorized user to change the room of an in-house stay.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000130 (PARTIALLY VERIFIED): The system shall allow an authorized user to check a guest in.
- FR-000131 (VERIFIED): The system shall allow an authorized user to queue an arrival.
- FR-000145 (PARTIALLY VERIFIED): The system shall allow an authorized user to check a guest out.
- FR-000160 (VERIFIED): The system shall allow an authorized user to check a guest out from a departure list.
- FR-000166 (PARTIALLY VERIFIED): The system shall allow an authorized user to add an accompanying guest to a stay.
- FR-000168 (PARTIALLY VERIFIED): The system shall allow a guest to complete mobile or self check-in when that channel is enabled.
- FR-000171 (VERIFIED): The system shall allow an authorized user to flag an arrival for advance check-in.
- FR-000172 (VERIFIED): The system shall allow an authorized user to check in multiple arrivals together.
- FR-000173 (VERIFIED): The system shall allow an authorized user to reverse a same-day check-in.
- FR-000174 (VERIFIED): The system shall allow an authorized user to reinstate a checked-out reservation.
- FR-000223 (PROPOSED): The system shall allow an authorized user to register a guest at arrival.
- FR-000224 (PROPOSED): The system shall record whether required identity verification was completed.
- FR-000225 (PROPOSED): The system shall allow early check-in when property policy allows it.
- FR-000226 (PROPOSED): The system shall allow an authorized user to check in a walk-in guest.
- FR-000227 (PROPOSED): The system shall allow an authorized user to operate an in-house stay.
- FR-000228 (PROPOSED): The system shall allow late check-out when property policy allows it.
- FR-000229 (PROPOSED): The system shall allow express checkout when the folio and stay meet the property checkout rules.
- FR-000230 (PROPOSED): The system shall record a check-out exception when check-out cannot complete.
- FR-000231 (PROPOSED): The system shall allow an authorized user to change the room of an in-house stay.

## Operational behavior

Front-desk agent registers arrivals, records identity-verification status, queues arrivals, checks guests in, handles early, walk-in, and self check-in, operates in-house stays, changes rooms, and checks guests out, including late, express, departure-list, exception, reversal, and reinstatement paths.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00135 (confirmed_constraint): Check-in requires an active reservation for the current business date, or an authorized walk-in, and an assigned room that can be occupied.
- BR-00136 (confirmed_constraint): A queued arrival remains not checked in until a room is assigned and check-in is completed.
- BR-00150 (configurable_policy): Check-out requires an in-house stay. Whether an unsettled folio blocks check-out is property policy and is not fixed by this draft.
- BR-00165 (confirmed_constraint): A departure-list check-out uses the same check-out rules as an individual check-out.
- BR-00171 (confirmed_constraint): An accompanying guest is stored on the stay and does not create a second reservation.
- BR-00173 (configurable_policy): Self check-in is accepted only when the property has enabled it and the same room and reservation checks used at the desk are satisfied.
- BR-00176 (confirmed_constraint): An advance check-in flag does not itself make the guest in-house.
- BR-00177 (confirmed_constraint): Mass check-in completes only the arrivals that pass the individual check-in rules and reports the arrivals that fail.
- BR-00178 (configurable_policy): Same-day check-in reversal returns the stay to arrival status only when property policy allows reversal and later postings do not block it.
- BR-00179 (configurable_policy): Reinstatement of a checked-out stay is allowed only under property policy and only when the room can be occupied again.
- BR-00228 (confirmed_constraint): Registration records the arriving guest on the reservation before or during check-in.
- BR-00229 (unresolved_decision): Which identity documents are required remains unresolved under GAP-0018 and GAP-0022. The system records verification status and does not invent a document rule.
- BR-00230 (configurable_policy): Early check-in is allowed only when the property policy permits it and the room can be occupied.
- BR-00231 (confirmed_constraint): Walk-in check-in requires a walk-in reservation, an assignable room, and the same occupancy checks as a reserved arrival.
- BR-00232 (confirmed_constraint): In-house operations, including messages and accompanying guests, apply only while the stay is in-house.
- BR-00233 (configurable_policy): Late check-out extends occupancy past the scheduled departure only under property policy.
- BR-00234 (configurable_policy): Express checkout uses the same settlement and occupancy rules as desk checkout.
- BR-00235 (confirmed_constraint): A check-out exception leaves the stay in-house until the exception is resolved.
- BR-00236 (confirmed_constraint): A stay room change uses Room Management assignment and keeps the front-desk stay identity.

## Acceptance criteria

- AC-000140: FR-000130 / FEAT-00006: R-100 arrives on the business date with room 204 assigned and inspected. Agent checks the guest in. The stay becomes in-house. Check-in is refused when no room is assigned or the room is out of order. This is a draft acceptance criterion, not an executed software test.
- AC-000141: FR-000131 / FEAT-00007: R-100 arrives before a clean room is ready. Agent places the arrival in the Harbor queue. The guest is not in-house. When room 204 is released, the queued arrival can proceed to check-in. This is a draft acceptance criterion, not an executed software test.
- AC-000155: FR-000145 / FEAT-00043: In-house stay R-100 has a settled folio under the illustrative policy that settlement is required. Agent checks the guest out. The stay becomes checked out and room 204 is released to housekeeping. Check-out of a reservation that is not in-house is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000170: FR-000160 / FEAT-00087: Departure list for the business date includes R-100. Agent checks R-100 out from the list. The stay becomes checked out. A reservation that is not due to depart is not checked out from that list. This is a draft acceptance criterion, not an executed software test.
- AC-000176: FR-000166 / FEAT-00094: Agent adds accompanying guest Rahul to in-house stay R-100. The stay shows both guests. No second reservation is created. Adding a guest to a cancelled reservation is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000178: FR-000168 / FEAT-00110: Harbor enables self check-in. Guest completes self check-in for R-100 after identity status is recorded and room 204 is assigned. If self check-in is disabled, the guest is directed to the desk. Desk check-in remains available. This is a draft acceptance criterion, not an executed software test.
- AC-000181: FR-000171 / FEAT-00160: Agent flags R-100 for advance check-in. The reservation shows the flag. The stay remains not in-house until check-in is completed. This is a draft acceptance criterion, not an executed software test.
- AC-000182: FR-000172 / FEAT-00161: Agent selects three Harbor arrivals. Two check in. The third fails because no room is assigned. The failure is listed. The successful stays become in-house. This is a draft acceptance criterion, not an executed software test.
- AC-000183: FR-000173 / FEAT-00162: R-100 was checked in today. Supervisor reverses the check-in. The stay returns to arrival and room 204 is no longer occupied. Reversal on a later business date is refused unless a later confirmed policy allows it. This is a draft acceptance criterion, not an executed software test.
- AC-000184: FR-000174 / FEAT-00163: R-100 was checked out today. Supervisor reinstates the stay. The stay returns to in-house and room 204 is occupied again if it is still available. Reinstatement is refused when the room has already been assigned to another arrival. This is a draft acceptance criterion, not an executed software test.
- AC-000233: FR-000223 / FEAT-00286: Agent registers guest Asha against R-100. The registration is stored. Registration of a cancelled reservation is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000234: FR-000224 / FEAT-00287: Agent records identity verification as completed for Asha. Check-in can proceed when the property requires a recorded status. The draft does not name a mandatory document type. This is a draft acceptance criterion, not an executed software test.
- AC-000235: FR-000225 / FEAT-00288: Harbor policy allows early check-in after an illustrative hour. Agent checks R-100 in early because room 204 is ready. If policy forbids early check-in, the action is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000236: FR-000226 / FEAT-00289: Agent creates walk-in R-120, assigns room 208, and checks the guest in. The stay becomes in-house. Walk-in check-in without an assignable room is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000237: FR-000227 / FEAT-00290: Agent opens in-house stay R-100 and records a guest message. The message is stored on the stay. The same operation is refused after check-out unless reinstated. This is a draft acceptance criterion, not an executed software test.
- AC-000238: FR-000228 / FEAT-00291: Harbor policy allows late check-out until an illustrative hour. Agent extends R-100. If policy forbids it, late check-out is refused. The hour is an example. This is a draft acceptance criterion, not an executed software test.
- AC-000239: FR-000229 / FEAT-00292: R-100 is eligible for express checkout and the folio is settled. The guest completes express checkout. An unsettled folio blocks express checkout when policy requires settlement. This is a draft acceptance criterion, not an executed software test.
- AC-000240: FR-000230 / FEAT-00293: Check-out of R-100 fails because the folio cannot be settled. The exception is stored and the guest remains in-house. This is a draft acceptance criterion, not an executed software test.
- AC-000241: FR-000231 / FEAT-00294: Agent moves in-house stay R-100 from room 204 to room 208. Front desk shows room 208. Housekeeping receives the departure condition for room 204. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Front desk and night audit depend on reservation and room context. Night audit is a business-date process inside this module, not a standalone product.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.
