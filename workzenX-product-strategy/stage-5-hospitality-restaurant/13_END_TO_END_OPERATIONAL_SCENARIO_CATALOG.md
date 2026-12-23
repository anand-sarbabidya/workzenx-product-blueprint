# End-to-end operational scenario catalog

Date: 2026-12-23
Status: Research-supported journeys for later prototype use. Not approved workzenX behavior and not a prototype script.
The stakeholder reference HTML was used only as a reminder that a journey needs a visible start, decision, and outcome. It was not used as a workflow source.
Draft workflow IDs are trace references, not approved designs.

The original example list was kept where the evidence supports it. Seating remains partial. Sales-to-recipe depletion was not given its own journey, because that procedure was not verified. Waste and count are used instead.

## Hospitality

### HM-JRN-001 Reservation to guest check-in

| Field | Record |
| --- | --- |
| Source system | Reservation and front desk |
| Owning module | MOD-003, then MOD-004 |
| Trigger | A guest requests a stay, or an arriving reservation is opened |
| Actors | Reservation agent or front desk, guest |
| Preconditions | Property, accommodation, and sellable availability exist. A room can be assigned before check-in. |
| Steps | Search availability. Create or open the reservation. Assign a room. Review arrival eligibility and readiness. Check in. |
| Decisions | Direct or channel source; room ready or not; continue or wait |
| States | Confirmed; assigned; ready or not ready; in house |
| Dependencies | MOD-002 for room context. DEP-0045, DEP-0046. Housekeeping optional. |
| Handoffs | Reservation to front desk. If not ready, front desk to housekeeping. |
| Exceptions | No availability, unconfirmed reservation, dirty required room, channel arrival not yet eligible |
| Recovery | Reassign room, wait or queue, confirm reservation, record continuation if the property allows it |
| Final output | In-house stay on an assigned room |
| Business outcome | The guest is checked in under the property’s arrival rule |
| Trace | HR-SRC-001, HR-SRC-002, HR-SRC-003, HR-SRC-013, XWF-0005, XWF-0006 |

### HM-JRN-002 Guest request to service completion

| Field | Record |
| --- | --- |
| Source system | Guest services |
| Owning module | MOD-026 |
| Trigger | Guest or staff request |
| Actors | Guest or requester, assignee, supervisor |
| Preconditions | Property context. Guest name for a guest request, or location for an internal request. |
| Steps | Create the request with the required service fields. Assign. Complete. Record the result. |
| Decisions | Guest or internal; assign now or leave unassigned |
| States | Open; assigned; completed |
| Dependencies | MOD-023 optional. DEP-0054. |
| Handoffs | Request to the responsible department |
| Exceptions | Missing required field; assignee unavailable |
| Recovery | Complete the required field; reassign |
| Final output | Completed request record |
| Business outcome | The request has an owner and a recorded result |
| Trace | HR-SRC-014 |

### HM-JRN-003 Check-out to housekeeping work

| Field | Record |
| --- | --- |
| Source system | Front desk |
| Owning module | MOD-004, then MOD-006 |
| Trigger | In-house guest checks out |
| Actors | Front desk, housekeeping |
| Preconditions | Stay is in house. Folio settlement is required only when folio is active and the property requires settlement at checkout. DEP-0047 allows checkout without folio when folio is inactive. |
| Steps | Check out. Mark the vacated room unclean. Create or update the cleaning assignment. |
| Decisions | Early checkout requires a stay-date change first |
| States | Checked out; dirty; assigned for cleaning |
| Dependencies | MOD-006 optional. If inactive, the room condition still needs an owner. |
| Handoffs | Checkout to housekeeping. XWF-0007. |
| Exceptions | Early checkout without date change; unsettled folio if settlement is required |
| Recovery | Change stay dates; settle or record the allowed open balance |
| Final output | Vacated unclean room and a cleaning need |
| Business outcome | The next arrival does not treat checkout as room release |
| Trace | HR-SRC-002, HR-SRC-005, HR-SRC-009 |

### HM-JRN-004 Cleaning to inspection and room release

| Field | Record |
| --- | --- |
| Source system | Housekeeping |
| Owning module | MOD-006, with room condition on MOD-002 |
| Trigger | Unclean room is assigned |
| Actors | Housekeeper, inspector if inspection is enabled, front desk |
| Preconditions | Room is dirty or otherwise not ready |
| Steps | Clean the room. Mark clean. If inspection is enabled, inspect. Release only at the required ready state. |
| Decisions | Inspection required or not; pass or fail |
| States | Dirty; clean; inspected; ready for arrival |
| Dependencies | Inspection setting and permission |
| Handoffs | Housekeeping to front desk readiness |
| Exceptions | Inspection disabled; inspector unavailable |
| Recovery | Property rule decides whether clean is enough |
| Final output | Room in the configured ready state |
| Business outcome | Arrival can use a room that meets the property rule |
| Trace | HR-SRC-004, HR-SRC-005, HR-SRC-011 |

### HM-JRN-005 Failed inspection to corrective action

| Field | Record |
| --- | --- |
| Source system | Housekeeping inspection |
| Owning module | MOD-006 SUB-0013 |
| Trigger | Inspection fails |
| Actors | Inspector, housekeeper |
| Preconditions | Inspection is enabled |
| Steps | Record the failure. Return the room to corrective cleaning. Reinspect. |
| Decisions | Reclean or other correction |
| States | Failed inspection; reclean; ready or failed again |
| Dependencies | MOD-027 only if the failure is a repair |
| Handoffs | Inspection to cleaning. XWF-0008. |
| Exceptions | Room released despite failure |
| Recovery | Reverse release and reopen cleaning |
| Final output | Passed inspection or an open correction |
| Business outcome | A failed room is not treated as ready |
| Trace | HR-SRC-004, HR-SRC-011 |

### HM-JRN-006 Maintenance issue to restriction and restoration

| Field | Record |
| --- | --- |
| Source system | Housekeeping or front desk finding |
| Owning module | MOD-027 for the work; MOD-002 for the restriction |
| Trigger | Room cannot be used, or cannot be sold |
| Actors | Housekeeping, maintenance, front desk |
| Preconditions | Room identity. Restriction reason. |
| Steps | Record the issue. Restrict the room. Complete the work. Restore the configured return condition. Recheck other commitments. |
| Decisions | Sellable restriction or inventory removal; restore now or at the planned return |
| States | Restricted; in repair; restored; available only if no other commitment remains |
| Dependencies | DEP-0053, DEP-0060 |
| Handoffs | Finding to work order to room availability. XWF-0009, XWF-0017. |
| Exceptions | Remaining reservation or hold; unfinished repair |
| Recovery | Keep the restriction; move the guest if a stay is affected |
| Final output | Restored room or a still-restricted room |
| Business outcome | Availability matches the remaining commitments |
| Trace | HR-SRC-007, HR-SRC-010, HR-SRC-011 |

### HM-JRN-007 Folio settlement to business-date close

| Field | Record |
| --- | --- |
| Source system | Front desk and folio |
| Owning module | MOD-005, then MOD-004 SUB-0009 |
| Trigger | Departures are due, or the business date is ready to close |
| Actors | Front desk, cashier, night auditor |
| Preconditions | In-house stays and folio records exist when those modules are active |
| Steps | Settle or otherwise resolve departures. Close cashiers if required. Review unresolved due-outs, moves, and open folios. Advance the business date. |
| Decisions | Extend, checkout, or hold; allow an open folio or not |
| States | Unresolved; resolved; business date closed |
| Dependencies | DEP-0047 if folio is inactive |
| Handoffs | Folio settlement to night audit. XWF-0011, XWF-0013. |
| Exceptions | Unresolved departure; open folio; night audit already run |
| Recovery | Resolve the blocking item. A started Cloudbeds-style audit cannot be rerun the same day. |
| Final output | Closed business date and close reports |
| Business outcome | The next day starts from resolved stays |
| Trace | HR-SRC-006, HR-SRC-009, HR-SRC-012 |

## Restaurant

### RM-JRN-001 Table reservation to seating

| Field | Record |
| --- | --- |
| Source system | Dining reservations |
| Owning module | MOD-019 |
| Trigger | Guest books a table, or arrives on the waitlist |
| Actors | Host, guest |
| Preconditions | Outlet and visit time. Table record optional. DEP-0085. |
| Steps | Record the booking or waitlist entry. Seat the party. |
| Decisions | Seat now, wait, or mark no-show |
| States | Booked; waiting; seated; left |
| Dependencies | MOD-017 optional |
| Handoffs | Reservation to seating, then optionally to an open check |
| Exceptions | No table; late arrival |
| Recovery | Waitlist or rebook |
| Final output | Seated visit |
| Business outcome | The party is seated against a recorded visit |
| Trace | HR-SRC-028. Evidence is partial. |
| Limit | Current SevenRooms procedure was not opened. |

### RM-JRN-002 Order to kitchen preparation and service

| Field | Record |
| --- | --- |
| Source system | POS |
| Owning module | MOD-018, with MOD-017 when kitchen operations are active |
| Trigger | Items are added to a check |
| Actors | Server or cashier, kitchen, expo |
| Preconditions | Outlet and menu item. Operating mode selected. |
| Steps | Add items. Hold or send. Prepare. Complete item or ticket. Serve or hand off. |
| Decisions | Hold or send; prep complete or expo complete |
| States | Unsent; held; sent; completed; recalled |
| Dependencies | DEP-0083 if POS is absent |
| Handoffs | Check to kitchen. XWF-0019 later settles through POS. |
| Exceptions | Accidental completion; held item not yet fired |
| Recovery | Recall the ticket; send held items |
| Final output | Completed kitchen ticket and served or handed-off order |
| Business outcome | The kitchen prepares only the items that were fired |
| Trace | HR-SRC-015, HR-SRC-020 |

### RM-JRN-003 Order completion to billing and payment

| Field | Record |
| --- | --- |
| Source system | POS |
| Owning module | MOD-018 |
| Trigger | Check is ready for settlement |
| Actors | Server or cashier, guest |
| Preconditions | Open check with items |
| Steps | Review the check. Take payment. Close the check. |
| Decisions | Pay now; room charge if eligible; leave open |
| States | Open; paid; closed |
| Dependencies | MOD-039 optional. DEP-0084. |
| Handoffs | Check to payment. Hotel room charge is HM-JRN-008. |
| Exceptions | Failed payment; unpaid open check |
| Recovery | Retry tender; keep the check open |
| Final output | Closed paid check |
| Business outcome | The sale is settled |
| Trace | HR-SRC-016 and HR-SRC-019 show payment exception and close behavior. A full restaurant tender procedure was not opened in this pass. |
| Limit | Settlement steps are the minimum operating path. They are not a completed POS payment profile. |

### RM-JRN-004 Order cancellation, void, or refund

| Field | Record |
| --- | --- |
| Source system | POS |
| Owning module | MOD-018 |
| Trigger | Item or check must be reversed |
| Actors | Server, manager, guest |
| Preconditions | Know whether the item was sent and whether payment was captured |
| Steps | Remove an unsent item, or void a sent item. Void a same-day payment when that rule applies. Refund a later or captured payment when that rule applies. |
| Decisions | Remove, void, refund, or comp |
| States | Removed; voided; refunded |
| Dependencies | Inventory restore if inventory is active. Kitchen does not receive a new ticket from a refund. |
| Handoffs | Payment exception to check, kitchen display, and stock |
| Exceptions | Voided unpaid check cannot be reopened; future prepaid cancel must be refunded |
| Recovery | Create a new check; use refund instead of void |
| Final output | Corrected check and payment result |
| Business outcome | Money, items, and kitchen state agree |
| Trace | HR-SRC-016, HR-SRC-017, HR-SRC-018 |

### RM-JRN-005 Stock use, waste, count, and replenishment

| Field | Record |
| --- | --- |
| Source system | Inventory, with POS or restaurant operations if active |
| Owning module | MOD-042, then MOD-041 if purchasing is active |
| Trigger | Item is held or sold, waste is found, or a count is due |
| Actors | Kitchen, manager, purchaser |
| Preconditions | Stock item and location |
| Steps | Record the stock movement once. Record waste once. Count and review variance. Create a purchase order if replenishment is needed. |
| Decisions | Waste already recorded in POS or not; count variance acceptable or not |
| States | On hand; wasted; counted; ordered |
| Dependencies | DEP-0061 |
| Handoffs | POS or waste to inventory; inventory to purchasing |
| Exceptions | Duplicate waste; count variance alert |
| Recovery | Remove the duplicate; recount or approve |
| Final output | Updated stock and, if needed, a sent purchase order |
| Business outcome | On-hand quantity can be explained |
| Trace | HR-SRC-015, HR-SRC-023, HR-SRC-024, HR-SRC-025, HR-SRC-026 |
| Limit | Recipe depletion from sales was not verified. |

### RM-JRN-006 Shift context for restaurant operations

| Field | Record |
| --- | --- |
| Source system | Workforce, if active; otherwise the restaurant close |
| Owning module | MOD-033 or MOD-031 when active |
| Trigger | Shift starts, or close of day asks for clock-out |
| Actors | Employee, manager |
| Preconditions | Workforce module active for that business |
| Steps | Use the accepted Stage 4 attendance or schedule cycle. If close requires clock-out and attendance is active, clock out before close. |
| Decisions | Attendance active or not |
| States | Scheduled; clocked in; clocked out |
| Dependencies | Stage 4 standalone rules |
| Handoffs | Schedule to attendance; attendance to restaurant close only if configured |
| Exceptions | Missing clock-out |
| Recovery | Stage 4 exception path |
| Final output | Time record, or a close that did not require attendance |
| Business outcome | Restaurant operation does not invent a second workforce system |
| Trace | Stage 4 journeys; HR-SRC-019 |

### RM-JRN-007 Daily sales to reconciliation and reporting

| Field | Record |
| --- | --- |
| Source system | POS |
| Owning module | MOD-018, reports through MOD-056 |
| Trigger | End of service |
| Actors | Manager |
| Preconditions | Checks and payments for the day |
| Steps | Close open checks or record why they remain open. Adjust tips and cash if required. Run the close report. |
| Decisions | Complete requirements or override |
| States | Open checks remain; close ready; closed with or without override |
| Dependencies | Attendance only if clock-out is required |
| Handoffs | Close to reporting |
| Exceptions | Offline device; override |
| Recovery | Reconnect; resolve open checks; record the override |
| Final output | Close report listing sales and any excluded checks |
| Business outcome | Managers can see what the day included and what it left open |
| Trace | HR-SRC-019 |

## Cross-system

### HM-JRN-008 Hotel restaurant order to kitchen and guest folio

| Field | Record |
| --- | --- |
| Source system | Hotel restaurant POS |
| Owning module | MOD-018, then MOD-005 |
| Trigger | In-house guest orders and asks to charge the room |
| Actors | Server, guest, front desk if the post fails |
| Preconditions | Stay in house. Posting allowed. Hotel and restaurant functions both available. |
| Steps | Open the check. Look up the guest. Confirm the guest is not No Post. Send to kitchen if required. Tender room charge. Confirm the folio post. |
| Decisions | Eligible guest; different tender |
| States | Assigned; charged; posted; unsettled |
| Dependencies | MOD-004 and MOD-005 |
| Handoffs | POS to folio. Assignment is not the charge. |
| Exceptions | No Post; guest not found; post failure |
| Recovery | Choose another tender; leave the check unsettled |
| Final output | Folio charge and settled check, or an unsettled check |
| Business outcome | The stay is charged only when posting succeeds |
| Trace | HR-SRC-021, HR-SRC-022 |

### HM-JRN-009 Checkout to workforce or housekeeping assignment

| Field | Record |
| --- | --- |
| Source system | Front desk |
| Owning module | MOD-006 for the room work. MOD-023 only if tasks are active. |
| Trigger | Checkout |
| Actors | Front desk, housekeeping |
| Preconditions | Vacated room |
| Steps | Create the cleaning need. Assign it on the housekeeping record, or on a task if MOD-023 is active. |
| Decisions | Task module active or not |
| States | Unassigned; assigned; completed |
| Dependencies | DEP-0054 is the request fallback. Housekeeping can keep its own assignment. |
| Handoffs | Checkout to cleaning. Workforce schedule is optional context from Stage 4. |
| Exceptions | No housekeeper available |
| Recovery | Reassign; keep the room unready |
| Final output | Assigned cleaning work |
| Business outcome | Checkout creates owned work without requiring the whole workforce set |
| Trace | HR-SRC-005, DEP-0052, DEP-0054 |

### HM-JRN-010 Restaurant sales to inventory and replenishment

| Field | Record |
| --- | --- |
| Source system | POS |
| Owning module | MOD-042 when inventory is active |
| Trigger | Item held, sent, voided, or wasted |
| Actors | Server, kitchen, manager |
| Preconditions | Inventory active and item counted |
| Steps | Apply the configured stock movement. Restore stock on void. Replenish if the count or on-hand quantity requires it. |
| Decisions | Consumption timing; purchase now or not |
| States | Reduced; restored; reordered |
| Dependencies | MOD-041 optional |
| Handoffs | Sale to stock to purchase order |
| Exceptions | Inventory inactive; duplicate waste |
| Recovery | Manual stock adjustment; remove duplicate |
| Final output | Stock quantity that matches the recorded movements |
| Business outcome | Sales and waste change stock once |
| Trace | HR-SRC-015, HR-SRC-025, HR-SRC-026 |

### HM-JRN-011 Approved leave to replacement shift

| Field | Record |
| --- | --- |
| Source system | Leave management |
| Owning module | MOD-032, then MOD-033 if scheduling is active |
| Trigger | Leave approved for a person who has a shift |
| Actors | Manager, employee, replacement |
| Preconditions | Stage 4 modules active for that hotel or restaurant business |
| Steps | Reuse WFM-JRN-003. Require a decision for the overlapping shift. Confirm a replacement before the shift is treated as covered. |
| Decisions | Unassign, replace, or audited override if stakeholders later allow it |
| States | Overlap open; decided; covered |
| Dependencies | Stage 4 |
| Handoffs | Leave to schedule |
| Exceptions | No replacement |
| Recovery | Keep the shift uncovered and visible |
| Final output | Decided overlap |
| Business outcome | Industry demand does not bypass the accepted workforce rule |
| Trace | Stage 4 WFM-JRN-003 and WFM-JRN-004 |

### HM-JRN-012 Maintenance restoration of operational availability

This journey is HM-JRN-006 for a hotel room. For a restaurant, the same ownership applies to equipment or outlet availability only when maintenance is active. Restaurant equipment evidence was not examined, so the restaurant variant stays a boundary note rather than a verified procedure.

### HM-JRN-013 Multi-business tenant with separately configured workspaces

| Field | Record |
| --- | --- |
| Source system | Organization context |
| Owning module | MOD-050 |
| Trigger | User switches from the hotel business to the restaurant business, or the reverse |
| Actors | User with membership in one or both businesses |
| Preconditions | Each business has its own activated modules |
| Steps | Select the business. Open only that business’s records. Run that business’s cycle. |
| Decisions | Whether a cross-business handoff is allowed. Currently undecided. |
| States | Hotel workspace; restaurant workspace |
| Dependencies | MBD-004, MBD-005, MBD-009 |
| Handoffs | None assumed across businesses |
| Exceptions | User lacks membership |
| Recovery | Stay in the authorized business |
| Final output | Operation completed inside one business |
| Business outcome | Separate businesses do not share records by default |
| Trace | Stage 4 multi-business boundary; configuration 9 |
