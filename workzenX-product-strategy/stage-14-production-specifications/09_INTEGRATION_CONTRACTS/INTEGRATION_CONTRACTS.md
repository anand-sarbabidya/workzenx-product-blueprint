# Integration contracts

Date: 2026-12-24
Status: Functional integration contracts for review. No live integration is authorized.
Prior requirements, reused: `workzenX-product-strategy/advanced-research/07_INTEGRATION_REQUIREMENTS.md`.

If an optional module or external system is inactive, the owning module keeps its local record. The external result stays pending or absent. It does not rewrite the local state as success.

## Contract fields

Each contract states source, destination, authoritative owner, trigger, data, dependencies, event identity, idempotency, concurrency, retry, duplicate prevention, failure, recovery, reconciliation, and audit.

## Internal handoffs

| Handoff | Source | Destination | Owner | Trigger | Failure | Idempotency |
| --- | --- | --- | --- | --- | --- | --- |
| Correction approved | MOD-031 | Attendance record | MOD-031 | Approver decision | Rejection leaves original event | Decision identifier |
| Cleaning issue | MOD-006 | MOD-027 | Housekeeping owns cleaning. Facility owns the request | Issue found with category and description | Cleaning can submit. Issue remains for retry | Cleaning assignment and issue identifier |
| Inspection result | MOD-006 | Room readiness | Housekeeping owns inspection. Release remains a property rule | PASS, FAIL, REWORK | Failed handoff does not mark the room ready | Inspection identifier |
| Hotel request referral | MOD-026 | MOD-027 | Each module keeps its record | Referral action | Hotel request stays open | Referral identifier |
| Leave approved | MOD-032 | MOD-033 when active | Leave owns the request | Approval | Shift decision remains optional while WFM-DEC-004 is open | Leave request identifier |
| Purchase receipt | MOD-041 | MOD-042 when active | Procurement owns receipt. Inventory owns stock | Receipt | Receipt recorded. Stock unchanged if inventory inactive | Receipt identifier |
| Work-order parts | MOD-027 | MOD-042 when active | Work order owns parts row | Parts recorded | Parts stored. Stock not reduced if inventory inactive | Work order and parts line |
| Notification | Owning module | MOD-052 | Owning module remains authoritative | Committed change | Delivery failure does not reverse the transaction | Source event identifier |
| Meeting action to task | Meetings, owner undecided | MOD-023 | Not closed | Convert action | Action item stays open | Blocked by AR-DEC-005 |

## External contracts

### Identity provider

Source: external identity provider, if later selected. Destination: MOD-048. Owner of the workzenX account remains MOD-048. Authentication does not grant membership or role. Failure refuses the session. No provider is selected.

### Attendance device

Source: registered device. Destination: MOD-031. Owner: MOD-031. Device identifier is not sole identity. Offline events keep occurrence time, sync time, and idempotency key. Duplicate key creates one event. Conflict refreshes server state.

### Payment provider

Source: MOD-039 business payment. Destination: MOD-058 provider request. Owner of the business payment: MOD-039. Owner of the provider result: MOD-058. Payload: amount, currency, business payment reference, idempotency key. A missing provider result does not mark the payment captured. Card-data handling remains GAP-0003. Retry requires the same idempotency key. Reconciliation compares provider result with the business payment and records a difference without inventing settlement.

### Webhook delivery

Source: committed domain event. Destination: configured HTTPS endpoint. Owner of the event: the originating module. Owner of delivery state: MOD-054. Delivery is signed. Unsigned or redirected delivery is not success. Transient failure retries. Exhausted retries move to dead-letter. Replay keeps the original event identifier. Secret is shown once and never returned later.

### Payroll handoff

Source: approved attendance or imported time. Destination: MOD-034. Owner of time: MOD-031. Handoff stores approved hours only. Statutory calculation is refused. A second handoff is refused. Dispute blocking remains WFM-DEC-005.

### Channel publication

Source: local availability and rates. Destination: channel, through MOD-054 when active. Owner of local availability: the hotel module. A failed publication stays failed. Pending external send is allowed when the gateway is absent.

## Concurrency and recovery

A concurrent update to the same record returns a conflict. The caller refreshes authoritative state. An interrupted handoff is recovered from the last committed local state. Reconciliation reports unmatched events. Audit records source, destination, event identifier, and result. Secrets are excluded.
