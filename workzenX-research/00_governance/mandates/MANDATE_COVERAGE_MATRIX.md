# Mandate coverage matrix

Status: Created under DEC-025
Date: 2026-12-21
Canonical dataset: [../../data/mandate_coverage.csv](../../data/mandate_coverage.csv)
Deliverables dataset: [../../data/deliverables.csv](../../data/deliverables.csv)

## Purpose

Map original mandatory requirements and all 33 final deliverables to phase, batch, output location, completion criteria, status, and approved changes.

No original requirement is silently removed. Sequencing and classification refinements are recorded as approved changes.

## Current Phase 0 status

| Area | Status |
| --- | --- |
| Original mandate preserved | Complete |
| Approved mandate recorded | Complete |
| Structured workspace and schemas | Complete with sponsor-accepted limitations noted where later-phase data is empty |
| Phase 1 authorization | B-1.1 through B-1.4 executed; later batches unauthorized |
| Deliverables DEL-01 to DEL-33 | Incomplete. B-1.4 added representative regional findings; this does not complete DEL-01 or establish regulatory coverage |

## How to read the CSV

- `item_type`: `final_deliverable` or `mandatory_requirement`
- `current_status`: uses the approved completion statuses
- `approved_changes_or_limitations`: records refinements without deleting the original obligation
