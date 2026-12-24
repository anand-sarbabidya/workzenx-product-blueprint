# Modular monolith to hybrid evolution plan

Date: 2026-12-24
Status: Proposed evolution path. Unapproved. No step is authorized for implementation.

The initial modular monolith is the starting deployment. It must be built so later horizontal scaling and selective extraction do not require a redesign of module ownership, authorization, or audit.

Microservices for every module are not the plan. A hybrid architecture means the transactional core can remain together while selected workloads scale or deploy separately.

## Step 1 — Initial scalable modular monolith

- Shape: Platform services and business modules deploy as one application. Background workers handle outbox publication and other post-commit work.
- Conditions to start: Stakeholder architecture approval and a stack decision. Neither exists yet.
- Measurements: None yet. Isolation, authorization, idempotency, and audit consistency are the first acceptance checks.
- Operational requirements: Separate application and worker deployments, environment separation, shared session state, backup, and request identifiers.
- Engineering implications: Module interfaces, dependency contracts, and outbox events must be explicit from the first release. In-process calls may be used. They must still respect ownership.

## Step 2 — Horizontal infrastructure scaling

- Shape: More than one stateless application instance behind a load balancer. Workers scale separately from request handling.
- Conditions: Confirmed concurrent-user or request volume exceeds one instance, or availability requires more than one instance. The volume is not confirmed today.
- Measurements: Instance saturation, error rate, and continued isolation under the added instances.
- Operational requirements: Load balancing, shared sessions, health checks, and deployment that does not depend on local request memory.
- Engineering implications: No module may store authorization or business state only in one process. Cache remains non-authoritative.

## Step 3 — Independently scalable background workloads

- Shape: Workload-specific queues and worker pools for webhooks, notifications, imports, exports, reports, and other long jobs.
- Conditions: A confirmed background volume delays another workload, or one tenant's jobs consume the shared worker pool.
- Measurements: Queue depth, job age, retry count, dead-letter count, and interactive command success during the background peak.
- Operational requirements: Per-workload scaling, per-tenant job quotas, and a failed-job view.
- Engineering implications: Job payloads carry tenant and business ownership. A worker repeats authorization and ownership checks before it writes a business result.

## Step 4 — Selective service extraction

- Shape: Extract a selected capability, such as webhook delivery, notification delivery, import and export, or heavy reporting, into an independently deployed service. Keep transactional modules together unless a later measurement justifies a further split.
- Conditions: The capability has a stable interface, its own operational load, and a measured need that worker scaling inside the monolith no longer meets. Extraction is not justified by module count alone.
- Measurements: The extracted service meets its confirmed workload. The remaining application still commits business state and audit together.
- Operational requirements: Independent deployment, versioned interface, monitoring, and failure handling that leaves the owning business record in its last valid state.
- Engineering implications: The service boundary follows the existing module or platform-service contract. Extraction does not move record ownership. A distributed transaction is avoided by keeping the business commit local and publishing through the outbox.

## Step 5 — Advanced tenant and database partitioning

- Shape: Partition high-growth tables, add read replicas, and shard by tenant or move a tenant to a dedicated database when justified.
- Conditions: Confirmed storage growth, reporting load, restore requirement, or regulatory separation that indexing and the shared database no longer meet.
- Measurements: Query scope, restore of one tenant, and absence of cross-tenant reads after the move.
- Operational requirements: Shard or database routing, backup per placement, and a migration procedure that preserves tenant boundaries.
- Engineering implications: Every query keeps tenant predicates after the move. MBD-001 remains relevant if a tenant's legal meaning changes placement.

## Step 6 — Regional deployment when justified

- Shape: Deploy the platform in more than one region.
- Conditions: A confirmed data-residency, latency, or availability objective cannot be met in one region.
- Measurements: The confirmed objective, plus continued isolation and restore behavior in each region.
- Operational requirements: Regional routing, regional backup, and a decision on where each tenant's records reside.
- Engineering implications: Cross-region reporting and membership need an explicit design. Regional deployment is not assumed for the first release.

## Rules that apply at every step

- Do not extract a module only to match the number of engineering teams.
- Do not let a new service become a second authority for permission or business state.
- Do not treat a proposed capacity target as achieved.
- Keep all 443 canonical features in the long-term catalog while the deployment shape evolves.
- Stop for stakeholder approval before selecting the final architecture or starting production implementation.
