# Architecture readiness assessment

Date: 2026-12-24
Status: Assessment for consolidated review. No architecture is approved.
Technical direction reused: `workzenX-product-strategy/advanced-research/WORKZENX_TECHNICAL_DIRECTION_V1.md`.

## What is ready for architecture review

- Functional module boundaries and owned records.
- Standalone fallbacks and dependency register DEP-0001 through DEP-0095.
- Proposed API and integration contracts, including idempotency, conflict, and failure behavior.
- Authorization controls and negative scenarios.
- Proposed non-functional targets, clearly unmeasured.
- Logical data requirements without a physical schema.

## What architecture must still decide

| Topic | Why it blocks build | Current treatment |
| --- | --- | --- |
| Technology stack | AR-DEC-004 is open | Historical conventions preserved, not approved |
| Identity and sessions | Factor method and session mechanism unselected | Functional account states specified |
| Physical database | No schema approved | Logical entities only |
| Tenant isolation mechanism | Shared database versus stronger isolation unselected | Server-derived tenant context required |
| Deployment and recovery | Hosting, backup frequency, and recovery objectives unselected | Capabilities required, figures not approved |
| Background jobs | Import, export, webhook, and report jobs need a mechanism | Functional requirement only |
| Payment and card data | GAP-0003 open | Provider contract specified without card-data rules |
| Jurisdiction services | WFM-DEC-008, GAP-0018, GAP-0020 open | No statutory or compliance claim |

## Proposed logical shape for review

Clients collect input and display server state. The application boundary authenticates the caller, binds tenant and business context, and enforces entitlement, activation, membership, permission, and scope. Platform services own shared controls. Business modules own operational records. Asynchronous workers publish committed events. This shape does not choose a monolith, service split, or hosting product.

## Readiness conclusion

The specification package is ready for architecture review. It is not ready for production implementation. Stage 15 is not started.
