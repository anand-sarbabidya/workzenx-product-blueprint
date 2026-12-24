# Restaurant order through daily close

Date: 2026-12-24
Status: Developer-level specification for review. Not implementation.
Shared rules: `00_SHARED_RULES.md`.

Journey boundary: open service, seat a table, open a check, add items, send and complete kitchen tickets, take payment, void when required, and close the day. Hotel room charge remains a separate handoff and is not required for standalone restaurant operation. Dining reservation is included only as an optional entry to seating.

No canonical feature is named restaurant day close. That behavior is `S14A-CAP-005`. It does not add a catalog feature. HRS-DEC-005 remains open. HRS-DEC-006 stock reduction timing remains open.

## FEAT-00403 Open a restaurant service period

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-017

1. Business objective: Open a service period for an outlet so checks can be opened against that service.
2. Actor: Restaurant manager or cashier.
3. Permission and scope: Controlled recommendation `restaurant.service.manage`, outlet scope.
4. Entry point: Restaurant service. Proposed operation `POST /outlets/{id}/service-periods`.
5. Inputs: outlet, service date, service name.
6. Preconditions: Outlet active. MOD-017 active.
7. Business rules: Checks cannot be opened against a closed service period. Opening service does not open a check.
8. Validation: Outlet missing 422. Service already open for the same outlet and name 409.
9. Success: Service period open.
10. State change: None to open.
11. Records: Service period owned by MOD-017.
12. Cross-module effects: POS reads the open service period.
13. Notification and audit: Service open audited.
14. API: `POST /outlets/{id}/service-periods`.
15. Failure: No service period stored.
16. Recovery: Retry. Do not open a second identical open period.
17. Acceptance: Opening a check against a closed service period is refused.
18. Sources: Restaurant scenario catalog; MOD-017 feature inventory.
19. Unresolved: None for opening service.
20. Dependencies: Outlet master data, FEAT-00220 for MOD-017.

## FEAT-00404 Seat a restaurant table

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-017

1. Business objective: Seat a party at a table for the open service period.
2. Actor: Host or server.
3. Permission and scope: Restaurant service authority, outlet scope.
4. Entry point: Table seating. Proposed operation `POST /tables/{id}/seat`.
5. Inputs: table, party size, optional dining reservation.
6. Preconditions: Service period open. Table available.
7. Business rules: Seating does not open a check. A table already seated cannot be seated again. Dining reservation seating, FEAT-00417, may supply the reservation reference.
8. Validation: Unavailable table 409. Party size missing 422.
9. Success: Table seated.
10. State change: Available to seated.
11. Records: Table seating owned by MOD-017.
12. Cross-module effects: A check may later reference the seated table.
13. Notification and audit: Seating audited.
14. API: `POST /tables/{id}/seat`.
15. Failure: Table remains available.
16. Recovery: Seat another table.
17. Acceptance: Seating a table does not create a paid check.
18. Sources: RM-JRN-001 limit noted; seating remains partial in research and this contract specifies the minimum operating path only.
19. Unresolved: Full dining-reservation procedure evidence remains partial.
20. Dependencies: FEAT-00403.

## FEAT-00124 Book a dining reservation

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-019

1. Business objective: Record a dining reservation for an outlet and visit time.
2. Actor: Host.
3. Permission and scope: Controlled recommendation `dining.reservation.manage`.
4. Entry point: Dining reservation. Proposed operation `POST /dining-reservations`.
5. Inputs: outlet, guest name, visit time, party size.
6. Preconditions: MOD-019 active. Outlet exists.
7. Business rules: A table is optional at booking. DEP-0085. Booking does not seat the party and does not open a check.
8. Validation: Missing visit time 422. Missing guest name 422.
9. Success: Dining reservation booked.
10. State change: None to booked.
11. Records: Dining reservation owned by MOD-019.
12. Cross-module effects: Seating may later reference the reservation.
13. Notification and audit: Booking audited.
14. API: `POST /dining-reservations`.
15. Failure: No reservation stored.
16. Recovery: Correct fields and retry.
17. Acceptance: Booking a dining reservation does not mark the table seated.
18. Sources: RM-JRN-001. Evidence is partial.
19. Unresolved: Current dining-reservation procedure evidence is partial.
20. Dependencies: Outlet master data.

## FEAT-00417 Seat a dining reservation

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-019

1. Business objective: Seat a booked dining party and hand the visit to restaurant seating.
2. Actor: Host.
3. Permission and scope: Dining reservation authority.
4. Entry point: Dining reservation seating. Proposed operation `POST /dining-reservations/{id}/seat`.
5. Inputs: dining reservation, table.
6. Preconditions: Reservation booked. Table available. Service period open.
7. Business rules: Seating the reservation calls the restaurant seating rule. It does not open a check.
8. Validation: Cancelled reservation 409. Unavailable table 409.
9. Success: Reservation seated. Table seated.
10. State change: Booked to seated.
11. Records: Dining reservation owned by MOD-019. Table seating owned by MOD-017.
12. Cross-module effects: FEAT-00404 seating record.
13. Notification and audit: Seating audited.
14. API: `POST /dining-reservations/{id}/seat`.
15. Failure: Reservation remains booked.
16. Recovery: Choose another table.
17. Acceptance: Seating a cancelled dining reservation is refused.
18. Sources: RM-JRN-001.
19. Unresolved: Partial evidence remains labeled.
20. Dependencies: FEAT-00124, FEAT-00404.

## FEAT-00412 Open an outlet check

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-018

1. Business objective: Open a check for an outlet service period.
2. Actor: Server or cashier.
3. Permission and scope: Controlled recommendation `pos.check.manage`, outlet scope.
4. Entry point: POS check. Proposed operation `POST /checks`.
5. Inputs: outlet, service period, optional table, optional server.
6. Preconditions: MOD-018 active. Service period open when MOD-017 is active. Standalone POS may open a check against the outlet when restaurant service is inactive, and that fallback is labeled.
7. Business rules: An open check starts with no items. Opening a check does not send a kitchen ticket.
8. Validation: Closed service period 409.
9. Success: Check open.
10. State change: None to open.
11. Records: Check owned by MOD-018.
12. Cross-module effects: Kitchen tickets later reference the check when MOD-017 kitchen path is active.
13. Notification and audit: Check open audited.
14. API: `POST /checks`. S14A-SHR-IDEMPOTENCY.
15. Failure: No check stored.
16. Recovery: Retry with the same key.
17. Acceptance: Opening a check does not mark items sent.
18. Sources: RM-JRN-002; POS list contract.
19. Unresolved: None for open.
20. Dependencies: FEAT-00220 for MOD-018.

## FEAT-00168 Add or archive a menu item

- Classification: Developer contract for review
- Operation class: Configuration change
- Module: MOD-018

1. Business objective: Maintain menu items that can be added to a check.
2. Actor: Restaurant manager.
3. Permission and scope: Menu maintenance authority.
4. Entry point: Menu. Proposed operation `POST /menu-items`.
5. Inputs: item name, price, outlet, active flag.
6. Preconditions: Outlet exists.
7. Business rules: An archived item cannot be added to a new check. Existing check lines keep the item name and price recorded when the line was added.
8. Validation: Price zero or greater. Name required.
9. Success: Menu item stored or archived.
10. State change: Item active or archived.
11. Records: Menu item owned by MOD-018.
12. Cross-module effects: Check lines read active items.
13. Notification and audit: Menu change audited.
14. API: `POST /menu-items`.
15. Failure: Prior menu remains.
16. Recovery: Correct the item and retry.
17. Acceptance: Adding an archived item to a check is refused.
18. Sources: MOD-018 feature inventory.
19. Unresolved: Tax display is jurisdiction-dependent and is not calculated here.
20. Dependencies: Outlet master data.

## FEAT-00413 Add an item to a check

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-018

1. Business objective: Add an active menu item to an open check.
2. Actor: Server or cashier.
3. Permission and scope: `pos.check.manage`.
4. Entry point: Open check. Proposed operation `POST /checks/{id}/lines`.
5. Inputs: check, menu item, quantity, modifiers if configured.
6. Preconditions: Check open. Menu item active. Quantity greater than zero.
7. Business rules: The line starts unsent. Adding an item does not send a kitchen ticket. Price is taken from the menu item at add time. Stock reduction timing remains HRS-DEC-006 and is not applied by this command.
8. Validation: Closed check 409. Inactive item 422. Quantity not greater than zero 422.
9. Success: Line added, unsent.
10. State change: Check remains open. Line unsent.
11. Records: Check line owned by MOD-018.
12. Cross-module effects: None until send or payment.
13. Notification and audit: Line add audited.
14. API: `POST /checks/{id}/lines`.
15. Failure: Check unchanged.
16. Recovery: Retry. Duplicate idempotency key does not add a second line.
17. Acceptance: Adding an item does not create a kitchen ticket.
18. Sources: RM-JRN-002; HRS-DEC-006.
19. Unresolved: HRS-DEC-006.
20. Dependencies: FEAT-00412, FEAT-00168.

## FEAT-00405 Send a kitchen ticket

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-017

1. Business objective: Send unsent check lines to the kitchen as a ticket.
2. Actor: Server.
3. Permission and scope: Check manage authority. Kitchen path requires MOD-017 active.
4. Entry point: Check send. Proposed operation `POST /checks/{id}/kitchen-tickets`.
5. Inputs: check, line identifiers to send.
6. Preconditions: Lines unsent or held. MOD-017 kitchen path active.
7. Business rules: Only sent items are prepared. Held items are not sent until fired. If the kitchen path is inactive, the check can still be settled and no ticket is created. DEP-0083.
8. Validation: Already sent line 409. Empty send 422.
9. Success: Ticket sent. Lines sent.
10. State change: Line unsent or held to sent. Ticket sent.
11. Records: Kitchen ticket owned by MOD-017. Line send state owned with the check.
12. Cross-module effects: Kitchen display reads the ticket.
13. Notification and audit: Send audited.
14. API: `POST /checks/{id}/kitchen-tickets`.
15. Failure: Lines remain unsent.
16. Recovery: Retry send. Do not create a second ticket for the same send key.
17. Acceptance: A held item does not appear on the kitchen ticket until it is sent.
18. Sources: RM-JRN-002.
19. Unresolved: None for the send rule.
20. Dependencies: FEAT-00413, MOD-017 activation for kitchen.

## FEAT-00406 Mark a kitchen ticket prepared

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-017

1. Business objective: Mark a sent kitchen ticket prepared.
2. Actor: Kitchen.
3. Permission and scope: Controlled recommendation `restaurant.kitchen.execute`.
4. Entry point: Kitchen ticket. Proposed operation `POST /kitchen-tickets/{id}/prepared`.
5. Inputs: ticket identifier.
6. Preconditions: Ticket sent.
7. Business rules: Prepared does not settle the check. An unsent ticket cannot be marked prepared. Accidental completion is recovered by recall, which returns the ticket to sent and does not create a new ticket.
8. Validation: Ticket not sent 409.
9. Success: Ticket prepared.
10. State change: Sent to prepared.
11. Records: Kitchen ticket owned by MOD-017.
12. Cross-module effects: Check remains open until payment.
13. Notification and audit: Prepared audited.
14. API: `POST /kitchen-tickets/{id}/prepared`.
15. Failure: Ticket remains sent.
16. Recovery: Recall if marked prepared by mistake.
17. Acceptance: Marking a ticket prepared does not close the check.
18. Sources: RM-JRN-002.
19. Unresolved: Expo completion is not separately specified beyond prepared.
20. Dependencies: FEAT-00405.

## FEAT-00111 Take an outlet payment and maintain menu items

- Classification: Specified with open limitation
- Operation class: State-changing command for payment. Menu maintenance is FEAT-00168.
- Module: MOD-018

1. Business objective: Take payment for an open check and close the check when payment succeeds.
2. Actor: Cashier.
3. Permission and scope: POS payment authority, outlet scope.
4. Entry point: Check settlement. Proposed operation `POST /checks/{id}/payments`.
5. Inputs: check, tender type, amount, idempotency key.
6. Preconditions: Check open. Amount covers the amount due under the outlet settlement rule.
7. Business rules: Failed payment leaves the check open. Successful payment closes the check. Card-data handling remains GAP-0003. Hotel room charge is a separate handoff and is refused when hotel folio is inactive. This feature name includes menu maintenance in the catalog; menu maintenance is specified by FEAT-00168 and is not repeated as payment behavior.
8. Validation: Closed check 409. Insufficient amount 422.
9. Success: Payment recorded. Check closed.
10. State change: Open to paid and closed.
11. Records: Payment and check owned by MOD-018. Provider settlement remains outside card-data specification.
12. Cross-module effects: Day close later reads closed checks.
13. Notification and audit: Payment audited. Card data is not written to audit.
14. API: `POST /checks/{id}/payments`.
15. Failure: Check remains open.
16. Recovery: Retry tender. Same idempotency key does not capture twice.
17. Acceptance: A failed payment leaves the check open.
18. Sources: RM-JRN-003. Full tender procedure evidence is limited and labeled.
19. Unresolved: GAP-0003. Full POS payment profile is not claimed.
20. Dependencies: FEAT-00412.

## FEAT-00414 Void an outlet check

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-018

1. Business objective: Void an unpaid check or a same-day payment when the void rule applies, and keep refund as a different path.
2. Actor: Manager for a sent or paid void. Server may remove an unsent line.
3. Permission and scope: Void authority. Controlled recommendation `pos.check.void`.
4. Entry point: Check void. Proposed operation `POST /checks/{id}/void`.
5. Inputs: check, reason.
6. Preconditions: Check exists. Reason present.
7. Business rules: An unsent item may be removed. A sent item is voided, not silently deleted. A captured later payment uses refund, not void. A voided unpaid check cannot be reopened. A refund does not create a new kitchen ticket. Stock restore follows the configured consumption timing when inventory is active. HRS-DEC-006.
8. Validation: Missing reason 422. Void of a check that requires refund 409.
9. Success: Check or line voided.
10. State change: Open to voided, or line to voided.
11. Records: Void owned by MOD-018.
12. Cross-module effects: Kitchen does not receive a new ticket. Inventory restore only if inventory is active and timing says so.
13. Notification and audit: Void audited with reason.
14. API: `POST /checks/{id}/void`.
15. Failure: Prior check state remains.
16. Recovery: Use refund when void is refused.
17. Acceptance: Voiding a captured payment that requires refund is refused. A voided unpaid check cannot be reopened.
18. Sources: RM-JRN-004.
19. Unresolved: HRS-DEC-006.
20. Dependencies: FEAT-00412.

## S14A-CAP-005 Close the restaurant day

- Classification: Decision-dependent
- Operation class: State-changing command
- Catalog note: No canonical feature owns restaurant day close. This contract does not add one.

1. Business objective: Close the outlet day only when the close record can show what remains unresolved.
2. Actor: Restaurant manager.
3. Permission and scope: Controlled recommendation `restaurant.day.close`.
4. Entry point: Day close. Proposed operation `POST /outlets/{id}/day-close`.
5. Inputs: outlet, business date, optional override reason.
6. Preconditions: MOD-018 active. Service periods for the date are identified.
7. Business rules: The close record lists open checks excluded from totals. An offline state does not mark the day closed. Clock-out is required only if the business configured it and attendance is active. Override of close requirements remains HRS-DEC-005. Stage 14A refuses override. If an override is later allowed, it must record actor and reason and keep excluded checks visible.
8. Validation: Override request 409 naming HRS-DEC-005. Offline close 409.
9. Success: Day closed only when no open check remains and no override is required.
10. State change: Day open to closed when the refusal conditions are absent.
11. Records: Day-close record. Owning module is not settled by a canonical feature; the close reads MOD-018 checks.
12. Cross-module effects: MOD-031 is consulted only when clock-out was configured and attendance is active.
13. Notification and audit: Close or refusal audited.
14. API: `POST /outlets/{id}/day-close`.
15. Failure: Day remains open.
16. Recovery: Settle or otherwise resolve open checks, then close again.
17. Acceptance: Day close with an open check is refused while override is not approved. The refusal lists the open check.
18. Sources: RM-SOL-002; HRS-DEC-005.
19. Unresolved: HRS-DEC-005. Catalog gap for day close.
20. Dependencies: FEAT-00412, FEAT-00111.
