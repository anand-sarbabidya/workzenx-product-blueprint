# Technical research evidence register

Date: 2026-12-24
Status: Focused technical evidence for architecture review. Not stakeholder approval.
This tranche did not restart competitor research.

| ID | Source | What it supports | Limit |
| --- | --- | --- | --- |
| TR-SRC-001 | Microsoft Azure Architecture Center, SaaS and multitenant solution architecture, https://learn.microsoft.com/en-us/azure/architecture/guide/saas-multitenant-solution-architecture/ | Shared components still require tenant isolation | Azure deployment models are not a workzenX hosting decision |
| TR-SRC-002 | Microsoft Azure Architecture Center, storage and data in multitenant solutions, https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/approaches/storage-data | Shared store, database per tenant, and sharding are alternatives with different isolation and cost | Physical storage is not chosen |
| TR-SRC-003 | OWASP Multi Tenant Security Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html | Tenant context comes from the authenticated principal. A client tenant identifier is a selector, not authorization | Cheat sheet guidance, not a product certification |
| TR-SRC-004 | OWASP Authorization Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html | Deny by default and least privilege | Does not define workzenX roles |
| TR-SRC-005 | Microsoft transactional outbox guidance, https://learn.microsoft.com/en-us/azure/architecture/databases/guide/transactional-outbox-cosmos | Business write and event record can commit together; a worker publishes afterward | Product example, not a required database |
| TR-SRC-006 | IETF draft-ietf-httpapi-idempotency-key-header-09, https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ | Client idempotency key, payload fingerprint, and expiry | Internet-Draft, not a final RFC |
| TR-SRC-007 | Stripe idempotent requests, https://docs.stripe.com/api/idempotent_requests | Retry with the same key returns the stored result; different parameters are rejected | Vendor API practice |
| TR-SRC-008 | CNCF CloudEvents HTTP webhook, https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/http-webhook.md | HTTPS POST delivery, no redirect following, 429 with Retry-After, 410 for retired targets | CloudEvents does not define the full retry policy |
| TR-SRC-009 | GitHub webhook signature guidance, AR-SRC-001 and AR-SRC-002 | HMAC signature over the payload | Vendor header names are examples |
| TR-SRC-010 | OWASP SSRF prevention, AR-SRC-004 | Integration and webhook URLs need destination controls | Guidance only |
| TR-SRC-011 | Android offline-first architecture, https://developer.android.com/topic/architecture/data-layer/offline-first | Local source of truth, queued writes, later synchronization | Android guidance. Flutter is not approved by this citation |
| TR-SRC-012 | Camunda 8 process versioning, https://docs.camunda.io/docs/components/best-practices/operations/versioning-process-definitions/ | Running instances stay on the version they started; new instances use the latest version unless migrated | Workflow engine is not chosen |
| TR-SRC-013 | JSON Schema 2020-12 validation, https://json-schema.org/draft/2020-12/json-schema-validation | Machine-readable field type, required, and constraint checks | workzenX metadata may use this vocabulary. It is not a chosen framework |
| TR-SRC-014 | OpenTelemetry observability primer, https://opentelemetry.io/docs/concepts/observability-primer/ | Traces, metrics, and logs correlated by request | Observability vendor is not chosen |
| TR-SRC-015 | Strategic enterprise benchmark principles SEB-PRN-001 through SEB-PRN-014 | Microsoft, Google, and SAP separate tenant, entitlement, activation, membership, and role | Vendor admin screens are not adopted |
| TR-SRC-016 | Microsoft Graph session revocation, AR-SRC-005 | Privileged response includes session revocation | Mechanism remains undecided |

No source in this register proves a workzenX design or grants implementation authority.
