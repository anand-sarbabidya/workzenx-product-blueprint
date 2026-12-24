# Cross-industry architecture validation

Date: 2026-12-24
Status: Logical validation against the canonical scope. Not an executed system test.

The full canonical scope remains 10 domains, 59 modules, 86 submodules, and 443 features. The journeys below test whether the recommended architecture can carry that scope. They do not reduce it.

## 1. SaaS onboarding and workspace configuration

- Modules: MOD-048, MOD-049, MOD-050, MOD-057, and capability contracts S14A-CAP-001 through S14A-CAP-004.
- Platform services: identity, roles, organization, catalog, entitlement, activation.
- Ownership: platform services own catalog, tenant, business, membership, and activation records.
- Authorization: platform authority for publication; tenant administration for business setup.
- Transaction: entitlement and activation are separate commits from later operational commands.
- Interaction: a business module becomes usable only after activation and dependency checks.
- Failure: missing dependency refuses activation and names the module. Empty workspace remains valid.
- Standalone: a tenant may configure no business module.
- Open: MBD-007, MBD-009, MBD-010, PX-DEC-006.

## 2. Hotel reservation through room release

- Modules: MOD-003, MOD-002, MOD-004, MOD-006. MOD-005 participates only when folio is active.
- Platform services: membership, activation, audit, notifications.
- Ownership: reservation stays with MOD-003, room with MOD-002, stay with MOD-004, cleaning and inspection with MOD-006.
- Authorization: property scope on the reviewed reservation and front-desk contracts.
- Transaction: reservation confirm, check-in, and inspection each commit with their own audit record.
- Interaction: availability hold, room assignment, check-in, checkout, cleaning, inspection.
- Failure: no availability stores no reservation. Check-in without an assigned room is refused. HRS-DEC-001 and HRS-DEC-003 remain open.
- Standalone: checkout does not require folio.
- Open: HRS-DEC-001 through HRS-DEC-004.

## 3. Restaurant order through settlement and close

- Modules: MOD-017, MOD-018, MOD-019. Inventory participates only when MOD-042 is active.
- Platform services: activation, audit, payment integration when a provider is used.
- Ownership: dining reservation, outlet check, and restaurant day remain with their modules.
- Authorization: business-scoped outlet operations.
- Transaction: check settlement commits separately from day close.
- Interaction: order, kitchen, settlement, day close. S14A-CAP-005 blocks close while checks are open.
- Failure: open checks block close. Override is not approved while HRS-DEC-005 is open.
- Standalone: restaurant operation does not require hotel folio.
- Open: HRS-DEC-005, HRS-DEC-006.

## 4. Employee registration, attendance, and payroll

- Modules: MOD-029, MOD-031, MOD-034.
- Platform services: identity, roles, audit.
- Ownership: employee with MOD-029, clock events with MOD-031, payroll run with MOD-034.
- Authorization: `workforce.employee.create`, `attendance.clock.execute`, and approval separate from execution.
- Transaction: clock event commits with audit. Payroll calculation is not specified as law.
- Interaction: attendance can use a minimum employee record when HRM is inactive.
- Failure: clock without permission is refused. Payroll formulas remain WFM-DEC-008.
- Standalone: attendance without scheduling or payroll.
- Open: WFM-DEC-002, WFM-DEC-008.

## 5. Project and task execution

- Modules: MOD-023, MOD-024, MOD-025.
- Platform services: workflow runtime, notifications, audit.
- Ownership: tasks with MOD-023, projects with MOD-024, definitions with MOD-025.
- Authorization: `tasks.task.create`, `tasks.task.execute`, and `tasks.report.view` for reports.
- Transaction: task state change commits with audit.
- Interaction: assignment, execution, approval, optional workflow.
- Failure: cross-business assignment follows open MBD-004 and is not finally allowed or refused here.
- Standalone: tasks without configurable workflow.
- Open: MBD-004, MBD-006.

## 6. Procurement and inventory

- Modules: MOD-041, MOD-042.
- Platform services: audit, optional inventory handoff.
- Ownership: purchase order and receipt with MOD-041. Stock with MOD-042 when active.
- Authorization: `procurement.receipt.execute` on the reviewed receipt contract.
- Transaction: receipt commits with audit. Stock increases only when inventory accepts the movement.
- Interaction: posted order to partial or full receipt.
- Failure: over-receipt is refused. Inactive inventory leaves the receipt as a procurement record.
- Standalone: procurement without inventory.
- Open: none that changes receipt quantity rules.

## 7. Facility and maintenance

- Modules: MOD-027, MOD-028.
- Platform services: audit, notifications.
- Ownership: facility request and work order with MOD-027. Asset with MOD-028. Hotel requests stay with MOD-026.
- Authorization: `facility.request.create`, `facility.request.manage`, `facility.work_order.execute`, `facility.work_order.verify`.
- Transaction: request creation does not create a work order. Verification happens after completion submission.
- Interaction: request, triage, work order, verification. SLA formula remains PX-LIM-006.
- Failure: rejection without a reason is refused. Technician cannot verify.
- Standalone: facility requests are not hotel service requests.
- Open: PX-LIM-006, AR-DEC-005 for meetings, which are not facility records.

## 8. Remaining canonical management systems

Distribution, guest relationships, outlets beyond restaurant, finance, reporting, integrations, and specialist modules remain in scope under DOM-02, DOM-03, DOM-04, DOM-07, DOM-09, and the shared platform modules. Each keeps its module ownership, activation rule, and dependency fallback. Research-only features with unnamed permissions, fields, APIs, or lifecycle states remain implementation-blocked until those specifications are closed. The architecture can host them without treating the gaps as complete.

## Validation result

The modular monolith, shared platform services, and module-owned records can carry the listed journeys. Open stakeholder decisions remain open. Specification gaps remain open.
