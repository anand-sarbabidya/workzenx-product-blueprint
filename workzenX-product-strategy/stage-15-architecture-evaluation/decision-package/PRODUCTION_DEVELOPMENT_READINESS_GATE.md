# Production development readiness gate

Date: 2026-12-24
Status: Not ready. Waiting for stakeholder approval.

Production implementation does not start until the gate items below are approved. Independent review acceptance does not open this gate.

## Gate items

| Gate | Required before implementation | Current status |
| --- | --- | --- |
| Architecture decisions | Approve or replace the 12 decisions in the executive package | Unapproved |
| Related policy decisions | Decide MBD-001 through MBD-010, AR-DEC-003, AR-DEC-005, and AR-DEC-006 | Unapproved recommendations |
| Technology stack | Decide AR-DEC-004 | Unselected |
| Specification proposals for the release being built | Approve the permissions, API contracts, fields, and lifecycle names that release needs | Proposed only |
| API schemas | Complete request, response, validation, authorization, and error contracts. Proposed operation identifiers are not schemas. | Not completed |
| Structuring-artifact fields | Approve or correct the 188 proposed resolutions | Proposed; authoritative records unchanged |
| Workloads and numeric performance targets | Confirm expected workloads and operating conditions, then define measurable capacity targets | Workloads not confirmed; numeric targets not defined |
| Scalability and evolution path | Approve or replace the scalable modular monolith, tenant scaling path, and hybrid evolution plan | Unapproved |
| Non-functional requirement register | Review `UPDATED_NON_FUNCTIONAL_REQUIREMENT_REGISTER.md` | Proposed; nothing measured |
| Jurisdiction, identity documents, and retention | Leave formulas, document rules, and retention periods undecided until the responsible decision is made | Open |

## Release priorities

The long-term catalog remains 10 domains, 59 modules, 86 submodules, and 443 canonical features. Release order sequences dependencies. It does not remove later features from the product.

### Release 0 — shared SaaS and authorization foundation

Identity, roles, tenant and organization records, catalog, entitlement, audit, and the five access controls. Notifications, import, export, reporting, integration, payment connection, and mobile access follow as shared services. Activation refuses a module whose required platform dependency is missing.

This release cannot start before architecture and stack approval. The 16 architecture-blocking platform features need approved permissions and completed API contracts before those operations can be implemented as authorized commands.

### Release 1 — company setup, user activation, workspace templates, configurable solution selection, and module activation

Company and legal-entity setup as separate records, business and location setup, invitation and user activation, workspace templates, configurable solution selection, and module activation. An empty workspace remains valid. Templates remain optional unless stakeholders decide otherwise. MBD-001 through MBD-003 and MBD-007 through MBD-010 stay visible. A prototype refusal is not permanent policy.

### Release 2 — standalone operational modules

Modules that can operate with the platform and their own fallbacks: attendance, tasks, procurement, facility requests, rooms, reservations, front desk, and restaurant operations where dependencies are met. Attendance may keep a minimum employee record when full HRM is inactive. Tasks may run without configurable workflow. Checkout does not require folio. Payroll waits for jurisdiction decisions.

### Release 3 — integrated cross-industry workflows

Optional handoffs among activated modules: housekeeping inspection, folio when purchased, inventory after receipt, projects with tasks, the workflow runtime, and front desk with housekeeping. Open hospitality decisions stay visible. Inspection PASS does not set a room Ready while HRS-DEC-003 is open.

### Later releases — remaining canonical management systems

Distribution, guest relationships, remaining outlets, finance, business intelligence, specialist operations, recruitment, learning, assets, and later industry expansion. Each module is implemented only after the permissions, fields, API contracts, and lifecycle states that block that module are approved. These systems remain in the catalog even when they are not in an early release.

## Stop condition

Stop after stakeholders approve, reject, or return this package. Do not select the final architecture, select the technology stack, or start production implementation before that decision.
