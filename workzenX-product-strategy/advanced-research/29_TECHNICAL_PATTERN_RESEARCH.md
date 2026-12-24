# Technical pattern research

Date: 2026-12-24
Status: Proposed technical direction for review. Not proven in a workzenX implementation and not stakeholder-approved.
Evidence identifiers are in [27_TECHNICAL_RESEARCH_EVIDENCE_REGISTER.md](27_TECHNICAL_RESEARCH_EVIDENCE_REGISTER.md).

Each pattern uses the same sequence: problem, industry approach, evidence, alternatives, trade-offs, recommended approach, modules, failure and recovery, validation, outstanding decisions.

## 1. Multi-tenant isolation

Problem: one platform serves many customers, and one customer may operate several businesses.
Industry approach: establish tenant context from the authenticated identity before any tenant-owned read or write. Treat a client-supplied tenant identifier as a selector only.
Evidence: TR-SRC-001, TR-SRC-003, original PDF rule never to trust client `com_id`.
Alternatives: shared database with tenant key; database per tenant; stamp per tenant group.
Trade-offs: shared storage is cheaper and needs stronger query isolation. Separate databases isolate restore and noisy neighbors at higher operational cost.
Recommended approach: every operational record carries the tenant boundary. Authorization checks membership before the record is read. Business isolation remains provisional while MBD-005 is open.
Modules: MOD-050, MOD-048, and every operational module.
Failure and recovery: a cross-tenant identifier returns 403 or 404 without revealing the other tenant's record. The attempt is audited.
Validation: a user of tenant A cannot read or update a record of tenant B by changing an identifier.
Outstanding: MBD-001, MBD-005, physical isolation model.

## 2. Modular enterprise application architecture

Problem: customers need different operating modules without rewriting the platform.
Industry approach: shared platform services, with business modules owning their operational records.
Evidence: TR-SRC-015, Stage 7 dependency map.
Alternatives: one monolith with feature flags only; fully separate applications per module.
Trade-offs: shared services reduce duplicate identity and audit. Separate applications isolate failure and complicate one login.
Recommended approach: platform services for identity, roles, organization, configuration, workflow, notifications, integration, audit, and reporting. Business modules own their records and call those services.
Modules: MOD-048 through MOD-059 as platform services; business modules remain the record owners.
Failure and recovery: an inactive optional module does not block a standalone module that has its minimum records.
Outstanding: deployment topology and AR-DEC-004.

## 3. Configuration-driven SaaS applications

Problem: tenant setup, templates, and module activation must change behavior without a code release for each customer.
Industry approach: publish a catalog, entitle the customer, then activate configuration in the customer workspace. Keep draft templates separate from the live workspace.
Evidence: TR-SRC-015, solution builder specification.
Alternatives: hard-coded editions; unrestricted customer scripting.
Trade-offs: editions are simpler to sell and harder to fit mixed businesses. Unrestricted scripting is flexible and difficult to authorize.
Recommended approach: catalog publication, commercial entitlement, template, activation, and customer configuration remain separate records.
Modules: MOD-057, MOD-050, MOD-025.
Failure and recovery: activation fails if a required dependency or entitlement is missing. The previous live configuration remains active.
Validation: a role cannot use a module that is entitled but not activated.
Outstanding: PX-DEC-004, PX-DEC-005, MBD-009.

## 4. Metadata-driven forms and lists

Problem: ordinary screens need consistent fields, validation, search, and permission without a separate handwritten form for every customer setting.
Industry approach: a form or list contract declares fields, types, required rules, conditions, and the server endpoint. The server repeats validation.
Evidence: original PDF metadata conventions; TR-SRC-013.
Alternatives: fully handwritten screens; runtime schema with no server contract.
Trade-offs: metadata speeds ordinary CRUD. Workflow actions still need dedicated screens because a status dropdown can bypass state rules.
Recommended approach: preserve the original form and list conventions. Machine-readable examples are proposed contracts. Workflow actions stay outside ordinary edit forms.
Modules: MOD-057 and each owning module.
Failure and recovery: invalid metadata is rejected before publication. A client that omits a required field receives 422.
Validation: the same required and conditional rules fail on the server when the client is bypassed.
Outstanding: AR-DEC-004 for the historical JSON implementation convention.

## 5. Scoped identity and authorization

Problem: a role name alone does not say which site, team, or record the actor may touch.
Industry approach: authenticate the person, then authorize the action and the object on every request. Deny by default.
Evidence: TR-SRC-003, TR-SRC-004, five controls from the access blueprint.
Alternatives: role-only RBAC; attribute rules with no named permission codes.
Trade-offs: role-only checks are easy to explain and leak across sites. Attribute rules are precise and harder to audit if unnamed.
Recommended approach: keep the PDF permission code and data scope, and keep entitlement, activation, membership, and role as separate checks. The server enforces all of them.
Modules: MOD-048, MOD-049, MOD-050.
Failure and recovery: missing permission returns 403. The interface hides the action, and the server still refuses it.
Validation: the same user with SITE scope cannot open another site's record.
Outstanding: AR-DEC-003, identity provider, MFA method.

## 6. Commercial entitlement enforcement

Problem: a customer must not operate a module the commercial agreement does not include.
Industry approach: entitlement is checked before role permission. A later grant cannot repair a missing entitlement.
Evidence: TR-SRC-015, SEB-PRN-002 and SEB-PRN-003.
Alternatives: entitlement only at login; entitlement only in billing.
Trade-offs: login-only checks miss later API calls. Billing-only checks do not protect operational screens.
Recommended approach: every operational request checks entitlement, account activation, workspace membership, module activation, and permission with scope.
Modules: MOD-057, MOD-048, MOD-049.
Failure and recovery: the refusal names the failed control in the audit record. The user sees a safe access message.
Validation: an entitled module that is not activated remains unavailable.
Outstanding: commercial package design is not part of this research.

## 7. Workflow execution and versioning

Problem: an in-flight cleaning, correction, or approval must not change meaning when the definition changes.
Industry approach: a running instance stays on the definition version it started with. New instances use the latest published version unless an explicit migration is approved.
Evidence: TR-SRC-012, canonical workflow WF-00017.
Alternatives: always run the latest definition; copy the definition into each instance.
Trade-offs: latest-only is simpler and can invalidate an in-flight approval. Copying every definition is durable and heavy.
Recommended approach: publish workflow versions. Running instances keep their version. Migration is an audited administrative action, not an automatic rewrite.
Modules: MOD-025 and the owning operational module.
Failure and recovery: an action that is invalid for the instance version returns 409. The user refreshes the current state.
Validation: publishing version 2 does not change the allowed actions of an instance started on version 1.
Outstanding: workflow engine selection.

## 8. Transaction consistency

Problem: a business change, its audit record, and its outbound event must not diverge.
Industry approach: commit the business record and an outbox record together. Publish the event after commit.
Evidence: TR-SRC-005, original PDF rule to write audit after success and publish after commit.
Alternatives: publish inside the request before commit; dual write without an outbox.
Trade-offs: publish-before-commit can announce a change that later rolls back. Dual write can lose the event if the process stops between writes.
Recommended approach: one transaction owns the business change and the outbox row. Audit is written for the successful transaction. The event publisher reads the outbox.
Modules: all operational modules, MOD-053, MOD-054.
Failure and recovery: if publication fails, the business record remains committed and the outbox row stays pending for retry.
Validation: a rolled-back action produces no audit success row and no outbound event.
Outstanding: database and broker selection.

## 9. Reliable asynchronous event processing

Problem: notifications, integrations, and reports must continue after the user request ends.
Industry approach: accept the command, persist the work, process it asynchronously, and record success or failure.
Evidence: TR-SRC-005, TR-SRC-008.
Alternatives: do all work inside the user request; fire-and-forget with no stored work item.
Trade-offs: synchronous work is easier to explain and fails the user when a downstream system is slow. Unstored work cannot be recovered.
Recommended approach: user-facing commands return after the local transaction. Downstream delivery is a stored work item with attempt history.
Modules: MOD-052, MOD-054, MOD-056.
Failure and recovery: failed work remains visible for retry. It does not silently become success.
Validation: stopping the worker after commit leaves a recoverable pending item.
Outstanding: queue product and retention of attempt logs.

## 10. Idempotency and concurrency

Problem: mobile retries and double clicks can create duplicate clocks, invitations, or webhook registrations.
Industry approach: the client sends an idempotency key. The server stores the first result and rejects reuse with a different payload. Concurrent updates use a version or state check.
Evidence: TR-SRC-006, TR-SRC-007, original 409 rule.
Alternatives: natural keys only; client-side disable of the button only.
Trade-offs: natural keys help some creates and do not cover every action. Button disable does not stop a retried request.
Recommended approach: retryable operational actions require an idempotency key. A stale state or version returns 409. The client refreshes authoritative state before retry.
Modules: MOD-031, MOD-048, MOD-054, and other action endpoints.
Failure and recovery: the same key and same payload return the original result. The same key and different payload returns 409.
Validation: two identical clock retries create one clock event.
Outstanding: key expiry period. The IETF draft allows the resource to define expiry.

## 11. Integration security and recovery

Problem: outbound webhooks and inbound connectors can leak secrets or call unsafe destinations.
Industry approach: sign deliveries, verify signatures, restrict destination URLs, retry transient failures, and stop on terminal failures.
Evidence: TR-SRC-008, TR-SRC-009, TR-SRC-010.
Alternatives: unsigned webhooks; allow any URL the administrator types.
Trade-offs: unsigned delivery is easy and forgeable. Unrestricted URLs enable server-side request forgery.
Recommended approach: HTTPS only, signing secret shown once and stored protected, destination allowlisting or private-address blocking, retry with backoff, dead-letter after the policy limit, and no redirect following.
Modules: MOD-054.
Failure and recovery: 429 honors Retry-After. Repeated failure moves the delivery to dead-letter. An administrator can replay after the cause is fixed. Replay uses the original event identifier.
Validation: a private or redirected destination is refused. A replay does not create a second business event.
Outstanding: exact retry schedule.

## 12. Offline-first synchronization

Problem: clock, cleaning, and work-order actions may occur with weak connectivity.
Industry approach: keep a local record of supported actions, mark them pending, and synchronize later. The server remains authoritative.
Evidence: TR-SRC-011, original offline UX state.
Alternatives: block every action while offline; accept last-write-wins for every field.
Trade-offs: blocking is safe and stops floor work. Last-write-wins can erase a supervisor correction.
Recommended approach: queue only supported actions. Preserve the idempotency key. Show Pending Sync. On conflict, keep the server state and ask the user to review. Do not apply last-write-wins to attendance corrections or approvals.
Modules: MOD-059, MOD-031, MOD-006, MOD-027, MOD-023.
Failure and recovery: a rejected sync stays visible with the server reason. The local action is not shown as completed.
Validation: an offline clock retry does not create a second event after reconnect.
Outstanding: which actions are offline-capable, and the mobile stack under AR-DEC-004.

## 13. Enterprise reporting and observability

Problem: operators need scoped metrics, and engineers need to explain a failed request.
Industry approach: reports use the same authorization scope as the operational screen. Telemetry records traces, metrics, and logs for one request.
Evidence: TR-SRC-014, reporting catalog.
Alternatives: unrestricted export; logs without a request identifier.
Trade-offs: unrestricted export breaks isolation. Uncorrelated logs slow recovery.
Recommended approach: drill-down and export follow the actor scope and are audited. Each request carries a request identifier into logs and audit. Metric formulas that the PDF does not define remain proposed.
Modules: MOD-056, MOD-053.
Failure and recovery: a report failure does not change operational records. The failed export is audited.
Validation: a site manager report contains no other site's rows.
Outstanding: SLA formulas, grace rules, and MBD-008 consolidated reporting.

## 14. Extensible module and submodule activation

Problem: a business must be able to start with one module and add others later without rewriting existing records.
Industry approach: check dependencies before activation, and keep historical records when a module is later deactivated.
Evidence: TR-SRC-015, SEB-PRN-008 and SEB-PRN-014.
Alternatives: activate the whole catalog; delete records when a module is turned off.
Trade-offs: full catalog activation is simple and forces unused modules. Deletion destroys audit history.
Recommended approach: activate a module or submodule only when entitlement, dependency, and publication checks pass. Deactivation stops new actions and preserves history.
Modules: MOD-057 and the activated business module.
Failure and recovery: a failed activation leaves the previous activation set unchanged.
Validation: attendance can operate without payroll. Deactivating tasks does not delete existing tasks.
Outstanding: MBD-009 for business-level versus tenant-level activation.
