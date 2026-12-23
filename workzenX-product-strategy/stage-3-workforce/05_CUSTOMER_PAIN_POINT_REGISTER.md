# Customer pain-point register

Date: 2026-12-23
Rule: official documentation can show a control or a limitation. It does not by itself prove a customer pain point. Customer interviews were not conducted.

Classification:

- Verified limitation: an official source states the constraint.
- Individual experience: one or a few customer accounts.
- Recurring evidence-supported problem: official exception handling plus more than one customer account, or the same operating failure documented by more than one product and echoed by customers.
- Hypothesis: a plausible problem that still needs validation.

| ID | Pain point | Who experiences it | Classification | Evidence | What is not established |
| --- | --- | --- | --- | --- | --- |
| WFM-PAIN-001 | A missed clock-in or clock-out leaves the time record incomplete until someone corrects it. | Employee and manager | Recurring evidence-supported problem | Homebase help makes missing clock-out a payroll-priority exception, WFM-SRC-006 and WFM-SRC-007. Deputy blocks simple approval when the end time is missing, WFM-SRC-013. Homebase reviewers describe asking a manager to fix a forgotten punch, WFM-SRC-080. 7shifts reviewers describe cumbersome missed-punch entry, WFM-SRC-083. ADP reviews describe failed or missed punches, WFM-SRC-086. | That every product lacks employee correction. Homebase marketing says employees can be prompted to fix punches, WFM-SRC-008, but no help procedure for that prompt was examined. |
| WFM-PAIN-002 | Approving leave does not by itself make the schedule safe. | Manager and replacement employee | Recurring evidence-supported problem | Deputy warns when leave overlaps a scheduled shift and leaves a warning if the manager does not open or empty the shift, WFM-SRC-012. 7shifts states that approved time off does not guarantee the employee will not be scheduled, WFM-SRC-042. A Unifocus reviewer said time-off approval can conflict with schedule rules if not checked, WFM-SRC-085. | That every product allows the same override. Homebase applies schedule-entered time off immediately, WFM-SRC-003. |
| WFM-PAIN-003 | Payroll preparation fails or drops hours when approval, dispute, or identity matching is incomplete. | Manager and payroll operator | Recurring evidence-supported problem | 7shifts excludes unapproved or disputed punches from labor reports, WFM-SRC-043 and WFM-SRC-044. Deputy export fails when payroll identifiers do not match, WFM-SRC-014. Homebase says missing payroll details can delay pay, WFM-SRC-006. | The frequency of these failures in live customer operations. |
| WFM-PAIN-004 | An absence creates an uncovered shift that still needs a qualified replacement. | Manager and remaining team | Recurring evidence-supported problem | Homebase, Deputy, Unifocus, and 7shifts all document a coverage path that still requires acceptance, approval, or reassignment, WFM-SRC-004, WFM-SRC-012, WFM-SRC-032, WFM-SRC-045. A Unifocus reviewer said a swap cannot finish without fast mutual agreement, WFM-SRC-085. | That customers consider the existing coverage tools inadequate in general. Several reviews also praise swaps. |
| WFM-PAIN-005 | Multi-location payroll readiness is easy to leave incomplete. | Multi-location manager | Verified limitation, with limited customer confirmation | Homebase multi-location payroll requires one FEIN, WFM-SRC-009. 7shifts closes timesheets one location at a time, and a manager without all-location rights cannot close the whole pay period, WFM-SRC-044. | A broad customer complaint set. This remains an operating constraint more than a proven unmet need. |
| WFM-PAIN-006 | Clock-in fails or becomes unreliable when the app crashes, logs out, or loads slowly. | Employee and manager | Individual experiences, repeated across products | 7shifts reviewers, WFM-SRC-083. ADP review summary, WFM-SRC-086. Homebase Capterra topic summary, WFM-SRC-081. | A verified defect rate, or a cause that workzenX research can treat as universal. |
| WFM-PAIN-007 | Automatic schedule generation can assign unsuitable people. | Manager | Individual experience | One Homebase daycare manager reported uncovered rooms and unavailable staff, WFM-SRC-080. | A recurring failure across the shortlist. |
| WFM-PAIN-008 | A denied leave request may not tell the employee why. | Employee | Verified limitation in one product | Homebase help states there is no denial reason field yet, WFM-SRC-005. Deputy requires a decline comment, WFM-SRC-012. | A market-wide gap. |
| WFM-PAIN-009 | Managers cannot finish timesheet approval easily away from the full web screen. | Manager | Individual experience | Deputy reviewers, WFM-SRC-082. | That mobile approval is unavailable. Deputy help documents mobile approval, WFM-SRC-013. |
| WFM-PAIN-010 | Task work can be invisible or unavailable when the employee is not on shift or clocked in. | Employee and supervisor | Verified product rule, not yet a proven customer pain | Homebase tasks are hidden from employees who are not scheduled or clocked in, WFM-SRC-070. | Customer evidence that this rule causes operational failure. Requires further validation. |
| WFM-PAIN-011 | A terminated or inactive employee can remain on a schedule if the record is not updated. | Manager | Individual experience | One Unifocus reviewer, WFM-SRC-085. | A recurring cross-product problem. |
| WFM-PAIN-012 | Shift handover at the end of a shift is poorly supported. | Outgoing and incoming employee | Hypothesis | No examined workforce source documented a required handover. | Any claim of an unmet need. |

## Validation notes

WFM-PAIN-001, WFM-PAIN-002, WFM-PAIN-003, and WFM-PAIN-004 meet the Stage 2 rule: an official source describes the failure or control, and a second product or customer account supports the same operating problem.

WFM-PAIN-006 is repeated in reviews, but the cause is product reliability rather than a documented workflow rule. It is recorded as a customer experience, not as a verified product limitation.

No pain point is closed by a homepage claim.
