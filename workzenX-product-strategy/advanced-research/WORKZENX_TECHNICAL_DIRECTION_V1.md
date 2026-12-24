# workzenX technical direction V1

Date: 2026-12-24
Status: Recommended technical direction for consolidated review.
This document does not approve a technology stack, a database, or implementation.
Stage 13 is not started.

The examples in this direction are not the product boundary. Cross-industry coverage for the canonical catalog is assessed in [MANAGEMENT_SYSTEM_TECHNICAL_ASSESSMENT.md](MANAGEMENT_SYSTEM_TECHNICAL_ASSESSMENT.md). Fictional demonstration workspaces do not limit which management systems a customer may configure.

Supporting research: [29_TECHNICAL_PATTERN_RESEARCH.md](29_TECHNICAL_PATTERN_RESEARCH.md). Decisions: [28_TECHNICAL_DECISION_AND_TRADEOFF_REGISTER.md](28_TECHNICAL_DECISION_AND_TRADEOFF_REGISTER.md).

## Recommended logical architecture

workzenX is one configurable operating platform. The logical shape is:

1. Clients: web and mobile. They collect input and display server state. They are not the authority for tenant, permission, or workflow state.
2. Application boundary: authenticates the caller, binds tenant and business context, and enforces the five access controls plus the PDF permission code and data scope.
3. Platform services: identity, roles, organization, configuration and activation, workflow, notifications, integration, audit, reporting, import and export, and localization or mobile access.
4. Business modules: each owning module keeps its operational records and calls platform services for shared controls.
5. Asynchronous workers: publish committed events, deliver webhooks, and run exports.

This is a logical architecture. It does not choose a monolith, a service split, or a hosting product.

## Module and platform service boundaries

Platform services do not own hotel rooms, attendance events, tasks, or work orders. Those records stay with MOD-002, MOD-031, MOD-023, and MOD-027. Housekeeping owns cleaning and inspection records in MOD-006. Facility service requests in this specification belong to MOD-027, not to hotel request module MOD-026.

Internal meetings still have no canonical module. AR-DEC-005 remains open.

An inactive optional module does not remove the minimum records a standalone module needs. Attendance can operate without scheduling or payroll.

## Data ownership and isolation

The tenant is the customer isolation boundary used by the original guide, pending MBD-001. Company, legal entity, business, site, and workspace stay distinct while MBD-001 through MBD-003 are open.

The server derives tenant context from the authenticated session or API client. A client-submitted company identifier is not authorization.

Business-level isolation is the provisional rule. Cross-business membership and shared master data remain MBD-004 and MBD-005. Consolidated reporting requires an explicit grant. MBD-008 remains open.

The recommended starting isolation model is a tenant identifier on operational records plus server membership checks. Database-per-tenant remains an alternative if a later compliance or restore requirement needs it. No physical model is selected.

## Configuration and activation

Publication, commercial entitlement, account activation, workspace membership, module activation, and role permission remain separate. A later control cannot repair an earlier failure.

A template is applied only when it is published and its modules are entitled. A submodule activates only with its module. Deactivation stops new actions and keeps history.

MBD-009 remains open for whether activation is tenant-level, business-level, or both.

## Authorization enforcement

Every operational request checks, in order:

1. Commercial entitlement.
2. Account activation.
3. Workspace membership.
4. Module activation.
5. Permission code and data scope.

The check is repeated for the target record. Hiding a control is not authorization. `*.approve` does not grant execution permission.

COMPANY scope meaning remains AR-DEC-003.

## Integration and event processing

A successful business transaction writes its audit record and an outbox record together. Events publish after commit. If publication fails, the business record stays committed and the outbox row remains pending.

Webhook delivery uses HTTPS, a signing secret stored protected and shown once, destination controls, retry with backoff, and dead-letter. Redirects are not followed. Replay keeps the original event identifier.

External systems that are inactive do not rewrite local operational state as success.

## Workflow execution

Operational state changes use explicit actions. A status dropdown is not a workflow transition.

A running workflow instance stays on the definition version it started with. New instances use the latest published version. Migration is an audited action.

Inspection PASS and room Ready remain separate while HRS-DEC-003 is open. Work-order completion does not restore room sellability.

## Web and mobile interaction contracts

Web uses role-aware navigation, lists, detail pages, and dedicated decision panels. Mobile uses dedicated workflow screens for clock, cleaning, inspection, work order, and scan.

Ordinary forms and lists follow the original metadata conventions. Machine-readable examples are in [contracts/](contracts/). Workflow actions stay outside ordinary edit forms.

Offline clients may queue only supported actions, show Pending Sync, and reuse the idempotency key. The server remains authoritative. Corrections and approvals are not resolved by last-write-wins.

The historical PDF stack — Laravel, React, Ant Design, and Flutter — remains a historical convention. It is not approved by this document. AR-DEC-004 remains open.

## Reliability and recovery

- Retryable actions require an idempotency key.
- Concurrent or stale updates return 409. The client refreshes authoritative state.
- Validation returns 422. Authorization returns 403.
- Failed webhook or integration work stays visible for recovery.
- Each request carries an identifier into logs and audit.
- Proposed performance numbers in the enterprise requirements remain untested.

## Technical risks

- COMPANY scope and tenant meaning are still undecided, so authorization tests cannot be final.
- Facility and hotel request capabilities can be confused if hotel feature identifiers are reused. The corrected traceability register removes those two mappings.
- Offline conflict handling can corrupt attendance if last-write-wins is applied.
- Webhook destinations can become a server-side request path if URL controls are weak.
- Workflow definition changes can alter in-flight approvals if instances are not version-pinned.
- Report formulas for lateness, SLA, and turnaround are still evidence-incomplete.

## Architecture alternatives and trade-offs

The alternatives are recorded in the technical decision register. The main trade-offs are shared versus isolated storage, role-only versus scoped permission checks, latest-workflow versus version-pinned instances, and synchronous versus outbox event publication.

## Recommended decisions

For architecture review, the recommended directions are TD-001 through TD-008 and TD-010. TD-009 recommends that the stack remain undecided until AR-DEC-004 is answered.

These recommendations are not approvals.

## Decisions requiring stakeholder approval

- AR-DEC-001 minutes and action-item fields.
- AR-DEC-002 lost-and-found ownership.
- AR-DEC-003 COMPANY scope meaning.
- AR-DEC-004 technology stack.
- AR-DEC-005 internal meeting ownership.
- AR-DEC-006 audit export permission.
- HRS-DEC-003 inspection PASS and room release.
- MBD-001 through MBD-010, including activation level and cross-business membership.
- WFM-DEC-002 minimum employee record.
- Offline action list and retention periods.
- Any production API design derived from the proposed contracts.
