# Ranked business problems

Date: 2026-12-23
Ranking uses the Stage 2 factors: operational consequence, frequency, actor impact, cross-module effect, evidence strength, and segment relevance.
Hypothesis-only items are not ranked as priority problems.

## Priority problems

| Rank | ID | Problem | Consequence | Evidence | Modules | Why this rank |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | WFM-PRB-001 | Incomplete attendance records block a trustworthy timesheet and can delay pay. | High. Pay and labor records stay wrong until correction. | WFM-PAIN-001, WFM-SRC-006, WFM-SRC-007, WFM-SRC-013, WFM-SRC-043 | MOD-031, MOD-034 | High consequence, normal daily cycle, affects employee pay, verified in several products. |
| 2 | WFM-PRB-002 | Time that is unapproved, disputed, or mismatched to payroll identity cannot move cleanly into pay. | High. Hours can be omitted or exported incorrectly. | WFM-PAIN-003, WFM-SRC-014, WFM-SRC-043, WFM-SRC-044, WFM-SRC-006 | MOD-031, MOD-034, MOD-029 | High consequence at period close, cross-module, verified. |
| 3 | WFM-PRB-003 | Approved leave can leave a published shift assigned to a person who should not work it. | High. Coverage and attendance expectations diverge. | WFM-PAIN-002, WFM-SRC-012, WFM-SRC-042 | MOD-032, MOD-033, MOD-031 | High consequence, verified in Deputy and 7shifts, with a supporting Unifocus review. |
| 4 | WFM-PRB-004 | An absence or dropped shift remains uncovered until a replacement accepts and a manager confirms. | High when the shift starts uncovered. | WFM-PAIN-004, WFM-SRC-004, WFM-SRC-032, WFM-SRC-045 | MOD-033, MOD-031 | High consequence during live operations, verified coverage workflows. |
| 5 | WFM-PRB-005 | Multi-location time and payroll close can remain partial because locations, permissions, or payroll identity differ. | Medium to high for multi-location employers. | WFM-PAIN-005, WFM-SRC-009, WFM-SRC-044 | MOD-029, MOD-031, MOD-034 | Cross-module and segment-relevant. Customer complaint evidence is still limited. |
| 6 | WFM-PRB-006 | Employees cannot record time when the clocking channel fails. | High while the failure lasts. | WFM-PAIN-006, WFM-SRC-081, WFM-SRC-083, WFM-SRC-086 | MOD-031 | Recurring customer reports, but not a documented workflow rule. Needs product-quality validation, not only process design. |

## Watch list

| ID | Problem | Why it is not priority |
| --- | --- | --- |
| WFM-PRB-007 | Auto-scheduling can produce unsuitable assignments. | One strong customer account. Not yet recurring across products. WFM-PAIN-007 |
| WFM-PRB-008 | Leave denial without a reason weakens the employee response path. | Verified in Homebase only. Deputy requires a comment. WFM-PAIN-008 |
| WFM-PRB-009 | Task visibility depends on schedule or clock-in state. | Official Homebase rule. Customer harm not yet evidenced. WFM-PAIN-010 |
| WFM-PRB-010 | End-of-shift handover is undefined in the examined workforce products. | Hypothesis only. WFM-PAIN-012 |
| WFM-PRB-011 | Jurisdiction-specific break, overtime, leave, and payroll rules. | Kept open. No target jurisdiction was approved. GAP-0018 remains open. |

## Problems that depend on open decisions

- Whether one employee can belong to several businesses, MBD-004, affects WFM-PRB-005.
- Whether module activation is per business or per tenant, MBD-009, affects standalone attendance versus a connected workforce suite.
- Whether a workflow may span businesses, MBD-006, affects replacement and approval across locations.

These decisions were not required to complete the desk research. They would become blocking before a product rule is approved.
