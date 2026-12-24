# Performance and load test strategy

Date: 2026-12-24
Status: Proposed strategy. No test has been executed. No result is claimed.

This strategy is for later engineering. It does not authorize implementation, and it does not treat proposed targets as achieved.

## Test purpose

Prove, when a production candidate exists, that the platform keeps isolation, authorization, idempotency, and audit consistency under the confirmed workloads. Performance measurement comes after those correctness checks.

## What is tested first

Before any numeric performance claim:

- A changed identifier cannot read or change another tenant's record.
- A business-scoped list or report returns no other business's rows.
- A request missing any of the five access controls is refused and leaves the stored record unchanged.
- A repeated idempotency key creates one result.
- A stale version returns a conflict.
- A state change and its audit record commit together, or both fail.
- A failed worker job remains visible and retryable.
- One tenant's burst does not remove another tenant's ability to complete an authorized command, once quotas are in the design under test.

## Workload tests

Use the scenario classes in `CAPACITY_AND_WORKLOAD_MODEL.md`. Do not invent volumes to fill a missing stakeholder input.

| Test | Scenario | What is observed |
| --- | --- | --- |
| Interactive command test | Small and medium | Clock, task, cleaning, POS, and reservation commands return accept or reject |
| Attendance burst | Medium, large, and platform peak | Clock events and later mobile sync do not create duplicates |
| Contended record test | Any scenario with concurrent editors | Two updates to the same version do not both succeed |
| List and filter test | Medium and large | First page returns inside the authorized business |
| Report and export test | Medium and large | A large result runs as a job. The operational command path remains usable |
| Integration volume test | Platform peak | Outbox publication and webhook retry do not undo or block the committed record |
| Workflow volume test | Medium and large | Transitions stay inside one business and keep the starting definition version |
| Noisy-neighbor test | Platform peak | A quota refusal for one tenant does not expose or alter another tenant's records |
| History growth test | Large | Audit and historical reads remain scoped. Retention deletion is not tested until a period is decided |
| Restore test | Any | Restore preserves tenant boundaries |

## Measurements to record

Record only observed results:

- Accept and reject counts.
- Duplicate results for a repeated key.
- Conflict counts for stale versions.
- Scope leaks, which are failures even if latency is acceptable.
- Queue depth, retry count, and dead-letter count.
- Response time by action class, after a latency objective has been confirmed.
- Error rate and refused quota events.

Do not publish a target as met unless the test used confirmed volumes and the result is recorded.

## Pass rules

A load test fails if isolation, authorization, idempotency, or audit consistency fails, even when response time looks acceptable.

A numeric latency, throughput, availability, or recovery objective can be judged only after stakeholders confirm that objective. Until then, the test may record observations. It may not declare a service level achieved.

## Environments

Development, test, and production stay separate. A performance test uses a test environment with representative data shape: more than one tenant, more than one business, and enough records that a list cannot be satisfied by loading the whole tenant. Production customer data is not required for the first tests.

## Relationship to implementation

This strategy does not start implementation. Release 0 must include the isolation and authorization checks. Later releases add the operational workloads those releases introduce. All 443 canonical features remain in scope even when a given test covers only the release under measurement.
