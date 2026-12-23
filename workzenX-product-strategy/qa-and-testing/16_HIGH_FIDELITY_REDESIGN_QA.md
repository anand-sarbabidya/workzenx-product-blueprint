# High-fidelity redesign QA

Date: 2026-12-23
Checkpoint before redesign: tag `prototype-before-ui-redesign` at `65b1d2a`
Scope: interface redesign of the simulated workzenX prototype. The simulation engine, corrected business rules, canonical identifiers, research evidence, and open decisions were preserved. Research was not restarted.

This remains a fictional demonstration. It is not a production system, and it has no live authentication, payment, or external integration.

## What changed

The prototype now opens as an enterprise application shell: grouped sidebar, workspace switcher, simulated role control, search, notifications, record drawers, and evidence drawers.

Ready scenarios:

- Northline Holdings, with Northline Hotel, Northline Kitchen, and Northline Software
- Standalone attendance desk
- Hotel, restaurant, and software workspaces
- Two attendance businesses of the same type

Guided demonstration still walks SaaS configuration, company setup, user activation, template setup, workspace activation, attendance operations, and reporting on the same screens.

## Dataset checks

| Area | Expected | Result |
| --- | --- | --- |
| Hotel rooms | 80 | Pass |
| Hotel reservations | 30, including 12 arriving and 8 departing | Pass |
| Housekeeping tasks | 15, plus the live stay task after checkout | Pass |
| Maintenance requests | 5 | Pass |
| Restaurant tables, menu, orders, inventory, purchases | 24, 40, 20, 15, 5 | Pass |
| Software employees, projects, tasks | 32, 8, 30 | Pass |
| Holdings businesses | Hotel, Kitchen, Software | Pass |

All names and records are labeled fictional. Record IDs include the business ID.

## Connected operations checked in Chrome

| Journey | Result |
| --- | --- |
| Guided demonstration through timesheet approval and reporting | Pass |
| Hotel reservation, room 204 assignment, check-in, checkout | Pass. Reservation becomes in-house, room 204 becomes occupied |
| Checkout to housekeeping | Pass. Room 204 becomes dirty and a queued housekeeping task appears |
| Cleaning, failed inspection, reclean, pass, release | Pass. Failed inspection returns the room to dirty. Release returns room 204 to ready |
| Restaurant open, send, prepare, pay | Pass. Payment is offered after kitchen preparation |
| Software create and assign task | Pass |
| Attendance clock-in | Pass. Live record shows 09:02 |
| Software attendance without MOD-031 | Pass. Screen states the module is not activated and offers no clock action |
| Role-specific controls | Pass. Front desk, housekeeper, inspector, server, kitchen, employee, and approver see the actions for that role |
| Business navigation | Pass. Hotel, restaurant, software, and attendance workspaces show their own operational menus |

## Regression

`npm test` in `prototype`: 33 passed, including the previous 31 engine checks and two new dataset and connected-stay checks.

Previously corrected rules rechecked by those engine tests: re-invite does not reset an active administrator, clock-in and leave refusals, invitation acceptance authority, restore only for suspended accounts, suspended accounts are not reactivated by accept, Platform Superadmin cannot be suspended, payment waits for kitchen preparation, a received purchase cannot be confirmed again, a running workflow cannot be restarted, hotel inspection is required in the hotel scenario, and failed verification remains available.

## Browser and layout

Chrome headless was used for the redesign pass. Desktop width 1440 and mobile width 390 were reviewed. Other browsers were not retested in this pass.

Screenshots are in `11_TEST_EVIDENCE/redesign/`.

## Remaining limits

- Deferred operations stay unavailable: folio billing, night audit, payroll, channel operations, project delivery, and restaurant close of day.
- Open stakeholder decisions remain open, including HRS-DEC-001, HRS-DEC-003, HRS-DEC-005, WFM-DEC-004, and MBD-003.
- Role switching is a simulation control, not sign-in.
- Contextual list records are fictional. Only the live simulation record accepts operational actions.
- The static export must be served over HTTP. Opening `index.html` from the file system does not load `/_next/` assets.

## Review package

`workzenX_High_Fidelity_Prototype_Review.zip` contains the prototype source, the static export, this QA note, and the redesign screenshots.
