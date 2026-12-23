# Stage 3 completion and validation report

Date: 2026-12-23
Status: Workforce Management tranche complete for stakeholder review
Stage 4, later industry research, taxonomy changes, prototype work, implementation, architecture, and portal changes have not started.

## What was completed

The authorized tranche examined Workforce Management as an operating lifecycle: employee record, schedule, attendance, breaks, corrections, leave, coverage, approvals, payroll handoff, multi-location operation, and standalone attendance.

Deliverables:

1. [01_SHORTLIST_CONFIRMATION.md](01_SHORTLIST_CONFIRMATION.md)
2. [02_COMPETITOR_EXAMINATION_RECORDS.md](02_COMPETITOR_EXAMINATION_RECORDS.md)
3. [03_EVIDENCE_AND_REFERENCE_REGISTER.md](03_EVIDENCE_AND_REFERENCE_REGISTER.md)
4. [04_COMPARATIVE_WORKFLOW_ANALYSIS.md](04_COMPARATIVE_WORKFLOW_ANALYSIS.md)
5. [05_CUSTOMER_PAIN_POINT_REGISTER.md](05_CUSTOMER_PAIN_POINT_REGISTER.md)
6. [06_RANKED_BUSINESS_PROBLEMS.md](06_RANKED_BUSINESS_PROBLEMS.md)
7. [07_PROBLEM_TO_SOLUTION_MAPPING.md](07_PROBLEM_TO_SOLUTION_MAPPING.md)
8. [08_DIFFERENTIATION_HYPOTHESES.md](08_DIFFERENTIATION_HYPOTHESES.md)
9. [09_CUSTOMER_VALUE_MEASUREMENTS.md](09_CUSTOMER_VALUE_MEASUREMENTS.md)
10. [10_OPERATIONAL_SCENARIO_CATALOG.md](10_OPERATIONAL_SCENARIO_CATALOG.md)
11. [11_LIMITATIONS_AND_UNRESOLVED_GAPS.md](11_LIMITATIONS_AND_UNRESOLVED_GAPS.md)
12. This report

## Shortlist result

Homebase, Deputy, Jibble, Unifocus, 7shifts, ADP, and UKG remain the primary set. The set is not a market-leader ranking. No substitution was proposed. Reserves were not promoted.

UKG was examined as UKG Ready and UKG Pro Workforce Management. ADP was examined as time and attendance connected to payroll.

## Evidence quality

| Area | Quality | Reason |
| --- | --- | --- |
| Homebase lifecycle | Strong for the examined workflows | Current help articles were opened for employee setup, scheduling, trades, time off, time-card review, payroll constraints, and tasks |
| Deputy lifecycle | Strong for leave, timesheet approval, and payroll export | Current help articles were opened. Swap approval is partially verified |
| Jibble attendance | Strong for clocking, member setup, and pay-period approval | Current help articles were opened. Scheduling depth is not established |
| 7shifts labor close | Strong for time off, punch approval, and timesheet close | Current help articles were opened. Invite-and-schedule text is inconsistent |
| Unifocus coverage | Strong for alerts and shift requests | Official help was opened. Leave and payroll procedures were not |
| ADP time-to-pay | Moderate | Official product pages support the handoff. Current procedures were not examined |
| UKG workforce suite | Moderate for boundary, weak for procedure | Official pages establish the product split and capability claims. Steps and reviews were not examined |
| Customer pain | Moderate | Review evidence supports the main operating problems, with incentivized and individual reviews labeled as such |

## Findings for review

The evidence supports four priority operating problems:

1. Incomplete attendance records block a trustworthy timesheet and can delay pay.
2. Unapproved, disputed, or mismatched time does not move cleanly into payroll.
3. Approved leave can leave a published shift assigned to a person who should not work it.
4. An absence remains uncovered until a replacement is confirmed.

Multi-location close and clocking-channel failure are recorded, with weaker or different evidence.

Differentiation statements remain hypotheses. The possible workzenX improvement is a clearer blocked state and a required decision, not a claim that competitors lack scheduling, clocks, or approvals.

## Manual evidence review

Structural presence of a source link was not treated as validation. The following conclusions were checked against the examined source text.

| Conclusion | Review result |
| --- | --- |
| Homebase missing payroll details can delay pay | Supported by the time-card review article, WFM-SRC-006 |
| Homebase denial has no reason field yet | Supported by the time-off article, WFM-SRC-005. Not generalized to other products |
| Deputy leave approval warns about scheduled shifts and can leave a warning if the shift is not opened or emptied | Supported by the leave article, WFM-SRC-012 |
| Deputy export depends on matching payroll identity and approved timesheets | Supported by the export article, WFM-SRC-014 |
| Jibble cannot approve a pay period while it is in progress, and approval locks the timesheet | Supported by the approvals article, WFM-SRC-023 |
| 7shifts approved time off does not prevent later scheduling | Supported by the employee time-off article, WFM-SRC-042 |
| 7shifts disputed punches become unapproved and drop out of the worked-hours report | Supported by the punch-approval and timesheet-close articles, WFM-SRC-043 and WFM-SRC-044 |
| Unifocus shift approval shows potential violations, and a drop can be reassigned or opened | Supported by the shift-request help, WFM-SRC-032 |
| ADP sends time data to payroll, and scheduling availability varies by product | Supported by the ADP time-and-attendance page, WFM-SRC-050. Procedure steps were not claimed |
| UKG Dimensions is now UKG Pro Workforce Management | Supported by the UKG rename page, WFM-SRC-062 |
| Homebase employees can fix their own missed punches | Not accepted as verified. The claim appears on a marketing page, WFM-SRC-008, and no help procedure was examined |
| Competitors fail to handle missed punches | Not accepted. The evidence shows that products flag and route these exceptions. The customer problem is the remaining correction burden |
| The shortlist ranks global market leaders | Not accepted. No such ranking was made |
| A jurisdiction rule can be written now | Not accepted. Jurisdictions remain unnamed |

One documentation conflict was retained rather than resolved: the 7shifts invite article both restricts schedule visibility until invite acceptance and says scheduling can happen before acceptance. That conflict is WFM-GAP-011.

## Stage 2 completion criteria

| Criterion | Result |
| --- | --- |
| Each primary product has an examination record or a stop reason | Met |
| Applicable workflows marked with an evidence status | Met, with ADP and UKG procedure status marked not evidenced |
| Each target segment has evidence or a recorded gap | Met. Standalone attendance is supported by Jibble and ADP Timekeeping positioning |
| Actor, state, block, and recovery recorded where sources show them | Met for the scenarios with procedure evidence |
| Pain points classified | Met |
| Problems ranked | Met |
| Differentiation kept as hypotheses | Met |
| Measurements tied to workflow steps | Met |
| MBD decisions left open | Met |
| Research baseline unchanged | Met. Stage 3 files were written only under `workzenX-product-strategy/` |

## Stakeholder review requested

Please review the shortlist confirmation, the evidence quality, the four priority problems, and the hypotheses. Stage 4 should not start until that review is explicit.

Outstanding decisions that remain open, and were not required to finish this tranche:

- Named jurisdictions for any later compliance research
- MBD-001 through MBD-010
- Whether the ADP and UKG procedure gaps must be closed before later stages use those two products as workflow references
- Whether the later sequence remains hospitality, restaurant management, project and task management, configurable workflows, then other enterprise systems
