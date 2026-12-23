# Customer value and validation matrix

Date: 2026-12-23
Status: Proposed indicators. No customer metric was collected. No target value is set.
Stage 3 measurements WFM-MEAS-001 through WFM-MEAS-008 are retained and tied to the challenged problems.

| Value ID | Customer value | Problem and solution | Indicator | Baseline status | Validation method | Pass condition for a later trial | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| WFM-VAL-001 | Incomplete time is corrected before approval | WFM-PRB-001, WFM-SOL-001 | WFM-MEAS-001: missing clock-outs corrected before timesheet approval | Proposed. No workzenX baseline. | Later prototype or operating trial. Count exceptions open at approval. | No timesheet is approved while a blocking clock exception remains. | High that the indicator matches the control. Unmeasured. |
| WFM-VAL-002 | Correction does not wait until period end | WFM-PRB-001, WFM-SOL-001 | WFM-MEAS-002: time from exception creation to resolution | Proposed. | Measure elapsed time in a trial. | Exceptions are decided in the open pay period. No numeric target yet. | Medium. Customer delay is review-based. |
| WFM-VAL-003 | Payroll handoff does not hide excluded time | WFM-PRB-002, WFM-SOL-002 | WFM-MEAS-003: pay periods handed off with zero unresolved blocking items | Proposed. | Inspect readiness lists before a simulated handoff. | A handoff with an open dispute or identity mismatch cannot be marked complete. | High for the control. Medium for customer frequency. |
| WFM-VAL-004 | Approved leave does not silently keep the person scheduled | WFM-PRB-003, WFM-SOL-003 | WFM-MEAS-004: approved leave records that still overlap a published shift | Proposed. | Simulate leave approval with an overlapping shift. | Overlap count is zero unless an audited override was recorded. | High for the documented limitation. Medium for demand. |
| WFM-VAL-005 | An uncovered shift is visible until confirmed | WFM-PRB-004, WFM-SOL-004 | WFM-MEAS-005: time from absence or drop to confirmed replacement; shifts that start without a confirmed assignee | Proposed. | Simulate an unanswered coverage request. | The shift remains uncovered while the request is unanswered. | Medium. Coverage tools already exist. |
| WFM-VAL-006 | A multi-location close shows the unfinished location | WFM-PRB-005, WFM-SOL-005 | WFM-MEAS-006: locations not ready at the intended close time | Proposed. | Simulate two locations with one still unapproved. | The period is not shown as ready. | Medium for the constraint. Low for customer demand. |
| WFM-VAL-007 | Publication does not hide an unresolved conflict | WFM-SOL-003, WFM-SOL-004 | WFM-MEAS-007: shifts published with an unresolved conflict or warning | Proposed. | Review the publish decision in a later demonstration. | A blocking overlap is resolved or explicitly overridden before employees rely on the shift. | Medium. Homebase Schedule Builder already blocks some conflicts, WFM-SRC-093. |
| WFM-VAL-008 | Attendance can be completed alone | Standalone operation, WFM-HYP-006 | WFM-MEAS-008: standalone attendance cycles completed without scheduling or payroll | Proposed. | Run the attendance-only journey with those modules inactive. | Clock, correction, and approval finish. | High that the cycle is a valid test. Unmeasured. |
| WFM-VAL-009 | A later dispute reopens pay readiness | WFM-PRB-002, WFM-SOL-002 | Count of disputes after close that return the time to unapproved and remove it from the handoff set | Proposed. | Simulate a dispute after a close. | Readiness returns to blocked until re-approval. | High that 7shifts documents this behavior, WFM-SRC-044. |
| WFM-VAL-010 | A failed clock attempt is not silent | WFM-PRB-006, WFM-SOL-006 | Failed attempts later converted into an approved time record | Proposed. | Product-quality test, not only a workflow demonstration. | The failed attempt is visible and can enter the correction path. | Low. |

## What would count as validation

A later prototype can show that the proposed states and blocks are understandable. It cannot prove customer value or competitive preference. Customer interviews, operating trials, and named jurisdictions remain outside this stage.

Vendor marketing percentages are not used as value evidence.
