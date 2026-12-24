# Manual semantic review

Date: 2026-12-24
Reviewer: Stage 14A specification pass. This is not the independent audit.

Structural counts were not treated as semantic completeness.

## Mappings reviewed

- ORG-0001 and ORG-0002 are documentation requirements. Corrected module is blank. They are not mapped to module activation or to a shared access rule.
- ORG-0156 remains an attendance correction comment, not a facility field.
- ORG-0197 and ORG-0202 remain facility request fields.
- ORG-0340 and ORG-0341 remain work-order assignment fields.
- Meetings remain specified without an invented canonical module. AR-DEC-005.

## Behavior reviewed

- FEAT-00019 creates a maintenance request. Work-order creation remains a later authorized conversion. A hotel service request is not used.
- FEAT-00230, FEAT-00225, FEAT-00209, and FEAT-00186 record two multi-business alternatives. Neither alternative is approved.
- Inspection PASS does not release a room while HRS-DEC-003 is open.
- Payroll features specify inputs and refusal and do not invent a formula.
- Checkout does not release a room. Room release stays separate from housekeeping inspection.

## Permissions reviewed

- Original dotted codes are preserved in the permission matrix.
- Facility create, manage, assign, execute, verify, and view use different codes.
- Housekeeping clean, assign, inspect, and lost-and-found use different codes.
- Task create and task execute remain distinct original codes.
- Proposed codes are labeled proposed.

## Workflow reviewed

- State-changing features have success, validation refusal, authorization refusal, duplicate, concurrent update, and recovery rows.
- Query and report features are classified as non-state operations and do not invent a state change.
- Current state and permission are written on the row.

## Limits of this review

A sample of contracts was read across foundation, attendance, housekeeping, facility, payroll, and membership. The remaining contracts were generated from each feature's functional requirement, acceptance criterion, and prior feature-specific rule. Generation does not replace the independent audit.

Contract fields that restate shared access, audit, and API conventions are shared rules. Feature-specific behavior is in the objective, business rules, inputs, acceptance criterion, and unresolved decision.
