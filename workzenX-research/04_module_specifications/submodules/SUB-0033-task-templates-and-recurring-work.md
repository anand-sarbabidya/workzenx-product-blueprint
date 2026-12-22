# SUB-0033 Task templates and recurring work

Status: Phase 4 submodule specification draft. Not implementation-ready.
Parent module: MOD-023 Task management

## Feature inventory

- FEAT-00035 Create recurring work (VERIFIED). FR-000009: The system shall create recurring work from a configured recurrence rule.
- FEAT-00060 Save and apply a task template (VERIFIED). FR-000015: The system shall allow an authorized user to save a task template and apply it to create a task.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000009 (VERIFIED): The system shall create recurring work from a configured recurrence rule.
- FR-000015 (VERIFIED): The system shall allow an authorized user to save a task template and apply it to create a task.

## User roles and actors

Task manager saves a template and defines recurrence. The system creates the recurring task.

## Required master data

Task template and recurrence rule.

## Preconditions and triggers

- Preconditions: Task management is active. The manager is authorized for the business.
- Trigger: A template is saved, a template is applied, or a recurrence date arrives.

## Inputs and outputs

- Inputs: Template content, recurrence rule, and business.
- Outputs: Saved template, created task, and audit entry.

## Processing rules

Save the template in the business. Apply it to create a task with the template defaults. Create recurring work when the schedule is due, using the business workflow and task type.

## Statuses and transitions

Template active or retired. Recurrence active or stopped.

## Validation requirements

A retired template cannot create a new task. Recurrence requires a schedule and a business.

## Configuration requirements

Template fields and recurrence schedule are business-specific.

## Permissions

Only authorized task managers save templates or stop recurrence.

## Approval and rejection rules

A task created from a template follows the same approval rule as a manually created task of that type.

## Notifications

Notify assignees when a recurring task is created.

## Business rules

- BR-00009 (configurable_policy): Recurring work is created only while the recurrence rule is active and the owning module is active for that business.
- BR-00015 (confirmed_constraint): A retired task template cannot create a new task. Applying a template copies defaults and does not change the template.

## Exceptions and error scenarios

Missing schedule, retired template, and recurrence in a deactivated module.

## Audit requirements

Record template save, template use, and recurring creation.

## Reporting requirements

Managers can list templates and recurring tasks for the permitted business.

## Acceptance criteria

- AC-000009: FR-000009 / FEAT-00035: One recurring work item is created in Hotel-A. This is a draft acceptance criterion, not an executed software test. Initial data and state: Recurrence rule R-1 is active for Hotel-A and due today. Illustrative date only. Configuration: Task management active. Actor and permission scope: Scheduled recurrence. Action or trigger: The due time arrives. Expected result: One recurring work item is created in Hotel-A. Expected state transition or data change: Recurrence remains active. New work item is open. Alternative outcome: Manager stops the recurrence and the next due time creates nothing. Failure and exception behavior: A deactivated task module creates no recurring work. Example values are illustrative.
- AC-000015: FR-000015 / FEAT-00060: A new task is created with the template defaults. This is a draft acceptance criterion, not an executed software test. Initial data and state: Template 'Daily opening' is active in Hotel-A. Configuration: Task management active. Actor and permission scope: Task manager. Action or trigger: Apply the template. Expected result: A new task is created with the template defaults. Expected state transition or data change: Template unchanged. New task open. Alternative outcome: Manager saves a revised template for future use. Failure and exception behavior: A retired template cannot create a task. Example values are illustrative.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
