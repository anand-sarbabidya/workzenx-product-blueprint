# MOD-056 Reporting services

Status: Tranche 2 draft. Not implementation-ready.
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-056 Reporting services
- Business purpose: Produce business-scoped and authorized consolidated reports.
- Problems addressed: Business reports and consolidated reports.
- Target industries and users: Business managers and parent-level managers.
- Functional scope: Business reports and consolidated reports.
- Out-of-scope items: A reporting architecture decision. Technical architecture, pricing, and implementation are also out of scope.
- Standalone product applicability: Shared service. Not a standalone business product.
- Integrated ecosystem applicability: Modules supply the business records.

## Submodule inventory

- [SUB-0080 Reporting services operations](submodules/SUB-0080-reporting-services-operations.md)

Draft workflow: WF-00042.

## Dependencies and standalone operation

- Minimum shared services: identity, roles, tenant and business context, module activation, notifications, and audit.
- Import and export are required where the module accepts external records or must return results.
- Reporting is required for operational review inside the permitted business.
- Hotel PMS is not required.
- Purchase of another business module is not required merely because a minimum person record is needed.
- MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Jurisdiction, privacy, retention, and security requirements remain open. This draft is not approved for implementation.
