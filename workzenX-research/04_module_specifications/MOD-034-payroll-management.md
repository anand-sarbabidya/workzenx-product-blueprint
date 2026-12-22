# MOD-034 Payroll management

Status: Tranche 2 draft. Not implementation-ready.
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-034 Payroll management
- Business purpose: Run regular, multi-location, and off-cycle payroll from configured inputs.
- Problems addressed: Location scope, time inputs, configured calculation, unresolved jurisdiction items, regular run, and off-cycle run.
- Target industries and users: Payroll administrators and reviewers.
- Functional scope: Location scope, time inputs, configured calculation, unresolved jurisdiction items, regular run, and off-cycle run.
- Out-of-scope items: Invented tax, contribution, or other statutory formulas. Technical architecture, pricing, and implementation are also out of scope.
- Standalone product applicability: Standalone candidate for payroll operation. Leave and attendance are optional when time is imported.
- Integrated ecosystem applicability: May consume attendance or leave exports when those modules are entitled.

## Submodule inventory

- [SUB-0052 Regular and multi-location payroll](submodules/SUB-0052-regular-and-multi-location-payroll.md)
- [SUB-0053 Off-cycle payroll](submodules/SUB-0053-off-cycle-payroll.md)

Draft workflow: WF-00036.

## Dependencies and standalone operation

- Minimum shared services: identity, roles, tenant and business context, module activation, notifications, and audit.
- Import and export are required where the module accepts external records or must return results.
- Reporting is required for operational review inside the permitted business.
- Hotel PMS is not required.
- Purchase of another business module is not required merely because a minimum person record is needed.
- Standalone clarification: Payroll can run from imported time when attendance is not purchased. Jurisdiction-specific tax, contribution, and statutory formulas remain unresolved and are not invented. This draft does not prove commercial standalone viability.
- MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Jurisdiction, privacy, retention, and security requirements remain open. This draft is not approved for implementation.
