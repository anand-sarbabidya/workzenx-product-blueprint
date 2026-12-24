# Executive architecture decision package

Date: 2026-12-24
Status: Prepared for stakeholder decision. Every recommendation in this package is unapproved.

The independent review accepted the Stage 15 architecture evaluation and the research-driven refinement as suitable for stakeholder architecture approval. That acceptance is not approval of the proposed architecture, the technology stack, or the business decisions.

This package does not restart research, regenerate the functional specification, or authorize production implementation. Supporting evidence is the completed research already cited in `refinement/RECOMMENDED_STAKEHOLDER_DECISION_REGISTER.md` and `audit-export/RESEARCH_REFERENCE_INDEX.md`.

## How to read each decision

Each decision states the recommended option, the alternatives, the industrial research that supports the recommendation, the business and technical implications, the risks, and the approval still required. A recommended option remains a recommendation until stakeholders approve it.

## 1. Modular monolith with background workers

- Decision: ADR-15-001, with the scalability and evolution path in `ENTERPRISE_SCALABILITY_ARCHITECTURE.md` and `MODULAR_MONOLITH_TO_HYBRID_EVOLUTION_PLAN.md`.
- Recommended option: Keep platform services and business modules in one horizontally scalable modular monolith. Run background workers for work that must continue after the request commits. Treat this as the initial deployment. Allow later hybrid evolution and selective service extraction without redesigning module ownership.
- Alternatives: Deploy each module as a separate service from the start. Split selected modules into separate services and keep the rest together.
- Supporting industrial research: Cross-module journeys must keep one committed business change and its audit record. The completed technical direction recommended logical service boundaries without requiring a separate deployment for each boundary. Shared storage, database per tenant, and sharding remain later placement alternatives.
- Business implications: A hotel, restaurant, or workforce journey can complete as one product action. Growth in tenants, businesses, attendance, POS, reservations, integrations, and reporting can be met first by adding application instances and workers.
- Technical implications: Application instances are stateless. Sessions are shared. Workers scale separately. Module interfaces, events, and transaction boundaries stay explicit so a selected capability can be extracted later.
- Risks: A module that ignores its ownership boundary will be harder to split later. Workers that write business state without the same checks can bypass authorization. Treating the first deployment as a permanent limit would block later scale.
- Approval required: Yes. This choice is unapproved. Numeric capacity targets remain unset until workloads are confirmed.

## 2. Tenant and business isolation model

- Decision: ADR-15-002, with MBD-001 and MBD-005 still open.
- Recommended option: Treat the tenant as the customer isolation and membership boundary. Store tenant and business keys on operational records. Derive tenant and business context on the server. Keep operational masters business-owned until a sharing rule is approved.
- Alternatives: A separate database for each tenant. Tenant-wide shared master data by default. Treating a client-submitted business identifier as authority.
- Supporting industrial research: monday.com accounts, Salesforce organizations, and Okta organizations are isolation boundaries with different legal meanings. PX-SOL-002 and SEB-OPP-006 keep tenant, company, and business distinct. Connected systems keep ownership of their records. SEB-OPP-010.
- Business implications: One customer can operate several businesses without reading another customer's records. Sharing a customer or employee across businesses remains a later decision.
- Technical implications: Every query applies tenant and business predicates. A shared database is acceptable only with that enforcement. A separate database remains available if restore or regulatory separation later requires it.
- Risks: A missing predicate exposes another tenant or business. A later legal meaning of tenant may require a migration.
- Approval required: Yes. MBD-001 and MBD-005 remain unapproved.

## 3. Multi-business organizational hierarchy

- Decision: MBD-002, MBD-003, and AR-DEC-003.
- Recommended option: Use tenant, business, and location. Keep legal entity as a separate record that a business may link to. Do not require a deeper parent hierarchy yet.
- Alternatives: Treat the business as the legal entity. Require a parent-company hierarchy now. Treat a property or brand as the business.
- Supporting industrial research: Odoo separates company and branch. A NetSuite subsidiary carries legal identity. A property is often a location rather than the legal entity. PX-SRC-003 and PX-SRC-015.
- Business implications: A hotel and a restaurant can belong to one tenant and still keep separate operational records and, where needed, a shared legal entity.
- Technical implications: MOD-050 stores distinct tenant, business, location, and legal-entity records. COMPANY scope is not enforced as business scope while AR-DEC-003 is open.
- Risks: Setup screens can still confuse business and legal entity. Later subsidiary reporting may need an optional parent link.
- Approval required: Yes. These decisions are unapproved.

## 4. Separate business memberships and roles

- Decision: MBD-004.
- Recommended option: Alternative A. A person may belong to more than one business. Membership and role are stored separately for each business. A role in one business does not apply in another. Cross-business administration requires an explicit grant.
- Alternatives: Alternative B refuses a second business membership. A single tenant-wide role applies in every business.
- Supporting industrial research: Workforce and platform products commonly attach a person to more than one operating unit with separate roles. The workzenX product statement allows several businesses in one tenant. PX-SOL-004.
- Business implications: The same person can manage one business and work in another with a different role.
- Technical implications: Switching business rebinds server authorization. Employment does not grant product access. A temporary prototype refusal is not permanent policy.
- Risks: A role can leak if the server does not rebind context. Approving Alternative B would block the multi-business operating model.
- Approval required: Yes. Alternative A is recommended and unapproved. Alternative B remains available.

## 5. Business-level module activation

- Decision: MBD-009. HRS-DEC-009 is the same activation question.
- Recommended option: Tenant entitlement is the commercial ceiling. Each business activates its own modules. Activation is refused, and the missing module is named, when a mandatory dependency is inactive.
- Alternatives: Activate modules once for the whole tenant. Activate modules only as a commercial package.
- Supporting industrial research: Entitlement and activation are separate records. PX-SOL-001 and PX-SOL-010.
- Business implications: A hotel and a restaurant in one tenant can run different modules.
- Technical implications: Activation is a business record owned through MOD-057. Submodule activation follows the parent module. Deactivation stops new work and keeps authorized history readable.
- Risks: A later tenant-wide commercial bundle may need an additional packaging rule on top of business activation.
- Approval required: Yes. MBD-009 is unapproved.

## 6. Configurable solution and workspace builder

- Decision: Configurable-platform direction, with PX-DEC-006 still open for template content.
- Recommended option: An administrator selects entitled modules for one business. An empty workspace is valid. Publication, entitlement, and activation stay separate. Changing a screen control does not activate a module.
- Alternatives: Sell a fixed industry edition. Activate a module by turning on a screen control.
- Supporting industrial research: Customers need one module without the full suite. SEB-OPP-005. Configuration preview stays separate from live activation. SEB-OPP-007.
- Business implications: A customer can start with no business module, or with attendance only, where the dependency baseline allows it.
- Technical implications: MOD-057 owns catalog publication, entitlement, and activation. Industry modules do not activate themselves.
- Risks: A builder can activate a module whose dependency is missing if the refusal does not name that dependency.
- Approval required: Yes. This direction is unapproved.

## 7. Optional industry templates

- Decision: MBD-007 and MBD-010.
- Recommended option: Industry templates are optional starting points. Platform templates and business templates may both exist. A template cannot activate an unentitled module. A live workspace changes only by an explicit upgrade.
- Alternatives: Require an industry default. Allow platform templates only.
- Supporting industrial research: Template products create a starting workspace and do not have to rewrite a live workspace. PX-SOL-006. Empty configuration is already a specified workzenX path.
- Business implications: A customer can use a template or configure an empty workspace.
- Technical implications: Template version and workspace instance stay separate records.
- Risks: A business template can copy another business configuration if scope is weak. A customer who starts empty may need guidance.
- Approval required: Yes. MBD-007 and MBD-010 are unapproved.

## 8. Shared platform and industry module boundaries

- Decision: Module-boundary recommendation. AR-DEC-005 remains a separate meetings decision.
- Recommended option: Shared platform services own identity, roles, organization, catalog, workflow execution, notification, audit, integration, import, export, reporting, payment connection, and localization. Each industry module owns its operational records.
- Alternatives: Let platform services own industry records. Let each module implement its own identity, audit, and activation.
- Supporting industrial research: Connected systems keep ownership of their records. SEB-OPP-010. The Stage 15 boundary design assigns each shared service a canonical module and names the records it must not own.
- Business implications: A module can be offered and operated on its own where the dependency baseline marks the other dependency optional.
- Technical implications: A related module reads a committed result. It does not take ownership of the source record. Hotel requests and facility requests remain separate.
- Risks: Blurring ownership makes history and permissions ambiguous. Meetings still have no approved canonical owner while AR-DEC-005 is open.
- Approval required: Yes. The boundary recommendation and AR-DEC-005 are unapproved.

## 9. Workflow runtime

- Decision: ADR-15-005 and MBD-006.
- Recommended option: MOD-025 defines workflows. MOD-051 executes instances. A running instance stays on the version it started with. Module business state stays with the module. A workflow instance stays inside one business.
- Alternatives: Use a status field as the transition. Embed a separate state machine in each module. Always apply the latest definition to work already in progress.
- Supporting industrial research: Workflow products version a definition and keep an in-progress run visible. PX-SOL-007.
- Business implications: Editing a workflow does not silently change work that has already started. Tasks can still operate without configurable workflow.
- Technical implications: An illegal transition returns a conflict and leaves the prior state. Inspection PASS does not set a room Ready while HRS-DEC-003 is open.
- Risks: A later cross-business workflow needs a grant model that is not designed while MBD-006 is open. Seventeen features still lack an approved lifecycle name.
- Approval required: Yes. ADR-15-005 and MBD-006 are unapproved.

## 10. API, event, and integration architecture

- Decision: ADR-15-006 and ADR-15-010.
- Recommended option: A server-authoritative resource API with explicit commands. A transactional outbox. Signed webhooks, retry, and a dead letter. A failed external call does not complete or rewrite the local business record.
- Alternatives: One operation for each screen. Publish an event inside the request before commit. Deliver webhooks without a signature.
- Supporting industrial research: Integration requirements keep local ownership when an external system fails. Stage 15 proposed operation identifiers for features whose functional API was unnamed. Those identifiers are backlog labels. They are not API schemas and not physical endpoints.
- Business implications: An operator can see a failed exchange and retry it. The local record stays in its last valid state.
- Technical implications: Commands carry an idempotency key and a version. Physical paths remain a later design task.
- Risks: Weak destination controls can turn a webhook into an uncontrolled outbound request. Treating a proposed identifier as a finished schema would skip request, response, and error design.
- Approval required: Yes. The API and integration conventions are unapproved.

## 11. Audit and data consistency model

- Decision: ADR-15-007, with AR-DEC-006, GAP-0020, and PX-DEC-007 still open.
- Recommended option: A state change, its audit record, and its outbox row commit together. If the audit record cannot be stored, the business change fails. History remains readable after deactivation. No retention period is invented.
- Alternatives: Keep only an operational log. Delete history when a module is removed or access is withdrawn.
- Supporting industrial research: Deactivation keeps history. PX-SOL-005 and SEB-OPP-009.
- Business implications: A reviewer can still see prior work after new activity stops.
- Technical implications: Audit export is proposed as a separate permission from audit view. That permission is unapproved.
- Risks: An undecided retention period blocks deletion design. A log-only model cannot prove the business change.
- Approval required: Yes. The consistency rule, audit export, and retention remain unapproved or undecided.

## 12. Technology stack recommendation

- Decision: AR-DEC-004 and ADR-15-011.
- Recommended option: Prefer Laravel for the backend, React and TypeScript for the web client, Flutter for mobile, and PostgreSQL for relational storage. This is a candidate for decision. It is not selected.
- Alternatives: A TypeScript backend. React Native. Another relational database that can store the same logical keys. The Stage 13 prototype stack is a web-client candidate only.
- Supporting industrial research: The original stakeholder specification names Laravel, React, TypeScript, Ant Design, and Flutter. No separate measured inventory of team skills is recorded. The prototype does not select the production stack.
- Business implications: The historical convention matches the audience named in the original specification. Approving it still requires the architecture decisions above.
- Technical implications: The chosen stack must support one transactional application, background workers, and tenant predicates. Physical schema is not approved.
- Risks: Selecting a stack before the architecture decisions would lock implementation to an unapproved design.
- Approval required: Yes. AR-DEC-004 remains open. See `RECOMMENDED_TECHNOLOGY_STACK_DECISION.md`.

## Scalability and evolution

The scalability documents in this package are part of the stakeholder decision. They recommend an initial scalable modular monolith and a controlled path through horizontal scaling, independent background workloads, selective extraction, later partitioning, and regional deployment when justified. They do not claim measured capacity. Workload inputs and numeric objectives remain open in `CAPACITY_AND_WORKLOAD_MODEL.md`.

## Decisions this package does not close

MBD-001 through MBD-010, HRS-DEC-001 through HRS-DEC-012, WFM-DEC-001 through WFM-DEC-010, AR-DEC-001 through AR-DEC-006, GAP-0003, GAP-0018, GAP-0020, GAP-0022, PX-DEC-001 through PX-DEC-008, PX-LIM-006, and TD-007 remain open except where a row above records a recommendation that still needs approval.

Production implementation does not start from this package.
