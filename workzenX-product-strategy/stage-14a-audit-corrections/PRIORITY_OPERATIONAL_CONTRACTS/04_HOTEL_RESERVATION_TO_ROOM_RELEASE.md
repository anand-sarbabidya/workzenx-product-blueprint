# Hotel reservation through room release

Date: 2026-12-24
Status: Developer-level specification for review. Not implementation.
Shared rules: `00_SHARED_RULES.md`.

Journey boundary: configure the property and rooms, create and change a reservation, check the guest in and out, clean and inspect the room, and release the room only under the open HRS-DEC-003 rule. Night audit, cashier close, and business-date advance remain future coverage and HRS-DEC-004. They are not on this journey's completion path.

Checkout marks the room unclean. Checkout does not release the room.

## FEAT-00252 Configure a hotel property

- Classification: Specified with open limitation
- Operation class: Configuration change
- Module: MOD-001

1. Business objective: Record the property that lodging operations use.
2. Actor: Property administrator.
3. Permission and scope: Controlled recommendation `property.configure`, business scope.
4. Entry point: Property setup. Proposed operation `POST /properties`.
5. Inputs: property name, business, timezone, site.
6. Preconditions: Business exists. Site belongs to the business.
7. Business rules: A property can be configured without activating channel management. Multiple properties stay inside the tenant and respect business access. Catalog coverage for MOD-001 is future; this contract specifies the minimum property record the reservation journey needs and does not mark the whole module implementation-ready.
8. Validation: Property name required. Site outside the business 422.
9. Success: Property stored.
10. State change: Property draft to active when required settings exist.
11. Records: Property owned by MOD-001.
12. Cross-module effects: Rooms and reservations reference the property.
13. Notification and audit: Property configuration audited.
14. API: `POST /properties`.
15. Failure: 422. No property stored.
16. Recovery: Correct fields and retry.
17. Acceptance: Configuring a property does not activate channel management.
18. Sources: MOD-001 Stage 14 boundary; hospitality hierarchy.
19. Unresolved: MOD-001 catalog coverage remains future. MBD-002 for property versus business.
20. Dependencies: FEAT-00231, FEAT-00217.

## FEAT-00254 Maintain property operational settings and policies

- Classification: Specified with open limitation
- Operation class: Configuration change
- Module: MOD-001

1. Business objective: Store property policies that arrival and room release read, without closing open hospitality decisions.
2. Actor: Property administrator.
3. Permission and scope: `property.configure`.
4. Entry point: Property policies.
5. Inputs: inspection required flag, not-ready arrival handling, out-of-service sellability.
6. Preconditions: Property exists.
7. Business rules: HRS-DEC-001, HRS-DEC-002, and HRS-DEC-003 remain open. The specification stores the policy choice as unset until the stakeholder decides. An unset not-ready rule does not silently check a guest into a not-ready room. An unset release rule does not treat inspection PASS as Ready.
8. Validation: Unknown policy key 422.
9. Success: Policy stored, including unset open decisions.
10. State change: Configuration only.
11. Records: Property policy owned by MOD-001.
12. Cross-module effects: Front desk and housekeeping read the policy.
13. Notification and audit: Policy change audited.
14. API: `PUT /properties/{id}/policies`.
15. Failure: Prior policy remains.
16. Recovery: Resubmit.
17. Acceptance: Saving property policy does not set a room Ready.
18. Sources: HRS-DEC-001, HRS-DEC-002, HRS-DEC-003.
19. Unresolved: Those three decisions.
20. Dependencies: FEAT-00252.

## FEAT-00263 Define room types and categories

- Classification: Developer contract for review
- Operation class: Configuration change
- Module: MOD-002

1. Business objective: Define the room types that availability and reservation use.
2. Actor: Property administrator.
3. Permission and scope: Property configuration authority.
4. Entry point: Room types. Proposed operation `POST /room-types`.
5. Inputs: room type code, name, property, occupancy capacity reference.
6. Preconditions: Property active. MOD-002 active.
7. Business rules: Room type code unique in the property. A room type is not a physical room.
8. Validation: Duplicate code 409.
9. Success: Room type stored.
10. State change: Room type active or inactive.
11. Records: Room type owned by MOD-002.
12. Cross-module effects: Reservation selects a room type. FEAT-00282.
13. Notification and audit: Room type change audited.
14. API: `POST /room-types`.
15. Failure: 409 or 422.
16. Recovery: No second room type is created.
17. Acceptance: Creating a room type does not create physical inventory.
18. Sources: MOD-002 feature inventory.
19. Unresolved: None for the definition itself.
20. Dependencies: FEAT-00252, FEAT-00220 for MOD-002.

## FEAT-00264 Maintain physical room inventory

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-002

1. Business objective: Maintain physical rooms that can be assigned, cleaned, and restricted.
2. Actor: Property administrator.
3. Permission and scope: Property configuration authority.
4. Entry point: Room inventory. Proposed operation `POST /rooms`.
5. Inputs: room number, room type, property, active flag.
6. Preconditions: Room type exists.
7. Business rules: Room number unique in the property. An inactive room cannot be newly assigned. History remains.
8. Validation: Unknown room type 422. Duplicate room number 409.
9. Success: Room stored.
10. State change: Room active or inactive. Housekeeping condition is a separate record. FEAT-00268.
11. Records: Physical room owned by MOD-002.
12. Cross-module effects: Assignment, housekeeping, and maintenance reference the room.
13. Notification and audit: Inventory change audited.
14. API: `POST /rooms`.
15. Failure: 409 or 422.
16. Recovery: Failed create stores no room.
17. Acceptance: A reservation cannot be assigned a room number that does not exist.
18. Sources: MOD-002 inventory feature.
19. Unresolved: None for inventory identity.
20. Dependencies: FEAT-00263.

## FEAT-00274 Distinguish sellable availability from physical inventory

- Classification: Specified with open limitation
- Operation class: Read-only query with a derived availability result
- Module: MOD-002

1. Business objective: Show sellable availability separately from the count of physical rooms.
2. Actor: Reservation agent or front desk.
3. Permission and scope: Reservation or front-desk read scope.
4. Entry point: Availability. Proposed operation `GET /properties/{id}/availability`.
5. Inputs: property, stay dates, room type.
6. Preconditions: Property, room types, and rooms exist.
7. Business rules: Physical inventory counts active rooms. Sellable availability subtracts rooms that are not sellable for those dates, including assigned stays and restrictions that the property treats as unsellable. Out-of-service sellability remains HRS-DEC-002. Until that decision, an out-of-service room is excluded from sellable availability and the exclusion is labeled provisional.
8. Validation: End date before start date 422.
9. Success: Availability returned with physical count and sellable count.
10. State change: None.
11. Records: Read of rooms, reservations, and restrictions.
12. Cross-module effects: Reservation create uses this result.
13. Notification and audit: None for an authorized read.
14. API: `GET /properties/{id}/availability`.
15. Failure: 422.
16. Recovery: Correct dates.
17. Acceptance: An out-of-service room is not counted as sellable while HRS-DEC-002 remains open.
18. Sources: MOD-002 availability feature; HRS-DEC-002.
19. Unresolved: HRS-DEC-002.
20. Dependencies: FEAT-00264, FEAT-00044.

## FEAT-00002 Search availability and create a reservation

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-003

1. Business objective: Search sellable availability and create a confirmed reservation for a stay.
2. Actor: Reservation agent.
3. Permission and scope: Controlled recommendation `reservations.manage`, property scope.
4. Entry point: Reservation form. Proposed operation `POST /reservations`.
5. Inputs: property, guest name, arrival, departure, room type, adult count, booking source.
6. Preconditions: Property active. Room type exists. Departure after arrival. Sellable availability exists for the room type.
7. Business rules: The reservation holds the room type. It does not by itself assign a physical room unless the agent assigns one. Channel source is recorded when supplied and does not require channel management to be active for a direct reservation.
8. Validation: Missing dates 422. No availability 409. Departure not after arrival 422.
9. Success: Reservation confirmed.
10. State change: None to confirmed.
11. Records: Reservation owned by MOD-003. Guest details stored with the reservation.
12. Cross-module effects: Availability decreases for the held room type.
13. Notification and audit: Confirmation may be issued by FEAT-00093. Creation audited.
14. API: `POST /reservations`. S14A-SHR-IDEMPOTENCY.
15. Failure: 422 or 409. No reservation stored.
16. Recovery: Search again and submit. Same idempotency key returns the original reservation.
17. Acceptance: Creating a reservation with no sellable availability is refused.
18. Sources: HM-JRN-001; reservation field contract; MOD-003.
19. Unresolved: Rate and deposit rules are separate features.
20. Dependencies: FEAT-00274, FEAT-00282, FEAT-00281.

## FEAT-00281 Record booking source and guest details

- Classification: Developer contract for review
- Operation class: State-changing command as part of reservation create or modify
- Module: MOD-003

1. Business objective: Record who the guest is and where the booking came from.
2. Actor: Reservation agent.
3. Permission and scope: `reservations.manage`.
4. Entry point: Reservation form.
5. Inputs: guest name, contact needed for the stay, booking source.
6. Preconditions: Reservation being created or modified.
7. Business rules: Guest name is required. Booking source is required. Contact collection avoids unnecessary personal information. Identity verification is a front-desk feature, FEAT-00287, and is not completed by this reservation field.
8. Validation: Missing guest name 422. Missing source 422.
9. Success: Guest and source stored on the reservation.
10. State change: Reservation content updated. Status unchanged.
11. Records: Reservation guest and source owned by MOD-003.
12. Cross-module effects: Front desk reads the guest at arrival.
13. Notification and audit: Change audited.
14. API: Included in reservation create and modify.
15. Failure: Reservation is not confirmed without these fields.
16. Recovery: Supply the missing fields.
17. Acceptance: A reservation without a guest name is refused.
18. Sources: MOD-003 feature inventory; HM-JRN-001.
19. Unresolved: None for the minimum guest and source fields.
20. Dependencies: FEAT-00002.

## FEAT-00282 Select a room type during booking

- Classification: Developer contract for review
- Operation class: Validation on reservation create or modify
- Module: MOD-003

1. Business objective: Require a room type that belongs to the property and has sellable availability.
2. Actor: Reservation agent.
3. Permission and scope: `reservations.manage`.
4. Entry point: Reservation form.
5. Inputs: room type identifier.
6. Preconditions: Room type active for the property.
7. Business rules: The selected room type must belong to the reservation property. Availability is checked for the stay dates.
8. Validation: Room type from another property 422. No availability 409.
9. Success: Reservation stores the room type.
10. State change: None by itself.
11. Records: Room type reference on the reservation.
12. Cross-module effects: Availability hold uses the selected type.
13. Notification and audit: Included in reservation audit.
14. API: Part of `POST /reservations`.
15. Failure: 422 or 409.
16. Recovery: Select another room type.
17. Acceptance: Selecting a room type from another property is refused.
18. Sources: MOD-003 feature inventory.
19. Unresolved: None.
20. Dependencies: FEAT-00263, FEAT-00274.

## FEAT-00271 Allocate a room type to a reservation

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-002

1. Business objective: Confirm the room type allocated to a reservation when allocation is a separate room-management action.
2. Actor: Reservation agent or front desk.
3. Permission and scope: Reservation or room assignment authority.
4. Entry point: Room diary. Proposed operation `POST /reservations/{id}/room-type-allocation`.
5. Inputs: reservation, room type.
6. Preconditions: Reservation confirmed. Room type available.
7. Business rules: Allocation of a room type is not physical room assignment. FEAT-00005 assigns the room.
8. Validation: Unavailable room type 409.
9. Success: Reservation holds the allocated room type.
10. State change: Reservation allocation recorded. Stay is not in house.
11. Records: Allocation owned with the reservation. Room type owned by MOD-002.
12. Cross-module effects: Availability reflects the allocation.
13. Notification and audit: Allocation audited.
14. API: `POST /reservations/{id}/room-type-allocation`.
15. Failure: Prior allocation remains.
16. Recovery: Allocate another available type.
17. Acceptance: Allocating a room type does not mark the guest in house.
18. Sources: MOD-002 feature inventory.
19. Unresolved: None.
20. Dependencies: FEAT-00002, FEAT-00274.

## FEAT-00005 View the room diary and assign rooms

- Classification: Developer contract for review
- Operation class: Read-only query for the diary. Assignment is a state-changing command.
- Module: MOD-002

1. Business objective: Show room occupancy for dates and assign a physical room to a reservation.
2. Actor: Front desk or reservation agent.
3. Permission and scope: Room assignment authority, property scope.
4. Entry point: Room diary. Proposed operation `POST /reservations/{id}/room-assignment`.
5. Inputs: reservation, room identifier.
6. Preconditions: Reservation confirmed. Room belongs to the allocated room type. Room is not already assigned to an overlapping stay.
7. Business rules: Assignment does not check the guest in. A room that is out of order cannot be assigned. Out-of-service assignment follows HRS-DEC-002 and is refused while that decision is open.
8. Validation: Overlap 409. Wrong room type 422.
9. Success: Reservation has an assigned room.
10. State change: Reservation assigned. Room remains not in house until check-in.
11. Records: Room assignment owned by MOD-002 and referenced by MOD-003.
12. Cross-module effects: Front desk check-in reads the assigned room.
13. Notification and audit: Assignment audited.
14. API: `POST /reservations/{id}/room-assignment`.
15. Failure: Prior assignment remains.
16. Recovery: Assign another eligible room.
17. Acceptance: Assigning an overlapping room is refused.
18. Sources: HM-JRN-001; MOD-002 room diary.
19. Unresolved: HRS-DEC-002.
20. Dependencies: FEAT-00264, FEAT-00002.

## FEAT-00276 Modify a reservation

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-003

1. Business objective: Change stay dates, room type, or guest details on a reservation that has not checked in.
2. Actor: Reservation agent.
3. Permission and scope: `reservations.manage`.
4. Entry point: Reservation. Proposed operation `PATCH /reservations/{id}`.
5. Inputs: changed fields, reservation version.
6. Preconditions: Reservation confirmed or assigned. Stay not in house.
7. Business rules: Date or room-type change rechecks availability. An in-house stay is changed by front-desk stay operations, not by this reservation modify. Stale version returns 409.
8. Validation: New dates unavailable 409.
9. Success: Reservation updated.
10. State change: Status remains confirmed or assigned. Assigned room is cleared if it no longer matches the room type.
11. Records: Reservation owned by MOD-003.
12. Cross-module effects: Availability is recalculated.
13. Notification and audit: Before-and-after audit.
14. API: `PATCH /reservations/{id}`.
15. Failure: Prior reservation remains.
16. Recovery: Reload version and retry.
17. Acceptance: Modifying an in-house stay through reservation modify is refused.
18. Sources: MOD-003 feature inventory.
19. Unresolved: None for this modify rule.
20. Dependencies: FEAT-00002, FEAT-00274.

## FEAT-00003 Cancel or reinstate a reservation

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-003

1. Business objective: Cancel a reservation and release its availability, or reinstate a cancelled reservation when availability still exists.
2. Actor: Reservation agent.
3. Permission and scope: `reservations.manage`.
4. Entry point: Reservation. Proposed operations `POST /reservations/{id}/cancel` and `POST /reservations/{id}/reinstate`.
5. Inputs: reservation, cancellation reason.
6. Preconditions: Cancel requires a reservation that is not in house and not checked out. Reinstate requires a cancelled reservation.
7. Business rules: Cancellation reason is required. Cancellation releases the room hold. Reinstatement rechecks availability and is refused if the room type is no longer available. An in-house stay is not cancelled by this command.
8. Validation: Missing reason 422. Reinstate without availability 409.
9. Success: Reservation cancelled or reinstated.
10. State change: Confirmed or assigned to cancelled. Cancelled to confirmed on reinstatement.
11. Records: Reservation owned by MOD-003.
12. Cross-module effects: Availability updated.
13. Notification and audit: Cancellation or reinstatement audited.
14. API: Cancel and reinstate operations.
15. Failure: Prior status remains.
16. Recovery: Retry after availability changes.
17. Acceptance: Cancelling an in-house stay is refused.
18. Sources: MOD-003 feature inventory.
19. Unresolved: Deposit forfeiture is not specified here. FEAT-00277 records the deposit only.
20. Dependencies: FEAT-00002.

## FEAT-00063 Create a walk-in reservation

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-003

1. Business objective: Create a reservation for a guest who arrives without a prior booking, when a room type is available.
2. Actor: Front desk.
3. Permission and scope: `reservations.manage` and front-desk arrival authority.
4. Entry point: Walk-in. Proposed operation `POST /reservations/walk-in`.
5. Inputs: guest, room type, departure date, property.
6. Preconditions: Sellable availability for tonight. Property active.
7. Business rules: Walk-in creates a reservation with arrival equal to the current property date. It does not by itself check the guest in. Check-in remains FEAT-00289.
8. Validation: No availability 409.
9. Success: Walk-in reservation confirmed.
10. State change: None to confirmed.
11. Records: Reservation owned by MOD-003.
12. Cross-module effects: Availability decreases.
13. Notification and audit: Walk-in creation audited.
14. API: `POST /reservations/walk-in`.
15. Failure: No reservation stored.
16. Recovery: Choose another room type.
17. Acceptance: A walk-in reservation does not mark the guest in house.
18. Sources: MOD-003 feature inventory; front-desk walk-in feature FEAT-00289.
19. Unresolved: None for reservation creation.
20. Dependencies: FEAT-00274.

## FEAT-00277 Record a reservation deposit or guarantee

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-003

1. Business objective: Record that a reservation has a deposit or guarantee, without completing payment-provider settlement.
2. Actor: Reservation agent or cashier.
3. Permission and scope: Reservation manage authority. Payment capture uses payment services when those are active.
4. Entry point: Reservation guarantee. Proposed operation `POST /reservations/{id}/guarantee`.
5. Inputs: guarantee type, amount, currency, reference.
6. Preconditions: Reservation confirmed.
7. Business rules: The reservation stores the guarantee record. Card-data handling remains GAP-0003 and is not specified here. A guarantee does not check the guest in.
8. Validation: Amount greater than zero when an amount is required by the guarantee type.
9. Success: Guarantee recorded.
10. State change: Guarantee none to recorded.
11. Records: Guarantee owned by MOD-003. Payment settlement remains outside this feature if payment management is inactive.
12. Cross-module effects: Folio may later reference the deposit. FEAT-00307 is outside this journey's required path.
13. Notification and audit: Guarantee audited. Card data is not written to audit.
14. API: `POST /reservations/{id}/guarantee`.
15. Failure: Prior guarantee state remains.
16. Recovery: Retry recording. Do not store raw card data.
17. Acceptance: Recording a guarantee does not check the guest in.
18. Sources: MOD-003 feature inventory; GAP-0003.
19. Unresolved: GAP-0003.
20. Dependencies: FEAT-00002.

## FEAT-00093 Issue a booking confirmation

- Classification: Developer contract for review
- Operation class: Notification after a committed reservation. Not a reservation state change.
- Module: MOD-003

1. Business objective: Issue a confirmation for a confirmed reservation.
2. Actor: System after confirmation, or reservation agent requesting resend.
3. Permission and scope: `reservations.manage` for resend.
4. Entry point: Reservation confirmation. Proposed operation `POST /reservations/{id}/confirmation`.
5. Inputs: reservation identifier.
6. Preconditions: Reservation confirmed.
7. Business rules: Confirmation is issued only after the reservation commits. Delivery failure does not cancel the reservation. A cancelled reservation cannot receive a new confirmation.
8. Validation: Cancelled reservation 409.
9. Success: Confirmation queued or recorded as issued.
10. State change: Confirmation issued marker. Reservation status unchanged.
11. Records: Confirmation record owned by MOD-003. Delivery owned by MOD-052.
12. Cross-module effects: Notification delivery.
13. Notification and audit: Issue and resend audited.
14. API: `POST /reservations/{id}/confirmation`.
15. Failure: Delivery failure leaves the reservation confirmed.
16. Recovery: Resend. Do not create a second reservation.
17. Acceptance: A failed confirmation delivery leaves the reservation confirmed.
18. Sources: MOD-003 feature inventory; S14A-SHR-AUDIT.
19. Unresolved: Delivery channel provider.
20. Dependencies: FEAT-00002, FEAT-00193.

## FEAT-00280 Schedule arrival and departure

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-003

1. Business objective: Record expected arrival and departure times used by the arrival queue.
2. Actor: Reservation agent.
3. Permission and scope: `reservations.manage`.
4. Entry point: Reservation.
5. Inputs: expected arrival time, expected departure time.
6. Preconditions: Reservation confirmed.
7. Business rules: Expected times do not check the guest in or out. Departure time before arrival time on the same stay is refused.
8. Validation: Invalid time order 422.
9. Success: Expected times stored.
10. State change: Reservation content only.
11. Records: Reservation owned by MOD-003.
12. Cross-module effects: Arrival queue FEAT-00007 reads expected arrival.
13. Notification and audit: Time change audited.
14. API: Part of reservation modify.
15. Failure: Prior times remain.
16. Recovery: Correct the times.
17. Acceptance: Setting an expected arrival time does not mark the guest in house.
18. Sources: MOD-003 feature inventory.
19. Unresolved: None.
20. Dependencies: FEAT-00002.

## FEAT-00278 Process a no-show

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-003

1. Business objective: Mark a confirmed arrival that did not arrive as a no-show and release the room hold according to property policy.
2. Actor: Front desk or reservation agent.
3. Permission and scope: `reservations.manage` or front-desk authority.
4. Entry point: Arrival queue. Proposed operation `POST /reservations/{id}/no-show`.
5. Inputs: reservation, reason.
6. Preconditions: Arrival date has passed or the property no-show time has passed. Guest is not in house.
7. Business rules: No-show is refused for an in-house stay. The room hold is released. Deposit treatment is not decided by this feature.
8. Validation: In-house reservation 409. Missing reason 422.
9. Success: Reservation no-show.
10. State change: Confirmed or assigned to no-show.
11. Records: Reservation owned by MOD-003.
12. Cross-module effects: Availability released. Assigned room cleared.
13. Notification and audit: No-show audited.
14. API: `POST /reservations/{id}/no-show`.
15. Failure: Prior status remains.
16. Recovery: Reinstate only through an authorized reinstate if policy allows and availability remains.
17. Acceptance: Marking an in-house guest as no-show is refused.
18. Sources: MOD-003 feature inventory.
19. Unresolved: Deposit forfeiture.
20. Dependencies: FEAT-00002, FEAT-00007.

## FEAT-00007 Queue an arrival

- Classification: Developer contract for review
- Operation class: Read-only query
- Module: MOD-004

1. Business objective: List expected arrivals for the property date so front desk can open the reservation.
2. Actor: Front desk.
3. Permission and scope: Front-desk read scope, property.
4. Entry point: Arrival queue. Proposed operation `GET /properties/{id}/arrivals`.
5. Inputs: property, arrival date.
6. Preconditions: MOD-004 active.
7. Business rules: The queue lists confirmed and assigned arrivals. It does not check guests in. Cancelled and no-show reservations are excluded from the expected queue.
8. Validation: Unknown property 403.
9. Success: Arrival list returned.
10. State change: None.
11. Records: Read of reservations.
12. Cross-module effects: None.
13. Notification and audit: Denied read audited.
14. API: `GET /properties/{id}/arrivals`.
15. Failure: 403.
16. Recovery: None.
17. Acceptance: Opening the arrival queue does not change reservation status.
18. Sources: HM-JRN-001; MOD-004 feature inventory.
19. Unresolved: None.
20. Dependencies: FEAT-00002.

## FEAT-00006 Check a guest in

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-004

1. Business objective: Start an in-house stay for an eligible arrival with an assigned room.
2. Actor: Front desk.
3. Permission and scope: Controlled recommendation `frontdesk.checkin`, property scope.
4. Entry point: Check-in. Proposed operation `POST /stays/{id}/actions/check-in`.
5. Inputs: reservation, assigned room, identity verification status.
6. Preconditions: Reservation confirmed or assigned. Room assigned. Guest registered. Arrival eligible.
7. Business rules: Check-in requires an assigned room. A not-ready room follows HRS-DEC-001, which is open. Stage 14A refuses check-in to a not-ready room and records the refusal. It does not approve either continuation or permanent refusal as the final property rule. Check-in does not release any other room.
8. Validation: Missing room 422. Not-ready room 409 while HRS-DEC-001 is open.
9. Success: Stay in house. Room occupied.
10. State change: Expected to in house.
11. Records: Stay owned by MOD-004. Room occupancy owned by MOD-002.
12. Cross-module effects: Folio may be opened if MOD-005 is active. DEP-0048 applies only when folio is active.
13. Notification and audit: Check-in audited.
14. API: `POST /stays/{id}/actions/check-in`.
15. Failure: Prior reservation and room state remain.
16. Recovery: Assign another room or wait until the room meets the arrival rule.
17. Acceptance: Check-in without an assigned room is refused. Check-in to a not-ready room is refused while HRS-DEC-001 is open.
18. Sources: HM-JRN-001; check-in operation; HRS-DEC-001.
19. Unresolved: HRS-DEC-001.
20. Dependencies: FEAT-00005, FEAT-00286, FEAT-00287.

## FEAT-00286 Register a guest at arrival

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-004

1. Business objective: Record arrival registration details required before check-in.
2. Actor: Front desk.
3. Permission and scope: `frontdesk.checkin`.
4. Entry point: Arrival registration.
5. Inputs: reservation, registered guest name, required registration fields configured by the property.
6. Preconditions: Reservation is an expected arrival.
7. Business rules: Registration does not check the guest in. Missing required registration fields block check-in.
8. Validation: Missing required field 422.
9. Success: Registration recorded.
10. State change: Arrival unregistered to registered.
11. Records: Arrival registration owned by MOD-004.
12. Cross-module effects: Check-in reads registration.
13. Notification and audit: Registration audited.
14. API: `POST /stays/{id}/registration`.
15. Failure: Check-in remains blocked.
16. Recovery: Complete the missing fields.
17. Acceptance: Check-in before required registration is refused.
18. Sources: MOD-004 feature inventory.
19. Unresolved: Jurisdiction identity fields are not invented.
20. Dependencies: FEAT-00007.

## FEAT-00287 Record identity verification status

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-004

1. Business objective: Record whether identity verification was completed, failed, or not required by property policy.
2. Actor: Front desk.
3. Permission and scope: `frontdesk.checkin`.
4. Entry point: Arrival registration.
5. Inputs: verification status, method label, time.
6. Preconditions: Guest registration started.
7. Business rules: The status is recorded. Document images are stored only if property policy requires evidence. Jurisdiction identity rules are not invented. A failed verification blocks check-in.
8. Validation: Unknown status 422.
9. Success: Verification status stored.
10. State change: Verification pending to verified, failed, or not required.
11. Records: Verification status owned by MOD-004.
12. Cross-module effects: Check-in reads the status.
13. Notification and audit: Status change audited. Document contents are not copied into audit text.
14. API: `POST /stays/{id}/identity-verification`.
15. Failure: Prior status remains.
16. Recovery: Repeat verification.
17. Acceptance: Check-in with failed identity verification is refused.
18. Sources: MOD-004 feature inventory.
19. Unresolved: Jurisdiction identity requirements.
20. Dependencies: FEAT-00286.

## FEAT-00289 Check in a walk-in guest

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-004

1. Business objective: Check in a walk-in guest after the walk-in reservation and room assignment exist.
2. Actor: Front desk.
3. Permission and scope: `frontdesk.checkin`.
4. Entry point: Walk-in check-in.
5. Inputs: walk-in reservation, assigned room, registration, identity status.
6. Preconditions: Walk-in reservation confirmed. Room assigned and ready under the same arrival rule as FEAT-00006.
7. Business rules: Walk-in check-in uses the same readiness refusal as ordinary check-in. It does not skip registration.
8. Validation: Same as FEAT-00006.
9. Success: Walk-in stay in house.
10. State change: Expected to in house.
11. Records: Stay owned by MOD-004.
12. Cross-module effects: Room occupied.
13. Notification and audit: Check-in audited.
14. API: Same check-in operation with the walk-in reservation.
15. Failure: Prior state remains.
16. Recovery: Same as FEAT-00006.
17. Acceptance: Walk-in check-in without a reservation is refused.
18. Sources: FEAT-00063; HM-JRN-001.
19. Unresolved: HRS-DEC-001.
20. Dependencies: FEAT-00063, FEAT-00005, FEAT-00006.

## FEAT-00008 Review and update room status

- Classification: Developer contract for review
- Operation class: Read-only query, and state-changing command when status is updated by an authorized room action
- Module: MOD-002

1. Business objective: Show room condition and occupancy, and allow an authorized status update that the room lifecycle permits.
2. Actor: Front desk or housekeeping supervisor.
3. Permission and scope: Room status authority, property scope.
4. Entry point: Room status. Proposed operation `GET /rooms/{id}` and `POST /rooms/{id}/status`.
5. Inputs: room, requested condition when updating.
6. Preconditions: Room exists.
7. Business rules: Occupancy and housekeeping condition are distinct. A status update cannot mark an occupied room vacant. Inspection PASS does not set Ready while HRS-DEC-003 is open.
8. Validation: Illegal status combination 409.
9. Success: Current status returned, or permitted status stored.
10. State change: Only for a permitted status command.
11. Records: Room status owned by MOD-002.
12. Cross-module effects: Availability and housekeeping board read the status.
13. Notification and audit: Status change audited.
14. API: Read and status command.
15. Failure: Prior status remains.
16. Recovery: Use the owning operation, such as checkout or cleaning, rather than forcing status.
17. Acceptance: Updating status cannot set an in-house room to vacant.
18. Sources: MOD-002 room status feature.
19. Unresolved: HRS-DEC-003.
20. Dependencies: FEAT-00264.

## FEAT-00043 Check a guest out

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-004

1. Business objective: End an in-house stay and mark the vacated room unclean.
2. Actor: Front desk.
3. Permission and scope: `frontdesk.checkin` is the original front-desk execution context. Checkout authority is the same front-desk stay authority unless a separate code is later approved.
4. Entry point: Checkout. Proposed operation `POST /stays/{id}/actions/check-out`.
5. Inputs: stay identifier.
6. Preconditions: Stay in house.
7. Business rules: Checkout changes the stay to checked out and the room to dirty or unclean. It does not set the room Ready. Folio settlement is required only when folio is active and the property requires settlement at checkout. DEP-0047 allows checkout without folio when folio is inactive. Early checkout requires a stay-date change first.
8. Validation: Stay not in house 409. Required unsettled folio 409.
9. Success: Stay checked out. Room unclean.
10. State change: In house to checked out. Room occupancy to vacant unclean.
11. Records: Stay owned by MOD-004. Room condition owned by MOD-002.
12. Cross-module effects: Housekeeping need is created or updated when MOD-006 is active. XWF-0007. If housekeeping is inactive, the unclean condition still needs an owner and the room is not treated as ready.
13. Notification and audit: Checkout audited.
14. API: `POST /stays/{id}/actions/check-out`.
15. Failure: Stay remains in house.
16. Recovery: Settle the blocking folio or correct the stay date, then retry.
17. Acceptance: Checkout does not release the room. Already checked-out stay returns 409.
18. Sources: HM-JRN-003; checkout operation; DEP-0047.
19. Unresolved: Folio settlement policy at checkout. HRS-DEC-003 for later release.
20. Dependencies: FEAT-00006, FEAT-00010 when folio is active.

## FEAT-00293 Handle a check-out exception

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-004

1. Business objective: Record a checkout that cannot complete and keep the stay in house until the exception is resolved.
2. Actor: Front desk.
3. Permission and scope: Front-desk stay authority.
4. Entry point: Checkout exception. Proposed operation `POST /stays/{id}/checkout-exceptions`.
5. Inputs: stay, exception reason, blocking item.
6. Preconditions: Checkout was refused or cannot complete.
7. Business rules: An exception does not check the guest out. The room remains occupied. Resolution returns the stay to a checkout attempt.
8. Validation: Missing reason 422.
9. Success: Exception recorded. Stay remains in house.
10. State change: Stay gains an open checkout exception. Stay status remains in house.
11. Records: Checkout exception owned by MOD-004.
12. Cross-module effects: Housekeeping is not started by the exception.
13. Notification and audit: Exception audited.
14. API: `POST /stays/{id}/checkout-exceptions`.
15. Failure: No exception stored.
16. Recovery: Resolve the blocking item and check out.
17. Acceptance: Recording a checkout exception does not mark the room unclean.
18. Sources: MOD-004 feature inventory; HM-JRN-003 recovery.
19. Unresolved: None for the exception record.
20. Dependencies: FEAT-00043.

## FEAT-00162 Reverse a same-day check-in

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-004

1. Business objective: Reverse a check-in made on the same property date when the stay should not have started.
2. Actor: Front desk supervisor.
3. Permission and scope: Front-desk supervisor authority. Controlled recommendation `frontdesk.checkin.reverse`.
4. Entry point: Stay. Proposed operation `POST /stays/{id}/actions/reverse-check-in`.
5. Inputs: stay, reason.
6. Preconditions: Stay in house. Check-in date is the current property date. No later stay activity that the property treats as irreversible, such as a posted room charge that folio requires to be reversed first.
7. Business rules: Reversal returns the reservation to assigned or confirmed and returns the room to its pre-check-in condition. It is refused after the property date changes. Reason is required.
8. Validation: Different business date 409. Missing reason 422.
9. Success: Check-in reversed.
10. State change: In house to assigned.
11. Records: Stay reversal owned by MOD-004.
12. Cross-module effects: Room occupancy cleared. Folio opened only by check-in must be reversed or voided by the folio rule if folio is active.
13. Notification and audit: Reversal audited with reason.
14. API: `POST /stays/{id}/actions/reverse-check-in`.
15. Failure: Stay remains in house.
16. Recovery: Resolve the blocking folio posting, then retry on the same date.
17. Acceptance: Reversing a check-in from a previous property date is refused.
18. Sources: MOD-004 feature inventory.
19. Unresolved: Business-date ownership remains related to future night audit.
20. Dependencies: FEAT-00006.

## FEAT-00010 Open and manage a guest folio

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-005

1. Business objective: Open a folio for a stay when folio is active, so checkout can require settlement if the property requires it.
2. Actor: Front desk or cashier.
3. Permission and scope: Folio authority, property scope.
4. Entry point: Folio. Proposed operation `POST /stays/{id}/folio`.
5. Inputs: stay identifier.
6. Preconditions: Stay exists. MOD-005 active.
7. Business rules: A folio needs a stay. DEP-0048. Opening a folio does not post a charge. Tax calculation remains jurisdiction-dependent and is not part of opening the folio.
8. Validation: Stay missing 422. Folio already open 409.
9. Success: Folio open.
10. State change: None to open.
11. Records: Folio owned by MOD-005.
12. Cross-module effects: Checkout reads folio settlement state when settlement is required.
13. Notification and audit: Folio open audited.
14. API: `POST /stays/{id}/folio`.
15. Failure: No second folio.
16. Recovery: Use the existing open folio.
17. Acceptance: Opening a folio does not check the guest out.
18. Sources: DEP-0048; HM-JRN-003.
19. Unresolved: Tax and fiscal rules. Checkout settlement policy.
20. Dependencies: FEAT-00006, MOD-005 activation.

## FEAT-00310 Settle a folio

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-005

1. Business objective: Settle an open folio when the balance and required postings are resolved.
2. Actor: Cashier.
3. Permission and scope: Folio settlement authority.
4. Entry point: Folio settlement. Proposed operation `POST /folios/{id}/settle`.
5. Inputs: folio, settlement reference.
6. Preconditions: Folio open. Balance rules satisfied. Payment capture rules are outside card-data scope. GAP-0003.
7. Business rules: Settlement does not check the guest out. Checkout remains a separate command. An unsettled balance blocks settlement. Tax display remains jurisdiction-dependent.
8. Validation: Open balance that policy requires to be zero 409.
9. Success: Folio settled.
10. State change: Open to settled.
11. Records: Folio owned by MOD-005.
12. Cross-module effects: Checkout may proceed when settlement was the blocking item.
13. Notification and audit: Settlement audited.
14. API: `POST /folios/{id}/settle`.
15. Failure: Folio remains open.
16. Recovery: Post or reverse the blocking item, then settle.
17. Acceptance: Settling a folio does not release the room.
18. Sources: HM-JRN-007 is broader than this journey; this contract covers only the checkout dependency.
19. Unresolved: GAP-0003, fiscal jurisdiction.
20. Dependencies: FEAT-00010.

## FEAT-00268 Record housekeeping status on a room

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-002

1. Business objective: Record the housekeeping condition of a room separately from occupancy.
2. Actor: Housekeeping or front desk, according to the status being set.
3. Permission and scope: Housekeeping status authority. Checkout may set unclean through FEAT-00043.
4. Entry point: Room status. Proposed operation `POST /rooms/{id}/housekeeping-status`.
5. Inputs: room, condition dirty, clean, inspected, or pickup.
6. Preconditions: Room exists.
7. Business rules: Housekeeping condition does not change occupancy. Ready is not written by this feature while HRS-DEC-003 is open. Checkout sets unclean through the checkout contract.
8. Validation: Unknown condition 422.
9. Success: Housekeeping condition stored.
10. State change: Housekeeping condition changes. Occupancy unchanged.
11. Records: Room housekeeping status owned by MOD-002.
12. Cross-module effects: Housekeeping board and arrival readiness read the condition.
13. Notification and audit: Condition change audited.
14. API: `POST /rooms/{id}/housekeeping-status`.
15. Failure: Prior condition remains.
16. Recovery: Submit the correct condition.
17. Acceptance: Setting housekeeping status to clean does not set the room Ready while HRS-DEC-003 is open.
18. Sources: MOD-002 feature inventory; HRS-DEC-003.
19. Unresolved: HRS-DEC-003.
20. Dependencies: FEAT-00264.

## FEAT-00044 Take a room out of order or out of service

- Classification: Decision-dependent
- Operation class: State-changing command
- Module: MOD-002

1. Business objective: Remove a room from assignment when it cannot be used, and keep out-of-order distinct from out-of-service.
2. Actor: Front desk supervisor or maintenance coordinator.
3. Permission and scope: Room restriction authority.
4. Entry point: Room restriction. Proposed operation `POST /rooms/{id}/restrictions`.
5. Inputs: room, restriction type out of order or out of service, reason, start, expected return.
6. Preconditions: Room exists. Reason present.
7. Business rules: Out of order removes the room from assignment. Out-of-service sellability remains HRS-DEC-002. While that decision is open, an out-of-service room is not sellable and the refusal is labeled provisional. A restriction does not complete a maintenance work order.
8. Validation: Missing reason 422.
9. Success: Restriction recorded.
10. State change: Room unrestricted to restricted.
11. Records: Room restriction owned by MOD-002.
12. Cross-module effects: Availability excludes the room under the provisional rule. Maintenance may reference the restriction. FEAT-00334.
13. Notification and audit: Restriction audited.
14. API: `POST /rooms/{id}/restrictions`.
15. Failure: Prior room state remains.
16. Recovery: Lift the restriction through an authorized restore after the room can be used.
17. Acceptance: An out-of-order room cannot be assigned to an arrival.
18. Sources: HM-JRN-006; HRS-DEC-002.
19. Unresolved: HRS-DEC-002.
20. Dependencies: FEAT-00264.

## FEAT-00159 Take a room out of service

- Classification: Decision-dependent
- Operation class: State-changing command
- Module: MOD-002

1. Business objective: Record an out-of-service restriction as distinct from out of order.
2. Actor: Front desk supervisor.
3. Permission and scope: Room restriction authority.
4. Entry point: Room restriction, type out of service.
5. Inputs: room, reason, expected return.
6. Preconditions: Room exists.
7. Business rules: This feature is the out-of-service path of FEAT-00044. Sellability remains HRS-DEC-002. Stage 14A does not treat out of service as sellable.
8. Validation: Missing reason 422.
9. Success: Out-of-service restriction stored.
10. State change: Room to out of service.
11. Records: Restriction owned by MOD-002.
12. Cross-module effects: Sellable availability excludes the room provisionally.
13. Notification and audit: Restriction audited.
14. API: Restriction operation with type out of service.
15. Failure: Prior state remains.
16. Recovery: Authorized return to service.
17. Acceptance: An out-of-service room is not offered as sellable while HRS-DEC-002 is open.
18. Sources: HRS-DEC-002; MOD-002 feature inventory.
19. Unresolved: HRS-DEC-002.
20. Dependencies: FEAT-00044.

## FEAT-00270 Apply a maintenance restriction to a room

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-002

1. Business objective: Restrict a room because maintenance work makes it unusable, and keep the restriction until restoration.
2. Actor: Maintenance coordinator or front desk, from a work order.
3. Permission and scope: Room restriction authority. Work-order source uses `facility.work_order.execute` or maintenance authority.
4. Entry point: Room restriction from maintenance. Proposed operation `POST /rooms/{id}/maintenance-restrictions`.
5. Inputs: room, work order, reason.
6. Preconditions: Room exists. Work order exists when MOD-027 is active.
7. Business rules: The restriction is owned by room management. The work order does not itself rewrite availability without this room command. Restoration rechecks remaining reservations and holds.
8. Validation: Missing reason 422.
9. Success: Maintenance restriction active.
10. State change: Room restricted.
11. Records: Room restriction owned by MOD-002. Work order remains owned by MOD-027.
12. Cross-module effects: Availability updated. HM-JRN-006.
13. Notification and audit: Restriction audited.
14. API: `POST /rooms/{id}/maintenance-restrictions`.
15. Failure: Room remains unrestricted if the command fails.
16. Recovery: Retry the restriction. Do not sell the room while the work requires restriction.
17. Acceptance: Completing a work order does not by itself clear the room restriction.
18. Sources: HM-JRN-006; FEAT-00334.
19. Unresolved: None for the restriction ownership rule.
20. Dependencies: FEAT-00264, FEAT-00120 when maintenance is active.

## FEAT-00009 Generate and assign housekeeping tasks

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-006

1. Business objective: Create a cleaning assignment for a room that needs service.
2. Actor: Housekeeping supervisor.
3. Permission and scope: `housekeeping.assignment.assign`, site or property scope.
4. Entry point: Housekeeping assignment. Proposed operation `POST /housekeeping/assignments`.
5. Inputs: room, service date, service type, employee or team, priority.
6. Preconditions: Room exists. Assignee active when named.
7. Business rules: Assignment creates housekeeping work. It does not change occupancy. HRS-DEC-010 keeps housekeeping assignment as the owning record. Automatic generation may propose assignments; a supervisor assignment remains an explicit command.
8. Validation: Room outside property 422. Inactive assignee 422.
9. Success: Assignment created.
10. State change: Assignment created to assigned.
11. Records: Housekeeping assignment owned by MOD-006.
12. Cross-module effects: Room housekeeping status may show assigned.
13. Notification and audit: Assignment audited and notified.
14. API: `POST /housekeeping/assignments`.
15. Failure: No assignment stored.
16. Recovery: Correct the assignee and retry.
17. Acceptance: Assigning cleaning does not set the room Ready.
18. Sources: Housekeeping field contract; HRS-DEC-010.
19. Unresolved: HRS-DEC-010 is treated as the owning-record rule already recorded, not reopened.
20. Dependencies: FEAT-00264, FEAT-00220 for MOD-006.

## FEAT-00315 Assign cleaning manually or automatically

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-006

1. Business objective: Allow a supervisor to assign cleaning manually, and allow an automatic proposal that still becomes an assignment record.
2. Actor: Housekeeping supervisor. System may propose.
3. Permission and scope: `housekeeping.assignment.assign`.
4. Entry point: Housekeeping board.
5. Inputs: room, assignee, assignment mode manual or automatic.
6. Preconditions: Same as FEAT-00009.
7. Business rules: Automatic assignment uses the same assignment record and the same permission check when a person confirms it. An unconfirmed proposal is not an accepted assignment. Manual assignment does not require the automatic path.
8. Validation: Same as FEAT-00009.
9. Success: Assignment accepted.
10. State change: Proposed or none to assigned.
11. Records: Assignment owned by MOD-006.
12. Cross-module effects: Same as FEAT-00009.
13. Notification and audit: Assignment mode audited.
14. API: `POST /housekeeping/assignments`.
15. Failure: Proposal remains unassigned.
16. Recovery: Assign manually.
17. Acceptance: An automatic proposal does not become assigned work until it is accepted as an assignment.
18. Sources: MOD-006 feature inventory.
19. Unresolved: Automatic assignment rules are business configuration, not a required algorithm.
20. Dependencies: FEAT-00009.

## FEAT-00018 Use housekeeping checklists and inspections

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-006

1. Business objective: Record checklist completion and submit cleaning for inspection when inspection is required.
2. Actor: Housekeeping staff for cleaning. Inspector for inspection.
3. Permission and scope: `housekeeping.cleaning.execute` for staff, OWN or ASSIGNED. `housekeeping.inspection.verify` for inspection.
4. Entry point: Cleaning assignment. Proposed operations `POST /housekeeping/assignments/{id}/actions/submit-inspection` and `POST /housekeeping/inspections/{id}/result`.
5. Inputs: checklist responses, linen and amenity quantities, issue details when an issue is found, inspection result PASS, FAIL, or REWORK, notes.
6. Preconditions: Assignment in progress. Required checklist items completed before submit.
7. Business rules: Required checklist items block submit. Linen and amenity quantities are zero or greater. Issue details are required when an issue is found. Inspection notes are required for FAIL or REWORK. PASS records the inspection. PASS does not set Ready while HRS-DEC-003 is open.
8. Validation: Missing required checklist item 422. Missing fail notes 422.
9. Success: Assignment pending inspection, or inspection result recorded.
10. State change: In progress to pending inspection. Inspection to passed, failed, or rework.
11. Records: Checklist response and inspection owned by MOD-006.
12. Cross-module effects: Failed repair issue may create a facility or maintenance request. FEAT-00320.
13. Notification and audit: Submit and inspection audited.
14. API: Submit and inspection operations.
15. Failure: Prior assignment state remains.
16. Recovery: Complete missing checklist items and resubmit.
17. Acceptance: PASS does not set the room Ready while HRS-DEC-003 is open.
18. Sources: Priority journey checkout, cleaning, and room release; housekeeping fields.
19. Unresolved: HRS-DEC-003.
20. Dependencies: FEAT-00009.

## FEAT-00269 Record a room inspection result

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-002

1. Business objective: Store the inspection result against the room without treating that result as room release.
2. Actor: Inspector.
3. Permission and scope: `housekeeping.inspection.verify`.
4. Entry point: Inspection result.
5. Inputs: room, inspection result, notes.
6. Preconditions: Inspection exists for the room.
7. Business rules: The room record stores the latest inspection result. PASS does not set Ready while HRS-DEC-003 is open. FAIL keeps the room not ready.
8. Validation: FAIL without notes 422.
9. Success: Inspection result stored on the room.
10. State change: Room inspection result updated. Ready is not set by PASS.
11. Records: Inspection result referenced on the room owned by MOD-002. Inspection record owned by MOD-006.
12. Cross-module effects: Release command reads the result and the open decision.
13. Notification and audit: Result audited.
14. API: Inspection result operation.
15. Failure: Prior room result remains.
16. Recovery: Reinspect.
17. Acceptance: Recording PASS leaves room release unchanged while HRS-DEC-003 is open.
18. Sources: HRS-DEC-003; MOD-002 feature inventory.
19. Unresolved: HRS-DEC-003.
20. Dependencies: FEAT-00018.

## FEAT-00319 Return a failed inspection to cleaning rework

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-006

1. Business objective: Return a failed or rework inspection to cleaning and keep the room not ready.
2. Actor: Inspector.
3. Permission and scope: `housekeeping.inspection.verify`.
4. Entry point: Inspection result FAIL or REWORK.
5. Inputs: inspection, notes.
6. Preconditions: Inspection pending. Notes present.
7. Business rules: FAIL or REWORK returns the assignment to rework. The room is not ready. A later cleaning submit is required before another inspection.
8. Validation: Missing notes 422.
9. Success: Assignment in rework.
10. State change: Pending inspection to rework.
11. Records: Assignment and inspection owned by MOD-006.
12. Cross-module effects: Room remains not ready.
13. Notification and audit: Rework audited and housekeeper notified.
14. API: Inspection result operation.
15. Failure: Assignment remains pending inspection.
16. Recovery: Resubmit the inspection result with notes.
17. Acceptance: A failed inspection returns the assignment to rework and does not release the room.
18. Sources: HM-JRN-005.
19. Unresolved: HRS-DEC-003.
20. Dependencies: FEAT-00018.

## FEAT-00317 Release a room after cleaning

- Classification: Decision-dependent
- Operation class: State-changing command
- Module: MOD-006

1. Business objective: Release a room only when the property release rule is satisfied.
2. Actor: Housekeeping supervisor or front desk, according to the eventual release rule.
3. Permission and scope: Controlled recommendation `housekeeping.room.release`. Not an original stakeholder code.
4. Entry point: Room release. Proposed operation `POST /rooms/{id}/release`.
5. Inputs: room, release reason.
6. Preconditions: Cleaning submitted. Inspection result present when inspection is required.
7. Business rules: HRS-DEC-003 is open. Inspection and release remain separate. Stage 14A refuses a release that relies on PASS alone, and refuses release when inspection failed. The final rule for whether clean without inspection is enough is not approved. Checkout does not call this command.
8. Validation: Failed inspection 409. PASS-only release 409 naming HRS-DEC-003.
9. Success: Not available as an approved Ready transition while HRS-DEC-003 is open.
10. State change: None while the decision blocks the Ready transition.
11. Records: Release attempt audited. Room Ready is not written.
12. Cross-module effects: Front desk continues to see the room as not released.
13. Notification and audit: Refusal audited.
14. API: `POST /rooms/{id}/release` returns 409 while the decision is open.
15. Failure: 409. Room state unchanged.
16. Recovery: None that sets Ready before the decision.
17. Acceptance: Inspection PASS does not release the room. Checkout does not release the room.
18. Sources: HRS-DEC-003; priority journey room release.
19. Unresolved: HRS-DEC-003.
20. Dependencies: FEAT-00018, FEAT-00269.

## FEAT-00320 Escalate a housekeeping finding to maintenance

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-006

1. Business objective: Create a maintenance request from a housekeeping finding without blocking cleaning submit when maintenance is unavailable.
2. Actor: Housekeeping staff or supervisor.
3. Permission and scope: `housekeeping.cleaning.execute` to record the finding. Maintenance request creation uses the maintenance module when active.
4. Entry point: Cleaning issue. Proposed operation `POST /housekeeping/assignments/{id}/maintenance-findings`.
5. Inputs: room, issue category, description.
6. Preconditions: Assignment in progress or submitted. Issue details present.
7. Business rules: If MOD-027 is active, the finding creates a maintenance request. FEAT-00019. If maintenance is inactive, cleaning can still submit and the issue remains visible on the assignment.
8. Validation: Missing description 422.
9. Success: Finding recorded, and maintenance request created when maintenance is active.
10. State change: Finding open. Assignment state follows the cleaning command, not this finding.
11. Records: Finding owned by MOD-006. Maintenance request owned by MOD-027 when created.
12. Cross-module effects: DEP related housekeeping to maintenance.
13. Notification and audit: Finding audited.
14. API: `POST /housekeeping/assignments/{id}/maintenance-findings`.
15. Failure: Finding remains unsaved. Cleaning state unchanged.
16. Recovery: Retry the finding. Cleaning submit is not reversed by a later maintenance failure.
17. Acceptance: Cleaning can submit with a visible issue when maintenance is inactive.
18. Sources: Priority journey housekeeping handoff; HM-JRN-006.
19. Unresolved: None for the fallback.
20. Dependencies: FEAT-00018, FEAT-00019 when MOD-027 is active.

## FEAT-00067 Record housekeeping discrepancies and room conditions

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-006

1. Business objective: Record a discrepancy between expected room condition and the condition found.
2. Actor: Housekeeping staff or supervisor.
3. Permission and scope: `housekeeping.cleaning.execute` or supervisor assignment authority.
4. Entry point: Housekeeping discrepancy. Proposed operation `POST /housekeeping/discrepancies`.
5. Inputs: room, expected condition, found condition, note.
6. Preconditions: Room exists.
7. Business rules: A discrepancy does not silently change occupancy. Front desk resolves occupancy discrepancies. The found condition is recorded.
8. Validation: Missing found condition 422.
9. Success: Discrepancy open.
10. State change: Discrepancy created.
11. Records: Discrepancy owned by MOD-006.
12. Cross-module effects: Front desk may review the discrepancy. Occupancy changes only through a front-desk stay command.
13. Notification and audit: Discrepancy audited.
14. API: `POST /housekeeping/discrepancies`.
15. Failure: No discrepancy stored.
16. Recovery: Resubmit with the found condition.
17. Acceptance: A discrepancy does not check a guest out.
18. Sources: MOD-006 feature inventory.
19. Unresolved: None for recording the discrepancy.
20. Dependencies: FEAT-00264.
