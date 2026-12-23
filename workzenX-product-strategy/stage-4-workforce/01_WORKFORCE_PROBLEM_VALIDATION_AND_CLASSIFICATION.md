# Workforce problem validation and classification

Date: 2026-12-23
Status: Stage 4 challenge of the accepted Stage 3 findings. Not an approved requirement.
Input: [../stage-3-workforce/06_RANKED_BUSINESS_PROBLEMS.md](../stage-3-workforce/06_RANKED_BUSINESS_PROBLEMS.md)
Supplementary checks: [00_SUPPLEMENTARY_EVIDENCE.md](00_SUPPLEMENTARY_EVIDENCE.md)

A common industry problem is not treated as a competitive gap. Where the examined products already provide an effective control, the control is recorded as market-standard.

## Classification rule

| Class | Meaning in this report |
| --- | --- |
| Common industry problem, sufficiently addressed | The operating risk is real, and the examined products already provide a usable control. |
| Documented competitor limitation | An official source states a constraint or an unsafe state that a manager can leave in place. |
| Usability or configuration difficulty | The control exists, but setup, channel, or role access makes it easy to miss. |
| Integration or operational coordination problem | Two records or two systems can disagree, even when each product has its own controls. |
| Recurring customer-reported pain | Customers describe the burden. The cause may be process, reliability, or both. |
| Unmet business requirement | Evidence shows a required business result that the examined market does not provide. None of the Stage 3 priority problems meets this class. |
| Unverified improvement hypothesis | A plausible workzenX improvement that still needs validation. |

## Challenge result

Stage 3 ranked six problems by operational consequence. That ranking remains useful as a description of pay and coverage risk. It is not a ranking of market gaps.

| Stage 3 rank | Problem | Revised class | Market-standard control already found | What remains | Strategy treatment |
| --- | --- | --- | --- | --- | --- |
| 1 | WFM-PRB-001 Incomplete attendance | Common industry problem, sufficiently addressed, with usability and configuration difficulty, and recurring customer-reported correction burden | Homebase flags missing clock-out and routes it ahead of other time-card issues, WFM-SRC-006 and WFM-SRC-007. Deputy opens a timesheet without an end time before approval, WFM-SRC-013. 7shifts keeps unapproved punches out of labor reports, WFM-SRC-043. Homebase official help now documents assisted clock-in and clock-out when the setting and notifications are on, WFM-SRC-090. | Customers still describe asking a manager to fix a forgotten punch, WFM-SRC-080. Assisted correction is a configured Homebase path, not proof that every customer uses it. Stage 3 WFM-GAP-005 is closed for Homebase only. | Include as required attendance behavior. Do not claim that competitors lack missed-punch handling. WFM-HYP-001 is reduced: a shared correction path is partly market-standard. |
| 2 | WFM-PRB-002 Payroll handoff blocked by unapproved, disputed, or mismatched time | Integration or operational coordination problem. Market-standard controls exist. | 7shifts excludes unapproved and disputed punches, WFM-SRC-043 and WFM-SRC-044. Deputy export depends on matching payroll identity and approved timesheets, WFM-SRC-014. Homebase treats missing payroll details as a pay-delay issue, WFM-SRC-006. Jibble blocks approval while a pay period is in progress and locks an approved timesheet, WFM-SRC-023. | A later dispute can remove time after a close, WFM-SRC-044. The handoff can look finished while excluded or mismatched items remain outside the payable set. Frequency in live operations is not measured. | Keep as a priority coordination problem. The proposed difference is visible blocked readiness, including after a later dispute. Not claimed superiority. |
| 3 | WFM-PRB-003 Approved leave leaves a published shift assigned | Documented competitor limitation in some products. Not a universal gap. Common industry problem with uneven solutions. | Homebase approved time off appears on the schedule, WFM-SRC-091 and WFM-SRC-003. Homebase Schedule Builder blocks publish when pending time off overlaps an assigned shift, WFM-SRC-093. Deputy mobile approval turns overlapping shifts into empty shifts, WFM-SRC-092. Deputy web offers open, empty, or leave a warning, WFM-SRC-012. | 7shifts states that approved time off does not prevent a later schedule assignment, WFM-SRC-042. Deputy web can approve leave and leave the shift with a warning, WFM-SRC-012. A Unifocus review described a conflict if schedule rules are not checked, WFM-SRC-085. | Keep as a priority coordination problem only when leave and scheduling are both active. A required shift decision is an evidence-supported improvement opportunity against the documented weaker paths. It is not a claim that every competitor leaves the conflict unresolved. |
| 4 | WFM-PRB-004 Uncovered shift after absence | Common industry problem, sufficiently addressed by coverage tools. Recurring operational burden remains. | Trade, cover, open shift, pickup, urgent pickup, and reassignment are documented, WFM-SRC-004, WFM-SRC-012, WFM-SRC-032, WFM-SRC-045. | Coverage still needs a willing replacement and a manager decision. One review said a swap stalls without fast mutual agreement, WFM-SRC-085. Other reviews praise swaps. | Include coverage as market-standard scheduling behavior. Treating an unanswered request as still uncovered is a hypothesis about visible unfinished state, not a missing swap feature. |
| 5 | WFM-PRB-005 Partial multi-location close | Documented competitor limitation, with limited customer confirmation. Also an integration constraint. | Products do support multi-location employees and location-level close, WFM-SRC-009 and WFM-SRC-044. | Homebase combined payroll requires one FEIN. 7shifts closes one location at a time. A manager without all-location rights cannot close the whole period. Broad customer complaint evidence is not established. Tenant and business rules remain open under MBD-002, MBD-004, and MBD-009. | Conditional scope. Show readiness by location. Do not decide the business hierarchy. |
| 6 | WFM-PRB-006 Clocking channel failure | Recurring customer-reported pain. Not a documented workflow rule. | Products offer more than one clocking channel, WFM-SRC-022. | Reviews report crashes, logouts, and failed punches, WFM-SRC-081, WFM-SRC-083, WFM-SRC-086. No defect rate was established. | Record as a product-quality risk. Do not treat an offline capture path as a validated solution. |

## Watch-list items

| Problem | Class after challenge | Treatment |
| --- | --- | --- |
| WFM-PRB-007 Unsuitable auto-schedule | Unverified improvement hypothesis, based on one customer account, WFM-SRC-080 | Out of priority scope. Do not copy a competitor auto-scheduler as differentiation. |
| WFM-PRB-008 Leave denial without a reason | Documented limitation in Homebase, WFM-SRC-005. Deputy requires a decline comment, WFM-SRC-012 and WFM-SRC-092. | Small usability control. Not a market gap. A required decline reason can be a default business rule, pending validation. |
| WFM-PRB-009 Task visibility depends on schedule or clock-in | Documented Homebase rule, WFM-SRC-070. Customer harm not evidenced. | Defer to a later task-management tranche. |
| WFM-PRB-010 Shift handover | Unverified improvement hypothesis | Not a scenario. |
| WFM-PRB-011 Jurisdiction rules | Open requirement. GAP-0018 and WFM-GAP-008 remain open. | No compliance rule is written. |

## What Stage 3 overstated, and what it still supports

Stage 3 correctly identified high-consequence failures: incomplete time, unsafe leave overlap, uncovered shifts, and a payroll handoff that drops hours. The challenge does not remove those operating risks.

Stage 3 should not be read as proof that the market lacks attendance, leave, coverage, or payroll controls. The remaining opportunity is narrower:

- Keep a blocking item visible until someone resolves it.
- When leave and scheduling are both active, do not leave an approved overlap unresolved on the weaker documented paths.
- Make payroll readiness show approved time, excluded time, and missing identity as separate states.
- Let a customer use one workforce capability without buying the whole set.

Those statements are strategy inputs. They are not approved product behavior.
