# Management system technical assessment

Date: 2026-12-24
Status: Cross-industry technical assessment for consolidated review.
Stage 13 is not started. The historical canonical baseline is unchanged.

The product scope is the canonical catalog: 10 domains, 59 modules, 86 submodules, and 443 features. Demonstration workspace names and fictional records do not define or limit that scope.

The detailed status of every module and assessment dimension is in [CROSS_INDUSTRY_TECHNICAL_COVERAGE_MATRIX.csv](CROSS_INDUSTRY_TECHNICAL_COVERAGE_MATRIX.csv). Each canonical module is assessed for business objectives, actors, hierarchy, rules, workflows, data ownership, screens and fields, permissions, APIs, handoffs, standalone operation, configuration, failure recovery, reporting, technical dependencies, and acceptance criteria. This assessment reuses the module drafts, Stage 7 dependency map, and the advanced technical specifications. No new competitor study was performed.

## How to read the status

| Status | Meaning |
| --- | --- |
| Fully specified | The dimension is specified at the level claimed. In this matrix, only the canonical module and submodule hierarchy meets that test. |
| Partially specified | A draft or priority contract exists, and material detail is still incomplete. |
| Deferred | Research or implementation detail was previously deferred and remains deferred. |
| Further technical investigation | The draft does not yet support a technical contract. |

No management system is technically complete for production development.

The matrix has 944 rows: 59 modules and 12 shared platform services, each assessed on 16 dimensions. Of those rows, 59 are fully specified, and those 59 are the canonical hierarchy rows. 621 are partially specified, 260 require further technical investigation, and 4 are deferred. The deferred rows belong to asset-management rules, workflows, data ownership, and acceptance.

## Named management systems

### Hospitality Management

Modules: MOD-001 through MOD-006, and MOD-026.
Objective: run a lodging stay from reservation through checkout, cleaning, inspection, and room release.
Actors: reservation, front desk, housekeeping, and property roles in the draft specifications.
Rules: checkout can proceed without folio settlement when folio is inactive. Check-in needs a reservation or walk-in context and an assignable room. Housekeeping can use a minimum room list when room management is inactive. Inspection PASS and room Ready remain separate while HRS-DEC-003 is open.
Journey coverage: the priority technical journeys now describe cleaning, inspection, and the open release rule. Reservation, arrival, check-in, stay, and checkout remain draft workflows without developer field contracts.
Standalone: reservations and housekeeping are standalone candidates. Front desk and folio are dependent components. Hotel property management coordinates only the lodging modules that are activated.
Status: partially specified. Screen, API, and stay-entity contracts need further technical investigation except for the housekeeping activities already tabulated.

### Restaurant Management

Modules: MOD-017 and MOD-019.
Objective: operate outlet service, tables, kitchen tickets, and dining visits beyond the register.
Rules: a restaurant may operate without hotel modules. If point of sale is inactive, the kitchen ticket remains and settlement stays pending.
Journey coverage: restaurant end-to-end operation opens service, seats a table, sends a kitchen ticket, and marks it prepared. Settlement is a point-of-sale workflow. Inventory issue and count are inventory workflows. A named restaurant daily-close workflow is not in the canonical catalog. Field and API contracts are not written.
Standalone: point of sale is a viable standalone candidate. Restaurant management remains a candidate requiring additional evidence, while its draft still allows outlet service without hotel modules.
Status: partially specified, with further technical investigation for screens, data contracts, daily close, and recovery.

### Project Management and Task Management

Modules: MOD-024 and MOD-023.
Objective: plan delivery and complete assigned work.
Rules: basic tasks run when configurable workflow is inactive. A project can use a minimum work record when tasks are inactive. Tasks do not require attendance history.
Journey coverage: task assignment and execution have priority field and proposed API detail. Project creation, review, and verification remain draft specifications.
Status: task execution is partially specified at developer level. Project management needs further technical investigation for screens, entities, and APIs.

### Human Resource, Attendance, Scheduling, Leave, and Payroll

Modules: MOD-029, MOD-030, MOD-031, MOD-032, MOD-033, MOD-034, MOD-035.
Objective: employ people, schedule work, record time, manage leave, and prepare pay.
Rules: attendance can use a minimum local employee record when HR is inactive. Leave approval remains stored when scheduling is inactive. Shifts can be published when leave is inactive. Payroll may import time when attendance is inactive. Statutory payroll formulas are not invented. Jurisdiction remains unresolved.
Journey coverage: employee registration, clock, correction, and approval have priority technical detail. Schedule publication and payroll handoff remain draft, and the handoff is blocked by open workforce decisions.
Status: attendance is the most specified workforce module and is still only partially specified for production. Payroll calculation needs further technical investigation. Recruitment and learning need additional evidence.

### Inventory and Procurement

Modules: MOD-042 and MOD-041.
Objective: request, order, receive, store, consume, and reconcile stock.
Rules: receipt confirmation alone does not change stock. Inventory can operate without procurement. Procurement can record a receipt without increasing stock when inventory is inactive.
Journey coverage: procurement and inventory drafts include requisition, receipt, stock issue, transfer, count, and variance workflows. The deferred-functionality register still marks transfer, consumption, and reconciliation as evidence-dependent. Confirmation of a purchase order does not change stock. Receipt increases stock only when inventory is active.
Status: partially specified functionally. Technical entity, field, and API contracts need further investigation.

### Point of Sale

Module: MOD-018.
Objective: take outlet orders and payments.
Rules: a standalone check can record local payment when payment management is inactive. A failed payment keeps the check open. Hotel room charge requires an in-house stay and remains subject to HRS-DEC-008.
Status: partially specified. Settlement recovery is identified. Field and API contracts need further technical investigation.

### Asset Management

Module: MOD-028.
Objective: register assets used by operations.
Status: deferred for the asset register lifecycle. Scan and meter fields are specified in the facility contracts and remain required while MOD-028 is deferred. Maintenance can record an asset identity on a work order without the asset register. Those scan requirements are not treated as completed asset-management research.

### Facility and Maintenance Management

Module: MOD-027.
Objective: triage requests, assign work, execute, verify, and close.
Rules: a maintenance request can be entered directly when housekeeping is inactive. Parts can be recorded without reducing stock when inventory is inactive. Asset register is optional.
Journey coverage: the priority technical journey specifies request, triage, work order, assignment, execution, verification, and closure at developer level for the original activities. Preventive maintenance remains a draft submodule.
Status: partially specified.

### Accounting and Financial Management

Modules: MOD-036 through MOD-040.
Objective: record accounting documents, expenses, budgets, payments, and performance.
Rules: folio, POS, and procurement links are optional. Budget variance can remain unavailable when actuals are absent. Provider capture is separate from the business payment record.
Status: partially specified as drafts. Payables, cash, reconciliation, tax, and multi-currency remain evidence-dependent. Technical investigation is still required.

### Customer Relationship Management

Modules: MOD-013 through MOD-016.
Objective: hold customer records and related loyalty, communication, and feedback.
Rules: profiles are business-scoped while MBD-005 is open. Loyalty, communication, and feedback can store a local reference when CRM is inactive.
Status: CRM profile operation is a standalone candidate and only partially specified. Loyalty, communication, and feedback need additional evidence.

### Configurable Workflow Management

Module: MOD-025, executed through MOD-051.
Objective: design, version, and run configurable workflows.
Rules: published execution requires the shared workflow service. A running instance keeps the version it started with.
Status: partially specified. The shared runtime pattern is proposed. Designer screens and tenant-specific workflow configuration need further technical investigation.

### Other canonical management systems

These remain in scope even though they were not named in the illustrative list:

- Distribution and revenue: MOD-007 through MOD-012.
- Spa, golf, and events: MOD-020 through MOD-022.
- Specialist operations: MOD-043 through MOD-047.

Each has a draft module specification and canonical hierarchy. Most need further technical investigation before developer contracts can be written. Casino hospitality integration remains limited by inaccessible source evidence. Channel publication can stay pending when the integration gateway is inactive. Direct booking can keep a request pending when reservations are inactive.

## Shared platform

MOD-048 through MOD-059 are shared services, not separate industry products. Their coverage is assessed in the matrix and in the shared capability map. They must not be duplicated per management system.

## Priority journeys and standalone alternatives

The representative journeys are assessed in [CROSS_INDUSTRY_WORKFLOW_AND_DEPENDENCY_MAP.md](CROSS_INDUSTRY_WORKFLOW_AND_DEPENDENCY_MAP.md). They are examples. They are not mandatory sequences for every customer.

A customer may operate one eligible module when its minimum records and required platform services exist. Optional connected modules stay inactive unless the customer selects them.
