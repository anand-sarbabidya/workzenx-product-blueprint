# Acceptance test specifications

Date: 2026-12-24
Status: Testable acceptance rules for review. Not executed against production software.
Stage 13 QA is an input. Prototype results are not verified production behavior.
Stage 13 report: `workzenX-product-strategy/stage-13/05_QA_REPORT.md`.

## Common cases for every material operation

| Case | Expected result |
| --- | --- |
| Successful operation | Authorized actor completes the action. Server status is returned. Audit is written. |
| Invalid input | 422 or equivalent validation error. Stored state unchanged. Entered values kept on a form. |
| Boundary value | Maximum length, date order, quantity, latitude, and longitude limits are enforced. |
| Invalid state change | 409. Prior state unchanged. |
| Permission failure | 403. Hidden or forced control does not bypass the server. |
| Missing dependency | Action refused or fallback recorded, according to the dependency register. |
| Cross-business isolation | Another business's record is not returned. Changing a business identifier does not bypass the check. |
| Duplicate action | Same idempotency key returns the original result and creates no second record. |
| Concurrent change | Stale version returns 409. |
| Integration failure | Local record stays in its last valid state. External result stays failed or pending. |
| Network interruption | Supported offline action remains Pending Sync. Unsupported action is refused. |
| Recovery | After reconnect, queued actions are revalidated. Conflict refreshes server state. |
| Configuration change | A later workflow publication does not change a running instance's version. Deactivation stops new operations and keeps history. |
| Data integrity | Balances, stock, and statuses change only through an accepted action. |

## Journey acceptance

1. Invited account cannot clock. Repeated invitation creates one user.
2. User without `attendance.clock.execute` cannot clock.
3. Duplicate clock retry creates one event. Rejected correction leaves the original event unchanged.
4. Task completion with a failed required checklist item is refused.
5. Reservation without dates is refused. Cancelled reservation cannot be checked in.
6. Checkout dirties the room and does not release it.
7. Inspection PASS does not release the room while HRS-DEC-003 is open. Release of a restricted room is refused.
8. Work-order verification before completion is refused. Verification does not release the room.
9. Unpaid check close is refused. New check after day close is refused. Failed payment does not close the check.
10. Purchase confirmation does not change stock. Repeat full receipt is refused. Receipt without inventory records receipt and does not increase stock.
11. Duplicate stock consumption of the same source document is refused.
12. Project completion is refused while a project task is unverified.
13. Payroll handoff stores approved time only and refuses a second handoff. Tax calculation without a jurisdiction rule is refused.
14. Integration enablement before a successful test is refused. Webhook secret is not returned on a later read.
15. Site-scoped report excludes other sites. Undefined metric is unavailable.
16. Suspended account, revoked permission, inactive module, and missing entitlement are refused on the next server check.
17. Approver cannot execute solely because approval permission is held.

## Stage 13 findings used as acceptance inputs

The demonstration found and retested isolation, room release, audit scope, duplicate actions, restaurant close, and draft-business empty state. Those findings remain acceptance rules. Passing the prototype regression does not verify production behavior.

## Original acceptance obligations

The original guide requires permission tests, invalid transition tests, audit, cache invalidation, responsive behavior, offline idempotency, interface states, secret handling, and API tests for success, validation, forbidden, cross-tenant access, and state conflict. Those obligations are specified here. Implementation has not started.
