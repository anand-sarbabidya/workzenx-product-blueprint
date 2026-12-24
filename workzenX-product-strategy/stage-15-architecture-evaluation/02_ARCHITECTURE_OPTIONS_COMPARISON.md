# Architecture options comparison

Date: 2026-12-24
Status: Recommendation for stakeholder review. Not approved.

Scores are relative judgments for this product: 1 is weaker, 5 is stronger. They are not measurements.

## Application shape

| Criterion | Modular monolith | Microservices | Hybrid |
| --- | --- | --- | --- |
| Development effort | 4 | 2 | 3 |
| Fit with undocumented team size | 4 | 2 | 3 |
| Maintainability at current scope | 4 | 2 | 3 |
| Security and isolation | 4 | 4 | 4 |
| Operational complexity | 4 | 2 | 3 |
| Cost | 4 | 2 | 3 |
| Scalability | 3 | 5 | 4 |
| Extensibility | 4 | 4 | 4 |
| Cross-module dependencies | 5 | 2 | 3 |

The canonical journeys cross module boundaries and require a committed audit record with the business change. A modular monolith keeps that transaction local. Microservices would add network failure and distributed recovery before the product has an approved physical design. Hybrid is the later option: keep the transactional core together, and run workers for outbox publication, webhooks, notifications, exports, and long reports.

**Recommendation:** modular monolith for the transactional platform and business modules, plus separate background workers. This is not a microservices approval.

## Other option areas

| Area | Options considered | Recommendation | Why |
| --- | --- | --- | --- |
| Tenant data | Shared database with tenant and business keys; database per tenant; schema per tenant | Shared database with mandatory tenant and business predicates | Lower operating cost. Isolation depends on server checks, which the functional rules already require. Database per tenant remains the alternative if restore or regulatory separation is later required. |
| Identity | Application-managed identity; external identity provider | Application membership and authorization records, with an external identity provider allowed later | Business membership, roles, and scopes are product records. An external provider may authenticate the person and must not become the authority for business scope. |
| Module architecture | Feature flags only; separately deployed module apps; in-process modules with activation records | In-process modules, published catalog, entitlement, and activation | Independent subscription is a commercial and activation rule, not a requirement for separate deployment. |
| Workflow | Status field only; embedded state machine per module; shared versioned workflow runtime | Shared runtime, with module-owned business state | MOD-025 and MOD-051 already separate definition from execution. |
| Integration | Synchronous calls only; events after commit; dual write | Transactional outbox, then events and signed webhooks | A failed publish must not undo a committed business record, and a publish must not precede commit. |
| Background work | Request thread; worker queue | Worker queue | Exports, webhooks, notification delivery, and payroll calculation exceed a request. |
| Audit | Log file only; same-transaction audit record | Same-transaction audit record plus operational logs | The functional rule blocks the business change if the audit record cannot be stored. |
| Reporting | Live query on operational tables; read model | Business-scoped operational queries first; read model later for heavy reports | MBD-008 is open. Consolidated reporting must not bypass isolation. |
| Mobile offline | Online only; queue supported actions | Queue only supported actions; server state wins | Corrections and approvals are not last-write-wins. |
| API | Operation per screen; resource API with explicit commands | Resource API plus explicit command operations | Workflow actions are not ordinary field edits. |
| Deployment | Single host; modular monolith plus workers; service mesh | One application deployment and worker deployment, with environment separation | Matches the recommended application shape. |

Existing team capabilities are not recorded as a measured inventory. The historical stakeholder convention names Laravel, React, TypeScript, Ant Design, and Flutter. The Stage 13 prototype uses Next.js, React, and TypeScript. Neither fact selects the production stack. See the technology recommendation.
