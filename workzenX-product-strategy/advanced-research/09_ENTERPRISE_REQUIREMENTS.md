# Enterprise requirements

Date: 2026-12-24
Status: Functional enterprise requirements for review. Awaiting architecture approval, implementation, and testing.
Historical enterprise research was not started. This document expands that deferred area without choosing infrastructure.

Security detail is in [10_SECURITY_AND_ACCESS_CONTROL_SPECIFICATION.md](10_SECURITY_AND_ACCESS_CONTROL_SPECIFICATION.md). Reporting detail is in [11_REPORTING_AND_KPI_CATALOG.md](11_REPORTING_AND_KPI_CATALOG.md).

## Multi-tenant isolation and governance

- Every operational record belongs to one tenant. A request cannot select another tenant by submitting a company identifier.
- Business-level isolation is the provisional operating rule. MBD-005 remains open for shared master data.
- Shared platform catalog data is not customer operational data.
- Business-specific master data, such as a site's rooms or an outlet's menu, stays with the owning business unless a later share rule is approved.
- Cross-business employee membership is unresolved under MBD-004. Until then, operations stay inside one business.
- Consolidated reporting requires an explicit grant. A parent relationship does not imply it. MBD-008 remains open.
- Record ownership stays with the business that created the record.
- Audit trails cover access, entitlement, activation, configuration, and operational changes.
- Configuration history keeps the prior value, actor, and time.
- Administrative responsibilities stay separated: platform provisioning, customer administration, security review, and operational approval are different authorities.

## Reliability and operational resilience

- A business action commits only after permission, scope, validation, and state checks succeed.
- Concurrent updates to the same record return a conflict. The user refreshes authoritative state before retry. PDF conflict state.
- Retryable mobile and integration actions use an idempotency key. A repeated key does not create a second clock event, cleaning action, or payment request.
- An interrupted operation is recovered from the last committed state. A queued offline action remains Pending Sync until the server accepts or rejects it.
- Backup and restoration are required operational capabilities. Frequency, retention, and recovery objectives are proposed targets only. They have not been tested, and no recovery-time figure is approved.
- Monitoring must show failed jobs, integration failures, dead-letter volume, and denied privileged actions.
- Error reporting must identify the tenant-safe request reference without exposing secrets.
- Integration failure leaves the local record in its last valid state and exposes retry.
- Business continuity requires that a standalone module can continue when an optional integration is unavailable.

## Performance and scalability

No validated capacity or performance result exists for workzenX. The following are proposed measurable targets for later testing. They are not tested results and are not approved service levels.

| Proposed target | Why it is proposed | Status |
| --- | --- | --- |
| Clock, task, and cleaning actions return a definitive accept or reject without requiring the user to resubmit blindly | High-frequency operational actions | Proposed. Not tested |
| List search for one site returns the first page without loading the whole tenant | Site-scoped daily work | Proposed. Not tested |
| Attendance exception review for one site and one day can be filtered without scanning unrelated businesses | Workforce administration | Proposed. Not tested |
| Dashboard widgets refresh after a committed mutation | PDF refresh rule | Proposed. Not tested |
| Report export for one business and one date range completes as a background job when the result is large | Reporting must not block operational screens | Proposed. Not tested |
| Webhook delivery retries do not block the originating transaction | Integration isolation | Proposed. Not tested |

Workloads the design must be able to discuss later, without invented numbers: concurrent users, large employee datasets, multiple businesses and locations, high-frequency attendance events, large operational transaction volumes, and reporting over those volumes.

Background processing is required for imports, exports, webhook retries, notification delivery, and large reports. The job technology is an architecture decision.

## Compliance and privacy

This section records functional obligations that follow from the product requirements. It does not claim compliance with a named law. Jurisdictions have not been chosen. GAP-0018 and GAP-0020 remain open.

- Personal data includes employee identity, contact details, attendance location when location policy is enabled, and lost-and-found descriptions that may identify a guest.
- Access to employee information follows role and scope. An employee sees own records. HR sees the assigned company or site.
- Location is captured only when geofence or location policy is enabled.
- Preferred contact on a service request should avoid unnecessary personal information.
- Lost-and-found descriptions should avoid unnecessary sensitive details.
- Audit retention period is not decided.
- Data export is an authorized action. Audit export is named for the security reviewer.
- Retention and deletion policies are not decided. Deactivation does not silently delete history.
- Financial data, including payment and payroll handoff, stays in the owning module and is not copied into unrelated screens.
- Sensitive credentials and webhook secrets are not returned after storage, except the one-time webhook secret display required by the PDF.
- Consent rules for biometrics, location, and guest data cannot be written until jurisdictions are named.

## Mobile and offline operations

- Offline attendance is a supported mobile action only when the server has already authorized the employee and the device. The queued action keeps device time, sync metadata, and the idempotency key.
- Offline task execution, cleaning actions, and work-order actions may be queued only when the PDF marks the action as supported. Unsupported actions are refused while offline.
- Synchronization sends queued actions in recorded order per record. The server revalidates permission, scope, and state at sync time.
- Duplicate prevention uses the idempotency key and the business event identity.
- Conflict resolution: if the server state changed, the client shows Conflict, refreshes, and does not overwrite silently.
- Delayed events keep the original occurrence time and the later sync time. The server validates drift and policy.
- Connection recovery retries pending actions and then refreshes My Day, lists, and dashboards.
- Device management records registered devices. A device identifier is not sole identity. Lost-device recovery requires session revocation. AR-SRC-005.
- Cached access is limited. A permission or membership change must take effect on the next server validation. A cached screen cannot authorize a new action after revocation.
- Sync conflicts are visible to the Security / Audit Admin, as the PDF sidebar requires.
