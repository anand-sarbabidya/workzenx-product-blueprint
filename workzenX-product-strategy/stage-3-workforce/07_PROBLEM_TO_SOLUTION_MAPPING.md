# Preliminary problem-to-solution mapping

Date: 2026-12-23
Status: Preliminary. Not an approved requirement, design, or implementation decision.
Jurisdiction rules remain open.

| Problem | Current competitor response | Remaining gap supported by evidence | Preliminary workzenX response | Measurement |
| --- | --- | --- | --- | --- |
| WFM-PRB-001 Incomplete attendance | Products flag missing punches and require manager review. Deputy requires an end time before simple approval. | Customers still report that correction depends on a manager, and that a missed punch can remain unnoticed until period end. Employee self-correction is claimed by Homebase marketing but not confirmed by an examined help procedure. | Keep the exception visible to both the employee and the approving manager. Require a correction request, a reason, and an approval before the time becomes payable. Do not invent a statutory grace period. | Share of shifts with a missing clock-out that are corrected before timesheet approval. Time from exception creation to resolution. |
| WFM-PRB-002 Payroll handoff blocked | 7shifts excludes unapproved punches. Deputy checks payroll identifiers before export. Homebase flags missing payroll details. | The handoff can look finished while disputed punches or mismatched identities remain outside the payable set. | Make payroll readiness a visible state: approved time, unresolved disputes, and missing employee pay identity are listed separately. A handoff cannot be marked complete while a blocking item remains. | Count of pay periods handed off with zero unresolved blocking items. Count of punches excluded from a handoff. |
| WFM-PRB-003 Leave and schedule conflict | Deputy warns and offers open or empty shift actions. 7shifts allows a manager to schedule over approved time off. | The unsafe state is documented: a person can remain scheduled, or be scheduled again, after leave is approved. | On leave approval, require an explicit decision for every overlapping shift: keep, open for replacement, or cancel. Show the unresolved overlap until that decision is made. | Number of approved leave records that still overlap a published shift. |
| WFM-PRB-004 Uncovered shift after absence | Trade, cover, open shift, pickup, and urgent pickup exist. | Coverage still depends on a willing replacement and a manager decision. A review says a swap can stall without mutual agreement. | Show the uncovered shift, eligible replacements, pending requests, and the manager decision in one coverage state. Do not treat an unanswered request as filled. | Time from absence or drop to a confirmed replacement. Count of shifts that start without a confirmed assignee. |
| WFM-PRB-005 Partial multi-location close | Homebase requires one FEIN for combined payroll. 7shifts closes each location timesheet separately. | A multi-location operator can finish one location and still have another location unapproved. | Show payroll readiness by location and for the whole pay period. Do not decide tenant or business hierarchy here. MBD-002 and MBD-004 stay open. | Locations in a pay period that are not ready at the intended close time. |
| WFM-PRB-006 Clocking channel failure | Products offer more than one clocking channel. | Reviews report crashes, logouts, and failed punches. Reliability evidence is customer-reported. | Record a failed clock attempt as an exception the employee can resubmit, and keep an offline or alternate capture path as a research hypothesis only. | Failed clock attempts that are later converted into an approved time record. |

## Items not mapped to a solution

- WFM-PRB-007 through WFM-PRB-012 remain on the watch list or as open jurisdiction questions.
- No mapping authorizes a screen design, data model, or prototype.
