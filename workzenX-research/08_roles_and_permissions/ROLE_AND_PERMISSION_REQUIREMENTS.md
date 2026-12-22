# Role and permission requirements

Status: Corrected draft for Tranche 1, with Tranche 2 role additions. Not a technical permission architecture. MBD-004 and MBD-008 remain proposed.

## Scope rules

- Tenant administration covers tenant lifecycle, business creation, invitations, entitlement, and tenant grants.
- Business administration covers one business, including module activation where the customer is entitled.
- A business role applies only in the business where it is assigned.
- Record ownership stays with the business that created the record unless an explicit share exists.
- A user sees only records in the permitted business, or consolidated reports when a parent-level grant exists.
- Approval authority is separate from execution permission.
- Cross-business task assignment requires PERM-0010 and an explicit grant.
- The Approver role holds timesheet, correction, and workflow approval permissions.
- Tranche 2 adds project management, recruitment, leave request and approval, shift scheduling, payroll run, leave-policy configuration, and hiring-decision permissions.
- A project manager sees projects in the permitted business. A leave approver sees requests awaiting that approver. A payroll administrator sees payroll runs for authorized locations.
- Hiring-decision authority is separate from recruitment intake. Jurisdiction hiring rules remain unresolved.
- Tranche 3 adds property manager, reservation agent, front-desk agent, night auditor, cashier, room manager, housekeeping supervisor, room attendant, inspector, and service coordinator.
- Hotel roles see only authorized properties. Refund approval, night-audit exception, room release after inspection, and configuration exception are approval or authority scopes, not implied by ordinary execution permission.
- Consolidated hotel reporting requires an explicit grant. MBD-008 remains unresolved.

## Restrictions

- A business-level manager cannot open another business without a separate grant.
- Deactivation removes new operations for that module in that business.
- Employees can record only their own attendance and execute only assigned tasks or workflow steps.
- Consolidated reporting is not implied by a parent-company relationship. That access rule remains unresolved under MBD-008.

Canonical assignments, including data visibility and approval authority, are in `data/role_permission_assignments.csv`.
