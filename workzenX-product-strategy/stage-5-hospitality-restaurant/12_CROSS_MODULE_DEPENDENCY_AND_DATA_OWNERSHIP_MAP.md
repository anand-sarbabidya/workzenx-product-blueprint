# Cross-module dependency and data ownership map

Date: 2026-12-23
Status: Provisional research map. Draft dependency IDs are referenced, not changed.
Ownership means the record that must be updated before the operational state is treated as true.

## Data ownership

| Record | Owning module | Read by | Must not be silently replaced by |
| --- | --- | --- | --- |
| Property or outlet context | MOD-050, with property controls on MOD-001 or restaurant context on MOD-017 | All industry modules | A user session without a selected business |
| Room inventory and restriction | MOD-002 | MOD-003, MOD-004, MOD-006, MOD-007 | Housekeeping cleanliness alone |
| Housekeeping condition and inspection | MOD-006, reflected on the room record | MOD-004, MOD-002 | An external ticket completion |
| Reservation and stay dates | MOD-003 | MOD-004, MOD-005, MOD-007 | A channel confirmation that has not been recorded locally |
| In-house stay | MOD-004 | MOD-005, MOD-018 room charge, MOD-026 | A restaurant guest assignment |
| Folio balance and settlement | MOD-005 | MOD-004 close, MOD-036, MOD-039 | A POS check that has not posted |
| Guest or internal request | MOD-026 | MOD-023 if tasks are active, MOD-027 if the request is a repair | The reservation note alone |
| Maintenance work and room restriction | MOD-027 for the work order; MOD-002 for the restriction | MOD-004, MOD-006 | A verbal repair note |
| Restaurant check and menu item | MOD-018 | MOD-017 kitchen path, MOD-042, MOD-005 | A kitchen ticket alone |
| Kitchen preparation state | MOD-017 when restaurant operations are active; otherwise the POS send state | Service staff, MOD-018 | A channel Ready status |
| Dining reservation | MOD-019 | MOD-017 seating | A hotel room reservation |
| Stock quantity, count, and waste | MOD-042 | MOD-018, MOD-041, MOD-017 | A second waste entry for the same event |
| Purchase order | MOD-041 | MOD-042 on receipt | An inventory count |
| Business payment or refund | MOD-039 when active; otherwise the folio or check tender | MOD-005, MOD-018 | A gateway attempt that did not complete |
| Employee time, leave, and shift | MOD-031, MOD-032, MOD-033 | Industry close or coverage views | A hotel or restaurant module |

## Dependency and fallback

| Handoff | Required when | Fallback if the receiving module is inactive | Draft rule |
| --- | --- | --- | --- |
| Bundle to lodging modules | MOD-001 coordinates only active lodging modules | Coordinate the activated subset | DEP-0039 to DEP-0043 |
| Reservation to room availability | MOD-002 is active | Local availability view | DEP-0044 |
| Check-in to reservation and room | Always for check-in | Block check-in | DEP-0045, DEP-0046 |
| Checkout to folio | MOD-005 is active | Check out without settlement | DEP-0047 |
| Folio to stay | Always for a stay folio | Block folio opening | DEP-0048 |
| Folio to accounting, payment, gateway | Those modules are active | Keep billing inside the folio or leave payment pending | DEP-0049 to DEP-0051 |
| Housekeeping to rooms | MOD-002 is active | Minimum room list | DEP-0052 |
| Housekeeping to maintenance | MOD-027 is active | Local referral and restriction | DEP-0053 |
| Hotel request to tasks | MOD-023 is active | Assign on the request | DEP-0054 |
| Maintenance to rooms | MOD-002 is active | Store restriction on the work order | DEP-0060 |
| Procurement to inventory | MOD-042 is active | Record receipt without increasing stock | DEP-0061 |
| Restaurant to POS | MOD-018 is active | Keep kitchen ticket; settlement pending | DEP-0083 |
| POS to payment management | MOD-039 is active | Record payment on the check | DEP-0084 |
| Dining reservation to restaurant tables | MOD-017 is active | Seat without a restaurant table record | DEP-0085 |
| Restaurant to business context | Always | Block restaurant service | DEP-0095 |
| Leave to scheduling | Both workforce modules are active | Stage 4 fallback: approved leave remains stored | DEP-0032, DEP-0034 |

## Workflow handoffs that must keep ownership clear

1. Reservation creates demand. Room management owns whether the room is sellable and assignable.
2. Check-in creates an in-house stay. Housekeeping ownership of cleanliness does not move to the front desk.
3. Checkout ends occupancy. Housekeeping owns the return to a ready condition.
4. A maintenance restriction is owned by room management once recorded. The work order remains the repair record.
5. A restaurant check owns the sale. Inventory owns the stock movement when inventory is active.
6. A room charge owns settlement only after the folio post succeeds. Guest assignment is not settlement.
7. A channel or delivery status is an external record. Local completion stays pending until the external result is recorded.
8. Workforce records stay owned by the workforce modules. Industry modules may read them only when those modules are active.

## Reporting and audit

MOD-056 reports the owning business by default. Consolidated hotel and restaurant results need an explicit grant. MOD-053 records protected changes, including readiness continuation, room release, restriction restore, void, refund, waste, close override, and room charge.
