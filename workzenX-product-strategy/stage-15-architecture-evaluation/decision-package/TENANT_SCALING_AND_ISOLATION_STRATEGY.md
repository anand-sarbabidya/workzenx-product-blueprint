# Tenant scaling and isolation strategy

Date: 2026-12-24
Status: Proposed. Unapproved. MBD-001 through MBD-010 remain open.

Isolation is required at every scale. A scaling change that weakens tenant or business isolation is not an acceptable optimization.

## Isolation rules that scaling must preserve

- The tenant is the customer isolation boundary used by current records. The legal meaning of tenant remains MBD-001.
- The server derives tenant and business context. A client-submitted identifier is a selector, not authorization.
- Every operational query applies tenant and business predicates.
- Business-level isolation is the provisional operating rule while MBD-005 is open.
- A consolidated report requires an explicit grant. MBD-008 remains open.
- Cache entries, object-storage keys, queue messages, and report extracts carry the same tenant and business ownership as the source record.
- Restore, replica reads, and later shards preserve those boundaries.

## Initial data placement

The initial recommendation is a shared relational database with tenant and business keys and mandatory server predicates. This is unapproved. It matches the current architecture recommendation and keeps operating cost lower than a database for every tenant.

Database per tenant and schema per tenant remain alternatives if restore or regulatory separation later requires them. TR-SRC-002 records that shared store, database per tenant, and sharding are alternatives. Physical storage is not chosen.

## Scaling path for tenant data

| Stage | Placement | When it is considered | Isolation condition |
| --- | --- | --- | --- |
| Initial | Shared database, tenant and business keys | First production design | Server predicates and the five access controls |
| Query growth | Indexes on tenant, business, and the filters used by operational lists | List or report queries scan unrelated businesses | Indexing does not replace the predicate |
| Read growth | Read replica for scoped reporting reads | Confirmed reporting load interferes with operational writes | Replica reads still apply the caller's scope. Replica delay is visible to the report design |
| History growth | Partition high-growth tables, especially audit | Confirmed audit or history volume makes shared-table maintenance unsafe | Each partition remains tenant-scoped in every query |
| Tenant growth | Shard by tenant when justified | A confirmed platform workload exceeds the shared database after indexing, replicas, and partitioning | A shard move cannot place one tenant's operational records where another tenant's queries can read them |
| Required separation | Dedicated tenant database | A named tenant requires separate restore, regulatory separation, or a confirmed isolation obligation | The application still derives context on the server. A dedicated database is not a substitute for authorization |

Sharding and dedicated databases are future options. They are not the initial requirement.

## Noisy-neighbor prevention

- Apply request rate limits per tenant and per caller.
- Apply job quotas so one tenant's export, import, or webhook retries cannot occupy every worker.
- Keep webhook and report work off the interactive command path.
- Refuse a quota breach with a visible error. Do not satisfy the breach by reading or writing another tenant's data.
- Record denied privileged actions and quota refusals for an authorized reviewer.

Quota numbers are unset until workloads are confirmed.

## Business and branch growth inside one tenant

Business and location growth is handled first by keys, membership, and scoped queries. It is not a reason by itself to shard the tenant. A person with membership in several businesses still receives only the role for the current business. Alternative A is recommended and unapproved.

## Object storage and reporting

Exports and attachments are stored outside the relational record, with tenant and business ownership on the metadata. A download rechecks authorization.

Reporting starts with business-scoped operational queries. A later analytics store may receive extracts. The extract and the report still enforce the caller's grant. Analytics isolation is a future option, not a reason to copy unrestricted tenant data into a shared warehouse.

## Backup and disaster recovery

Backup is an initial requirement. Restore must preserve tenant boundaries. Frequency, retention, recovery time, and recovery point remain unapproved until stakeholders set them and a restore test records a result.

## Regional deployment

Regional deployment is a later option. It is justified only when a confirmed residency, latency, or availability requirement cannot be met by the initial deployment. A region does not become a substitute for tenant isolation.
