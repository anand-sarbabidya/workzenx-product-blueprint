# Detailed engineering design plan

Date: 2026-12-24
Status: Plan for the next engineering stage. Not started. Not authorized.

This plan begins only after stakeholders approve or replace the architecture decisions. It does not regenerate the Stage 14A functional specification. It does not treat proposed API operation identifiers as completed API schemas.

## Entry conditions

- Stakeholders have decided the architecture rows in `STAKEHOLDER_DECISION_CHECKLIST.md`, or have returned them with named alternatives.
- AR-DEC-004 is decided before production code is written against a stack.
- Unapproved recommendations stay labeled unapproved in the design outputs.
- The canonical catalog remains 10 domains, 59 modules, 86 submodules, and 443 features.

## 1. Physical database design

Produce a physical schema after the logical ownership rules are approved. The design work is:

- Map each approved logical entity to a table or an equivalent relational structure.
- Place tenant and business keys on every operational record.
- Keep module-owned tables separate. A platform service stores only the records named in the boundary design.
- Record stable identifiers, versions, and history rules.
- Do not collapse an unapproved MBD alternative into a default. If MBD-004 is still open, the schema must not make Alternative B the only possible membership model.
- Apply physical types only after the logical type is approved.
- Leave retention deletion out of the schema until GAP-0020 has a decided period.

Output: a physical schema proposal, still unapproved until reviewed.

## 2. Entity and relationship specifications

For each entity, specify the owner, keys, required relationships, optional relationships, and the history rule. Cross-module references are specified only where the dependency baseline allows them.

Platform entities already identified in the logical model include tenant, business, location, legal entity, user account, tenant membership, business membership, role assignment, module entitlement, module activation, workflow definition, workflow instance, audit record, and outbox event. Industry modules keep their own operational entities.

### Structuring-artifact field resolution

The refinement classified 188 of the canonical unnamed-type fields as structuring artifacts. Those artifacts came from input sentences. They are not business field names. The 188 proposals cover 161 features and 49 labels.

`STRUCTURING_ARTIFACT_RESOLUTION.csv` resolves each artifact by reading the feature input:

- Remove the leading conjunction or the `Inputs:` label.
- Keep the business field named in the source sentence.
- Assign a proposed logical type from that feature's input and acceptance text.
- Split `inputs_language_choice_and_requested_function` into `language_choice` and `requested_function`.
- Keep payroll calculation inputs as a configuration reference. Do not invent a statutory formula while WFM-DEC-008 is open.
- Keep `business_required_fields` as configuration-defined fields, not one column. The minimum employee list remains WFM-DEC-002.
- Treat a submitted business field as a named input. The server still derives authoritative business context.

These resolutions are proposed. The Stage 14A authoritative feature records are unchanged. The remaining unspecified field types stay open until detailed modeling reviews them.

## 3. Complete functional API contracts

Proposed identifiers such as `connect.endpoint.configure` or `data.export.create` are labels for unnamed operations. They are not schemas.

For each operation required by the release being designed, specify:

- Request fields, including required and optional fields.
- Response fields and the resulting record state.
- Validation rules and refusal conditions.
- Authorization: the five access controls, permission code, and data scope.
- Idempotency key and version check where the command can be retried.
- Error codes for missing permission, wrong business, stale version, and invalid input.
- Audit fields written with the accepted command.

A contract is incomplete if it names only an operation identifier. Physical URLs remain unselected until the API conventions are approved.

## 4. Permission catalog and authorization enforcement

Publish one permission catalog that preserves original codes and lists proposed codes separately. A proposed code is not approved merely because it appears in the refinement.

Enforcement design:

1. Commercial entitlement.
2. Account activation.
3. Business membership.
4. Module activation.
5. Permission code and data scope.

The server repeats all five checks. A hidden control is not authorization. A request cannot widen scope by submitting another tenant or business identifier. Failure returns a refusal, leaves the stored record unchanged, and writes a denial audit. COMPANY scope stays unenforced until AR-DEC-003 is decided.

## 5. Shared platform service contracts

Specify a contract for each shared service: identity, roles, organization, catalog and activation, workflow execution, notification, audit, integration, import and export, reporting, payment connection, and localization and mobile access.

Each contract names:

- The owning module.
- The records the service owns.
- The records the service must not own.
- The commands other modules may call.
- The failure result when the service is unavailable.

Industry modules keep operational ownership. Payment connection stores provider results. Folio and accounting ownership stay with their modules. Card data remains GAP-0003.

## 6. Workflow runtime design

Specify:

- Definition versions owned by MOD-025.
- Instance execution owned by MOD-051.
- Version pinning for a running instance.
- Legal transitions and the conflict result for an illegal transition.
- Approval as a separate permission from execution.
- The rule that module business state stays with the module.
- The rule that an instance stays inside one business while MBD-006 is open.

A module that does not use configurable workflow keeps its own explicit actions. A status field is not a transition.

## 7. Integration and background processing

Specify:

- Outbox publication after commit.
- Webhook signing, retry, and dead letter.
- Export, import, notification, and large-report jobs.
- The rule that a worker failure leaves the committed business record unchanged.
- Secret handling: a stored secret is not returned, except the one-time webhook secret display already required.
- Mobile queueing only for actions confirmed under TD-007. Until that list is confirmed, offline design stays limited to actions the specification already marks as supported.

## 8. Security and isolation verification

Verify:

- A changed identifier cannot read or change another tenant's record.
- A business report returns no other business's rows unless an approved grant names those businesses.
- Secrets and card data are not exposed.
- A denial is audited.
- Restore preserves tenant boundaries.
- A permission or membership change takes effect on the next server check.

## 9. Testing architecture

- Contract tests cover authorization, isolation, idempotency, version conflict, and audit failure.
- Journey tests cover a release only after the owning modules are in scope.
- UI tests do not replace server checks.
- Proposed acceptance criteria in the specification remain draft criteria until tests are executed.
- Performance tests follow `PERFORMANCE_AND_LOAD_TEST_STRATEGY.md`. They wait for confirmed workloads before judging a numeric objective. They do not start from invented volumes.
- Correctness under load fails the test if isolation, authorization, idempotency, or audit consistency fails.

## 10. Deployment and environment strategy

- Deploy the application and the workers separately.
- Design application instances as stateless and able to run behind a load balancer.
- Store session state in a shared server store. Re-derive tenant and business context on each request.
- Keep development, test, and production environments apart.
- Do not select a hosting vendor until AR-DEC-004 and the deployment decision are approved.
- Backup and restore are required. Frequency, retention, and recovery-time figures remain proposed until tested and approved.
- A restore must preserve tenant boundaries.
- Treat read replicas, partitioning, tenant sharding, dedicated tenant databases, and regional deployment as later options. The conditions are in `MODULAR_MONOLITH_TO_HYBRID_EVOLUTION_PLAN.md` and `TENANT_SCALING_AND_ISOLATION_STRATEGY.md`.

## 10A. Scalability design work

The detailed design must carry the scalability package into physical design:

- Stateless request handling and horizontal scale.
- Shared sessions, and later distributed cache that is not authoritative.
- Worker scaling and later workload-specific queues.
- Indexing for tenant and business predicates.
- Object storage with ownership metadata.
- Rate limits, job quotas, and noisy-neighbor checks.
- Module interfaces, dependency contracts, domain events, and transaction boundaries that allow selective extraction.
- Load-test cases from `PERFORMANCE_AND_LOAD_TEST_STRATEGY.md`.

Do not design every module as a separately deployed service. Do not claim a capacity result before a test records one.

## 11. Development backlog and release sequencing

The backlog follows `PRODUCTION_DEVELOPMENT_READINESS_GATE.md`:

- Release 0: shared SaaS and authorization foundation.
- Release 1: company setup, user activation, workspace templates, configurable solution selection, and module activation.
- Release 2: standalone operational modules.
- Release 3: integrated cross-industry workflows.
- Later releases: remaining canonical management systems.

Each release backlog item names the canonical feature, the owning module, the unresolved decisions that still block it, and whether its permission, API contract, fields, and lifecycle are approved. All 443 canonical features stay in the long-term catalog.

## Measurable non-functional requirements

Expected workloads and operating conditions are not confirmed. Concurrent users, employee-dataset size, attendance frequency, transaction volume, and report volume have not been supplied. Numeric latency, throughput, and capacity targets are not defined in this plan. Previously published performance numbers remain untested and unapproved.

The following requirements can be measured without a confirmed workload:

| Requirement | Measure |
| --- | --- |
| Tenant isolation | A request that changes a record identifier to another tenant's record returns no foreign record. |
| Business isolation | A business-scoped read or report returns no row owned by another business. |
| Authorization | A request missing any of the five access controls is refused and the stored record is unchanged. |
| Idempotency | A repeated accepted command with the same idempotency key creates one result. |
| Concurrency | A stale version returns a conflict and leaves the prior state. |
| Audit consistency | A state change and its audit record commit together, or both fail. |
| Recovery | A refused command leaves the prior state. A failed worker job remains visible and retryable. |
| History | After deactivation, an authorized reviewer can still read retained history. |
| Reporting scope | A report uses the caller's authorized scope. |
| Secret handling | A stored secret is not returned by a later read. |

Numeric performance targets are written only after stakeholders confirm expected workloads and operating conditions. Until then, isolation, authorization, audit, idempotency, and recovery remain the measurable requirements. The updated register is `UPDATED_NON_FUNCTIONAL_REQUIREMENT_REGISTER.md`. The workload inputs still required are listed in `CAPACITY_AND_WORKLOAD_MODEL.md`.

## Unresolved requirements carried forward

Carry forward MBD-001 through MBD-010, HRS-DEC-001 through HRS-DEC-012, WFM-DEC-001 through WFM-DEC-010, AR-DEC-001 through AR-DEC-006, GAP-0003, GAP-0018, GAP-0020, GAP-0022, PX-DEC-001 through PX-DEC-008, PX-LIM-006, TD-007, the 280 unnamed permissions, the 280 unnamed functional API operations, the 73 unnamed field lists, the 17 missing lifecycle names, and the remaining unspecified field types.

Do not invent jurisdiction formulas, identity-document rules, retention periods, or offline actions to close those items.
