# Mandate coverage matrix

Status: Created under DEC-025
Date: 2026-12-21
Canonical dataset: [../../data/mandate_coverage.csv](../../data/mandate_coverage.csv)
Deliverables dataset: [../../data/deliverables.csv](../../data/deliverables.csv)

## Purpose

Map original mandatory requirements and all 33 final deliverables to phase, batch, output location, completion criteria, status, and approved changes.

No original requirement is silently removed. Sequencing and classification refinements are recorded as approved changes.

## Current status

| Area | Status |
| --- | --- |
| Original mandate preserved | Complete. The immutable original mandate was not modified. |
| Approved mandate recorded | Complete |
| Structured workspace and schemas | Complete with sponsor-accepted limitations noted where later-phase data is empty |
| Mandate coverage rows | 59. MITEM-0001 through MITEM-0033 and MITEM-0101 through MITEM-0126 are present. |
| Phase 1 authorization | B-1.1 through B-1.7 executed. Phase 1 discovery closure is recorded only after the authorized preflight corrections pass. |
| Phase 2 authorization | Only Batch B-2.P1 is conditionally authorized after preflight. Large-scale Phase 2 is not authorized. |
| Deliverables DEL-01 to DEL-33 | Remain in scope. Phase 1 discovery does not complete later-phase deliverables or establish regulatory coverage. |

## How to read the CSV

- `item_type`: `final_deliverable` or `mandatory_requirement`
- `current_status`: uses the approved completion statuses
- `approved_changes_or_limitations`: records refinements without deleting the original obligation
