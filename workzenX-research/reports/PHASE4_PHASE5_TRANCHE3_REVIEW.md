# Phase 4 and Phase 5 Tranche 3 sponsor review report

Date: 2026-12-22
Status: Draft specifications and draft workflows. Not stakeholder approval. Not implementation-ready.

## Authorization

The sponsor accepted Tranche 1 corrections and Tranche 2 drafts with documented limitations and authorized Tranche 3 for the core lodging modules. Earlier research and taxonomy phases were not reopened.

## Modules drafted

- MOD-001 Hotel Property Management, specified as an industry solution bundle that coordinates other lodging modules without taking their ownership.
- MOD-002 Room Management. Physical inventory, sellable availability, assignment, housekeeping status, and maintenance restriction are distinguished. Standalone assessment remains a candidate requiring additional evidence.
- MOD-003 Reservation Management. Verified competitor behavior remains distinct from proposed functions and configurable policies.
- MOD-004 Front Desk and Night Audit. Check-in, check-out, cashier operations, and business-date closing have separate workflows. Night audit is not treated as a standalone product.
- MOD-005 Guest Folio and Billing. Accounting, payment management, and payment integration are dependency contracts only. Jurisdiction tax rules are not invented.
- MOD-006 Housekeeping Management. Standalone operation uses minimum room, person, and task data. Linen and laundry remain unresolved under FSEED-020.
- MOD-026 Hotel Service Requests. Hotel requests remain distinct from generic tasks.

## Controlled extensions

FEAT-00252 through FEAT-00331 were added because the sponsor requested lodging behavior that the approved baseline did not separately name. Missing competitor evidence was not treated as exclusion.

## Coverage after this draft

| Status | Count |
| --- | --- |
| Fully specified | 0 |
| Partially specified drafts | 26 |
| Dependency-only services | 0 |
| Unstarted | 33 |
| Total modules | 59 |

26 = 19 earlier drafts + 7 Tranche 3 modules. 33 unstarted modules remain. No module is implementation-ready.

## Scenarios

The draft use cases include multiple hotel properties, a hotel with a non-hospitality business, independent room inventories, hotel and consolidated reporting, standalone Room Management, standalone Housekeeping, and the integrated PMS bundle. MBD-001 through MBD-010 remain unresolved.

## Open decisions and gaps

All 26 research gaps remain open. Unresolved mandate seed items remain, including FSEED-020. Privacy, retention, identity documents, tax, and fiscal compliance are not approved rules.

## Stopping point

Tranche 4, software implementation, database design, technical-stack selection, and commercial pricing were not started.
