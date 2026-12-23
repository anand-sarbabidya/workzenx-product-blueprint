# Prioritized interactive demonstration catalog

Date: 2026-12-23
Status: Preparation only. The HTML demonstration is not built in this tranche.
The later demonstration must use an original workzenX interface. It may keep the stakeholder reference's explanatory principles: visible trigger, current state, responsible role, blocking condition, and a completion statement that names the business result. It must not copy the reference design, labels, or code.

## Required first demonstration sequence

Management asked for one journey: SaaS Configuration, Company Setup, User Activation, Workspace Template Setup. The first future demonstration should follow that journey in this order.

| Order | ID | What the reviewer does | What must be visible | Blocking case to include |
| --- | --- | --- | --- | --- |
| 1 | PX-DEM-001 | Platform Superadmin configures systems and workspace templates | Published catalog, draft versus published template, dependency rule | Draft template cannot be selected |
| 2 | PX-DEM-002 | A new customer company is onboarded | Customer, tenant, and company as separate records | Onboarding stops if the customer is Disabled |
| 3 | PX-DEM-003 | Tenant administrator is created and activated | Invitation, pending state, acceptance, Active state | Invited administrator cannot configure the workspace |
| 4 | PX-DEM-004 | Business unit is created | Business type, and branch or location if used | Business unit is not yet an Active workspace |
| 5 | PX-DEM-005 | Workspace template is selected | Preview, empty-start alternative, template version | Preview does not activate the workspace |
| 6 | PX-DEM-006 | Systems, modules, and submodules are configured | Entitlement, eligible submodules, inactive modules | Unentitled module cannot be selected |
| 7 | PX-DEM-007 | Dependency validation runs | Missing dependency named | Activation blocked until the dependency is resolved |
| 8 | PX-DEM-008 | Employee is onboarded and given a role | Employee record, invitation, membership, role | Active user without the role cannot perform the action |
| 9 | PX-DEM-009 | Workspace is activated | Readiness checks and Active state | Missing master data blocks activation |
| 10 | PX-DEM-010 | Customer completes the first operational workflow | The first result for the selected configuration | Inactive module action is absent |

## Configuration variants for the first demonstration

The same ten steps should be reusable for:

- Attendance-only, first clock-in.
- Standalone restaurant, first settled check.
- Hotel, first reservation or check-in, with readiness shown as the property rule and HRS-DEC-001 left open.
- Software company, first assigned task.
- One tenant with three businesses, showing workspace switch and no module leak.
- Existing customer adding a business or module, showing the old workspace unchanged.

## Secondary demonstrations

| ID | Scenario | Use after the first sequence is accepted |
| --- | --- | --- |
| PX-DEM-011 | PX-JRN-012 | Suspension versus deactivation, history retained |
| PX-DEM-012 | Track B workflow publish | Running instance stays on its version until an authorized update |
| PX-DEM-013 | PX-JRN-013 | Purchase confirmation does not increase stock until receipt |
| PX-DEM-014 | Accepted hospitality and restaurant demonstrations | Reuse HM-DEM and RM-DEM records. Do not reopen those studies |

## Simulated interaction requirements

- Start from a simulated platform catalog, not from a finished hotel day.
- Let the reviewer switch role: Platform Superadmin, tenant administrator, employee.
- Show the five access controls when an action is blocked.
- Show company, tenant, legal entity, business unit, branch, and workspace as named record types.
- Show template version on the workspace.
- Show the audit line for invitation, activation, dependency block, and workspace activation.
- Use fictional names. Do not contact a live system.
- Offer the research reference on demand. Do not turn the demonstration into a documentation page.

## What the later HTML must not do

- Copy the stakeholder reference layout.
- Present pricing or packages.
- Settle MBD or hospitality policy decisions by hiding the open choice.
- Treat a completed setup screen as the first business operation.
