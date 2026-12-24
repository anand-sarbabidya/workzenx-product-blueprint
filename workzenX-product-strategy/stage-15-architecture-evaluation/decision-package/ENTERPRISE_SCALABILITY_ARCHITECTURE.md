# Enterprise scalability architecture

Date: 2026-12-24
Status: Proposed. Unapproved. Not a capacity claim. Not an implementation authorization.

The initial recommendation remains a modular monolith with background workers. That recommendation is an initial deployment shape. It is not a permanent limit on scale or on later service extraction.

No validated capacity or performance result exists for workzenX. This document does not claim that any workload has been sustained.

Supporting constraints already recorded: tenant isolation, server-derived context, module-owned records, same-transaction audit, transactional outbox, and the open multi-business decisions. Shared storage, database-per-tenant, and sharding remain alternatives with different isolation and cost. TR-SRC-002. Physical storage is not chosen.

## Scalability requirements

| Requirement | What growth means | Initial architectural response |
| --- | --- | --- |
| Increasing tenant counts | More customers share the platform. One tenant must not read another tenant's records. | Stateless application instances, server-derived tenant context, and mandatory tenant predicates. |
| Multiple businesses and branches per tenant | One customer operates several businesses and locations. | Business and location keys on operational records. Lists stay inside the authorized business. |
| Large employee populations | Employee, attendance, and schedule lists become large. | Server filters and pagination. A screen does not load the whole tenant. |
| Concurrent users | Many signed-in users act at the same time. | Horizontal application instances and shared session state. A client session is not authorization. |
| High-frequency attendance events | Clock actions arrive in bursts, including later mobile sync. | Idempotent commands, version checks, and a write path that does not wait for reporting. |
| POS and reservation transactions | Check payment and room commitment must stay correct under contention. | The owning module commits its record, audit, and outbox row together. A stale version returns a conflict. |
| Integration and webhook volume | External exchanges and retries grow independently of interactive use. | Outbox publication and webhook delivery run on workers. A retry does not block the originating transaction. |
| Workflow execution volume | More instances and transitions run across businesses. | The runtime stays shared. An instance stays inside one business while MBD-006 is open. Long notification work leaves the request. |
| Reporting workloads | Operational reports and later consolidated reports can be expensive. | Business-scoped queries first. Large exports run as background jobs. Reporting must not bypass isolation. |
| Historical data and audit growth | Audit and closed operational records accumulate. Retention period remains open. | History stays readable after deactivation. Deletion design waits for GAP-0020. Growth is planned through indexing and later partitioning. |
| New management systems and industry modules | The catalog grows beyond the first releases. | A new module adds catalog, entitlement, activation, owned records, and dependency contracts. It does not require a second product. |
| Multiple engineering teams | More than one team will change the platform. | Module ownership, controlled interfaces, and dependency contracts limit cross-module edits. Separate deployment is not required for team ownership. |

## Initial infrastructure requirements

These are proposed requirements for the first production design. They are unapproved.

- Application instances are stateless. Request handling does not depend on local memory that another instance cannot see.
- The application can run as more than one instance behind a load balancer.
- Session state is stored in a shared server store. The session identifies the signed-in account. The server still derives tenant and business context on each request.
- Background workers are deployed separately from request handling.
- Operational queries use tenant and business predicates and indexes that support those predicates.
- Files, exports, and attachments use object storage. The operational record keeps ownership metadata.
- Backup and restore are required. Restore preserves tenant boundaries.
- Each request carries an identifier into logs and audit. Failed jobs, integration failures, dead-letter volume, and denied privileged actions are visible.
- Rate limits and quotas are applied per tenant and per caller so one customer cannot exhaust the shared platform.
- Cache may hold sessions and reference data. Cache is not the authority for permission, membership, or business state.

## Future scaling options

These options are available later. They are not initial requirements.

- Distributed cache for read-heavy reference data, still subordinate to the database.
- Workload-specific queues for attendance bursts, webhooks, exports, notifications, and payroll calculation.
- Read replicas for reporting reads that can tolerate replica delay.
- Partitioning of high-growth tables, especially audit and historical operational records.
- Tenant sharding when a shared database can no longer meet a confirmed workload.
- A dedicated tenant database when restore, regulatory separation, or a confirmed isolation requirement justifies the operating cost.
- A reporting or analytics store that receives scoped extracts and cannot widen a caller's grant.
- Regional deployment when data residency, latency, or availability objectives justify more than one region.

## Module independence and later extraction

Canonical modules keep:

- Ownership of their business records.
- A controlled interface for reads and handoffs.
- Dependency contracts from the retained baseline.
- Domain events written to the outbox in the same transaction as the business change.
- Independent entitlement and activation.
- Limited cross-module coupling. A related module reads a committed result and does not take ownership.
- A clear transaction boundary around the owning module's state change.

A selected capability can later move to an independent service if its interface, events, and data ownership are already explicit. Extraction is selective. Every module does not require a separately deployed service.

Likely later extraction candidates, if measurements justify them, are background-heavy capabilities: webhook delivery, notification delivery, import and export, and heavy reporting. Transactional modules stay together while their journeys still need one committed business change and audit record.

## What this recommendation does not approve

It does not approve the modular monolith, a hybrid split, a database product, a hosting vendor, a shard key, a regional topology, or any numeric service level. Those decisions remain open. The evolution conditions are in `MODULAR_MONOLITH_TO_HYBRID_EVOLUTION_PLAN.md`.
