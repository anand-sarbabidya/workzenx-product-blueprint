# SUB-0054 Training assignment

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-035 Learning management

## Feature inventory

- FEAT-00137 Assign hospitality training (PARTIALLY VERIFIED). FR-000392: The system shall assign hospitality training.
- FEAT-00429 Maintain a training course (PROPOSED). FR-000429: The system shall maintain a training course for a business.
- FEAT-00430 Record training completion (PROPOSED). FR-000430: The system shall record completion of an assigned training course.
- FEAT-00431 Identify overdue training (PROPOSED). FR-000431: The system shall identify an assigned training course that is past its due date and incomplete.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000392 (PARTIALLY VERIFIED): The system shall assign hospitality training.
- FR-000429 (PROPOSED): The system shall maintain a training course for a business.
- FR-000430 (PROPOSED): The system shall record completion of an assigned training course.
- FR-000431 (PROPOSED): The system shall identify an assigned training course that is past its due date and incomplete.

## Actors and responsibilities

Training coordinator maintains courses and assigns training. Learner completes the assignment. Manager reviews overdue assignments.

## Master data requirements

Business, course, learner, assignment, and completion.

## Preconditions and triggers

Learning is active. Trigger is course create, assignment, completion, or overdue review.

## Inputs and outputs

Inputs are course, learner, and due date. Outputs are assignment state.

## Business processing logic

Create the course for one business. Assign it to a learner. Completion records the result. An incomplete assignment past the due date is overdue.

## Validation requirements

Course and learner are required. Completion of an unassigned course is refused.

## Configuration options

Due dates and required courses are business configuration.

## Statuses and state transitions

Assigned, completed, overdue, or cancelled.

## Approval and rejection mechanisms

Waiving a required course may require manager authority.

## Permissions and data visibility

Learners see their own assignments. Coordinators see assignments for authorized businesses.

## Notifications and escalations

Notify the learner when training is assigned. Notify the manager when an assignment becomes overdue.

## Exception handling

Missing learner, duplicate open assignment, and wrong business are refused.

## Audit requirements

Record course, assignment, completion, waiver, and overdue state.

## Reporting requirements

Open and overdue assignments are reported for the permitted business.

## Business rules

- BR-00397 (confirmed_constraint): A training assignment belongs to one learner and one business.
- BR-00434 (confirmed_constraint): A course belongs to one business and can be assigned only while active.
- BR-00435 (confirmed_constraint): Completion is recorded only against an open assignment.
- BR-00436 (configurable_policy): Overdue identification uses the configured due date. No statutory deadline is defined.

## Acceptance criteria

- AC-000402: FR-000392 / FEAT-00137: Coordinator assigns Harbor course food safety to learner Asha. The assignment is stored. The course title is illustrative and not a statutory claim. This is a draft acceptance criterion, not an executed software test.
- AC-000439: FR-000429 / FEAT-00429: Coordinator creates Harbor course TR-10. The course can be assigned. An inactive course cannot be assigned. This is a draft acceptance criterion, not an executed software test.
- AC-000440: FR-000430 / FEAT-00430: Asha completes TR-10. The assignment becomes completed. Completion without an assignment is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000441: FR-000431 / FEAT-00431: TR-10 due date passes without completion. The assignment shows overdue. The due date is configuration. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Learning can operate without Hotel PMS.

## Unresolved decisions

No statutory training rule is invented.
