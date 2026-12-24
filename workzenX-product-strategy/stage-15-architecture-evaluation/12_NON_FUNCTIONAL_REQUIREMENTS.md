# Non-functional requirements

Date: 2026-12-24
Status: Proposed architecture requirements. Previously published performance numbers remain untested.

The current stakeholder register is `decision-package/UPDATED_NON_FUNCTIONAL_REQUIREMENT_REGISTER.md`. That register adds scalability, tenant growth, and evolution requirements. It does not approve a capacity target or record a measured result.

| Area | Requirement | Status |
| --- | --- | --- |
| Isolation | A caller cannot read or change another tenant's record by changing an identifier. | Required by the functional baseline |
| Authorization | Hidden controls are not authorization. The server repeats the five checks. | Required |
| Audit consistency | A state change and its audit record commit or fail together. | Required |
| Idempotency | A repeated accepted command with the same key creates one result. | Required for retryable commands |
| Recovery | A refused command leaves the prior state. A failed worker job remains retryable. | Required |
| Availability of history | Deactivation stops new work and keeps authorized history readable. | Required; retention period open |
| Offline | Only supported mobile actions may queue. Server state wins. | Required; supported action list still needs confirmation |
| Reporting scope | A report uses the caller's authorized scope. | Required; MBD-008 open |
| Performance | Numeric latency and volume targets are not treated as proven. | Untested |
| Observability | Request identifier, audit, and failed-job visibility. | Proposed |
| Backup and restore | Restore must preserve tenant boundaries. | Proposed; physical design not selected |

These requirements constrain architecture. They do not approve capacity, hosting, or a service level.
