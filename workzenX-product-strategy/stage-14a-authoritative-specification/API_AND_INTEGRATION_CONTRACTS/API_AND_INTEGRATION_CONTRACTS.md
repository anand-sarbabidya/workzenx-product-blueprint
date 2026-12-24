# API and integration functional contracts

Date: 2026-12-24
Status: Functional contracts for architecture evaluation. No database, broker, cloud service, or deployment design is selected.

Shared conventions for every proposed operation:

- The server derives tenant and business context. A client-submitted identifier is not authorization.
- Missing or invalid input returns 422. Permission or scope failure returns 403. State, duplicate, or concurrency conflict returns 409.
- A retryable command carries an idempotency key. The same key returns the original result and does not create a second record.
- A state-changing command and its audit event commit together. If the audit event cannot be stored, the command fails and business state stays unchanged.
- A domain event is published after commit. Notification or webhook failure does not reverse the business transaction.
- Secrets are stored on the server and are never returned in plaintext.

## Identity and access

Operation: create or invite a user. Proposed `POST /users`. Actor: company administrator. Permission `core.user.create`. Scope COMPANY, subject to AR-DEC-003.
Inputs: email, display name, optional employee, roles the administrator can grant, scope type, scope identifiers, invitation flag.
Success: user stored as invited or active according to the invitation rule. Duplicate email does not create a second user.
Failure: invalid email 422. Role the administrator cannot grant 403.

## Attendance clock

Operation: record a clock or break event. Proposed `POST /attendance/events`. Permission `attendance.clock.execute`. Scope OWN.
Inputs: event type, site, source set by the trusted client, optional location when policy requires it, device reference, idempotency key.
Success: one accepted event. A repeated key returns the original event.
Offline: the device may queue the event with device time and sync metadata. The server validates the event on sync. A rejected event stays visible as an exception and does not become a clock-in.
Concurrency: two events with different keys are both evaluated against sequence policy. An invalid sequence is refused.

## Task execution

Create uses `tasks.task.create`. Execute, start, and complete use `tasks.task.execute`. Scope TEAM or OWN/ASSIGNED.
A required checklist item blocks completion. Completion does not require the configurable workflow module.

## Facility request, triage, and work order

Create request: `facility.request.create`, OWN. Title maximum 220.
Triage: `facility.request.manage`. Rejection requires a reason. Conversion creates one work order.
Assign: `facility.work_order.assign`. Execute: `facility.work_order.execute`. Verify: `facility.work_order.verify`. View: `facility.work_order.view`.
These permissions are not interchangeable. SLA recalculation remains undefined under PX-LIM-006.

## Housekeeping

Assign: `housekeeping.assignment.assign`. Clean: `housekeeping.cleaning.execute`. Inspect: `housekeeping.inspection.verify`. Lost and found: `housekeeping.lost_found.create`.
Inspection PASS does not set the room Ready while HRS-DEC-003 is open. FAIL or REWORK requires notes and returns the assignment.

## Audit reliability

Operation: review audit events. Proposed `GET /audit/events`. Permission `audit.view`. Read-only. Scope COMPANY/SITE.
Audit events are append-only. A reviewer cannot edit or delete an event.
A state-changing business command writes its audit event in the same transaction. Audit failure fails the command.
Denied actions are audited.
Export remains required by the original obligation and has no approved export permission. AR-DEC-006.
Retention period is not decided. GAP-0020.
Search filters: date range, actor, action, module, target, site, request identifier.

## Webhook subscription and delivery

Subscribe: proposed `POST /webhooks`. Permission `connect.webhook.manage`.
Inputs: HTTPS URL, allowed event names, retry policy, active flag.
Validation: non-HTTPS URLs and destinations that resolve to disallowed addresses are refused.
Signing: the server generates a signing secret, shows it once, and stores it protected. Deliveries are signed over the raw body.
Event mapping: a subscription names allowed event names. An unsubscribed event is not delivered.
Delivery payload: event name, delivery identifier, timestamp, tenant-safe business reference, signature.
Verification: the subscriber can verify the signature. workzenX records the delivery result.
Duplicate handling: retries reuse the delivery identifier.
Retry and dead letter: configured retry policy. Exhausted retries move to dead letter. The original business transaction stays committed.
Recovery: an authorized administrator can replay a dead-letter delivery after the endpoint is healthy. Replay is explicit and audited.
Integration configuration uses `connect.integration.configure`. A connector is enabled only after a successful test. Credentials are never returned.

## Import and export

Proposed import job and export job under MOD-055.
Invalid rows are reported individually. A repeated import job identifier does not create duplicate employees or clock events.
Whether a job is all-or-nothing is an architecture decision and is not selected here.
Attendance and task export remain available when payroll or other modules are inactive.

## Mobile synchronization

Mobile clients send the same command fields as web. The server revalidates permission, scope, and state.
A stale record version returns 409. The client reloads the server record.
Sync status shows pending, accepted, rejected, or conflict. A conflict is not silently overwritten.

## Offline operations

Offline clock and assigned-task updates may be queued. Each queued action has an idempotency key.
On reconnect, the server applies accepted actions once and returns rejected actions with the reason.
An offline action that the user was not permitted to perform is rejected. Offline mode does not widen scope.

## Duplicate operational actions

A second submit with the same idempotency key returns the first result.
A second submit with a new key is a new command and is accepted only if the current state allows it.
Concurrent updates use the record version. The later stale update is refused.

## Notification delivery

Notifications are created after the business commit.
Delivery failure is recorded and retried. The business record stays committed.
Notification content does not include secrets.

## Payment

Business payment and provider integration stay separate. MOD-039 owns the business payment. MOD-058 owns the provider connection.
A failed provider result leaves the payment pending or failed. The operational record is not marked paid.
Card-data handling is not specified. GAP-0003.
