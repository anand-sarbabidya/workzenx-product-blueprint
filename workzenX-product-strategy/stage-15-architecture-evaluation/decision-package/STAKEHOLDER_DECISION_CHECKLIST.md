# Stakeholder decision checklist

Date: 2026-12-24
Status: Awaiting decision. Every row is unapproved.

Record approve, reject, or return with a named alternative. Independent review acceptance does not mark any row approved.

## Architecture decisions

| ID | Decision | Recommended option | Alternatives | Approval |
| --- | --- | --- | --- | --- |
| 1 | Application shape | Horizontally scalable modular monolith with background workers, and a later path to hybrid architecture and selective extraction | Microservices for every module from the start; hybrid service split | Required |
| 13 | Scalability and evolution | Stateless instances, shared sessions, separate workers, and later extraction only when justified | Permanent single-instance deployment; mandatory microservices for every module | Required |
| 14 | Tenant data growth | Shared database first; replicas, partitioning, sharding, or a dedicated database only when justified | Database per tenant from the start; sharding before workloads are confirmed | Required |
| 15 | Capacity objectives | Confirm workload inputs before numeric targets; do not treat untested targets as achieved | Adopt numeric service levels before workloads are confirmed | Required |
| 2 | Tenant and business isolation | Tenant boundary, server-derived context, business keys, business-owned masters | Database per tenant; tenant-wide shared masters | Required |
| 3 | Organizational hierarchy | Tenant, business, and location; legal entity separate | Business equals legal entity; deeper hierarchy now | Required |
| 4 | Memberships and roles | Alternative A: separate membership and role in each business | Alternative B: refuse a second membership; one tenant-wide role | Required |
| 5 | Module activation | Tenant entitlement and business-level activation | Tenant-wide activation; package-only activation | Required |
| 6 | Solution and workspace builder | Select entitled modules; empty workspace valid | Fixed industry edition; activation by screen control | Required |
| 7 | Industry templates | Optional templates; explicit live upgrade | Required industry defaults; platform templates only | Required |
| 8 | Module boundaries | Platform services own shared services; modules own operational records | Platform owns industry records; each module owns its own identity and audit | Required |
| 9 | Workflow runtime | Versioned shared runtime; instance stays in one business | Status field; embedded module state machines; always use the latest definition | Required |
| 10 | API, events, and integration | Explicit commands, transactional outbox, signed webhooks | Screen operations; publish inside the request; unsigned delivery | Required |
| 11 | Audit and consistency | Same-transaction audit and outbox; retain history | Log only; delete history on deactivation | Required |
| 12 | Technology stack | Laravel, React, TypeScript, Flutter, and PostgreSQL as the preferred candidate | TypeScript backend; React Native; another relational database | Required |

## Related decisions required with the architecture

| ID | Recommended option | Alternatives | Approval |
| --- | --- | --- | --- |
| MBD-008 | Business reports by default; consolidated report only with a grant | Consolidated report without a grant | Required |
| AR-DEC-003 | Do not enforce COMPANY as business scope yet | Treat COMPANY as the current business | Required |
| AR-DEC-005 | Keep meetings outside facility and hotel-request ownership | Assign meetings to one of those modules | Required |
| AR-DEC-006 | Separate audit export from audit view | Reuse audit view for export | Required |
| GAP-0003 | Store a provider reference; do not store raw card data | Store card data in workzenX | Required |
| GAP-0020 | Retain history; do not invent a retention period | Delete history on deactivation | Required |
| PX-DEC-006 | Template content remains a later configuration decision | Fix template content now | Required |
| PX-DEC-007 | Authorized reviewers can read retained history after module removal | Hide or delete history after removal | Required |

## Requirements carried forward and still unresolved

These items are not closed by architecture approval. Recommendations already recorded elsewhere remain unapproved.

| ID | What remains open |
| --- | --- |
| MBD-001 through MBD-010 | Permanent multi-business policy |
| HRS-DEC-001 through HRS-DEC-008 | Hospitality operating rules, including room readiness, sellability, inspection, night audit, day close, stock reduction, waste ownership, and cross-business charges |
| HRS-DEC-009 | Same activation question as MBD-009 |
| HRS-DEC-010 through HRS-DEC-012 | Remaining hospitality decisions with no invented rule |
| WFM-DEC-002 | Minimum employee field list |
| WFM-DEC-004 | Leave and shift conflict default |
| WFM-DEC-005 | Payroll handoff while a blocking dispute is open |
| WFM-DEC-008 | Statutory payroll formulas |
| WFM-DEC-001, WFM-DEC-003, WFM-DEC-006, WFM-DEC-007, WFM-DEC-009, WFM-DEC-010 | Remaining workforce decisions |
| AR-DEC-001, AR-DEC-002, AR-DEC-004 | Remaining architecture and stack decisions |
| GAP-0018 | Workforce leave, holiday, biometric, and contractor rules are incompletely covered. Some feature records also cite this gap where a document rule was not specified. No rule is invented. |
| GAP-0022 | Specialist legal or regulatory verification before any compliance claim |
| PX-LIM-006 | Proposed elapsed-time calculation, not a verified formula |
| PX-DEC-001, PX-DEC-002, PX-DEC-003, PX-DEC-004, PX-DEC-005, PX-DEC-008 | Remaining platform decisions, including suspension behavior |
| TD-007 | Supported offline actions |
| Specification limitations | 280 unnamed permissions, 280 unnamed functional API operations, 73 unnamed field lists, 17 missing lifecycle names, and the remaining unspecified field types |
| API identifiers | Proposed operation identifiers are not completed API schemas |

## Scalability documents for this decision

- `ENTERPRISE_SCALABILITY_ARCHITECTURE.md`
- `CAPACITY_AND_WORKLOAD_MODEL.md`
- `PERFORMANCE_AND_LOAD_TEST_STRATEGY.md`
- `TENANT_SCALING_AND_ISOLATION_STRATEGY.md`
- `MODULAR_MONOLITH_TO_HYBRID_EVOLUTION_PLAN.md`
- `UPDATED_NON_FUNCTIONAL_REQUIREMENT_REGISTER.md`

## Outcome requested

Approve the recommended options, reject an option and name the alternative, or return this package. Final architecture selection and production implementation wait for that decision.
