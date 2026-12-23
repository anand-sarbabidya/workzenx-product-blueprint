# Scenario coverage matrix after correction

Date: 2026-12-23
Basis: engine regression and static-export browser results in `01_TEST_REPORT.md`.
Historical Stage 7 coverage records are unchanged. This matrix records the corrected prototype only.

| Scenario | Coverage | Evidence from this pass |
| --- | --- | --- |
| RX-SCN-001 catalog and template publication | Interactive | Guided publication and draft refusal |
| RX-SCN-002 customer, company, business | Interactive | Guided setup and unique business IDs |
| RX-SCN-003 invitation, activation, membership | Interactive | Role assignment refused without membership |
| RX-SCN-004 template preview | Interactive | Preview does not activate |
| RX-SCN-005 readiness and activation | Interactive | Activation refused before Ready |
| RX-SCN-006 standalone attendance | Interactive | Clock, exception, approval on one business |
| Access refusals | Interactive | Employee disable refused; outsider read refused |
| RX-SCN-007 leave | Interactive | Approval requires pending; scheduling optional |
| RX-SCN-008 tasks | Interactive | Assignment requires created task and eligible member |
| RX-SCN-009 hotel arrival | Interactive | Reservation, room, check-in |
| RX-SCN-010 checkout and release | Interactive | Dirty, clean, inspection, maintenance restriction |
| RX-SCN-011 restaurant settlement | Interactive | Failed payment keeps check open; close requires payment |
| RX-SCN-012 stock receipt | Interactive | Count recorded, confirmation left on-hand unchanged, receipt increased on-hand to 18 |
| RX-SCN-013 maintenance | Interactive | Completion does not release; unverified restriction blocks release |
| RX-SCN-014 workflow version | Engine retained | Instance keeps started version. Not the guided first path |
| RX-SCN-015 business isolation | Interactive | biz-0001 and biz-0002 keep separate attendance |
| Add Leave to active attendance | Provisional interactive | Records kept. MBD-009 remains open |
| Canonical catalog | On demand | 59 / 86 / 443, classified |
| Night audit, folio close, restaurant close of day | Not simulated | Open decisions |
| Research backlog and documentation-only catalog items | Catalog only | No operating cycle |

## Canonical classification used by the catalog

The catalog is generated from the existing research CSVs. No canonical ID was added.

- Modules: 59
- Submodules: 86
- Features: 443

A feature is marked interactive only when this prototype operates that feature. Other features of an interactive module stay documentation-only unless their module is future, research backlog, or decision-blocked.
