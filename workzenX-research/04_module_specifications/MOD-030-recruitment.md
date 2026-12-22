# MOD-030 Recruitment

Status: Tranche 2 draft. Not implementation-ready.
Canonical identifier establishes traceability only.

## Module overview

- Module identifier and name: MOD-030 Recruitment
- Business purpose: Post jobs and carry candidates through application, interview, and hiring decision.
- Problems addressed: Job posting, intake, application, hiring status, interview outcome, and hiring decision.
- Target industries and users: Recruiters and hiring managers in hospitality and non-hospitality organizations.
- Functional scope: Job posting, intake, application, hiring status, interview outcome, and hiring decision.
- Out-of-scope items: Statutory hiring rules, background-check law, and payroll setup after hire. Technical architecture, pricing, and implementation are also out of scope.
- Standalone product applicability: Can operate without Hotel PMS and for non-hospitality employers.
- Integrated ecosystem applicability: May create an employee record in HRM or a minimum employee record after hire.

## Submodule inventory

- [SUB-0045 Job posting and hiring intake](submodules/SUB-0045-job-posting-and-hiring-intake.md)

Draft workflow: WF-00028.

## Dependencies and standalone operation

- Minimum shared services: identity, roles, tenant and business context, module activation, notifications, and audit.
- Import and export are required where the module accepts external records or must return results.
- Reporting is required for operational review inside the permitted business.
- Hotel PMS is not required.
- Purchase of another business module is not required merely because a minimum person record is needed.
- MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Jurisdiction, privacy, retention, and security requirements remain open. This draft is not approved for implementation.
