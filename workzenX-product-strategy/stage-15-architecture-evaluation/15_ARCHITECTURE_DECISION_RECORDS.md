# Architecture decision records

Date: 2026-12-24
Status: Recommendations for review. None is approved.

Each record separates the requirement that is already confirmed from the architecture choice that still needs a decision.

## ADR-15-001 Application shape

- Confirmed requirement: Cross-module journeys must keep business state and audit consistent.
- Recommended choice: Modular monolith for platform and business modules, plus background workers.
- Alternatives: Microservices. Hybrid split of selected modules into separate services.
- Stakeholder decision: Approve the application shape before implementation.
- Not a blocker for this evaluation: The logical boundaries can be reviewed without deploying services.

## ADR-15-002 Tenant data placement

- Confirmed requirement: Tenant isolation on every operational record. Server-derived context.
- Recommended choice: Shared database with tenant and business keys and mandatory server predicates.
- Alternatives: Database per tenant. Schema per tenant.
- Stakeholder decision: Approve the isolation model. Revisit if restore or regulatory separation requires separate databases.
- Architecture blocker: None for logical design. Physical schema is not approved.

## ADR-15-003 Identity and authorization

- Confirmed requirement: Five separate access controls. Permission code plus data scope. Client identifiers are not authorization.
- Recommended choice: Application membership and authorization records. An external identity provider may authenticate later.
- Alternatives: External provider as the source of business roles.
- Stakeholder decision: Confirm COMPANY scope under AR-DEC-003. Confirm MBD-004 Alternative A or Alternative B.
- Architecture blocker: AR-DEC-003 blocks final enforcement of COMPANY scope. It does not block the other scopes already specified.

## ADR-15-004 Configurable modules

- Confirmed requirement: Independent subscriptions, eligible submodule activation, mandatory platform services, dependency-aware activation, empty workspace.
- Recommended choice: In-process modules with catalog, entitlement, and activation records.
- Alternatives: Feature flags only. Separately deployed module applications.
- Stakeholder decision: MBD-007, MBD-009, MBD-010, and PX-DEC-006.
- Later implementation blocker: 16 platform features with unnamed permission or API cannot be implemented as authorized operations.

## ADR-15-005 Workflow runtime

- Confirmed requirement: MOD-025 defines workflows. MOD-051 executes them. A status field is not a transition. Module business state stays with the module.
- Recommended choice: Shared versioned runtime. Running instances stay on the starting version.
- Alternatives: Embedded state machine in each module. Always use the latest definition.
- Stakeholder decision: MBD-006 for any later cross-business workflow.
- Later implementation blocker: 17 features still lack a recorded lifecycle state name.

## ADR-15-006 Events and integration

- Confirmed requirement: A committed business change must not be lost or published before commit. External delivery must be recoverable.
- Recommended choice: Transactional outbox, signed webhooks, retry, and dead letter.
- Alternatives: Publish inside the request. Unsigned best-effort delivery.
- Stakeholder decision: Approve the integration pattern.
- Architecture blocker: None for the logical pattern.

## ADR-15-007 Audit

- Confirmed requirement: A state change is blocked if the audit record cannot be stored.
- Recommended choice: Same-transaction audit record, plus operational logs.
- Alternatives: Log file only.
- Stakeholder decision: AR-DEC-006 for audit export permission. GAP-0020 and PX-DEC-007 for retention.
- Architecture blocker: None for recording. Export and retention remain open.

## ADR-15-008 Reporting

- Confirmed requirement: Reports use the caller's authorized scope.
- Recommended choice: Business-scoped operational queries first. Read models later.
- Alternatives: Consolidated warehouse from the first release.
- Stakeholder decision: MBD-008.
- Architecture blocker: Consolidated reporting cannot be designed as approved behavior while MBD-008 is open.

## ADR-15-009 Mobile and offline

- Confirmed requirement: Server state is authoritative. Corrections and approvals are not silent overwrites.
- Recommended choice: Queue only supported actions and review conflicts.
- Alternatives: Online only. Last write wins.
- Stakeholder decision: Confirm the supported offline action list.
- Later implementation blocker: Mobile features without named permissions or APIs.

## ADR-15-010 API conventions

- Confirmed requirement: Server validation, explicit refusals, and history that is not silently replaced.
- Recommended choice: Resource API with explicit commands, shared error contracts, idempotency, and version checks.
- Alternatives: One operation per screen.
- Stakeholder decision: Approve the conventions. Physical endpoints remain a later design.
- Later implementation blocker: 280 unnamed functional API operations.

## ADR-15-011 Technology stack

- Confirmed requirement: The product needs a backend, web client, mobile client, relational data, background work, and audit.
- Recommended choice: See the technology recommendation. Laravel and React/TypeScript and Flutter remain candidates because they are the historical convention. They are not approved.
- Alternatives: TypeScript backend. React Native. Another relational database.
- Stakeholder decision: AR-DEC-004.
- Architecture blocker: AR-DEC-004 blocks implementation technology. It does not block this evaluation.

## ADR-15-012 Multi-business policy

- Confirmed requirement: A tenant may hold several businesses. Isolation remains required. Unapproved alternatives stay visible.
- Recommended choice: Support the data structures needed by Alternative A and the policy needed by Alternative B, and keep both unapproved.
- Alternatives: Approve Alternative A now. Approve Alternative B now.
- Stakeholder decision: MBD-001 through MBD-010.
- Architecture blocker: MBD-004, MBD-005, and MBD-008 block permanent multi-business policy. They do not block same-business logical design.

## Classification of remaining items

| Class | Items |
| --- | --- |
| Confirmed requirements | Tenant isolation, five access controls, module ownership, audit with the business change, canonical scope of 59 modules |
| Recommended architecture choices | ADR-15-001 through ADR-15-011 recommendations |
| Alternatives | Microservices, database per tenant, Alternative B membership refusal, historical stack as a non-binding candidate |
| Stakeholder decisions required | MBD-001 through MBD-010, HRS-DEC-001 through HRS-DEC-009, WFM-DEC-002, WFM-DEC-004, WFM-DEC-005, WFM-DEC-008, AR-DEC-001 through AR-DEC-006, PX-DEC-003, PX-DEC-006, PX-DEC-007 |
| Architecture blockers | AR-DEC-003 for COMPANY enforcement, AR-DEC-004 for stack approval, MBD-004, MBD-005, and MBD-008 for permanent multi-business policy |
| Later module implementation blockers | 280 unnamed permissions, 280 unnamed APIs, 73 unnamed field lists, 17 missing lifecycle names, 1081 unspecified field types, plus feature-specific open decisions |
| Jurisdiction-dependent requirements | WFM-DEC-008 and unresolved tax or fiscal rules. Localization records the obligation as unresolved. No formula is invented. |
