# Housekeeping contracts

## Assign rooms

Actor: Housekeeping Supervisor. Permission `housekeeping.assignment.assign`.
Required: `service_date`, `room_ids`, `service_type`, `priority`. Employee or team is required.
Validation: rooms are eligible and in the supervisor's site; employee is active, available, and in scope.
Audit: rooms, assignee, service type, and priority.

## Execute cleaning

Actor: Housekeeping Staff. Permission `housekeeping.cleaning.execute`.
Required: `assignment_id`, `action`, `checklist_responses`.
Actions: ACCEPT, START, SUBMIT_INSPECTION.
Optional: `linen_usage`, `amenity_usage`, `minibar_notes`, `notes`.
Conditional: issue category and description when `issue_found` is true; evidence when policy requires it.
Validation: assignment belongs to the user or team; quantities are zero or greater; required checklist items are present.
Idempotency: each mobile action carries a key.
Audit: action, checklist, usage quantities, issue handoff, and evidence.

## Inspect

Actor: Housekeeping Supervisor. Permission `housekeeping.inspection.verify`.
Required: `assignment_id`, `result` PASS, FAIL, or REWORK.
Conditional: notes required for fail or rework. Score optional, 0 to 100.
Conflict preserved: the PDF says PASS sets Ready. Later research separates inspection from room release. The contract records the inspection result and does not silently choose the release rule. HRS-DEC-003 remains open.
Audit: result, score, notes, and evidence.

## Lost and found

Actor: Housekeeping Staff creates. Supervisor takes custody.
Permission to create: `housekeeping.lost_found.create`.
Required: `room_id`, `found_at`, `item_category`, `description`, `found_by`, `storage_location`.
Status changes only by action: FOUND, STORED, CLAIMED, RETURNED, DISPOSED.
Validation: room is site scoped; description avoids unnecessary sensitive detail; `found_by` is derived by the server when possible.
Audit: custody changes, claimant reference where recorded, and disposal reason.
