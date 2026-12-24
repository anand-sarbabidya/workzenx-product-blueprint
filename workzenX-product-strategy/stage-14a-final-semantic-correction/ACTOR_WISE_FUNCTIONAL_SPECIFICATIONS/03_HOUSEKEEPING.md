# Housekeeping actors

## Housekeeping Staff.1 Execute room cleaning

Scenario: Mina accepts room 412 for checkout cleaning, starts the job, completes the room checklist, records two bath towels and one amenity kit, reports a broken lamp, photographs the room, and submits for inspection.

1. Actor: Housekeeping Staff.
2. Workspace: housekeeping, mobile primary.
3. Objective: complete the assigned clean and hand the room to inspection.
4. Trigger: assignment appears in Today's rooms.
5. Preconditions: assignment belongs to the user or team; `housekeeping.cleaning.execute`.
6. Module: MOD-006, SUB-0012 and SUB-0013.
7. Permission: `housekeeping.cleaning.execute`. Scope OWN/ASSIGNED.
8. Screen: dedicated cleaning workflow.
9. Fields: assignment, action, checklist, linen usage, amenity usage, minibar notes, issue flag, issue category, issue description, evidence, notes.
10. Types: reference, action, dynamic checklist, repeatable rows, switch, select, textarea, camera.
11. Required: assignment, action, checklist. Issue details required when an issue is found. Evidence conditional.
12. Defaults: issue found off.
13. Validation: quantities zero or greater; required checklist items mandatory; assignment ownership.
14. Actions: ACCEPT, START, SUBMIT_INSPECTION.
15. Transitions: assigned to accepted to cleaning to pending inspection. Invalid action returns conflict.
16. Rules: linen and amenity rows are preserved. FEAT-00321 deferral does not remove the PDF requirement.
17. Approval: inspection is a separate supervisor activity.
18. Exceptions: room reassigned, offline queue, missing evidence.
19. Recovery: retry with the same idempotency key, or return to the assignment list after refresh.
20. Handoffs: issue creates a facility request. Submission opens inspection.
21. Success: assignment is pending inspection and usage is recorded.
22. Audit: actions, checklist, quantities, issue, evidence.
23. Reporting: cleaning state counts and consumption.
24. API: housekeeping contract.
25. Acceptance: another attendant's room is refused; submit without required checklist items is refused.
26. Traceability: PDF pages 20–21; FEAT-00018; FEAT-00321; FEAT-00320.
27. Research: cleaning and inspection retained. PDF usage and action fields restored.

## Housekeeping Staff.2 Lost and found

Scenario: during cleaning, Mina finds a wallet in room 412, records a non-sensitive description, places it in the floor safe, and the supervisor later records claim and return.

1. Actor: Housekeeping Staff creates. Supervisor takes custody.
2. Workspace: Lost and Found.
3. Objective: record the item and keep custody traceable.
4. Trigger: an item is found.
5. Preconditions: `housekeeping.lost_found.create`; room in the site.
6. Module: MOD-006, SUB-0013. FEAT-00072 is related and does not replace this lifecycle.
7. Permission: `housekeeping.lost_found.create`.
8. Screen: JSON form, mobile and web.
9. Fields: room, found at, category, description, found by, storage location, photo, status.
10. Types: select, datetime, textarea, read only, camera, workflow.
11. Required: room, found at, category, description, found by, storage location.
12. Defaults: found by is the current employee when the server can derive it. Status starts at FOUND.
13. Validation: room site scoped; description avoids unnecessary sensitive detail.
14. Actions: record, store, claim, return, dispose.
15. Transitions: FOUND, STORED, CLAIMED, RETURNED, DISPOSED. Status changes only by action.
16. Rules: custody stays with housekeeping unless stakeholders later assign a handoff.
17. Approval: disposal may later need a policy. None is invented here.
18. Exceptions: room outside site, missing storage location.
19. Recovery: correct the record before custody changes. Do not edit status directly.
20. Handoffs: supervisor custody, then claim or return.
21. Success: item is stored with a custody history.
22. Audit: each custody change.
23. Reporting: open items and returned items.
24. API: housekeeping lost-and-found contract.
25. Acceptance: direct status edit is refused; missing storage location is refused.
26. Traceability: PDF page 22; FEAT-00322.
27. Research: recording retained. Custody states restored.

## Housekeeping Supervisor.1 Assign rooms

Scenario: the supervisor selects checkout rooms for the service date, assigns Mina or the housekeeping team, sets priority, and notifies staff.

1. Actor: Housekeeping Supervisor.
2. Workspace: housekeeping board.
3. Objective: give eligible rooms to an available housekeeper or team.
4. Trigger: rooms enter the queue for the service date.
5. Preconditions: `housekeeping.assignment.assign`; rooms eligible and in site.
6. Module: MOD-006, SUB-0012. HRS-DEC-010 remains open.
7. Permission: `housekeeping.assignment.assign`.
8. Screen: board and drawer, web and tablet.
9. Fields: service date, rooms, service type, employee, team, priority, expected start, notes.
10. Types: date, multi-select, select, remote select, datetime, textarea.
11. Required: service date, rooms, service type, priority. Employee or team required.
12. Defaults: none specified.
13. Validation: only eligible rooms; employee active, available, and in scope.
14. Actions: assign, reassign.
15. Transitions: unassigned to assigned.
16. Rules: housekeeping assignment remains the owning record in the provisional model.
17. Approval: none specified.
18. Exceptions: room no longer eligible, employee unavailable.
19. Recovery: refresh the queue and assign again.
20. Handoffs: notify staff. Staff acceptance starts cleaning.
21. Success: rooms show the assignee and service type.
22. Audit: rooms, assignee, service type, priority.
23. Reporting: assigned count and staff workload.
24. API: assignment contract.
25. Acceptance: assignment without employee or team is refused.
26. Traceability: PDF pages 24–25; FEAT-00017.
27. Research: assignment retained. PDF fields restored.

## Housekeeping Supervisor.2 Inspect room

Scenario: the supervisor inspects room 412, scores the checklist, and either passes the room or returns it for rework with notes.

1. Actor: Housekeeping Supervisor.
2. Workspace: inspection queue.
3. Objective: accept or return the submitted clean.
4. Trigger: staff submits for inspection.
5. Preconditions: assignment pending inspection; `housekeeping.inspection.verify`.
6. Module: MOD-006, SUB-0013.
7. Permission: `housekeeping.inspection.verify`.
8. Screen: dedicated inspection, mobile and web.
9. Fields: assignment, result, score, checklist results, notes, evidence.
10. Types: reference, segmented, number, dynamic checklist, textarea, camera.
11. Required: assignment and result. Notes required for fail or rework.
12. Defaults: score optional.
13. Validation: score 0 to 100; assignment pending inspection.
14. Actions: PASS, FAIL, REWORK.
15. Transitions: FAIL or REWORK returns the room to staff. PASS records the inspection result.
16. Rules: the PDF says PASS sets Ready. Later research separates room release. HRS-DEC-003 stays open. Neither text is deleted.
17. Approval: inspection is the verification.
18. Exceptions: assignment not submitted, missing rework notes.
19. Recovery: staff completes rework and resubmits.
20. Handoffs: notify staff. Room release follows the later property rule once decided.
21. Success: inspection result is recorded and the queue updates.
22. Audit: result, score, notes, evidence.
23. Reporting: pending inspection, rework, and ready counts, subject to the open release rule.
24. API: inspection contract.
25. Acceptance: rework without notes is refused.
26. Traceability: PDF pages 25–26; FEAT-00018; FEAT-00319.
27. Research: rework retained. Conflict with Ready preserved.

## Supervisor oversight

Dashboard states preserved: Dirty, Assigned, Cleaning, Pending Inspection, Rework, Ready, DND/OOO, staff workload, average turnaround. Sidebar also preserves consumables and linen, lost and found, handover, and reports.
