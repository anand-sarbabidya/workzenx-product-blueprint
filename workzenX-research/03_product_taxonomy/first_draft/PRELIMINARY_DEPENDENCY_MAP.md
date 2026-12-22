# Preliminary module dependency map

Date: 2026-12-22
Status: Preliminary. Not a technical architecture.

Dependencies are functional. They do not select a database or deployment model.

| Module | Depends on | Dependency type | Evidence note |
| --- | --- | --- | --- |
| P3M-001 Property operations | Profiles, permissions, payments, room status from housekeeping | Internal functional | PMS evidence |
| P3M-002 Distribution and booking | Property or central inventory, rates, content, payments | Internal and integration | Channel and booking evidence |
| P3M-003 Revenue and market intelligence | Inventory, historical performance, channel rates | Internal and external data | RoomPriceGenie upload depends on PMS or channel manager |
| P3M-004 Guest relationship and loyalty | Profiles, stay and outlet history, consent | Shared master data | Revinate overview; OPERA loyalty requires profile sharing |
| P3M-005 Service operations and tasks | Locations or rooms, staff, workflow, notifications | Shared platform | ALICE and Quore |
| P3M-006 Outlet operations | Payments, customer record, inventory | Internal and shared | Toast; spa and golf overviews |
| P3M-007 Sales, events, and groups | Availability, accounts, documents, payments | Internal | Tripleseat |
| P3M-008 Payments and settlement | Folio or invoice, payment provider | Integration-dependent | Apaleo Pay |
| P3M-009 Finance, planning, and expense | Operational actuals, approvals, entity structure | Internal and integration | ProfitSword import; Planning wizard |
| P3M-010 Procurement and inventory | Approvals, suppliers, finance | Internal | BirchStreet and Eatec |
| P3M-011 Workforce | Organization structure, approvals | Shared platform | Deputy and related products |
| P3M-012 Learning and standards | Roles, locations | Shared platform | Typsy overview |
| P3M-013 Guest technology and access | Stay record, devices | Integration-dependent | Ambiance, ElevenOS, SONIFI overviews |
| P3M-014 Facilities, energy, and sustainability | Assets, work orders, source data | Internal and integration | MaintainX; INNCOM and Greenview overviews |
| P3M-015 Demand generation | Rates, availability, content, payments | Integration-dependent | Retailing, metasearch, voice overviews |
| P3M-016 Membership and specialist operations | Customer records, payments, specialist systems | Internal and integration | Club overviews; casino evidence missing |

Shared services P3S-045 through P3S-052 are dependencies of every business module.
