# Meetings, approvals, integration, and security

## Meeting Organizer.1 Create meeting

Scenario: a department manager books a Tuesday operations meeting, invites the site team, reserves the Gulshan meeting room, adds agenda items, and after the meeting records minutes and converts an action item into a task.

1. Actor: Meeting Organizer / Manager.
2. Workspace: meetings, scope OWN/TEAM.
3. Objective: schedule the meeting and carry decisions into action items.
4. Trigger: a coordination need.
5. Preconditions: `meetings.meeting.create`; participants allowed; room free if a room is chosen.
6. Module: no canonical module. FEAT-00140 is not this activity.
7. Permission: `meetings.meeting.create`.
8. Screen: JSON form and calendar.
9. Fields: title, description, start, end, timezone, participants, room, virtual URL, agenda items, attachments.
10. Types: text, textarea, datetime, select, multi-select, URL, repeatable, upload.
11. Required: title, start, end, timezone, participants.
12. Defaults: timezone from the organizer or site.
13. Validation: end after start; room conflict checked.
14. Actions: create, invite, record minutes, create action item, convert to task.
15. Transitions: scheduled, held, minutes recorded, actions open or converted.
16. Rules: conversion creates a task and leaves the meeting record intact.
17. Approval: none specified for ordinary meetings.
18. Exceptions: room conflict, participant outside scope.
19. Recovery: choose another time or room.
20. Handoffs: notifications, and MOD-023 if an action becomes a task.
21. Success: meeting exists on the calendar with participants and any reserved room.
22. Audit: create, room booking, participant change, conversion.
23. Reporting: the PDF gives the generic actor dashboard. Meeting counts are proposed additions.
24. API: meetings contract.
25. Acceptance: overlapping room booking refused; end before start refused.
26. Traceability: PDF pages 33–34.
27. Research: internal meetings were not specified. Original requirement restored. Minutes field table awaits clarification.

## Approver.1 Approval decision

Scenario: an approver opens a leave or correction request from My Approvals, reviews the source record, rejects it with a comment, and the downstream workflow stops.

1. Actor: Approver / Verifier.
2. Workspace: My Approvals.
3. Objective: decide a pending request.
4. Trigger: request enters the approval inbox.
5. Preconditions: configured approval scope; `*.approve`; request pending.
6. Module: MOD-051 and the owning module.
7. Permission: `*.approve`. Scope CONFIGURED.
8. Screen: dedicated decision, web and mobile.
9. Fields: request, decision, comment, attachments.
10. Types: reference, segmented, textarea, upload.
11. Required: request and decision. Comment required for rejection or configured approvals.
12. Defaults: none.
13. Validation: request pending and visible in scope.
14. Actions: approve, reject.
15. Transitions: pending to approved or rejected. Downstream workflow continues or stops.
16. Rules: execution permission does not grant approval permission.
17. Approval: this is the approval.
18. Exceptions: already decided, source record outside scope.
19. Recovery: conflict refresh. Do not submit a second decision.
20. Handoffs: owning module continues from the decision.
21. Success: decision history shows the actor, decision, and comment.
22. Audit: decision and comment.
23. Reporting: items requiring decision.
24. API: approval contract.
25. Acceptance: rejection without a required comment is refused.
26. Traceability: PDF pages 35–36; MOD-051.
27. Research: approval separated from execution. PDF fields restored.

## Integration Admin.1 Configure integration

Scenario: an integration administrator connects a biometric device service, enters the base URL, stores credentials, selects least-privilege scopes, tests the connection, maps employees, and enables the connector only after the test succeeds.

1. Actor: Integration Admin / Developer.
2. Workspace: WorkzenX Connect.
3. Objective: connect an external system without exposing secrets.
4. Trigger: a customer needs device, payroll, PMS, or custom exchange.
5. Preconditions: `connect.integration.configure`.
6. Module: MOD-054, SUB-0078.
7. Permission: `connect.integration.configure`.
8. Screen: structured wizard.
9. Fields: name, type, method, base URL, auth type, credentials, scopes, enabled.
10. Types: text, select, URL, sensitive fields, multi-select, switch.
11. Required: name, type, method, auth type, scopes, enabled. URL and credentials conditional.
12. Defaults: enabled only after test success.
13. Validation: allowlist and SSRF protection; plaintext credentials never returned.
14. Actions: configure, test, map, activate.
15. Transitions: draft, tested, active, error.
16. Rules: inactive integration does not stop standalone local operation.
17. Approval: none specified.
18. Exceptions: failed test, disallowed URL.
19. Recovery: correct configuration and test again.
20. Handoffs: mappings, sync rules, event logs.
21. Success: connector active and visible on integration health.
22. Audit: configuration and test result, without secret values.
23. Reporting: connected systems and health.
24. API: integration contract.
25. Acceptance: enable before successful test refused; credential readback refused.
26. Traceability: PDF pages 37–38; FEAT-00014.
27. Research: gateway retained. Field contract restored. AR-SRC-004.

## Integration Admin.2 Webhook endpoint

Scenario: the administrator creates an HTTPS endpoint, subscribes to attendance and work-order events, copies the signing secret once, and later replays a dead-letter delivery after the customer endpoint recovers.

1. Actor: Integration Admin / Developer.
2. Workspace: Webhooks, failed events, retry queue.
3. Objective: deliver signed events and recover failures.
4. Trigger: customer system needs outbound events.
5. Preconditions: `connect.webhook.manage`.
6. Module: MOD-054.
7. Permission: `connect.webhook.manage`.
8. Screen: JSON form and delivery log.
9. Fields: URL, events, signing secret, active, retry policy.
10. Types: URL, multi-select, secret, switch, select.
11. Required: URL, events, active. Secret generated by the system.
12. Defaults: retry policy optional until configured.
13. Validation: HTTPS, SSRF and domain checks, allowed event names.
14. Actions: create, rotate secret, activate, retry, replay dead-letter.
15. Transitions: configured, active, retrying, dead-letter.
16. Rules: sign deliveries; exhausted retries do not reverse the business transaction.
17. Approval: none specified.
18. Exceptions: endpoint failure, invalid signature on the customer side, disallowed URL.
19. Recovery: retry, then dead-letter, then explicit replay.
20. Handoffs: event log and integration dashboard.
21. Success: endpoint active and deliveries signed.
22. Audit: create, rotation, activation, replay.
23. Reporting: failures, retrying, last sync.
24. API: webhook contract.
25. Acceptance: HTTP URL refused; secret shown only once.
26. Traceability: PDF pages 38–39.
27. Research: previously deferred. Original workflow restored. AR-SRC-001, AR-SRC-002.

## Security / Audit Admin.1 Audit review

Scenario: a security reviewer filters yesterday's denied actions for one site, opens the immutable event, and exports the result only if export is permitted.

1. Actor: Security / Audit Admin.
2. Workspace: audit trail.
3. Objective: inspect immutable events in the configured audit scope.
4. Trigger: security review, denied action, or privileged change.
5. Preconditions: `audit.view`.
6. Module: MOD-053, SUB-0077.
7. Permission: `audit.view`. Scope COMPANY/SYSTEM as configured.
8. Screen: read-only search.
9. Fields: date range, actor, action, module, target, site, request identifier.
10. Types: date range, search, select, text.
11. Required: none of the filters is mandatory.
12. Defaults: newest first.
13. Validation: results stay inside the reviewer's tenant and scope.
14. Actions: filter, inspect, export if permitted.
15. Transitions: none. Events are immutable.
16. Rules: sessions, devices, denied actions, sync conflicts, and security events remain required sidebar areas even without a PDF field table.
17. Approval: export permission is required and its code is AR-DEC-006.
18. Exceptions: request outside scope.
19. Recovery: narrow the filter. Do not edit the event.
20. Handoffs: session revocation is a separate security action.
21. Success: reviewer sees the event and can export only when permitted.
22. Audit: export itself is audited.
23. Reporting: denied actions, privileged changes, security events.
24. API: audit search contract.
25. Acceptance: another tenant's event is not returned.
26. Traceability: PDF pages 41–42; MOD-053.
27. Research: audit retained. Search fields and security sidebar restored.
