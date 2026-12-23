# Detailed problem-to-solution matrix

Date: 2026-12-23
Status: Provisional Stage 4 design. Not an approved requirement, screen, or implementation.
Traceability: Stage 3 problems, pains, sources, and draft workflows. Canonical modules are referenced, not changed.
Supplementary sources: [00_SUPPLEMENTARY_EVIDENCE.md](00_SUPPLEMENTARY_EVIDENCE.md)

Solutions are written only for problems that still need a workzenX response after the challenge in [01_WORKFORCE_PROBLEM_VALIDATION_AND_CLASSIFICATION.md](01_WORKFORCE_PROBLEM_VALIDATION_AND_CLASSIFICATION.md). Watch-list items are not given solutions here.

## WFM-SOL-001 Attendance exception remains open until correction is decided

| Field | Record |
| --- | --- |
| Problem | WFM-PRB-001. Stage 3 rank 1. Classification: common industry problem already addressed, with configuration difficulty and recurring correction burden. |
| Affected segments | Attendance-only customers; leave-and-attendance customers; integrated workforce customers; employers using external payroll. |
| Business context | A shift or work period needs a complete time record before approval and pay. |
| Trigger | Missing clock-in or clock-out, no-show, unscheduled punch, or missed required break where the business has configured that rule. |
| Root cause | The clock record is incomplete. Correction can wait until a manager notices it. Some correction paths depend on a setting or a notification channel. |
| Operational consequences | The timesheet cannot be trusted. Pay can be delayed. A manager may reconstruct hours from memory. |
| Competitors addressing it | Homebase, Deputy, 7shifts, Jibble, Unifocus alerts, ADP and UKG as described on product pages. |
| Existing solutions | Exception lists, manager review, blocked simple approval, exclusion of unapproved punches, and Homebase assisted employee correction when configured. WFM-SRC-006, WFM-SRC-007, WFM-SRC-013, WFM-SRC-043, WFM-SRC-090. |
| Evidence-supported limitations | Customer reviews describe manager-dependent correction, WFM-SRC-080. Homebase assisted correction requires the setting and employee notifications, WFM-SRC-090. ADP and UKG procedures were not examined. |
| Proposed workzenX response | Treat incomplete attendance as a required market-standard control. Show the exception to the employee and the approving manager. Record a correction, a reason, and an approval before the time is treated as complete. Do not invent a statutory grace period. Do not claim this path is unique. |
| Management systems | Workforce management. |
| Modules and submodules | MOD-031; SUB-0046 clock events; SUB-0047 time-card and timesheet approval. Draft workflows WF-00023 and WF-00014. |
| Shared services and dependencies | MOD-048, MOD-049, MOD-050, MOD-052, MOD-053, MOD-056. MOD-029 is optional under DEP-0005. |
| Actors | Employee, approving manager. |
| Business rules | Incomplete time stays in an exception state. A correction is auditable. Approval of a timesheet that still contains an unresolved blocking exception is refused. Break and overtime statutes stay open. |
| Expected customer value | Fewer incomplete records at approval time. Shorter time from exception to decision. |
| Measurement | WFM-MEAS-001 and WFM-MEAS-002. |
| Evidence confidence | High that the problem and the market-standard controls exist. Medium that customers still feel the correction burden. |
| Unresolved assumptions | Whether employee self-correction is required when a manager is always present. Target jurisdictions. Minimum employee record confirmation. |
| Trace | WFM-PAIN-001, WFM-SCN-004, WFM-HYP-001, DEP-0005, XWF-0001. |

## WFM-SOL-002 Payroll readiness is a visible blocked state

| Field | Record |
| --- | --- |
| Problem | WFM-PRB-002. Stage 3 rank 2. Classification: integration and coordination problem, with market-standard exclusions already present. |
| Affected segments | Integrated workforce customers; attendance customers connected to external payroll; multi-location employers. |
| Business context | Approved time must move to an internal payroll run or an external payroll system. |
| Trigger | Pay-period close, export, or a later dispute after a close. |
| Root cause | Payable status depends on approval, dispute state, and matching employee pay identity. Those conditions sit in different records. |
| Operational consequences | Hours are omitted, an export fails, or pay is delayed. A later dispute can reopen a period that looked closed. |
| Competitors addressing it | 7shifts, Deputy, Homebase, Jibble lock, ADP time-to-payroll description. |
| Existing solutions | Exclude unapproved or disputed punches. Fail or warn on identity mismatch. Flag missing payroll details. Lock an approved timesheet. WFM-SRC-014, WFM-SRC-023, WFM-SRC-043, WFM-SRC-044, WFM-SRC-006, WFM-SRC-050. |
| Evidence-supported limitations | 7shifts removes a disputed punch from worked hours until re-approval, including after close, WFM-SRC-044. Deputy export depends on matching identifiers, WFM-SRC-014. Procedure depth for ADP and UKG is not evidenced. |
| Proposed workzenX response | Show three readiness lists: approved time, unresolved disputes or unapproved time, and missing or mismatched pay identity. A handoff cannot be marked complete while a blocking item remains. A later dispute returns the affected time to unapproved and reopens readiness. External payroll uses export or integration. It does not require purchase of MOD-034. |
| Management systems | Workforce management. Payroll when MOD-034 is activated. |
| Modules and submodules | MOD-031 and SUB-0047. MOD-034 and SUB-0052 only when payroll is activated. MOD-029 when full employee pay identity is held there. |
| Shared services and dependencies | MOD-053, MOD-054, MOD-055, MOD-056. MOD-034 is optional. DEP-0036 and DEP-0037 allow payroll from imported time. |
| Actors | Approving manager, payroll operator, employee who disputes time. |
| Business rules | Unapproved or disputed time is excluded from the handoff. Identity mismatch blocks completion of that employee’s handoff. Reopen is recorded. No tax or statutory payroll rule is defined. |
| Expected customer value | The operator can see why pay cannot proceed, and can recover after a later dispute. |
| Measurement | WFM-MEAS-003. |
| Evidence confidence | High for the documented controls and the dispute reopen. Medium for how often customers misread a partial handoff. |
| Unresolved assumptions | Which identity fields are mandatory before a jurisdiction is named. Whether workzenX payroll is activated or an external system is the system of record. |
| Trace | WFM-PAIN-003, WFM-SCN-008, WFM-HYP-002, DEP-0036, DEP-0037, WF-00036, WF-00037. |

## WFM-SOL-003 Leave approval requires a decision for each overlapping shift

| Field | Record |
| --- | --- |
| Problem | WFM-PRB-003. Stage 3 rank 3. Classification: documented limitation in some products, not in all. |
| Affected segments | Leave-and-scheduling customers; integrated workforce customers; hotel and restaurant labor operations once those tranches are researched. Leave-only customers are outside this handoff. |
| Business context | Approved absence must not leave the published plan depending on the absent person. |
| Trigger | Leave is approved for dates that overlap a published or assigned shift. |
| Root cause | Leave approval and schedule ownership are separate decisions. Some products warn, some update the schedule, and some allow a later override. |
| Operational consequences | A person on leave can remain expected to work. Attendance and coverage diverge. A replacement may not be sought. |
| Competitors addressing it | Homebase, Deputy. 7shifts documents the opposite constraint. |
| Existing solutions | Homebase places approved time off on the schedule, WFM-SRC-091. Deputy warns and can open or empty the shift; mobile approval empties overlapping shifts, WFM-SRC-012 and WFM-SRC-092. |
| Evidence-supported limitations | Deputy web approval can leave a warning, WFM-SRC-012. 7shifts allows a manager to schedule over approved time off, WFM-SRC-042. |
| Proposed workzenX response | When MOD-032 and MOD-033 are both active, leave approval does not finish while an overlapping shift lacks a decision: keep only with an explicit override reason, open for replacement, or cancel. The overlap stays visible until that decision. When scheduling is absent, approved leave is stored and no schedule handoff is required. DEP-0032 and DEP-0034 stay in force. |
| Management systems | Workforce management. |
| Modules and submodules | MOD-032, SUB-0048, SUB-0049; MOD-033, SUB-0050. Draft workflows WF-00030, WF-00032, WF-00033, WF-00034. |
| Shared services and dependencies | MOD-049, MOD-052, MOD-053. MOD-051 only if a later configured approval path is used. DEP-0032 and DEP-0034 keep leave and scheduling independently operable. |
| Actors | Employee, leave approver, scheduling manager, replacement employee if the shift is opened. |
| Business rules | Approval of leave and clearance of the shift are separate recorded decisions. An override is exceptional and audited. A decline records a reason. That decline rule is a usability control, not a claimed gap against Deputy. |
| Expected customer value | Fewer approved leave records that still overlap a published shift. |
| Measurement | WFM-MEAS-004. |
| Evidence confidence | High for the documented product differences. Medium for customer frequency. |
| Unresolved assumptions | Whether an authorized override must remain available for emergency coverage. Jurisdictional leave rules. |
| Trace | WFM-PAIN-002, WFM-SCN-005, WFM-HYP-003. |

## WFM-SOL-004 An uncovered shift stays uncovered until a replacement is confirmed

| Field | Record |
| --- | --- |
| Problem | WFM-PRB-004. Stage 3 rank 4. Classification: common industry problem already addressed by coverage tools. |
| Affected segments | Scheduling customers; integrated workforce customers. |
| Business context | A published shift needs a confirmed assignee before it starts. |
| Trigger | Absence, drop, trade, cover, or a shift opened by a leave decision. |
| Root cause | Coverage tools exist, but a request can remain unanswered while the shift still looks assigned or merely offered. |
| Operational consequences | The shift can start without a confirmed person. The remaining team absorbs the work. |
| Competitors addressing it | Homebase, Deputy, Unifocus, 7shifts. ADP and UKG describe coverage without examined procedures. |
| Existing solutions | Teammate acceptance and manager approval; open, pickup, urgent pickup, swap, and reassignment. WFM-SRC-004, WFM-SRC-032, WFM-SRC-045. |
| Evidence-supported limitations | The tools do not remove the need for acceptance. One review described a stalled swap, WFM-SRC-085. Several reviews also praise swaps. |
| Proposed workzenX response | Provide the market-standard coverage actions inside MOD-033. Show one coverage state: uncovered, offered, accepted and awaiting approval, or confirmed. An unanswered or declined request does not mark the shift filled. This visible unfinished state is a hypothesis, not a new swap product. |
| Management systems | Workforce management. |
| Modules and submodules | MOD-033 and SUB-0050. No new shift-management module. |
| Shared services and dependencies | MOD-049, MOD-052, MOD-053. Leave is optional under DEP-0034. |
| Actors | Absent employee, eligible replacement, scheduling manager. |
| Business rules | Confirmation requires an eligible replacement and the manager decision the business has configured. Cross-business replacement stays blocked until MBD-004 and MBD-006 are decided. |
| Expected customer value | Managers can see shifts that will start uncovered, and can reassign before start. |
| Measurement | WFM-MEAS-005. |
| Evidence confidence | High that coverage tools exist. Low to medium that customers find the existing tools inadequate. |
| Unresolved assumptions | Which eligibility checks are required before a jurisdiction and a business policy are named. |
| Trace | WFM-PAIN-004, WFM-SCN-006, WFM-HYP-004. |

## WFM-SOL-005 Readiness is visible by location without deciding the tenant hierarchy

| Field | Record |
| --- | --- |
| Problem | WFM-PRB-005. Stage 3 rank 5. Classification: documented limitation, limited customer evidence. |
| Affected segments | Multi-location employers. Multi-business tenants only after MBD decisions. |
| Business context | One employer closes time for more than one location in the same pay period. |
| Trigger | Period close or payroll handoff. |
| Root cause | Locations, permissions, and payroll identity can differ. One location can finish while another remains open. |
| Operational consequences | The period looks closed while some approved time is missing. |
| Competitors addressing it | Homebase and 7shifts document the constraints. Deputy can export one location or all locations, WFM-SRC-014. |
| Existing solutions | Location-level close; combined payroll only when payroll identity matches, WFM-SRC-009 and WFM-SRC-044. |
| Evidence-supported limitations | One FEIN for combined Homebase payroll. Per-location 7shifts close. Limited customer complaint evidence. |
| Proposed workzenX response | Show readiness for each location and for the period as a whole. Do not decide whether locations are businesses, and do not approve a cross-business close rule. |
| Management systems | Workforce management. |
| Modules and submodules | MOD-031, MOD-034 when payroll is active, MOD-029 for location membership. |
| Shared services and dependencies | MOD-049, MOD-050, MOD-053, MOD-056. Cross-business close stays blocked by MBD-002, MBD-004, and MBD-009. |
| Actors | Location manager, manager with wider rights, payroll operator. |
| Business rules | A period is not ready while any included location has a blocking item. Access follows the permissions already granted. |
| Expected customer value | The incomplete location remains visible at the intended close time. |
| Measurement | WFM-MEAS-006. |
| Evidence confidence | High for the product constraints. Low for unmet customer demand. |
| Unresolved assumptions | MBD-002, MBD-004, MBD-008, MBD-009. |
| Trace | WFM-PAIN-005, WFM-SCN-009, WFM-HYP-005. |

## WFM-SOL-006 Failed clock attempt is recorded

| Field | Record |
| --- | --- |
| Problem | WFM-PRB-006. Classification: recurring customer-reported reliability pain. |
| Affected segments | Any customer using attendance. |
| Business context | The employee must be able to record time during the shift. |
| Trigger | Clock action fails, the session ends, or the channel does not load. |
| Root cause | Not established as one product defect. Reviews report several reliability failures. |
| Operational consequences | Time is missing until someone reconstructs it. |
| Competitors addressing it | Multiple clocking channels are market-standard, WFM-SRC-022. |
| Existing solutions | Alternate channels. No examined source proved a common recovery rule for a failed attempt. |
| Evidence-supported limitations | Customer reports only. No defect rate. |
| Proposed workzenX response | Record a failed attempt as an exception the employee can resubmit, and keep the missed-punch path in WFM-SOL-001. An offline capture path remains a hypothesis. Reliability targets are not set in this stage. |
| Management systems | Workforce management. |
| Modules and submodules | MOD-031, SUB-0046. |
| Shared services and dependencies | MOD-053. MOD-059 is optional under DEP-0017. |
| Actors | Employee, manager. |
| Business rules | A failed attempt does not create payable time. Recovery uses the normal correction and approval path. |
| Expected customer value | A failed punch is not silent. The size of the benefit is unmeasured. |
| Measurement | Failed attempts later converted into an approved time record. |
| Evidence confidence | Low to medium. |
| Unresolved assumptions | Whether customers need offline capture, or mainly a reliable primary channel. |
| Trace | WFM-PAIN-006. |

## Responses deliberately not designed

- WFM-PRB-007 through WFM-PRB-011.
- A new approval module, reporting module, or timesheet module.
- Hotel room workflows and restaurant service workflows.
- Pricing, packaging, and technical integration design.
