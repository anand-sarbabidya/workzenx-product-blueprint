# Production development roadmap

Date: 2026-12-24
Status: Proposed sequencing. Not an implementation authorization.

The long-term canonical scope remains 10 domains, 59 modules, 86 submodules, and 443 features. Early releases sequence dependencies. They do not remove later modules from the product.

## Dependency order

```mermaid
flowchart TB
  R0[Release 0: platform foundation] --> R1[Release 1: configurable workspace]
  R1 --> R2[Release 2: standalone operating modules]
  R2 --> R3[Release 3: integrated operational journeys]
  R3 --> R4[Release 4: remaining canonical modules]
  R4 --> R5[Release 5: later industry expansion]
```

## Release 0 — platform foundation

Build identity, roles, tenant and organization, catalog, entitlement, audit, and the application boundary. Notifications, import, export, reporting, integration, payment integration, and mobile access follow as shared services. Activation must refuse a module whose required platform dependency is missing.

This release cannot start until stakeholders approve the architecture and AR-DEC-004. The 16 architecture-blocking platform features need named permissions and API operations before those operations can be implemented as authorized commands.

## Release 1 — configurable workspace

Tenant provisioning, company and legal entity setup as separate records, business and location setup, invitations, memberships, empty workspace, optional templates, and module activation. MBD-001 through MBD-003 and MBD-007 through MBD-010 remain visible. The product must not hard-code a prototype refusal as permanent policy.

## Release 2 — standalone operating modules

Modules that can operate with the platform and their own fallbacks come next: attendance, tasks, procurement, facility requests, room and reservation operations, and restaurant operations where their required dependencies are met. Attendance may keep a minimum employee record when MOD-029 is inactive. Tasks may run without configurable workflow. Checkout does not require folio.

Payroll stays later because WFM-DEC-008 is jurisdiction-dependent.

## Release 3 — integrated journeys

Add the optional handoffs: housekeeping inspection, folio when purchased, inventory after receipt, projects with tasks, workflow runtime for modules that use MOD-025, and hotel front desk with housekeeping. Open hospitality decisions stay open. Inspection PASS does not set a room Ready while HRS-DEC-003 is open.

## Release 4 — remaining canonical modules

Distribution, guest relationships, outlets beyond the first restaurant slice, finance, business intelligence, specialist operations, recruitment, learning, assets, and the remaining research-backlog modules. Each module is implemented only after its unnamed permissions, fields, APIs, and lifecycle states that block that module are closed.

## Release 5 — later industry expansion

New industries add catalog entries, templates, and module records. They reuse the same platform services. They do not require a second product.

## What the first release does not do

The first release does not reduce the canonical catalog. Modules that are not in the first release remain in scope and remain blocked where their specifications are incomplete.
