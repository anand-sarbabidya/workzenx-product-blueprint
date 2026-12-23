# Competitor examination records

Date: 2026-12-23
Status: Stage 3 examination. Not a completed market profile of any vendor.
Evidence identifiers refer to [03_EVIDENCE_AND_REFERENCE_REGISTER.md](03_EVIDENCE_AND_REFERENCE_REGISTER.md).

Each record follows the operational lifecycle. A topic marked not evidenced was not shown in the sources examined. That is not proof of absence.

## Homebase — PR-0227

Objective: hourly scheduling, attendance, leave, and timesheet-to-payroll.

| Lifecycle topic | Finding | Status | Evidence |
| --- | --- | --- | --- |
| Employee record | A manager can save a team member with only a first name, then invite the person by phone or email. Staff can also be imported from a connected POS or payroll system. | Verified | WFM-SRC-002 |
| Schedule and publish | Shifts are added, copied, and published. The team sees the schedule after publish. Time off added on the schedule applies without a separate publish. | Verified | WFM-SRC-003 |
| Shift trade or cover | The employee asks a teammate to trade or cover. The teammate accepts, then the manager approves. A decline returns the employee to another attempt. | Verified | WFM-SRC-004 |
| Leave | Managers approve or decline requests. Denial notifies the employee. The examined help article states that denial has no reason field yet. | Verified | WFM-SRC-005 |
| Attendance exceptions | Needs-review cards include no-show, missing clock-out, unscheduled shift, missed mandatory break, and missing payroll details. Missing payroll details can delay pay. | Verified | WFM-SRC-006, WFM-SRC-007 |
| Payroll handoff | Hours move from time cards into payroll after review. Multi-location payroll requires one FEIN and one pay schedule. An employee can work at more than one linked location. | Verified | WFM-SRC-008, WFM-SRC-009 |
| Tasks and availability | Tasks are visible to employees who are scheduled or clocked in. Employees without a shift, or who have not clocked in, do not see tasks. | Verified | WFM-SRC-070 |
| Breaks | Break rules are configurable, including mandatory breaks that later appear as missed-break exceptions. Procedure detail was taken from the official help extract. | Partially verified | WFM-SRC-006; earlier help extract for breaks |
| Customer experience | Reviewers describe forgotten punches that require a manager correction, and one manager reported unsuitable auto-schedule results. | Individual experiences | WFM-SRC-080 |

Limits: payroll findings apply to Homebase Payroll as documented, including the FEIN constraint. Break-rule screens were not fully re-opened in this pass. Marketing claims about employee self-correction of missed punches were not confirmed by a help procedure.

## Deputy — PR-0090

Objective: shift scheduling, leave, timesheet approval, and payroll export.

| Lifecycle topic | Finding | Status | Evidence |
| --- | --- | --- | --- |
| Employee record | A team member requires first name, last name, and a main location. Invitation can wait until setup is finished. | Verified | WFM-SRC-011 |
| Leave and schedule | Approving leave when the employee is already scheduled produces a warning. The manager can open the shift for others to claim, empty it for later replacement, or approve and leave a warning on the remaining shift. Decline requires a comment. | Verified | WFM-SRC-012 |
| Timesheet approval | Time and pay are separate. A supervisor can approve time. A timesheet without an end time must be reviewed before approval. Future timesheets cannot be approved. | Verified | WFM-SRC-013 |
| Payroll handoff | Approved timesheets are exported. Export troubleshooting checks payroll ID, exact name, email, pay rate, date range, and export codes. Salaried timesheets do not export. | Verified | WFM-SRC-014 |
| Shift swap | Swap can be configured to require manager approval. | Partially verified | WFM-SRC-015 |
| Publish | The location-manager guide describes publishing shifts and notifying the team. | Partially verified | Earlier baseline SRC-000508; publish steps not re-fetched in full |
| Customer experience | Reviewers report slower or less usable timesheet approval on mobile, and difficulty correcting a missed clock-off. | Individual experiences | WFM-SRC-082 |

Limits: Deputy payroll itself was not the examination target. The export path is the evidenced handoff. Trademark and ownership questions from the baseline remain unresolved and were not reopened.

## Jibble — PR-0138

Objective: standalone attendance, corrections, and timesheet approval.

| Lifecycle topic | Finding | Status | Evidence |
| --- | --- | --- | --- |
| Employee record | A person can be invited, or added by name only so they can clock in on a shared kiosk. | Verified | WFM-SRC-021 |
| Clock, break, clock-out | The same actions exist on web, mobile, desktop, and kiosk. | Verified | WFM-SRC-022 |
| Timesheet approval | A pay period is In Progress, then Open, then Approved. Approval cannot happen while the period is in progress. Approval locks the timesheet until an approver reopens it. | Verified | WFM-SRC-023 |
| Leave | A request stays pending until a manager acts. Only a pending request can be edited. | Partially verified | WFM-SRC-024 |
| Scheduling depth | The homepage lists work schedules. Full shift publication, swaps, and open-shift coverage were not established from the examined help. | Not evidenced in this pass | WFM-SRC-020 |
| Payroll handoff | The homepage says approved time can be exported or connected to payroll tools. A current export procedure was not re-opened. | Partially verified | WFM-SRC-020 |
| Customer experience | Reviewers describe restrictive approval and delayed verification of hours. | Individual experiences | WFM-SRC-084 |

Limits: Jibble is suitable as the standalone attendance comparison. It is not treated as a full scheduling competitor on the evidence examined here.

## Unifocus — PR-0096

Objective: hotel labor scheduling, attendance exceptions, and shift coverage.

| Lifecycle topic | Finding | Status | Evidence |
| --- | --- | --- | --- |
| Positioning | The official site presents hospitality forecasting, scheduling, time capture, exception management, and payroll integration. | Verified as positioning | WFM-SRC-030 |
| Attendance exceptions | Manager alerts include late clock-in, late clock-out, clocked in but not scheduled, and call-in absent. | Verified | WFM-SRC-031 |
| Publication | Shifts can exist as unannounced until published. | Verified | WFM-SRC-031 |
| Shift coverage | A drop can be made open, converted to an urgent pickup, or reassigned. Swap approval updates both schedules and shows potential hour or cost violations. | Verified | WFM-SRC-032 |
| Leave versus schedule | A reviewer reported that time-off approval can conflict with schedule rules if not checked. Official help examined here shows violation checks on shift requests, not the leave-approval screen itself. | Individual experience, partly consistent with official controls | WFM-SRC-085, WFM-SRC-032 |
| Payroll handoff | The homepage names payroll partners, including ADP. The export procedure was not examined. | Partially verified | WFM-SRC-030 |
| Terminated employee | One reviewer said a terminated employee can remain scheduled if removal is late. | Individual experience | WFM-SRC-085 |

Limits: hotel operations modules were not examined as hospitality research. Current leave-approval help was not opened. Payroll handoff remains a positioning claim plus a named integration list.

## 7shifts — PR-0091

Objective: restaurant scheduling, shift pool, punch approval, and payroll handoff.

| Lifecycle topic | Finding | Status | Evidence |
| --- | --- | --- | --- |
| Employee record | First name, last name, and email are required. Location, department, and role control schedule eligibility. The examined article contains two statements about whether an unaccepted invite blocks scheduling. | Verified, with a documentation inconsistency | WFM-SRC-041 |
| Leave and schedule | Approved time off does not prevent a manager from assigning a shift. | Verified | WFM-SRC-042 |
| Shift pool | Managers approve trades and bids. Assignment can warn of conflicts, labor exceptions, or overtime. | Partially verified | WFM-SRC-045 |
| Punch approval | Only approved punches appear in labor reports. A dispute returns the punch to unapproved. | Verified | WFM-SRC-043 |
| Timesheet close | A location timesheet closes only after punches are approved. A later dispute removes the punch from the worked-hours report until re-approval. Multi-location accounts close each location separately, or close the pay period if the manager covers every location. | Verified | WFM-SRC-044 |
| Customer experience | Reviewers describe crashes or logouts that interrupt clock-in, stale open-shift information, and cumbersome missed-punch entry. | Individual experiences | WFM-SRC-083 |

Limits: restaurant operations outside labor were not examined. The invite-and-schedule inconsistency should be rechecked before any design uses it as a rule.

## ADP — PR-0128

Objective: time and attendance and the handoff into ADP payroll. The wider portfolio was not examined.

| Lifecycle topic | Finding | Status | Evidence |
| --- | --- | --- | --- |
| Time capture | Official pages describe clocking by mobile, kiosk, web timesheet, and related devices, with optional location controls. | Verified as product positioning | WFM-SRC-050, WFM-SRC-051 |
| Exceptions | Managers are alerted to missed punches, edits, and other exceptions. Employees can enter breaks, time off, and job transfers. | Verified as product positioning | WFM-SRC-050 |
| Scheduling | Draft schedules, publish notification, swaps, and open shifts are described. ADP states that scheduling availability varies by time product. Timekeeping alone is narrower than Timekeeping Plus Scheduling. | Verified as a product split | WFM-SRC-050, WFM-SRC-051 |
| Payroll handoff | Time data flows into ADP payroll without re-entry. Some time can be automatically approved and sent to payroll. | Verified as product positioning | WFM-SRC-050, WFM-SRC-051 |
| Procedure depth | Current step-by-step help for approving a Workforce Now or RUN timecard was not available as a public procedure page in this pass. The earlier 2014 payroll page was not used. | Not evidenced | Limitation record |
| Marketplace listing | The RUN Timekeeping Plus Scheduling listing describes the workflow, and also says the services are provided by an independent third party. | Limited source | WFM-SRC-052 |
| Customer experience | Reviews describe failed punches from crashes or slow loading, and manager effort to find timesheets and correct missed punches. | Individual and aggregated experiences | WFM-SRC-086, WFM-SRC-087 |

Limits: ADP findings support the time-to-payroll pattern. They do not establish current screen-level procedure, jurisdiction rules, or the full ADP product set.

## UKG — PR-0102, bounded

Objective: workforce time, scheduling, exceptions, and time-to-pay, after splitting the suite.

| Lifecycle topic | Finding | Status | Evidence |
| --- | --- | --- | --- |
| Suite boundary | UKG Ready is the connected HR, payroll, time, and scheduling suite for smaller and midsize organizations. UKG Dimensions is now UKG Pro Workforce Management, aimed at complex enterprise workforce needs. | Verified | WFM-SRC-061, WFM-SRC-062, WFM-SRC-063 |
| UKG Ready time and pay | The official page says one employee record supports time tracking, approvals, time-off requests, missing-punch and overtime alerts, scheduling, and payroll calculation. | Verified as product positioning | WFM-SRC-060 |
| UKG Pro Workforce Management | The official page describes time approvals, scheduling, open-shift filling, and visibility across locations. | Verified as product positioning | WFM-SRC-061 |
| Procedure depth | Public pages examined here do not give the approval, swap, or payroll-handoff steps. Customer-specific training guides found in search were not used as UKG product evidence. | Not evidenced | Limitation record |
| Customer experience | No UKG review set was examined in this pass. | Not examined | Limitation record |

Limits: UKG remains on the shortlist as the suite comparison. It does not yet support procedure-level workflow conclusions. Absence of public procedure pages is not evidence that the workflows are absent.

## Cross-product observation

The strongest procedure evidence is for Homebase, Deputy, 7shifts, Jibble, and Unifocus shift coverage. ADP and UKG support the connected time-to-pay pattern, with weaker public procedure evidence. That difference is recorded in the completion report and is not filled by inference.
