# Updated non-functional requirement register

Date: 2026-12-24
Status: Proposed register for stakeholder review. No numeric performance, availability, or recovery target has been measured or approved.

This register updates the Stage 15 non-functional requirements. It adds scalability, isolation under growth, and evolution constraints. It does not replace confirmed functional rules. It does not invent confirmed workloads.

Prior sources: `stage-15-architecture-evaluation/12_NON_FUNCTIONAL_REQUIREMENTS.md`, `stage-14-production-specifications/11_NON_FUNCTIONAL_REQUIREMENTS.md`, and `advanced-research/09_ENTERPRISE_REQUIREMENTS.md`.

## Requirements that do not depend on an unconfirmed volume

| ID | Area | Requirement | Status |
| --- | --- | --- | --- |
| NFR-001 | Isolation | A caller cannot read or change another tenant's record by changing an identifier. | Required by the functional baseline. Not measured on production software. |
| NFR-002 | Business isolation | A business-scoped read or report returns no other business's rows unless an approved grant names those businesses. | Required. MBD-008 open. |
| NFR-003 | Authorization | The server repeats entitlement, account activation, membership, module activation, and permission plus data scope. A hidden control is not authorization. | Required. |
| NFR-004 | Audit consistency | A state change and its audit record commit or fail together. | Required. |
| NFR-005 | Idempotency | A repeated accepted command with the same key creates one result. | Required for retryable commands. |
| NFR-006 | Concurrency | A stale version returns a conflict and leaves the prior state. | Required. |
| NFR-007 | Recovery | A refused command leaves the prior state. A failed worker job remains retryable. | Required. |
| NFR-008 | History | Deactivation stops new work and keeps authorized history readable. | Required. Retention period open. |
| NFR-009 | Reporting scope | A report uses the caller's authorized scope. | Required. MBD-008 open. |
| NFR-010 | Secrets | A stored secret is not returned by a later read, except the one-time webhook secret display. | Required. |
| NFR-011 | Offline | Only supported mobile actions may queue. Server state wins. | Required. TD-007 open. |
| NFR-012 | Optional integration | A failed optional integration leaves the owning module able to continue on its local record. | Proposed. Not measured. |

## Scalability and operations requirements

| ID | Area | Requirement | Initial or future | Status |
| --- | --- | --- | --- | --- |
| NFR-013 | Application scale | Application instances are stateless and can run behind a load balancer. | Initial | Proposed. Unapproved. |
| NFR-014 | Session | Session state is shared across instances. The session is not authorization. | Initial | Proposed. Unapproved. |
| NFR-015 | Workers | Background workers deploy and scale separately from request handling. | Initial | Proposed. Unapproved. |
| NFR-016 | Queues | Workload-specific queues are introduced when a confirmed background workload requires them. | Future option after initial shared worker queues | Proposed. Unapproved. |
| NFR-017 | Query scope | Lists and reports are filtered and paginated on the server inside the caller's scope. | Initial | Proposed. Not measured. |
| NFR-018 | Indexing | Operational queries have indexes that support tenant and business predicates. | Initial design requirement | Proposed. Physical schema unapproved. |
| NFR-019 | Read replicas | Reporting reads may use a replica when confirmed load requires it. Scope checks still apply. | Future | Proposed. Unapproved. |
| NFR-020 | Partitioning | High-growth history and audit tables may be partitioned when confirmed growth requires it. | Future | Proposed. Unapproved. |
| NFR-021 | Tenant sharding | Tenant sharding is used only when justified by a confirmed workload. | Future | Proposed. Unapproved. |
| NFR-022 | Dedicated database | A dedicated tenant database is used only when restore, regulation, or a confirmed isolation requirement justifies it. | Future alternative | Proposed. Unapproved. |
| NFR-023 | Object storage | Exports and attachments use object storage. Metadata keeps tenant and business ownership. | Initial | Proposed. Unapproved. |
| NFR-024 | Analytics isolation | A reporting or analytics store cannot widen the caller's grant. | Future | Proposed. Unapproved. |
| NFR-025 | Quotas | Rate limits and job quotas limit one tenant's use of the shared platform. Quota numbers are unset. | Initial control; numbers later | Proposed. Unapproved. |
| NFR-026 | Noisy neighbor | One tenant's burst must not expose or alter another tenant's records. | Initial | Proposed. Not measured. |
| NFR-027 | Cache | Distributed cache may be added later. Cache is not the authority for permission or business state. | Future for distributed cache; session store is initial | Proposed. Unapproved. |
| NFR-028 | Observability | Request identifier, structured logs, audit, failed jobs, integration failures, dead-letter volume, and denied privileged actions are visible. | Initial | Proposed. |
| NFR-029 | Backup | Backup and restore are required. Restore preserves tenant boundaries. | Initial | Proposed. Recovery figures unapproved. |
| NFR-030 | Evolution | Module ownership, interfaces, events, and transaction boundaries allow selective later extraction. | Initial design constraint | Proposed. Unapproved. |

## Performance, capacity, availability, and recovery

| ID | Area | Requirement | Status |
| --- | --- | --- | --- |
| NFR-031 | Interactive result | A clock, task, cleaning, POS, or reservation command returns a definitive accept or reject. | Proposed. Not measured. Numeric latency unset. |
| NFR-032 | List behavior | A scoped list returns the first page without loading the whole tenant. Proposed discussion page size: 50. | Proposed. Not measured. Not approved. |
| NFR-033 | Background reports | A large report or export completes as a background job when the result is large. | Proposed. Not measured. |
| NFR-034 | Workloads | Concurrent users, throughput, event rates, storage growth, availability, recovery time, and recovery point remain unset until stakeholders confirm the inputs in `CAPACITY_AND_WORKLOAD_MODEL.md`. | Open. |
| NFR-035 | Evidence | No measured performance result exists. An untested target is not described as achieved. | Constraint. |

## Distinctions

- Required functional rule: isolation, authorization, audit, idempotency, and history.
- Proposed architecture requirement: stateless scale, workers, quotas, and later partitioning.
- Proposed target: a rule for later testing.
- Open numeric objective: waiting for confirmed workloads and operating conditions.
- Measured result: none.
