# SUB-0041 Preventive maintenance

Status: tranche_4 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-027 Maintenance management and CMMS

## Feature inventory

- FEAT-00021 Plan and schedule preventive maintenance (PARTIALLY VERIFIED). FR-000271: The system shall allow an authorized user to plan and schedule preventive maintenance.
- FEAT-00050 Control a preventive-maintenance cycle (VERIFIED). FR-000272: The system shall control a preventive-maintenance cycle from due work to recorded completion.
- FEAT-00335 Generate due preventive work (PROPOSED). FR-000285: The system shall generate due preventive-maintenance work from an active schedule.
- FEAT-00336 Defer preventive maintenance (PROPOSED). FR-000286: The system shall allow an authorized user to defer due preventive maintenance.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000271 (PARTIALLY VERIFIED): The system shall allow an authorized user to plan and schedule preventive maintenance.
- FR-000272 (VERIFIED): The system shall control a preventive-maintenance cycle from due work to recorded completion.
- FR-000285 (PROPOSED): The system shall generate due preventive-maintenance work from an active schedule.
- FR-000286 (PROPOSED): The system shall allow an authorized user to defer due preventive maintenance.

## Actors and responsibilities

Planner maintains preventive schedules. System generates due work. Technician completes the cycle. Supervisor may defer due work.

## Master data requirements

Asset or location, preventive schedule, due work, and completion record.

## Preconditions and triggers

A schedule is active and the due point has been reached.

## Inputs and outputs

Inputs are asset, interval, due work, and completion or deferral reason. Outputs are generated work and cycle state.

## Business processing logic

Generate due work from the active schedule. Completion closes the cycle and sets the next due point. Deferral keeps the cycle open.

## Validation requirements

An inactive schedule generates no work. Deferral without a reason is refused.

## Configuration options

Service interval and whether deferral is allowed are configuration. No interval is sponsor-approved.

## Statuses and state transitions

Schedule active or inactive. Cycle due, deferred, or completed.

## Approval and rejection mechanisms

Deferral requires supervisor authority. Completion does not require a second approval.

## Permissions and data visibility

Planners see schedules for authorized businesses. Technicians see due work assigned through work orders.

## Notifications and escalations

Notify the planner when preventive work becomes due.

## Exception handling

Missing asset, inactive schedule, and unauthorized deferral are refused.

## Audit requirements

Record schedule changes, generation, deferral, and completion.

## Reporting requirements

Due and overdue preventive work is reported for the business.

## Business rules

- BR-00276 (configurable_policy): Preventive schedules are business configuration. No sponsor-approved service interval is fixed by this draft.
- BR-00277 (confirmed_constraint): A preventive cycle remains open until the due work is completed or an authorized deferral is recorded.
- BR-00290 (configurable_policy): Due work is generated only while the preventive schedule is active. Generation timing follows the configured interval.
- BR-00291 (configurable_policy): A deferral records the reason and the new due point. Whether deferral is allowed is business configuration.

## Acceptance criteria

- AC-000281: FR-000271 / FEAT-00021: Planner schedules a quarterly illustrative inspection for boiler B-1 at Harbor. The schedule is stored. The interval is an example. Quay does not receive the Harbor schedule. This is a draft acceptance criterion, not an executed software test.
- AC-000282: FR-000272 / FEAT-00050: The boiler cycle becomes due. Technician completes the generated work. The cycle records completion and the next due point is calculated from the configured interval. Skipping completion leaves the cycle open. This is a draft acceptance criterion, not an executed software test.
- AC-000295: FR-000285 / FEAT-00335: Boiler B-1 reaches its illustrative due date. The system generates preventive work PW-10. An inactive schedule generates nothing. This is a draft acceptance criterion, not an executed software test.
- AC-000296: FR-000286 / FEAT-00336: Supervisor defers PW-10 with reason parts unavailable. The cycle stays open with the new due point. Deferral without a reason is refused. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Preventive maintenance can operate with a local asset or location record when asset management is not purchased.

## Unresolved decisions

Regulatory inspection intervals remain unresolved and are not invented.
