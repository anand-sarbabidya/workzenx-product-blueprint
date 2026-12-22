# Phase 4 and Phase 5 Tranche 1 correction and Tranche 2 status

Date: 2026-12-22
Status: Draft specifications and draft workflows. Not implementation approval.

## What this stop includes

Tranche 1 business rules, acceptance criteria, workflows, use-case coverage, permissions, and dependency contracts were corrected. A development handover was prepared. Tranche 2 drafts were then prepared for the authorized modules and the shared services those modules require.

Phases 1, 2, and 3 were not reopened. No further specification tranche, software implementation, database design, technical-stack selection, or commercial pricing was started.

## Specification status

No module is fully specified.

| Status | Count | Modules |
| --- | --- | --- |
| Fully specified | 0 | None |
| Partially specified drafts | 19 | MOD-023, MOD-024, MOD-025, MOD-029, MOD-030, MOD-031, MOD-032, MOD-033, MOD-034, MOD-048, MOD-049, MOD-050, MOD-051, MOD-052, MOD-053, MOD-055, MOD-056, MOD-057, MOD-059 |
| Dependency-only services | 0 | The five services previously cited only as dependencies now have Tranche 2 draft specifications. |
| Unstarted | 40 | 38 business modules and shared services MOD-054 and MOD-058 |
| Total | 59 | 0 + 19 + 0 + 40 = 59 |

Business modules: 9 of 47 have draft specifications. 38 business modules are unstarted.

Shared services: 10 of 12 have draft specifications. MOD-054 Integration gateway and MOD-058 Payment integration are unstarted.

## Tranche 1 corrections

- Business rules now state constraints, configurable policies, or unresolved decisions. They do not repeat the functional requirement statement.
- Acceptance criteria now identify initial state, configuration, actor, action, result, state change, alternative outcome, and failure behavior. They are draft criteria, not executed tests.
- Workflow swimlanes are workflow-specific. Decision points sit at the step they gate. Workflow definition lifecycle remains distinct from workflow instance lifecycle.
- Features not named in a use case are either mapped or justified.
- Role assignments include data visibility and approval authority. The Approver role has explicit assignments.

## Tranche 2 drafts

Authorized modules:

- MOD-024 Project Management, usable without Hotel PMS.
- MOD-030 Recruitment, usable by non-hospitality organizations.
- MOD-032 Leave Management, operable without Payroll.
- MOD-033 Workforce Scheduling, with business-specific shift policies.
- MOD-034 Payroll Management, with configurable calculation inputs and unresolved jurisdiction obligations.

Shared-service drafts: MOD-052, MOD-053, MOD-055, MOD-056, MOD-059.

Controlled feature additions: FEAT-00238 through FEAT-00251.

## Outstanding business decisions

- MBD-001 through MBD-010 remain proposed.
- Leave accrual numbers, negative-balance policy, and cancellation after approval are configurable and unapproved.
- Shift length and rest rules are business configuration and unapproved as fixed values.
- Payroll calculation inputs are configurable. No statutory formula is approved.
- Self-approval of leave remains unresolved.
- Minimum employee and assignee fields remain proposed.

## Requirements awaiting stakeholder confirmation

- Proposed Tranche 1 requirements and the Tranche 2 proposed features.
- Consolidated reporting visibility.
- Cross-business membership and assignment grants.
- Whether payroll completion requires a reviewer separate from the payroll administrator.

## Remaining research and specification gaps

- All 26 research gaps remain open, including GAP-0018, GAP-0020, and GAP-0022.
- 38 unresolved mandate seed items remain.
- Jurisdiction payroll, tax, contribution, hiring, privacy, and retention rules are not specified as approved obligations.
- MOD-054 and MOD-058 are unstarted.
- 38 business modules remain unstarted.
- No draft is implementation-ready.

## Content-quality review

The review checked that Tranche 1 rules are not copies of requirements, acceptance criteria are feature-specific, swimlanes differ by workflow, use-case traceability uses requirement identifiers, permission visibility fields are populated, and Tranche 2 specifications name module-specific actors, validations, rules, and acceptance cases. Documentation links were checked. Draft criteria are not represented as executed software tests.
