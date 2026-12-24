# Capacity and workload model

Date: 2026-12-24
Status: Proposed model. Assumptions are labeled. No workload is confirmed. No capacity result has been measured.

workzenX has no validated capacity or performance result. The enterprise requirements already state that workloads must be discussed later without invented numbers. This model names the scenarios and the business inputs needed to set targets. It does not set confirmed numeric targets.

## Scenario classes

These classes are planning categories. The counts inside them are not supplied by stakeholders and are not filled in here.

| Scenario | Intended customer shape | Workloads the scenario must describe |
| --- | --- | --- |
| Small customer | One tenant, one business, a small number of locations and users | Daily attendance, tasks, and a small operational list |
| Medium business | One tenant, one or more businesses, several locations, more concurrent staff | Attendance peaks, POS or reservation activity where those modules are active, scheduled reports |
| Large multi-business enterprise | One tenant, many businesses and branches, large employee populations | Cross-business administration, business-scoped reports, integration volume, audit growth |
| Platform-wide peak | Many tenants active together | Simultaneous attendance bursts, POS and reservation transactions, webhook retries, workflow transitions, and report jobs |

A scenario is incomplete until the business inputs below are confirmed for that scenario.

## Business inputs required before numeric targets

| Target to establish | Business inputs still required |
| --- | --- |
| Concurrent user targets | Signed-in users per tenant, per business, and platform-wide at ordinary load and at peak. Mix of web, mobile, and API clients. |
| Transaction throughput | Clock events, task actions, cleaning actions, POS payments, reservation creates and changes, and check-ins per minute at ordinary load and at peak. |
| Event processing rates | Outbox events, domain handoffs, notification deliveries, and webhook deliveries per minute, including retry volume. |
| API latency requirements | Which actions need a definitive interactive response, and the acceptable response time for each action class. No latency figure is approved. |
| Reporting performance | Report types, date ranges, row volumes, interactive versus background execution, and whether consolidated reports are in scope. MBD-008 remains open. |
| Database storage growth | Tenants, businesses, employees, operational records per day, audit records per change, attachment volume, and the undecided retention period. |
| Availability objectives | Required availability window, maintenance policy, and whether an optional integration outage may affect only that integration. |
| Recovery time and recovery point | Acceptable data loss and acceptable time to restore, including tenant-boundary preservation. No recovery-time figure is approved. |

## Labeled assumptions

| ID | Assumption | Status |
| --- | --- | --- |
| CAP-ASM-001 | One tenant may operate several businesses and locations. | Product constraint. MBD decisions remain unapproved. |
| CAP-ASM-002 | Attendance, task, cleaning, POS, and reservation actions can arrive concurrently and can be retried. | Functional constraint. Volumes unconfirmed. |
| CAP-ASM-003 | A list or report must be filterable inside one business without loading the whole tenant. | Proposed design rule. Not measured. |
| CAP-ASM-004 | Imports, exports, webhook retries, notifications, and large reports run outside the interactive request. | Proposed architecture rule. Not measured. |
| CAP-ASM-005 | Audit grows with accepted and denied actions. Retention length is unknown. | GAP-0020 remains open. |
| CAP-ASM-006 | Peak load is not a multiple of ordinary load until stakeholders state both. | No peak factor is invented. |
| CAP-ASM-007 | Previously proposed page size 50 is a discussion value for a first page of a site-scoped list. | Proposed. Not measured. Not approved. |

## Proposed targets

These targets can be used for later test design. They are not achieved results and not approved service levels.

| ID | Proposed target | Status |
| --- | --- | --- |
| CAP-TGT-001 | A clock, task, cleaning, POS, or reservation command returns a definitive accept or reject. The user is not required to resubmit blindly. | Proposed. Not measured. Numeric latency unset. |
| CAP-TGT-002 | A site-scoped or business-scoped list returns the first page without loading the whole tenant. | Proposed. Not measured. |
| CAP-TGT-003 | A repeated accepted command with the same idempotency key creates one result. | Proposed. Not measured. |
| CAP-TGT-004 | A stale version returns a conflict and leaves the prior state. | Proposed. Not measured. |
| CAP-TGT-005 | A large report or export runs as a background job and does not block the operational command path. | Proposed. Not measured. |
| CAP-TGT-006 | Webhook retries do not block the originating transaction. | Proposed. Not measured. |
| CAP-TGT-007 | An optional integration failure leaves the owning module able to continue on its local record. | Proposed. Not measured. |
| CAP-TGT-008 | Concurrent-user, throughput, latency, availability, storage, recovery-time, and recovery-point numbers remain unset until the inputs in this document are confirmed. | Open. |

## What must not be claimed

No scenario in this model has been load-tested. No concurrent-user count, throughput rate, latency percentile, availability percentage, storage forecast, recovery-time objective, or recovery-point objective is confirmed or achieved.
