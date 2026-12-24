# Facility and asset actors

## Facility Technician.1 Execute work order

Scenario: a technician accepts a work order for a failed air handler, arrives, starts work, records time and a filter part, reads the asset meter, and submits completion for verification. If the part is missing, the technician holds the work with a reason.

1. Actor: Facility Technician.
2. Workspace: facility, mobile primary.
3. Objective: complete assigned maintenance with evidence and a verifiable outcome.
4. Trigger: work order assigned.
5. Preconditions: work order assigned to the technician or team; `facility.work_order.execute`.
6. Module: MOD-027, SUB-0040. Asset register optional.
7. Permission: `facility.work_order.execute`. Scope OWN/ASSIGNED.
8. Screen: dedicated work-order workflow.
9. Fields: work order, action, checklist, time log, parts, resolution, hold reason, photos, meter reading.
10. Types: reference, action, checklist, timer, repeatable rows, textarea, camera, number.
11. Required: work order and action. Resolution required on completion. Hold reason required on hold.
12. Defaults: meter reading optional.
13. Validation: state allows the action; part quantity greater than zero; time logs valid; meter monotonic when the asset requires it.
14. Actions: ACCEPT, ARRIVE, START, HOLD, RESUME, SUBMIT_COMPLETE.
15. Transitions: follow that action set. Completion submission waits for verification.
16. Rules: completion does not by itself restore hotel room sellability.
17. Approval: supervisor verification is separate.
18. Exceptions: pending parts, SLA risk, conflict if another technician changed the order.
19. Recovery: resume after hold; refresh on conflict.
20. Handoffs: supervisor verification. Asset history if the asset register is active.
21. Success: work order is pending verification, with resolution recorded.
22. Audit: each action, parts, time, meter, and photos.
23. Reporting: current work, pending parts, completed today.
24. API: facility contract.
25. Acceptance: hold without reason refused; complete without resolution refused.
26. Traceability: PDF pages 27–28; FEAT-00120.
27. Research: work-order ownership retained. PDF execution states restored. MaintainX completion was not used as evidence.

## Facility Technician.2 Scan asset

Scenario: the technician scans the air handler QR code. The server resolves the code in the current site and opens asset detail, history, and related work orders. If the camera fails, the technician enters the manual code.

1. Actor: Facility Technician.
2. Workspace: asset scan, mobile.
3. Objective: open the correct asset without typing an internal identifier.
4. Trigger: technician is at the asset or needs its history.
5. Preconditions: `assets.asset.view`; site context known.
6. Module: MOD-028, SUB-0042. Deferred in research. Requirement preserved.
7. Permission: `assets.asset.view`.
8. Screen: dedicated scanner.
9. Fields: scan value, site context, manual code.
10. Types: scanner, hidden, text.
11. Required: scan value and site context. Manual code optional fallback.
12. Defaults: site context from the current site.
13. Validation: server resolves the public code inside the site. Out-of-site codes do not reveal another site's asset.
14. Actions: scan, enter manual code, open history, create issue.
15. Transitions: none on the asset from a scan alone.
16. Rules: scan is identification, not a work-order completion.
17. Approval: none.
18. Exceptions: unreadable code, unknown code, wrong site.
19. Recovery: manual code, or search if later authorized.
20. Handoffs: asset detail, related work orders, or a new issue.
21. Success: asset detail opens.
22. Audit: scan attempt and result where security policy requires it.
23. Reporting: none required by the PDF for the scan itself.
24. API: scan contract.
25. Acceptance: a code from another site does not open that asset.
26. Traceability: PDF pages 28–29; FEAT-00052.
27. Research: asset lifecycle was deferred. Original scan restored.

## Facility Supervisor.1 Triage service request

Scenario: the supervisor opens a new leak request, confirms plumbing, sets priority, applies the site SLA policy if one is configured, assigns the facility team, and converts the request to a work order. A rejected request requires a reason.

1. Actor: Facility Supervisor.
2. Workspace: triage queue.
3. Objective: accept, reject, or convert the request.
4. Trigger: new service request.
5. Preconditions: `facility.request.manage`; request in site scope.
6. Module: MOD-027, SUB-0040.
7. Permission: `facility.request.manage`.
8. Screen: drawer action form.
9. Fields: request, confirmed category, priority, SLA policy, team, decision, reason.
10. Types: reference, select, action, textarea.
11. Required: request, category, priority, decision. Reason required for rejection. SLA conditional.
12. Defaults: SLA derived if configured.
13. Validation: request still open; rejection has a reason.
14. Actions: APPROVE, REJECT, CONVERT.
15. Transitions: new to approved, rejected, or converted to a work order.
16. Rules: no unverified SLA formula is adopted. PX-LIM-006.
17. Approval: triage is the decision.
18. Exceptions: duplicate request, missing reason.
19. Recovery: reopen only by an authorized later action. The rejected request stays in history.
20. Handoffs: work order dispatch and requester notification.
21. Success: decision recorded. CONVERT links a work order.
22. Audit: decision, priority, SLA policy, reason.
23. Reporting: new requests and SLA risk.
24. API: triage contract.
25. Acceptance: rejection without reason refused.
26. Traceability: PDF pages 30–31.
27. Research: hotel request features are related and do not replace facility triage.

## Facility Supervisor.2 Assign and verify work order

Scenario: the supervisor assigns the technician, watches SLA risk, and after completion submission records PASS or returns the order for rework with notes.

1. Actor: Facility Supervisor.
2. Workspace: dispatch board and pending verification.
3. Objective: assign the work and close or return it after review.
4. Trigger: approved work order, or technician submission.
5. Preconditions: `facility.work_order.assign` or `facility.work_order.verify`.
6. Module: MOD-027, SUB-0040.
7. Permission: `facility.work_order.assign` / `verify`.
8. Screen: drawer and verification.
9. Fields: technician, team, planned start, planned end, verification result, verification notes.
10. Types: select, datetime, segmented, textarea.
11. Required: employee or team for assignment. Verification only after submission. Notes required for rework.
12. Defaults: none specified.
13. Validation: technician active and available; planned end not before start.
14. Actions: assign, pass, rework.
15. Transitions: open to assigned to pending verification to closed or rework.
16. Rules: completion does not restore hotel room sellability.
17. Approval: verification is separate from technician completion.
18. Exceptions: technician unavailable, submission missing.
19. Recovery: reassign, or return for rework.
20. Handoffs: technician queue, SLA monitor, requester notice.
21. Success: work order closed or returned with notes.
22. Audit: assignment and verification.
23. Reporting: pending verification, SLA risk, technician workload.
24. API: assign and verify contract.
25. Acceptance: verification before submission refused; rework without notes refused.
26. Traceability: PDF pages 31–32; FEAT-00120.
27. Research: work-order ownership retained. Verification fields restored.

## Supervisor oversight

Sidebar preserved: triage, dispatch, assignment, SLA monitor, verification, assets, preventive maintenance, technician workload, reports. Dashboard preserved: new requests, open work orders, critical, SLA risk, pending verification, technician workload, PM due, assets out of service.
