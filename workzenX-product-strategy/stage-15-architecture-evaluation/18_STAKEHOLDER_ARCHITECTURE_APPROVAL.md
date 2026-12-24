# Stakeholder architecture approval document

Date: 2026-12-24
Status: Awaiting consolidated stakeholder approval. Not approved.

## What is being submitted

Stage 14A is conditionally accepted for architecture evaluation. This package evaluates the production architecture. It does not declare functional completion, architecture approval, or production implementation.

## Recommended architecture

- Modular monolith for transactional platform and business modules, plus background workers.
- Shared relational storage with tenant and business keys, subject to server isolation checks.
- Application-managed membership, roles, and scopes.
- In-process modules controlled by catalog, entitlement, and activation.
- Shared versioned workflow runtime, with module-owned business state.
- Transactional outbox, signed webhooks, and worker jobs.
- Same-transaction audit.
- Business-scoped reporting until MBD-008 is decided.
- Offline queue only for supported actions.
- Technology stack remains open under AR-DEC-004. Historical Laravel, React, TypeScript, Ant Design, and Flutter conventions are candidates. The Stage 13 prototype stack is not a production decision.

## Decisions requested

Stakeholders are asked to approve, reject, or return each of the following:

1. Application shape in ADR-15-001.
2. Tenant data placement in ADR-15-002.
3. Identity and authorization direction in ADR-15-003, including AR-DEC-003.
4. Module architecture in ADR-15-004.
5. Workflow runtime in ADR-15-005.
6. Event and integration pattern in ADR-15-006.
7. Audit recording in ADR-15-007, with AR-DEC-006 still separate.
8. Reporting direction in ADR-15-008, with MBD-008 still separate.
9. Mobile offline direction in ADR-15-009.
10. API conventions in ADR-15-010.
11. Technology recommendation in ADR-15-011 and AR-DEC-004.
12. Multi-business treatment in ADR-15-012, without silently approving MBD-001 through MBD-010.

## Items that remain open even if the architecture is approved

- 280 unnamed permissions.
- 280 unnamed functional API operations.
- 73 unnamed field lists.
- 17 missing lifecycle names.
- 1081 field records with unspecified data types.
- Jurisdiction formulas, including WFM-DEC-008.
- Retention, card-data handling, SLA calculation, and meeting ownership.

## Requested outcome

Approve the architecture for later production planning, return it with required changes, or reject a recommended choice and name the alternative. Implementation must not start from this document alone.
