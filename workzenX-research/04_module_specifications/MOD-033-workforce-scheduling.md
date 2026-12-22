# MOD-033 Workforce scheduling

Status: Tranche 2 draft. Not implementation-ready.
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-033 Workforce scheduling
- Business purpose: Plan, forecast, publish, and assign shifts with business-specific policies.
- Problems addressed: Shift policy, draft schedule, publication, assignment, and labor forecast.
- Target industries and users: Schedulers, managers, and employees in different operating businesses.
- Functional scope: Shift policy, draft schedule, publication, assignment, and labor forecast.
- Out-of-scope items: Attendance clocking and payroll calculation. Technical architecture, pricing, and implementation are also out of scope.
- Standalone product applicability: Standalone candidate. Hotel PMS is not required.
- Integrated ecosystem applicability: Approved leave may appear when leave is entitled. Attendance may later consume a published shift.

## Submodule inventory

- [SUB-0050 Shift planning and publication](submodules/SUB-0050-shift-planning-and-publication.md)
- [SUB-0051 Labor forecast](submodules/SUB-0051-labor-forecast.md)

Draft workflow: WF-00033.

## Dependencies and standalone operation

- Minimum shared services: identity, roles, tenant and business context, module activation, notifications, and audit.
- Import and export are required where the module accepts external records or must return results.
- Reporting is required for operational review inside the permitted business.
- Hotel PMS is not required.
- Purchase of another business module is not required merely because a minimum person record is needed.
- Standalone clarification: Scheduling can draft, publish, and assign shifts without attendance, payroll, or Hotel PMS. Leave display is optional when leave is entitled. This draft does not prove commercial standalone viability.
- MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Jurisdiction, privacy, retention, and security requirements remain open. This draft is not approved for implementation.
