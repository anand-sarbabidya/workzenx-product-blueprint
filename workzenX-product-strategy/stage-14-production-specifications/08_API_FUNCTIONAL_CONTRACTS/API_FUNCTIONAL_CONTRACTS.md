# API functional contracts

Date: 2026-12-24
Status: Proposed functional contracts for review. These endpoints are not implemented and are not approved production APIs.
Prior contracts, reused: `workzenX-product-strategy/advanced-research/08_API_FUNCTIONAL_CONTRACTS/` and `advanced-research/contracts/`.

## Common rules

- Tenant context comes from the authenticated session or API client. A client-submitted company identifier is not authorization.
- The server checks entitlement, account activation, workspace membership, module activation, permission code, and data scope.
- Reference identifiers must belong to the same tenant and the allowed site or scope.
- Field validation returns 422. Permission or scope failure returns 403. State, concurrency, or idempotency conflict returns 409.
- Retryable mobile and integration actions send an idempotency key. A repeated key returns the original result.
- Workflow changes use explicit action endpoints and validate the allowed current state.
- Audit is written after a successful transaction. The domain event publishes after commit.
- Transaction boundary: permission, validation, state change, and required audit succeed or fail together for approvals that require audit.

## Prioritized operations

| Operation | Purpose | Proposed method and endpoint | Permission | State rule | Idempotency |
| --- | --- | --- | --- | --- | --- |
| Publish catalog item | Make a catalog item eligible for entitlement | POST /platform/catalog/{id}/publish | Platform authority | draft to published. Submodule requires published module | Concurrent publish returns 409 |
| Provision tenant | Create the customer isolation record | POST /platform/tenants | SYSTEM | provisioned | Duplicate request with same key returns original tenant |
| Create site | Add a site | POST /sites | core.tenant.configure | active | Duplicate site code returns 409 |
| Invite user | Create invitation | POST /users/invitations | core.user.create | invited | Same key and email return original invitation |
| Replace grants | Set role and scope grants | PUT /users/{id}/grants | core.role.manage | grant active or revoked | Stale version returns 409 |
| Activate module | Activate an entitled module for a business | POST /businesses/{id}/module-activations | core.tenant.configure | inactive to active | Failed activation leaves previous set |
| Publish workflow | Publish an immutable version | POST /workflows/{id}/publish | workflow.design | draft to published | Repeat publish of same version returns original |
| Start workflow instance | Run a published version | POST /workflows/{id}/instances | workflow.execute | instance running | Same key returns original instance |
| Clock event | Record next attendance event | POST /attendance/clock-events | attendance.clock.execute | next sequence only | Repeated key creates one event |
| Decide correction | Approve or reject correction | POST /attendance/corrections/{id}/decision | attendance.correction.approve | pending to approved or rejected | Second decision returns 409 |
| Request leave | Create leave request | POST /leave/requests | leave.request | pending | Same key returns original request |
| Decide leave | Approve or decline | POST /leave/requests/{id}/decision | *.approve | pending to approved or declined | Second decision returns 409 |
| Publish shifts | Publish a draft schedule | POST /schedules/{id}/publish | schedule.publish | draft to published | Overlap returns 422 or 409 |
| Create task | Create a work item | POST /tasks | tasks.task.create | open | Same key returns original task |
| Complete task | Complete assigned work | POST /tasks/{id}/actions/complete | tasks.task.execute | assigned or in progress to complete | Required checklist failure returns 422 |
| Create reservation | Create a stay reservation | POST /reservations | reservations.manage | confirmed | Missing dates returns 422 |
| Check in | Start a stay | POST /stays/{id}/actions/check-in | frontdesk.checkin | expected to in-house | Missing room or reservation returns 422 |
| Check out | End a stay | POST /stays/{id}/actions/check-out | frontdesk.checkin | in-house to checked-out. Room becomes dirty | Already checked out returns 409 |
| Submit cleaning | Submit assignment for inspection | POST /housekeeping/assignments/{id}/actions/submit-inspection | housekeeping.cleaning.execute | in progress to pending inspection | Required checklist returns 422 |
| Record inspection | Record PASS, FAIL, or REWORK | POST /housekeeping/inspections/{id}/result | housekeeping.inspection.verify | pending inspection to passed or rework | PASS does not release the room while HRS-DEC-003 is open |
| Release room | Release a ready room | POST /rooms/{id}/actions/release | rooms.status.update | released only when configured ready condition holds | Restriction or open inspection decision blocks release |
| Triage request | Approve, reject, or convert | POST /facility/requests/{id}/triage | facility.request.manage | submitted to triaged, rejected, or converted | Rejection without reason returns 422 |
| Complete work order | Submit completion | POST /facility/work-orders/{id}/actions/complete | facility.work_order.execute | in progress to complete | Missing resolution returns 422 |
| Verify work order | PASS or REWORK | POST /facility/work-orders/{id}/verification | facility.work_order.verify | complete to verified or rework | Verification before completion returns 409. Room is not released |
| Open check | Open an outlet check | POST /pos/checks | pos.check.manage | open | Closed day returns 409 |
| Pay check | Record local payment | POST /pos/checks/{id}/payments | pos.check.manage | paid only after successful payment | Failed payment leaves check unpaid |
| Close day | Close restaurant business day | POST /pos/days/{id}/close | pos.check.manage | open to closed when required checks are settled | Override is not an approved rule. HRS-DEC-005 |
| Receive purchase | Record receipt | POST /purchase-orders/{id}/receipts | procurement.manage | approved to received | Repeat full receipt returns 409. Stock unchanged if inventory inactive |
| Count stock | Record count and variance | POST /storerooms/{id}/counts | inventory.manage | on hand updated by variance | Duplicate count submission with same key returns original |
| Read record | Read one record | GET /records/{id} | Owning permission | Server business context | Cross-business read returns 403 |
| Test integration | Test a connection | POST /integrations/{id}/test | connect.integration.configure | tested only after success | Enablement before test returns 409 |
| Replay webhook | Replay a failed delivery | POST /webhook-deliveries/{id}/replay | connect.webhook.manage | Keeps original event identifier | Replay does not create a second business event |
| Read audit | Review audit events | GET /audit-events | audit.view | Read-only | Out-of-scope events omitted |

## Example payloads

Clock event request:

```json
{
  "event_type": "CLOCK_IN",
  "source": "MOBILE",
  "site_id": "site-northline",
  "idempotency_key": "clock-2026-12-24-001"
}
```

Clock event success:

```json
{
  "event_id": "clk-1001",
  "event_type": "CLOCK_IN",
  "accepted_at": "2026-12-24T03:15:00Z",
  "status": "clocked_in"
}
```

Reservation refusal:

```json
{
  "error": "validation_failed",
  "fields": {"departure_date": "Departure must be after arrival."}
}
```

Inspection result that does not release the room:

```json
{
  "inspection_id": "insp-204",
  "result": "PASS",
  "room_status": "inspected",
  "released": false,
  "open_decision": "HRS-DEC-003"
}
```

Machine-readable examples are in this folder. Each file states `contract_status: proposed`.

## Error conditions

- 422: missing required field, invalid reference, failed checklist, rejected transition condition.
- 403: missing permission, scope, membership, entitlement, inactive module, suspended account, cross-tenant or cross-business access.
- 409: invalid current state, stale version, duplicate business action, idempotency conflict.

## Acceptance

API acceptance covers success, validation, forbidden, cross-tenant access, and state conflict. These tests are specified in `14_ACCEPTANCE_TEST_SPECIFICATIONS/`. They have not been executed against a production implementation.
