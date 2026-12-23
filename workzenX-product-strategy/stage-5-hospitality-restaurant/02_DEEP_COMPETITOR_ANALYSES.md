# Deep competitor analyses

Date: 2026-12-23
Status: Focused examination. Not a completed market profile of any vendor.
Evidence IDs refer to [03_EVIDENCE_AND_REFERENCE_REGISTER.md](03_EVIDENCE_AND_REFERENCE_REGISTER.md).
A topic marked not evidenced was not shown in the sources examined. That is not proof of absence.

## Track A

### OPERA Cloud Property Management — PR-0001

| Topic | Finding | Status |
| --- | --- | --- |
| Room readiness and check-in | If the assigned room is occupied, or rooms of the type are dirty, the agent is prompted to continue check-in or stop and queue the reservation. The same article says check-in is finished after the room is vacant and clean or inspected. HR-SRC-013 | Verified. Both statements are kept. |
| Housekeeping | Board statuses include Dirty, Clean, optional Inspected, optional Pickup, Out of Service, and Out of Order. HR-SRC-011 | Verified |
| Out of order | Room is removed from inventory and cannot be allocated. It returns at end of day on the through date if status is not changed. HR-SRC-010 | Verified |
| Out of service | Room is unavailable for occupancy but can remain in sellable inventory. HR-SRC-011 | Verified |
| End of day | Stops for unresolved departures, scheduled room moves, open folios, and configured deposit balances. Then advances the business date. HR-SRC-012 | Verified |
| Multi-property | End of day can be run for multiple properties in separate sessions. HR-SRC-012 | Verified for that procedure only |
| Reservation creation, folio settlement, guest messaging | Not re-examined in this pass. Prior product-page claims remain positioning only. | Not evidenced in this pass |

### Cloudbeds — PR-0013

| Topic | Finding | Status |
| --- | --- | --- |
| Reservation | Search uses source, dates, rates, and restrictions. Direct booking can be blocked by availability, zero rates, or restrictions. HR-SRC-001 | Verified |
| Check-in | Requires assigned room and eligible arrival date. Optional checklist can block on dirty room, balance, or guest details. HR-SRC-002, HR-SRC-003 | Verified |
| Housekeeping | Dirty, Clean, and optional Inspected. Dirty does not remove bookable inventory. HR-SRC-004, HR-SRC-005 | Verified |
| Room move | In-house move after completed nights splits the stay. Rate change is a separate decision. HR-SRC-008 | Verified |
| Out of service | Removes the room from sellable availability and requires a reason. HR-SRC-007 | Verified |
| Folio | Charges, payments, refunds, adjustments, invoices, multiple folios. HR-SRC-009 | Verified |
| Night audit | Once daily, cannot be stopped. HR-SRC-006 | Verified |
| Channel | OTA changes may also need an extranet update. HR-SRC-002 | Verified |
| Maintenance work orders | Not examined. Out of service is the examined room restriction. | Not evidenced |

### Mews — PR-0011

Historical rendered help recorded reservation creation, check-in with an inspected-space requirement, billing, checkout that marks the room dirty, and space-status change. HR-SRC-027. Current pages did not render in this pass. No new Mews procedure claim is added.

### ALICE — PR-0088

Guest requests and internal requests are created as tickets with a service and required fields. HR-SRC-014. Closure, escalation timing, and PMS room-status update were not examined.

### Flexkeeping — PR-0094

The product page claims live room status, assignment, and inspection beside a PMS. HR-SRC-029. Procedure steps were not verified. Flexkeeping is retained only as the housekeeping-specialist pattern, with a procedure gap.

## Track B

### Toast — PR-0118

| Topic | Finding | Status |
| --- | --- | --- |
| Order to kitchen | Send fires items. Hold keeps them unfired. Stay sends selected items and holds the rest. HR-SRC-015 | Verified |
| Inventory effect | Holding or sending can reduce item count before kitchen completion. Void restores the count. HR-SRC-015 | Verified |
| Void and refund | Same-day void and later refund are different actions. Item void does not refund payment. HR-SRC-016, HR-SRC-017 | Verified |
| Kitchen after refund | Refund does not fire a new ticket. HR-SRC-018 | Verified |
| Reservations, recipes, purchasing | Not examined on Toast in this pass. | Not evidenced |

### Square for Restaurants — PR-0120

Kitchen display completion and recall are documented, including prep and expo stations. HR-SRC-020. Close of day can require operational close tasks, excludes open checks from the report, and can be overridden. HR-SRC-019. Full-service, quick-service, and bar modes are named in the close-of-day article.

### Simphony Cloud — PR-0009

Hotel guest lookup and room-charge tender are documented against OPERA. No Post blocks the charge. Assigning a guest does not itself post the charge. HR-SRC-021, HR-SRC-022. Standalone restaurant use of Simphony was not examined.

### SevenRooms — PR-0121

The official training manual describes floor-plan seating, waitlist, and statuses from booked through seated, paid, and left. HR-SRC-028. Current help procedures were not opened. Finding remains partially verified.

### Restaurant365 — PR-0140

Inventory count, waste log, and purchase order are location-based and have completion or approval states. HR-SRC-023, HR-SRC-024, HR-SRC-025. Sales-to-inventory consumption procedure was not opened.

### MarketMan — PR-0206

Waste logging is verified and warns against double entry when the POS already recorded the waste. HR-SRC-026. Count, purchasing, and recipe pages are marketing and are not used as procedures. HR-SRC-030.

## What the examinations support

- A lodging stay is safe only when reservation, room assignment, room condition, folio, and business date agree.
- A restaurant order is safe only when the check, kitchen ticket, payment exception, and close-of-day state agree.
- Hotel restaurant charging is an integration between POS and folio, with a No Post block.
- Inventory accuracy depends on sales, waste, counts, and receipts being recorded once.

## What they do not support

- A claim that any shortlisted product lacks reservations, check-in, POS, or inventory.
- A completed Flexkeeping or Mews procedure profile in this pass.
- Jurisdiction-specific lodging tax, tipping, or food-safety rules.
