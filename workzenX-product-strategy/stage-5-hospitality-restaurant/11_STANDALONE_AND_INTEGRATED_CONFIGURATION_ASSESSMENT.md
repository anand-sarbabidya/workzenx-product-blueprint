# Standalone and integrated configuration assessment

Date: 2026-12-23
Status: Functional configuration examples. Not approved commercial packages and not pricing.
Shared services in every configuration: MOD-048, MOD-049, MOD-050, MOD-052, MOD-053, MOD-056, and MOD-057. Import or export and localization remain available as platform services.

A configuration is usable only if the customer can finish its main cycle without opening an inactive module.

## 1. Standalone hotel management

| Field | Record |
| --- | --- |
| Selected systems | Hotel stay operations |
| Selected modules and eligible submodules | MOD-002, MOD-003, MOD-004, MOD-005, MOD-006. MOD-001 only as the coordinator of those active modules. SUB-0001 to SUB-0013. |
| Mandatory dependencies | Property context. Check-in needs reservation and room context. Folio needs a stay. |
| Optional integrations | MOD-007, MOD-008, MOD-015, MOD-026, MOD-027, MOD-036, MOD-039, restaurant modules, workforce modules |
| Minimum required master data | Property, room or accommodation, rate or price basis, reservation guest identity |
| Shared platform services | Identity, roles, property context, notifications, audit, reporting |
| Business-specific permissions | Who may check in, change room condition, inspect, restrict a room, settle a folio, and run night audit |
| Operational workflows available | Reserve, assign, check in, clean and inspect, charge and settle, check out, close the business date |

## 2. Hotel without an integrated restaurant

| Field | Record |
| --- | --- |
| Selected systems | Same lodging set as configuration 1 |
| Selected modules and eligible submodules | Same as configuration 1. MOD-017, MOD-018, and MOD-019 remain inactive. |
| Mandatory dependencies | Same lodging dependencies |
| Optional integrations | Channel, guest messaging, maintenance, workforce |
| Minimum required master data | Same lodging master data. No menu, table, or outlet. |
| Shared platform services | Same as configuration 1 |
| Business-specific permissions | Same lodging permissions. No room-charge tender. |
| Operational workflows available | Full stay lifecycle. No restaurant order, kitchen ticket, or room charge. |

## 3. Hotel with an integrated restaurant

| Field | Record |
| --- | --- |
| Selected systems | Lodging stay operations and restaurant service |
| Selected modules and eligible submodules | Configuration 1 plus MOD-017 and MOD-018. MOD-019 if the restaurant takes table bookings. SUB-0025, SUB-0026, SUB-0086 as needed. |
| Mandatory dependencies | Restaurant business or outlet context. Room charge needs an in-house stay and folio. |
| Optional integrations | Dining reservations, inventory, payment gateway, workforce |
| Minimum required master data | Lodging master data plus outlet, menu items, and room-charge eligibility |
| Shared platform services | Same platform services, with hotel and restaurant roles |
| Business-specific permissions | Who may tender a room charge; who may post to a folio; No Post handling |
| Operational workflows available | Stay lifecycle, restaurant order and settlement, room service or restaurant charge to folio |

## 4. Standalone restaurant management

| Field | Record |
| --- | --- |
| Selected systems | Restaurant service |
| Selected modules and eligible submodules | MOD-017 and MOD-018. MOD-019 if table booking is used. MOD-042 if stock is tracked. |
| Mandatory dependencies | Business context. DEP-0095. |
| Optional integrations | Dining reservations, inventory, procurement, payment management, workforce, delivery channel |
| Minimum required master data | Outlet, menu items, and a check identity. Tables only if the operating mode uses them. |
| Shared platform services | Identity, roles, location context, notifications, audit, reporting |
| Business-specific permissions | Who may send, hold, void, refund, and close the day |
| Operational workflows available | Order, kitchen path if used, settlement, void or refund, day close. Hotel modules remain inactive. |

## 5. Restaurant using only POS and Inventory Management

| Field | Record |
| --- | --- |
| Selected systems | Point of sale and inventory |
| Selected modules and eligible submodules | MOD-018 SUB-0026; MOD-042 SUB-0064 and SUB-0084 |
| Mandatory dependencies | Business or outlet context for POS. Business context for inventory. |
| Optional integrations | MOD-017, MOD-019, MOD-041, MOD-039 |
| Minimum required master data | Menu items, stock items, and location or storeroom |
| Shared platform services | Same platform services |
| Business-specific permissions | Who may sell, void, adjust stock, and record waste |
| Operational workflows available | Open check, take payment, void or refund, consume or restore stock, count and waste. Kitchen coordination, table booking, and recipes are not required. DEP-0083 is the reverse fallback and is not needed here. |

## 6. Customer using only Attendance Management

| Field | Record |
| --- | --- |
| Selected systems | Attendance, as already assessed in Stage 4 |
| Selected modules and eligible submodules | MOD-031; SUB-0046 and SUB-0047 |
| Mandatory dependencies | Stage 4 platform services and the minimum employee record, still pending confirmation |
| Optional integrations | Scheduling, leave, payroll, hotel, restaurant |
| Minimum required master data | Minimum employee record |
| Shared platform services | Stage 4 shared services |
| Business-specific permissions | Who may correct and approve time |
| Operational workflows available | Clock, exception, correction, timesheet approval. Hotel and restaurant modules are not required. |

## 7. Customer operating multiple hotel properties

| Field | Record |
| --- | --- |
| Selected systems | Lodging operations repeated by property |
| Selected modules and eligible submodules | The lodging modules activated for each property. MOD-009 only if central reservations are later activated. |
| Mandatory dependencies | Property context for each operation. DEP-0056. |
| Optional integrations | Channel, central reservations, shared reporting with an explicit grant |
| Minimum required master data | Property identity and property room inventory |
| Shared platform services | Organization context that can select one property |
| Business-specific permissions | Property-scoped front desk, housekeeping, and night audit rights |
| Operational workflows available | Each property runs its own stay and close cycle. OPERA evidence shows end of day can run per property. Cross-property guest history was not examined. |

## 8. Customer operating multiple restaurant branches

| Field | Record |
| --- | --- |
| Selected systems | Restaurant operations repeated by location |
| Selected modules and eligible submodules | The restaurant modules activated for each branch |
| Mandatory dependencies | Location or business context |
| Optional integrations | Shared menu, inventory transfer, consolidated reporting with an explicit grant |
| Minimum required master data | Location, menu or item list, and stock location if inventory is active |
| Shared platform services | Organization context that can select one branch |
| Business-specific permissions | Location-scoped close, void, count, and purchase rights |
| Operational workflows available | Each branch runs its own order, stock, and close cycle. Restaurant365 evidence is location-based. Transfer between branches was not examined. |

## 9. One tenant operating a hotel and a restaurant as separate businesses

| Field | Record |
| --- | --- |
| Selected systems | One hotel business and one restaurant business |
| Selected modules and eligible submodules | Hotel lodging modules for the hotel business. Restaurant modules for the restaurant business. |
| Mandatory dependencies | Separate business context for each operation until MBD decisions say otherwise |
| Optional integrations | Room charge only if stakeholders later allow a cross-business folio handoff |
| Minimum required master data | Separate property and outlet master data |
| Shared platform services | Tenant membership and business switching, subject to MBD-004 and MBD-005 |
| Business-specific permissions | A hotel role does not automatically receive restaurant void rights, and the reverse |
| Operational workflows available | Each business runs its own cycle. A shared guest or employee rule is not assumed. |

## 10. Tenant adding or removing eligible modules over time

| Field | Record |
| --- | --- |
| Selected systems | The modules currently active for that business |
| Selected modules and eligible submodules | Only the active set. Newly activated modules add their own records. |
| Mandatory dependencies | A newly activated module must meet its required dependencies. Check-in still needs reservation and room context. |
| Optional integrations | Handoffs appear only after both sides are active |
| Minimum required master data | Master data for the modules being added. Removing a module must not delete historical stay, check, or stock records. |
| Shared platform services | Unchanged |
| Business-specific permissions | New roles only for the added module |
| Operational workflows available | Existing cycles continue. A new handoff starts only after both modules are active. Removal returns the remaining module to its standalone fallback. |

## Boundaries these examples do not approve

- Prices, editions, or named packages.
- Whether activation is per tenant, per business, or per property. MBD-009 remains open.
- Cross-business room charge between a hotel business and a separate restaurant business.
- A requirement that hotel or restaurant customers also buy workforce modules.
