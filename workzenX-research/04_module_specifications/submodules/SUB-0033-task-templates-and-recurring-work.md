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

Templates do not cross businesses unless an explicit share is configured.

- BR-00009 (VERIFIED): The system shall create recurring work from a configured recurrence rule.
- BR-00015 (VERIFIED): The system shall allow an authorized user to save a task template and apply it to create a task.

## Exceptions and error scenarios

Missing schedule, retired template, and recurrence in a deactivated module.

## Audit requirements

Record template save, template use, and recurring creation.

## Reporting requirements

Managers can list templates and recurring tasks for the permitted business.

## Acceptance criteria

- AC-000009: An authorized actor can complete the behavior in FR-000009, and an unauthorized actor or wrong business context is refused. Given Create recurring work is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000015: An authorized actor can complete the behavior in FR-000015, and an unauthorized actor or wrong business context is refused. Given Save and apply a task template is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
