# Prioritized Workforce product scope

Date: 2026-12-23
Status: Provisional scope for stakeholder review. Not an implementation backlog, price list, or package.

## Priority order

The order follows remaining customer risk after the challenge. Market-standard controls are in scope as required behavior. They are not ranked as competitive gaps.

| Priority | Scope item | Why it is in this position | Solution | Configuration |
| --- | --- | --- | --- | --- |
| 1 | Leave-to-schedule decision when both modules are active | Documented unsafe states remain in some examined products. Homebase shows that a safer path already exists, so this is an improvement opportunity, not a universal gap. | WFM-SOL-003 | Leave and scheduling; integrated workforce |
| 2 | Payroll readiness, including dispute after close | High pay consequence. Exclusion controls already exist. The remaining issue is visible blocked handoff. | WFM-SOL-002 | Attendance with internal or external payroll |
| 3 | Attendance exception and timesheet approval | High daily consequence, and already market-standard. Required so payable time is complete. | WFM-SOL-001 | Attendance-only and every attendance configuration |
| 4 | Schedule publication and coverage confirmation | Coverage tools are market-standard. The shift must still end with a confirmed assignee or a visible uncovered state. | WFM-SOL-004 | Scheduling-only and integrated |
| 5 | Standalone activation boundaries | Customers can need one capability. Draft dependencies already support this. Packaging is not approved. | WFM-SOL boundaries in the standalone assessment | All standalone configurations |
| 6 | Location readiness view | Documented constraint, limited customer evidence, open hierarchy decisions. | WFM-SOL-005 | Multi-location |
| 7 | Failed clock attempt recorded | Customer-reported reliability pain. Quality validation is still required. | WFM-SOL-006 | Any attendance configuration |

## In scope for the provisional workforce strategy

- Minimum employee record, pending confirmation.
- MOD-031 clocking, exceptions, correction, and timesheet approval.
- MOD-032 leave request and approval, with schedule handoff only when MOD-033 is active.
- MOD-033 publication, change, and coverage confirmation.
- MOD-034 only when payroll is activated.
- External payroll handoff without requiring MOD-034.
- Audit of corrections, leave decisions, coverage decisions, and handoffs.
- Role separation among employee, approving manager, and payroll operator.

## Out of scope

- New canonical modules for shifts, timesheets, approvals, or workforce reporting.
- Auto-scheduling as a differentiator.
- Task management research.
- Jurisdiction, tax, benefit, and statutory leave rules.
- Hotel and restaurant operating workflows.
- Technical architecture, production integration, pricing, and final packaging.
- Interactive HTML.

## First review slice

If stakeholders want a smaller next decision, the review slice is priorities 1 through 5. Priorities 6 and 7 can stay conditional without blocking that review.

## Reconciliation

This scope can change after hospitality and restaurant research, and after MBD-004, MBD-006, and MBD-009 are decided. Until then it remains a workforce proposal only.
