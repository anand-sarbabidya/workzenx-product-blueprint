# Security, isolation, and audit architecture

Date: 2026-12-24
Status: Proposed. Not approved.

## Isolation

Tenant isolation is mandatory. Business isolation is the provisional operating rule while MBD-005 is open. A request for another tenant's record returns 403 or 404 without revealing that record. The attempt is audited.

Query enforcement belongs on the server. A shared database recommendation is acceptable only with that enforcement. Database-per-tenant remains an alternative if a later requirement needs separate restore or regulatory separation.

```mermaid
flowchart LR
  Request[Incoming request] --> Authn[Authenticate]
  Authn --> Scope[Derive tenant and business]
  Scope --> Controls[Five access controls]
  Controls --> Query[Apply tenant and business predicates]
  Query --> Record[Return only authorized records]
  Controls -->|fail| Refuse[403 and audit]
```

## Secrets and sessions

Secrets are never returned after issue. Sign-in secrets are not written to audit payloads. Webhook signing secrets are shown once. Session context is server-side. Card-data handling remains GAP-0003 and is not designed as an approved payment-storage model.

## Audit

A successful state change writes an audit record in the same transaction. The record includes actor, business, target record, action, prior state, new state, and time. If the audit record cannot be stored, the business change fails.

A denied attempt is audited. A query does not change operational state.

Audit export permission remains AR-DEC-006. Retention remains GAP-0020 and PX-DEC-007.

## Observability

Each request carries an identifier into logs and audit. Operational logs do not replace the audit record. Metrics and traces are proposed operational controls. They are not a substitute for authorization.
