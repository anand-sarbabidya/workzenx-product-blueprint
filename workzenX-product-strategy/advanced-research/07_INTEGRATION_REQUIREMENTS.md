# Integration requirements

Date: 2026-12-24
Status: Functional integration requirements for review. No live integration is authorized.
Canonical placement: MOD-054, with payment connection in MOD-058, import and export in MOD-055, and notifications in MOD-052.

Historical data and integration research was not started. These requirements restore the original Connect activities and add contract rules needed for later architecture work.

## Standalone rule

If an external system or an optional module is inactive, the owning module continues with its local record. The external result stays pending or absent. It does not rewrite the local state as if the external system had succeeded.

Examples:

- Attendance clocks locally when a biometric device is not connected.
- A work order can be completed when the asset register is inactive. Meter reading and scan are unavailable and are not required for that standalone path.
- A hotel stay can proceed without a channel manager. Channel results stay pending.
- A restaurant check can record a local payment when the payment provider is inactive.
- Payroll handoff stays blocked only when payroll is part of the configured path and the readiness rule applies. Standalone attendance does not require payroll.

## Contract fields used below

Each integration states source, destination, trigger, ownership, payload, authentication, validation, idempotency, duplicate handling, retry, failure, reconciliation, audit, and recovery.

## Internal module handoffs

| Handoff | Source | Destination | Trigger | Ownership | Failure behavior |
| --- | --- | --- | --- | --- | --- |
| Correction approved | MOD-031 | Attendance record and later payroll readiness | Approver decision | Attendance owns the time record | Rejection leaves the original event unchanged |
| Cleaning issue found | MOD-006 | MOD-027 service request or work order | `issue_found` with category and description | Housekeeping owns the cleaning record. Facility owns the request | Cleaning can still submit if the request service is unavailable, and the issue remains visible for retry |
| Inspection result | MOD-006 | Room readiness | PASS, FAIL, or REWORK | Housekeeping owns inspection. Room release remains a property rule | A failed handoff does not mark the room ready |
| Hotel request referred to maintenance | MOD-026 | MOD-027 | Referral action | Each module keeps its own record | Referral failure leaves the hotel request open |
| Meeting action converted to task | Meetings, no canonical module yet | MOD-023 | Convert action | Meeting owns the action item. Tasks own the task | Conversion failure leaves the action item open |
| Leave approved | MOD-032 | MOD-033 when scheduling is active | Approval | Leave owns the request. Scheduling owns the shift decision | WFM-DEC-004 remains open |
| Notification | Owning module | MOD-052 | Committed state change | Owning module remains authoritative | Delivery failure does not reverse the committed transaction |

## External integrations

### Identity provider

Source: customer identity provider. Destination: MOD-048.
Trigger: sign-in or provisioning, if single sign-on is later enabled.
Ownership: workzenX remains authoritative for workspace membership, role, and scope. The identity provider asserts authentication only.
Payload: stable subject, email, and display name. Group claims are not automatically roles.
Authentication: the approved protocol is an architecture decision. This document does not choose SAML or OpenID Connect.
Validation: the subject must map to one tenant user. An unknown subject does not create an active operator.
Idempotency: repeated sign-in assertions do not create duplicate users.
Failure: sign-in fails closed. Local invitation remains the preserved path while PX-DEC-002 is open.
Audit: sign-in success, failure, and mapping changes.
Recovery: administrator can unlink a mapping without deleting the employee.

### Attendance devices

Source: biometric, NFC, kiosk, or QR device. Destination: MOD-031.
Trigger: a capture event.
Ownership: attendance owns the clock event. The device identifier is never the sole identity. PDF `device_id` rule.
Payload: employee reference, event type, capture time, source, site, device reference, and idempotency key.
Authentication: registered device or integration client with least-privilege scope.
Validation: employee active, site permitted, event sequence accepted by policy, source set by the trusted client.
Idempotency: the same device event key returns the original result.
Duplicate handling: a repeated capture does not create a second payable event.
Retry: device or integration retries with the same key.
Failure: rejected events remain visible as exceptions. They do not silently become clock-ins.
Reconciliation: compare device log counts with accepted and rejected events for the site and day.
Audit: accepted, rejected, and corrected events.
Recovery: attendance correction request, then approval.

### Point of sale

Source: MOD-018. Destination: payment record and, if active, inventory.
Trigger: check settlement or item send, according to the open stock-timing decision HRS-DEC-006.
Ownership: POS owns the check. Payment management owns the business payment. Inventory owns stock.
Failure: a failed provider payment leaves the check unsettled or in the recorded exception state. It does not mark the check paid.
Standalone: POS can settle a local payment without hotel modules.

### Payment provider

Source: MOD-058. Destination: provider. Result returns to MOD-039.
Trigger: capture or refund request.
Ownership: MOD-039 owns the business payment. MOD-058 owns the provider connection.
Payload: amount, currency, business payment reference, idempotency key. Card data handling is not specified because GAP-0003 remains open.
Authentication: provider credentials stored server-side and never returned in plaintext. PDF integration credential rule.
Idempotency: provider retries use the same key. AR-SRC-003.
Failure: payment stays pending or failed. The operational record is not rewritten as paid.
Reconciliation: compare provider settlement with business payment records.
Audit: request, provider reference, result, and operator.

### Accounting and payroll

Source: operational modules. Destination: MOD-036 or MOD-034 when those modules are active.
Trigger: an approved handoff, not every operational edit.
Ownership: the operational module owns the source record. Accounting or payroll owns its own document or run.
Failure: handoff stays pending. Operational completion is not reversed solely because export failed.
Standalone: leave and attendance can finish without payroll. Accounting documents are not required for first operation.

### Hotel property system and channels

Source: MOD-054 connector. Destination: rooms, reservations, and housekeeping status.
Trigger: reservation, room status, or housekeeping status change.
Ownership: the local module remains authoritative for the workzenX record. External identifiers are technical metadata.
Payload: property, room or reservation reference, status, event time, external identifier.
Validation: property belongs to the tenant and the integration's site scope.
Duplicate handling: external event identifier is stored and ignored on repeat.
Failure: local operation continues. Sync status shows warning or error. PDF integration dashboard.
Recovery: retry, then dead-letter, then manual reconciliation.

### Notifications

Source: owning module after commit. Destination: MOD-052 and the chosen channel.
Trigger: invitation, assignment, approval, SLA risk, or integration failure.
Ownership: the business event remains with the owning module.
Failure: notification failure is logged. The business transaction stays committed.
Audit: notification attempt and result, without secret content.

### Webhooks

Source: workzenX after commit. Destination: customer HTTPS endpoint.
Trigger: a subscribed event.
Ownership: workzenX owns the event. The subscriber owns its processing.
Payload requirements from the PDF and AR-SRC-001 and AR-SRC-002: event name, delivery identifier, timestamp, tenant-safe business reference, and a signature over the raw body.
Authentication and authorization: HTTPS URL, SSRF and domain validation, signing secret shown once, least-privilege event subscription. AR-SRC-004.
Validation: reject non-HTTPS URLs and destinations that resolve to disallowed addresses.
Idempotency: delivery identifier lets the subscriber ignore duplicates.
Duplicate handling: retries reuse the delivery identifier.
Retry: configured policy. PDF `retry_policy`.
Failure: exhausted retries move to dead-letter. The original business transaction is not reversed.
Reconciliation: customer can compare delivery log with received events.
Audit: subscription changes, secret rotation, delivery result.
Recovery: replay from dead-letter after the endpoint is healthy. Replay is an explicit action.

### Import and export

Source or destination: MOD-055.
Trigger: authorized user action.
Ownership: imported records become module records only after validation.
Validation: tenant, required fields, and reference scope. Invalid rows are rejected with row-level errors.
Idempotency: an import job identifier prevents a repeated file from creating duplicate employees or clock events.
Failure: partial success is reported by row. Successful rows are not silently rolled back unless the job was defined as all-or-nothing. The all-or-nothing choice is an architecture decision and is not made here.
Audit: who imported or exported, file reference, counts, and failures.
Standalone: import and export remain available for attendance and tasks.

## Third-party and custom connectors

PDF integration types remain required: PMS, HRMS, PAYROLL, ERP, BIOMETRIC, BMS_IOT, CUSTOM. Connection methods remain required: PLUGIN, REST_API, WEBHOOK, SFTP, OAUTH. A connector is enabled only after a successful test. Mappings and sync rules are tenant configuration. They do not change another tenant's data.

## Event rules

- Publish the domain event after commit. PDF API rule.
- Include tenant, business, event name, record reference, and occurrence time.
- Do not include credentials, signing secrets, or unnecessary personal data.
- Consumers inside workzenX are idempotent on the event identifier.
- An inactive subscriber module ignores events it does not own and does not fail the publisher.
