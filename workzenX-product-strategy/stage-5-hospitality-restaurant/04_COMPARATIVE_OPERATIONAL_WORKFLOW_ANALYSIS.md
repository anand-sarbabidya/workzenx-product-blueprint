# Comparative operational workflow analysis

Date: 2026-12-23
Status: Focused comparison. Not a completed vendor profile.
Evidence IDs refer to [03_EVIDENCE_AND_REFERENCE_REGISTER.md](03_EVIDENCE_AND_REFERENCE_REGISTER.md).
Tracks remain separate. Shared patterns are noted only where the lifecycle step is the same kind of operational decision.

## Track A — Hospitality Management

### Stay and room lifecycle

| Lifecycle step | What the examined products document | Where the rules differ | workzenX reading |
| --- | --- | --- | --- |
| Property and room configuration | Cloudbeds room conditions and availability blocks are property settings. OPERA room status controls are optional OPERA Controls. HR-SRC-004, HR-SRC-011 | Inspected, Out of Service, and Out of Order can be switched on or off. | Room readiness rules are configuration, not one fixed status list. |
| Availability and reservation | Cloudbeds direct booking can be blocked by availability, zero rates, restrictions, or blocks. Split stays need consecutive dates. HR-SRC-001 | Third-party sources can use different search requirements. OTA manual entry needs the source reservation ID. | Reservation success depends on sellable availability, not only on a free calendar cell. |
| Arrival and check-in | Cloudbeds requires an assigned room and an eligible arrival date. Optional checklist can block on balance, guest details, or room readiness. HR-SRC-002, HR-SRC-003 | OPERA prompts the agent to continue or stop and queue when the room is occupied or the room type is dirty. The same article says check-in is finished after the room is vacant and clean or inspected. HR-SRC-013 | Not-ready arrival is a known condition. The block is configurable, and some products allow continuation. |
| Front desk stay management | Cloudbeds in-house move after completed nights splits the stay. A room-type move can require a rate decision. HR-SRC-008 | Early checkout requires a stay-date change first. HR-SRC-002 | A room move is both an inventory event and a stay-history event. |
| Housekeeping and inspection | Cloudbeds Dirty, Clean, and optional Inspected. Rooms become Dirty on check-in, after 2:00 AM while in house, and on an in-house move. HR-SRC-004, HR-SRC-005 | OPERA also documents optional Pickup, guest service status, and discrepancy states. HR-SRC-011 | Cleaning completion and inspection are separate decisions when inspection is enabled. |
| Room restriction | Cloudbeds Out of Service removes sellable availability. Channel closeout leaves direct booking open. HR-SRC-007 | OPERA Out of Service can remain sellable. Out of Order is removed from inventory and cannot be allocated. HR-SRC-010, HR-SRC-011 | Occupancy restriction and sellable inventory are not the same state. |
| Restoration | Cloudbeds removal of a block can leave the room unavailable if another commitment remains. HR-SRC-007 | OPERA Out of Order returns at end of day on the through date, or earlier if housekeeping status is changed. HR-SRC-010 | Restoration needs a recorded return, and other commitments still have to be checked. |
| Folio, payment, checkout | Cloudbeds folio records charges, payments, refunds, and adjustments. Room revenue service date must fall inside the stay. HR-SRC-009 | Checkout itself does not make the room ready. Historical Mews checkout marks the room dirty. HR-SRC-027 | Settlement and room release are separate outcomes. |
| Night audit and business date | Cloudbeds night audit runs once per day and cannot be stopped. Reports depend on posted transactions and completed check-in or checkout. HR-SRC-006 | OPERA end of day stops for unresolved departures, scheduled moves, open folios, and configured deposit balances, then advances the business date. HR-SRC-012 | Close rules are stronger in the OPERA procedure examined here. The Cloudbeds article does not describe those same stops. That is not proof they are absent. |
| Guest requests | ALICE separates guest requests from internal requests and requires a service and marked fields. HR-SRC-014 | Cloudbeds housekeeping does not send daily schedules by guest SMS or WhatsApp. HR-SRC-005 | Guest communication and staff task delivery are different channels. |
| Multi-property | OPERA end of day can run for several properties in separate sessions. HR-SRC-012 | Cloudbeds multi-property administration was not examined. | Multi-property close is evidenced only for the OPERA procedure. |
| Workforce and tasks | Cloudbeds housekeeper assignment does not grant system access. HR-SRC-005 | OPERA can alert housekeeping to a queued rush room when SMS is configured. HR-SRC-013 | Assignment, access, and workforce scheduling are separate records. Stage 4 workforce rules are not reopened. |

### Connections examined

| Connection | Evidence | Boundary |
| --- | --- | --- |
| Housekeeping specialist or integration | Cloudbeds states that completing a Whistle ticket does not update Cloudbeds room condition. HR-SRC-004 | An external completion is not the PMS room condition unless the owning record is updated. |
| Distribution | Cloudbeds channel closeout and OTA extranet updates. HR-SRC-002, HR-SRC-007 | Local reservation change and channel update can be separate actions. |
| Restaurant | Simphony room charge to an OPERA folio, with No Post exclusion. HR-SRC-021, HR-SRC-022 | Room charge is a hotel-restaurant integration, not a default restaurant payment. |
| Inventory, procurement, accounting | Folio can relate to accounts receivable when that feature is enabled. HR-SRC-009 | Hotel storeroom and purchasing procedures were not examined in this tranche. |
| Payment providers | Cloudbeds folio can collect terminal or stored-card payment. HR-SRC-009 | Gateway behavior beyond the folio article was not examined. |

### Core functions, dependencies, and extensions

- Core lodging functions: reservation, room inventory and condition, check-in and checkout, folio when billing is active, housekeeping when the property uses it, and business-date close when the property closes a day.
- Dependencies: check-in needs reservation and room context. A folio needs a stay. Housekeeping can start from a minimum room list.
- Integrations: channel, OTA extranet, door lock, guest messaging, external housekeeping, restaurant POS room charge.
- Shared services: identity, roles, property context, notifications, audit, reporting.
- Optional extensions: channel management, direct booking, central reservations, revenue management, guest communication, loyalty, spa, events.

## Track B — Restaurant Management

### Service and back-of-house lifecycle

| Lifecycle step | What the examined products document | Where the rules differ | workzenX reading |
| --- | --- | --- | --- |
| Location and operating mode | Square close of day is location-specific and applies in full-service, quick-service, or bar mode. HR-SRC-019 | Toast Send, Stay, and Hold are default in Table Service and optional in Quick Order. HR-SRC-015 | Operating mode changes the order path. It does not create a separate product. |
| Menu, recipe, and item | Restaurant365 purchase and count records distinguish purchase items and recipes. HR-SRC-023, HR-SRC-025 | Toast item count can be tracked on the menu item. HR-SRC-015 | Menu price and ingredient stock are different records. Recipe procedure depth was limited. |
| Tables, reservations, seating | SevenRooms training material describes floor plan, waitlist, and seating statuses. HR-SRC-028 | OpenTable restaurant seating procedure was not established. | Seating remains partially verified. |
| Order and kitchen | Toast Send fires items. Hold keeps them unfired. Square completes an item or ticket and can recall it. Prep and expo completion differ. HR-SRC-015, HR-SRC-020 | A Square recall may not reverse a third-party Ready status. | Kitchen state and guest-facing or channel state can diverge. |
| Billing and payment exceptions | Toast void is same business day before batch close. Refund is later. Voiding an item alone does not refund payment. An unsent item can be removed without a void. HR-SRC-016, HR-SRC-017 | UK, Ireland, and Canada capture immediately, so same-day card payments are refunded. Future prepaid cancellation is refunded, not voided. | Payment exception type depends on business day, capture, and channel. |
| Inventory consumption and waste | Toast deducts item count when an item is held or sent, and restores it on void. HR-SRC-015 | MarketMan waste reduces on-hand quantity and warns against logging waste already recorded in the POS. Restaurant365 waste needs a waste account and approval. HR-SRC-024, HR-SRC-026 | Stock can move before the guest is served, and waste must be recorded once. |
| Purchasing | Restaurant365 purchase order selects location and vendor, then is saved and sent. Some users must use a template. HR-SRC-025 | MarketMan purchasing procedure was not opened. | Purchasing is location and vendor scoped. |
| End of day | Square close of day can require closed checks, tips, cash drawers, and clock-out. Open checks are excluded from the report. Requirements can be overridden with the owner passcode. The report cannot run offline. HR-SRC-019 | Hotel night audit is a different close. Restaurant close is examined only for Square in this pass. | A close report can be produced while unfinished checks remain, if an override is used. |
| Multi-location | Restaurant365 counts, waste logs, and purchase orders are location records. HR-SRC-023, HR-SRC-024, HR-SRC-025 | Cross-location transfer procedure was not examined. | Location is a required business context. |
| Workforce | Square close of day can require team members to clock out. HR-SRC-019 | 7shifts scheduling was not re-examined. | Clock-out at close is a restaurant close option. Leave and schedule rules remain Stage 4. |

### Operating models

| Model | What changed in the examined evidence | What was not established |
| --- | --- | --- |
| Full-service | Table Service uses Send, Stay, and Hold. Held tables are visually distinct. HR-SRC-015 | Course firing beyond hold and send was not examined. |
| Quick-service | Send, Stay, and Hold can be enabled for Quick Order. Square quick-service mode uses the same close-of-day article. HR-SRC-015, HR-SRC-019 | A counter-only path without tables was not separately documented in this pass. |
| Takeaway and delivery | Toast third-party and online orders use channel-specific void articles. Square third-party Ready status may remain after a kitchen recall. HR-SRC-017, HR-SRC-020 | Delivery dispatch and courier handoff were not examined. |
| Hotel-operated restaurant | Simphony can assign an in-house guest and tender a room charge. No Post blocks the charge. HR-SRC-021, HR-SRC-022 | Hotel restaurant breakfast or banquet workflows were not examined. |

### Core functions, dependencies, and extensions

- Core restaurant functions: outlet context, menu item, order or check, kitchen preparation when the kitchen path is used, settlement, and day close.
- Dependencies: restaurant operations need business context. A kitchen ticket can remain if POS settlement is inactive. A dining reservation can seat without a restaurant table record.
- Integrations: payment gateway, delivery channel, hotel folio room charge, external inventory.
- Shared services: identity, roles, location context, notifications, audit, reporting.
- Optional extensions: dining reservations, recipe costing, procurement, inventory, workforce scheduling.

## Shared comparative observations

1. A finished operational step is a recorded state, not a nearby action. Checkout is not room release. Send is not payment. Assigning a hotel guest is not a room charge.
2. Several examined products already stop or warn on unsafe states. Other examined paths allow continuation, override, or a later recovery. Those differences are evidence. They are not a general claim that competitors lack the control.
3. Configuration changes the workflow. Inspection, check-in rules, Send and Hold, and close-of-day requirements are optional until the business turns them on.
4. Integration completion is not the same as the owning record. Channel extranet updates, specialist housekeeping status, and third-party Ready status can remain out of step.
5. Workforce handoff stays under the accepted Stage 4 rules. This tranche adds only the industry context in which those rules may later run.
