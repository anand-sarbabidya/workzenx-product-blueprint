# Stage 16 detailed engineering design execution plan

Date: 2026-12-24
Status: Plan only. Detailed design has not started. Not authorized to implement.

This plan prepares Stage 16. It does not produce the physical schema, completed API contracts, or production code. Those outputs start only after stakeholders accept this plan and decide the approval items in `04_APPROVAL_REQUIREMENTS.md`.

Architecture and the technology stack remain recommendations until explicitly approved. Where a design choice depends on an unapproved decision, the Stage 16 output will record the dependency and keep alternatives visible.

## Design sequence

```mermaid
flowchart TB
  Plan[Execution plan and approval requirements] --> Gate{Stakeholder response}
  Gate -->|return| Plan
  Gate -->|accept plan| Design[Detailed engineering design]
  Design --> R0[Release 0 design priority]
  Design --> R1[Release 1 design priority]
  Design --> Later[Later releases remain in the long-term catalog]
  R0 --> ImplGate[Implementation readiness gate]
  R1 --> ImplGate
  ImplGate --> Stop[Stop before production implementation]
```

## Work packages

Each package produces structured documentation and technical diagrams only. No package changes the Stage 14A specification or the Stage 13 prototype.

| Order | Work package | Design output | Depends on |
| --- | --- | --- | --- |
| 1 | Physical database design and ER diagrams | Physical schema proposal, keys, indexes, and ER diagrams for platform records first | Decisions 2, 3, 4, 11, and 14 |
| 2 | Entity relationships and data dictionaries | Entity ownership, relationships, field dictionary, and the proposed 188 structuring-artifact resolutions | Decisions 2, 3, and 8; WFM-DEC-002 for employee minimum fields |
| 3 | Complete API contracts | Request, response, validation, authorization, idempotency, version, and error contracts. Proposed operation identifiers are inputs, not finished schemas. | Decisions 4, 8, and 10; approved permissions for the release |
| 4 | Multi-tenant and multi-business isolation | Server context, query predicates, business switching, and isolation tests | Decisions 2, 3, 4, and 14; MBD-001 through MBD-005 |
| 5 | Authentication and authorization architecture | Sign-in, invitation, activation, session, five access controls, permission catalog, and data scope | Decisions 4 and 12; AR-DEC-003 |
| 6 | Commercial entitlement and module activation | Catalog publication, tenant entitlement, business activation, submodule activation, and dependency refusal | Decisions 5 and 8; MBD-009 |
| 7 | Configurable solution and workspace builder | Empty workspace, management-system selection, template selection, and the separation of configuration from activation | Decisions 6 and 7; MBD-007, MBD-010, PX-DEC-006 |
| 8 | Shared workflow engine design | Definition versions, instance execution, approvals, and the rule that module state stays with the module | Decision 9; MBD-006 |
| 9 | Backend and frontend module boundaries | Module interfaces, ownership, dependency contracts, and client boundaries for web and mobile | Decisions 1, 8, and 12 |
| 10 | Event-driven integration and background jobs | Outbox, domain events, webhooks, queues, retries, and job visibility | Decisions 10, 11, and 13 |
| 11 | Security, auditing, and recovery | Secret handling, denial audit, backup, restore, and history retention rules that do not invent a retention period | Decisions 11 and 12; AR-DEC-006, GAP-0003, GAP-0020 |
| 12 | Infrastructure and deployment architecture | Application instances, workers, environments, object storage, and observability | Decisions 1, 12, and 13 |
| 13 | Horizontal scalability and future evolution | Stateless scale now, and the conditions for later extraction, partitioning, and regional deployment | Decisions 13, 14, and 15 |
| 14 | Testing and measurable performance objectives | Isolation, authorization, and recovery tests now; numeric objectives only after workload inputs are confirmed | Decision 15 and the non-functional requirement register |
| 15 | Release-wise implementation backlog | Backlog for Release 0 through later releases, retaining all 443 features | Release priority and the unresolved specification limitations |

## Priority inside Stage 16

Design Release 0 and Release 1 before later operational modules. The priority scope is listed in `05_RELEASE_0_AND_1_PRIORITY.md`:

- SaaS configuration
- Platform administration
- Tenant and company setup
- User invitation and activation
- Business and workspace creation
- Workspace template selection
- Management system selection
- Module and submodule activation
- Roles and permissions
- Operational readiness

Later modules stay in the catalog. Their detailed contracts are sequenced after the foundation design, and they remain blocked where permissions, fields, APIs, or lifecycle names are still unapproved.

## Rules for the design stage

- Preserve canonical identifiers.
- Do not regenerate the functional specification.
- Do not treat a proposed API identifier as a completed schema.
- Do not invent jurisdiction formulas, retention periods, or workload numbers.
- Do not select the stack in a design document. If a physical type or framework detail is required, mark it conditional on AR-DEC-004.
- Label every design recommendation unapproved until stakeholders accept it.
- Stop before production implementation.

## Exit from Stage 16

Stage 16 is complete when the 15 work packages have reviewable design outputs, the Release 0 and Release 1 backlog is traceable to canonical features, and the implementation readiness gate lists the remaining approvals. Completion of design is not authorization to implement.
