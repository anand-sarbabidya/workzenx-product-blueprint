# MOD-032 Leave management

Status: Tranche 2 draft. Not implementation-ready.
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-032 Leave management
- Business purpose: Request, balance, approve, and cancel leave for a business.
- Problems addressed: Leave policy, balances, requests, cancellation, schedule visibility, and approval.
- Target industries and users: Employees, leave administrators, and leave approvers.
- Functional scope: Leave policy, balances, requests, cancellation, schedule visibility, and approval.
- Out-of-scope items: Payroll calculation and statutory leave entitlements that are not yet evidenced. Technical architecture, pricing, and implementation are also out of scope.
- Standalone product applicability: Standalone candidate. Payroll is not required.
- Integrated ecosystem applicability: Approved leave may be exported later if payroll is entitled. Scheduling display is optional when scheduling context exists.

## Submodule inventory

- [SUB-0048 Leave requests and balances](submodules/SUB-0048-leave-requests-and-balances.md)
- [SUB-0049 Leave approval](submodules/SUB-0049-leave-approval.md)

Draft workflow: WF-00030.

## Dependencies and standalone operation

- Minimum shared services: identity, roles, tenant and business context, module activation, notifications, and audit.
- Import and export are required where the module accepts external records or must return results.
- Reporting is required for operational review inside the permitted business.
- Hotel PMS is not required.
- Purchase of another business module is not required merely because a minimum person record is needed.
- Standalone clarification: Leave can be requested, approved or declined, and cancelled without payroll or Hotel PMS. Approval and decline are alternative outcomes. This draft does not prove commercial standalone viability and does not invent statutory leave rules.
- MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Jurisdiction, privacy, retention, and security requirements remain open. This draft is not approved for implementation.
