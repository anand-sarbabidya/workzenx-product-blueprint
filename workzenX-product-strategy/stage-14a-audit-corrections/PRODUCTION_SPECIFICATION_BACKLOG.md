# Production specification backlog

Date: 2026-12-24
Status: Controlled backlog. Not a release plan. Not a completion percentage.

Canonical scope remains 59 modules, 86 submodules, and 443 features. Demonstration workspaces do not add or remove scope.

## Closed in this correction for developer review

Shared foundation features in MOD-048, MOD-049, MOD-050, MOD-051, MOD-052, MOD-053, MOD-057, and MOD-025, plus the employee-master features named in the foundation contracts.

Journey features with developer contracts are listed in `CORRECTED_FEATURE_CONTRACT_REGISTER.csv` where `contract_file` is populated.

## Priority backlog inside journey modules

These features belong to modules on the priority journeys. Neighboring journey contracts do not specify them.

| Area | Still requiring a developer contract |
| --- | --- |
| Hotel property MOD-001 | Stay coordination, multi-property access, business date, accommodation types, dashboard, lodging coordination, reports, synchronization, configuration exceptions |
| Rooms MOD-002 | Sell limits, holds, room swaps, in-house moves, batch assignment, amenities, capacity, occupancy reconciliation, availability reports |
| Reservations MOD-003 | Group blocks, member rates, split stays, rate plans, multi-leg stays, corporate reservations, waiting list, overbooking, packages, reservation reports |
| Front desk MOD-004 | Departure-list checkout, accompanying guest, self check-in, advance check-in, batch check-in, reinstate checkout, early check-in, in-house stay, late checkout, express checkout, room change during stay |
| Front desk future | Cashier shift, night audit, business-date advance. Blocked with HRS-DEC-004 |
| Folio MOD-005 | Charge posting, adjustment, transfer, payment, invoice, refund, windows, discounts, deposits, corporate routing, tax display, reconciliation |
| Housekeeping MOD-006 | Board, timeline, status codes, attendant progress, productivity, linen scope, lost-and-found ownership |
| Restaurant MOD-017 | Recipes, food cost, waste, room service, minibar. Waste owner remains HRS-DEC-007 |
| Dining MOD-019 | Modify and cancel a dining reservation |
| Projects MOD-024 | Board, timeline, dependencies, documents, status configuration, software delivery statuses, dashboard |
| Maintenance MOD-027 | Preventive maintenance planning, cycle control, due-work generation, deferral |
| Hotel requests MOD-026 | The hotel service-request lifecycle. This remains separate from facility maintenance |
| Workforce MOD-029 | Announcements, HR approval, HR workflow automation |
| Scheduling MOD-033 | Labor forecast and recommended schedules |

## Broader catalog backlog

Modules outside the shared foundation and the seven journeys remain in the catalog. Each feature has a distinct recorded behavior in the corrected feature register. None of those rows is a developer contract.

Priority order for the next specification pass:

1. Folio posting and settlement details required when checkout requires a settled folio.
2. Remaining reservation and room-assignment operations used before arrival.
3. Housekeeping board and lost-and-found ownership, AR-DEC-002.
4. Hotel service requests, kept separate from MOD-027.
5. Integration, import, export, and reporting services used by the foundation.
6. Finance modules, without inventing jurisdiction posting or tax rules.
7. Remaining hospitality, recreation, and research-backlog modules.

## Rules for closing a backlog item

- Write the 20 contract fields that apply.
- Cite shared rules instead of copying them.
- Do not invent a state change for a read-only feature.
- Do not mark the feature specified because an API name exists.
- Keep decision-dependent, architecture-dependent, and jurisdiction-dependent portions open.
