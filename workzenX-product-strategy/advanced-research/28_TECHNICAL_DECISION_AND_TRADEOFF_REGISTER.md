# Technical decision and trade-off register

Date: 2026-12-24
Status: Recommendations for architecture review. None is stakeholder-approved.
The technology stack is not finalized.

| ID | Decision | Recommended direction | Alternative | Trade-off | Approval needed |
| --- | --- | --- | --- | --- | --- |
| TD-001 | Tenant isolation model | Tenant key on operational records, with server-side membership checks | Database per tenant | Shared storage needs stricter query enforcement. Separate databases cost more to operate | Architecture |
| TD-002 | Authorization model | Permission code plus data scope, after entitlement, activation, and membership | Role name only | Named codes are more work to administer and prevent cross-site role leakage | Stakeholder confirmation of COMPANY scope, AR-DEC-003 |
| TD-003 | Workflow versioning | Running instances stay on their starting version | Always use the latest definition | Version pinning preserves in-flight work and requires version administration | Architecture |
| TD-004 | Event publication | Transactional outbox, publish after commit | Publish inside the request | Outbox adds a worker and prevents lost or premature events | Architecture |
| TD-005 | Retry safety | Idempotency key on retryable actions | Rely on button disable | Keys require server storage and expiry | Architecture, including expiry |
| TD-006 | Webhook delivery | Signed HTTPS delivery, destination controls, retry, dead-letter | Unsigned best-effort POST | Signing and dead-letter add operational work and make recovery auditable | Architecture |
| TD-007 | Offline actions | Queue only supported actions; server state wins on conflict | Last write wins | Review on conflict is slower and protects corrections and approvals | Stakeholder confirmation of offline action list |
| TD-008 | Form contracts | Preserve metadata form and list conventions; server revalidates | Handwritten screens only | Metadata needs a published contract and still excludes workflow actions | AR-DEC-004 |
| TD-009 | Technology stack | Do not select Laravel, React, Flutter, or a database in this document | Adopt the historical PDF stack | Historical conventions remain available as a candidate, not an approval | AR-DEC-004 |
| TD-010 | Module activation level | Keep tenant and business activation distinct until decided | Activate once for the whole tenant | Separate activation fits mixed businesses and adds configuration | MBD-009 |

Open decisions already recorded remain open: MBD-001 through MBD-010, HRS-DEC-001 through HRS-DEC-012, WFM-DEC-001 through WFM-DEC-010, PX-DEC-001 through PX-DEC-008, GAP-0003, GAP-0018, GAP-0020, and AR-DEC-001 through AR-DEC-006.
