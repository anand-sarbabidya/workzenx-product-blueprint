# Proposed interactive demonstration catalog

Date: 2026-12-23
Status: Proposal only. The interactive prototype is not built in this tranche.
The stakeholder reference HTML remains a reference for explanatory clarity. Its interface is not copied.
Each demonstration should later show a starting point, a successful outcome, the blocking condition, and the recovery.

## Priority demonstrations

| ID | Scenario | Why demonstrate it | Roles to switch | What must be visible |
| --- | --- | --- | --- | --- |
| HM-DEM-001 | HM-JRN-001 | Arrival is the main hotel start-to-outcome path | Front desk, housekeeping | Assigned room, readiness, queue or continuation, in-house result |
| HM-DEM-002 | HM-JRN-003 and HM-JRN-004 | Checkout must not look like room release | Front desk, housekeeper, inspector | Dirty room, cleaning, inspection, ready state |
| HM-DEM-003 | HM-JRN-005 | Failed inspection is a clear recovery path | Inspector, housekeeper | Failed state, reclean, blocked release |
| HM-DEM-004 | HM-JRN-006 | Restriction and restoration show inventory ownership | Maintenance, front desk | Restriction reason, remaining commitment, restored availability |
| HM-DEM-005 | HM-JRN-007 | Business-date close shows unresolved stays | Cashier, night auditor | Open folio or due-out, blocked close, closed date |
| RM-DEM-001 | RM-JRN-002 and RM-JRN-003 | Order to kitchen to payment is the main restaurant path | Server, kitchen, cashier | Held versus sent items, ticket completion, paid check |
| RM-DEM-002 | RM-JRN-004 | Void and refund are easy to confuse | Server, manager | Unsent remove, sent void, later refund, kitchen effect |
| RM-DEM-003 | RM-JRN-007 | Close of day shows excluded checks and override | Manager | Open checks, override actor, close report |
| RM-DEM-004 | RM-JRN-005 | Waste and count show stock ownership | Kitchen, manager | Single waste record, count variance, purchase order |
| HM-DEM-006 | HM-JRN-008 | Room charge is the hotel-restaurant handoff | Server, front desk | Guest lookup, No Post block, folio post, unsettled check if posting fails |
| X-DEM-001 | HM-JRN-013 | Workspace switching shows separate businesses | Hotel manager, restaurant manager | Different modules, records, and permissions after the switch |
| X-DEM-002 | Configuration 6 and configuration 10 | Module activation changes available work | Attendance-only user, hotel user | Attendance cycle without hotel modules; a newly activated handoff |

## Secondary demonstrations

| ID | Scenario | Use later if the first set is accepted |
| --- | --- | --- |
| HM-DEM-007 | HM-JRN-002 | Guest request completion |
| RM-DEM-005 | RM-JRN-001 | Seating, only after seating evidence is strengthened |
| RM-DEM-006 | RM-JRN-006 and HM-JRN-011 | Workforce handoff reused from Stage 4, not a new workforce study |
| X-DEM-003 | HM-JRN-010 | Sale or hold to stock, if inventory activation is accepted |

## Demonstration rules for the later prototype

- Start from a realistic simulated record, such as an arriving reservation, a dirty room, an open check, or a waste event.
- Show the inactive-module case as well as the integrated case.
- Show the audit trail for continuation, release, void, refund, waste, override, and room charge.
- Offer the research reference on demand. Do not turn the demonstration into a documentation page.
- Do not use the stakeholder reference layout, labels, or navigation as the workzenX interface.

## Not proposed for the first prototype set

- Channel manager configuration.
- Revenue management.
- Recipe costing, until the depletion procedure is verified.
- A full multi-property network.
- Any workforce demonstration that reopens Stage 4 findings.
