# Non-functional requirements

Date: 2026-12-24
Status: Proposed measurable requirements for review. None of these targets has been measured on a production implementation.
Prior enterprise requirements, reused: `workzenX-product-strategy/advanced-research/09_ENTERPRISE_REQUIREMENTS.md`.
The historical nonfunctional CSV had no usable data rows. These requirements are written here. They are not copied from that file.
No jurisdiction obligation is invented. No legal compliance is claimed. GAP-0018 and GAP-0020 remain open.

## Workload assumptions

These are discussion assumptions for later testing. They are not approved capacity figures.

- One tenant may operate several businesses and sites.
- Attendance, task, cleaning, and check actions are high-frequency operational actions.
- Employee, room, check, and audit lists can be large enough that a screen must not load an entire tenant.
- Imports, exports, webhook retries, notifications, and large reports run in the background.
- Concurrent updates to the same operational record will occur.

## Proposed targets

| Area | Proposed acceptance target | Status |
| --- | --- | --- |
| Performance | A clock, task completion, cleaning submission, or check payment returns a definitive accept or reject. The user is not required to resubmit blindly. | Proposed. Not measured |
| Performance | A site-scoped list returns the first page without loading the whole tenant. Proposed page size 50. | Proposed. Not measured |
| Performance | A committed mutation refreshes the affected list, detail, and dashboard widgets. | Proposed. Not measured |
| Scalability | Authorization and list filters are applied on the server for the current business and scope. | Proposed. Not measured |
| Availability | A failed optional integration leaves the owning module able to continue on its local record. | Proposed. Not measured |
| Reliability | A retry with the same idempotency key does not create a second clock event, cleaning action, payment request, or receipt. | Proposed. Not measured |
| Reliability | A concurrent update returns a conflict. The user refreshes server state before retry. | Proposed. Not measured |
| Data integrity | A refused action leaves the prior state unchanged. Stock, balances, and folio amounts change only through an accepted action. | Proposed. Not measured |
| Security | Server enforcement of the five access controls plus permission and scope. Secrets are not returned after storage, except the one-time webhook secret display. | Proposed. Not measured |
| Accessibility | Operational screens can be completed with keyboard access and readable status text. A specific accessibility standard is not claimed until a jurisdiction or product decision names one. | Proposed. Not measured |
| Maintainability | Configuration-driven forms keep field metadata separate from workflow actions. | Proposed. Not measured |
| Localization | Datetimes are stored in UTC and displayed in the user or site timezone. A missing translation falls back to the source label. | Proposed. Not measured |
| Mobile | Clock, cleaning, and work-order actions have dedicated mobile screens. A device identifier is not sole identity. | Proposed. Not measured |
| Offline recovery | Supported offline actions queue as Pending Sync with the idempotency key. The server revalidates at sync. Unsupported actions are refused while offline. | Proposed. Not measured |
| Observability | Failed jobs, integration failures, dead-letter volume, and denied privileged actions are visible to an authorized reviewer. Error reports use a tenant-safe request reference. | Proposed. Not measured |
| Backup and recovery | Backup and restoration are required capabilities. Frequency, retention, and recovery time are not approved figures. | Proposed. Not measured |
| Data retention | Deactivation does not silently delete history. Retention length remains PX-DEC-007 and GAP-0020. | Decision-dependent |
| Disaster recovery | Recovery from the last committed state is required. Recovery objectives are not approved. | Proposed. Not measured |

## Distinctions

- Proposed target: a rule for later testing.
- Measured performance: none exists for workzenX production software.
- Architecture-dependent: job technology, identity product, database, and hosting are unselected. AR-DEC-004.
- Jurisdiction-dependent: privacy consent, biometric rules, fiscal retention, and statutory payroll remain open until jurisdictions are named.
