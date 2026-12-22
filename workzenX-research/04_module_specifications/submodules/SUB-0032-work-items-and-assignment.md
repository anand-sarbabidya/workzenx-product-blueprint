# SUB-0032 Work items and assignment

Status: Phase 4 submodule specification draft. Not implementation-ready.
Parent module: MOD-023 Task management

## Feature inventory

- FEAT-00030 Create and update a work item (VERIFIED). FR-000005: The system shall allow an authorized user to create and update a work item in the permitted business.
- FEAT-00031 Break work into subtasks and checklists (VERIFIED). FR-000006: The system shall allow an authorized user to break a work item into subtasks.
- FEAT-00034 Configure custom fields and task types (VERIFIED). FR-000008: The system shall allow an authorized administrator to configure custom fields and task types for a business.
- FEAT-00036 Share a work item (VERIFIED). FR-000010: The system shall allow an authorized user to share a work item with another permitted participant.
- FEAT-00049 Send internal team messages (VERIFIED). FR-000011: The system shall allow permitted participants to send an internal team message about work.
- FEAT-00058 Attach files and comments to a work item (VERIFIED). FR-000013: The system shall allow an authorized user to attach a file or comment to a work item.
- FEAT-00059 Follow a work item (VERIFIED). FR-000014: The system shall allow a permitted user to follow a work item and receive its updates.
- FEAT-00061 Import work items from a spreadsheet (VERIFIED). FR-000016: The system shall allow an authorized user to import work items from a spreadsheet into the permitted business.
- FEAT-00079 Assign a shift task list (VERIFIED). FR-000019: The system shall allow an authorized user to assign a shift task list to the employees covered by that shift.
- FEAT-00085 Track time against work items (VERIFIED). FR-000021: The system shall allow a permitted user to track time against a work item.
- FEAT-00155 Define custom task types (VERIFIED). FR-000036: The system shall allow an authorized administrator to define custom task types for a business.
- FEAT-00156 Use a task checklist (VERIFIED). FR-000037: The system shall allow an authorized user to add and complete checklist items on a task.
- FEAT-00157 Comment on a work item (VERIFIED). FR-000038: The system shall allow a permitted participant to comment on a work item.
- FEAT-00185 Assign a work item to one or more people (VERIFIED). FR-000041: The system shall allow an authorized user to assign a work item to one or more people.
- FEAT-00204 Set task priority and deadline (PROPOSED). FR-000052: The system shall allow an authorized user to set a task priority and deadline.
- FEAT-00205 Approve or reject a task (PROPOSED). FR-000053: The system shall allow an authorized approver to approve or reject a task when approval is required.
- FEAT-00206 Reassign a task (PROPOSED). FR-000054: The system shall allow an authorized user to reassign a task and shall record the previous and new assignees.
- FEAT-00207 Escalate an overdue task (PROPOSED). FR-000055: The system shall escalate a task when its deadline passes without the required completion or approval.
- FEAT-00208 Complete and reopen a task (PROPOSED). FR-000056: The system shall allow an authorized user to complete a task and, where permitted, reopen a completed task.
- FEAT-00209 Assign a task across authorized businesses (PROPOSED). FR-000057: The system shall allow a task to be assigned across businesses only when an explicit cross-business grant exists.
- FEAT-00234 Record a task dependency (PROPOSED). FR-000082: The system shall allow an authorized user to record that one task depends on another task.
- FEAT-00237 Produce task reports (PROPOSED). FR-000085: The system shall produce task reports for the business context the requester is permitted to see, and consolidated task reports only when a parent-level grant exists.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000005 (VERIFIED): The system shall allow an authorized user to create and update a work item in the permitted business.
- FR-000006 (VERIFIED): The system shall allow an authorized user to break a work item into subtasks.
- FR-000008 (VERIFIED): The system shall allow an authorized administrator to configure custom fields and task types for a business.
- FR-000010 (VERIFIED): The system shall allow an authorized user to share a work item with another permitted participant.
- FR-000011 (VERIFIED): The system shall allow permitted participants to send an internal team message about work.
- FR-000013 (VERIFIED): The system shall allow an authorized user to attach a file or comment to a work item.
- FR-000014 (VERIFIED): The system shall allow a permitted user to follow a work item and receive its updates.
- FR-000016 (VERIFIED): The system shall allow an authorized user to import work items from a spreadsheet into the permitted business.
- FR-000019 (VERIFIED): The system shall allow an authorized user to assign a shift task list to the employees covered by that shift.
- FR-000021 (VERIFIED): The system shall allow a permitted user to track time against a work item.
- FR-000036 (VERIFIED): The system shall allow an authorized administrator to define custom task types for a business.
- FR-000037 (VERIFIED): The system shall allow an authorized user to add and complete checklist items on a task.
- FR-000038 (VERIFIED): The system shall allow a permitted participant to comment on a work item.
- FR-000041 (VERIFIED): The system shall allow an authorized user to assign a work item to one or more people.
- FR-000052 (PROPOSED): The system shall allow an authorized user to set a task priority and deadline.
- FR-000053 (PROPOSED): The system shall allow an authorized approver to approve or reject a task when approval is required.
- FR-000054 (PROPOSED): The system shall allow an authorized user to reassign a task and shall record the previous and new assignees.
- FR-000055 (PROPOSED): The system shall escalate a task when its deadline passes without the required completion or approval.
- FR-000056 (PROPOSED): The system shall allow an authorized user to complete a task and, where permitted, reopen a completed task.
- FR-000057 (PROPOSED): The system shall allow a task to be assigned across businesses only when an explicit cross-business grant exists.
- FR-000082 (PROPOSED): The system shall allow an authorized user to record that one task depends on another task.
- FR-000085 (PROPOSED): The system shall produce task reports for the business context the requester is permitted to see, and consolidated task reports only when a parent-level grant exists.

## User roles and actors

Task manager creates and assigns work. Employee performs work. Approver accepts or rejects. Parent-level manager sees consolidated reports only with a grant.

## Required master data

Task type, task, assignee, checklist, dependency, comment, attachment, and business context.

## Preconditions and triggers

- Preconditions: Task management is active. The actor is authorized for the business. Assignees have the minimum person identity.
- Trigger: Task creation, assignment, status change, approval, escalation, or report request.

## Inputs and outputs

- Inputs: Task type, title, priority, deadline, assignees, checklist, dependency, comment, attachment, and status action.
- Outputs: Task record, assignment, status, approval decision, escalation, report, and audit entry.

## Processing rules

Create or import the task. Assign one or more people. Track subtasks, checklists, comments, attachments, dependencies, and time where used. Move through configured statuses. Approve, reject, reassign, escalate, complete, or reopen. Keep the task in its business unless a cross-business grant exists.

## Statuses and transitions

Statuses are business-configurable. Completion and reopening are required behaviors. A dependent task cannot complete while a blocking dependency remains open, unless an authorized override is recorded.

## Validation requirements

Task type and business are required. Deadline and priority are required when the business policy says so. Cross-business assignment without a grant is refused.

## Configuration requirements

Task types, custom fields, statuses, priorities, and whether approval is required.

## Permissions

Task managers manage tasks in their business. Employees update assigned tasks. Cross-business assignment requires the tenant grant.

## Approval and rejection rules

When approval is required, completion waits for approval or rejection. Rejection records a reason and returns the task.

## Notifications

Notify assignees, approvers, and escalation recipients.

## Business rules

Hotel task types and software-company task types may differ in the same tenant. Shift task lists may be assigned when shift context exists.

- BR-00005 (VERIFIED): The system shall allow an authorized user to create and update a work item in the permitted business.
- BR-00006 (VERIFIED): The system shall allow an authorized user to break a work item into subtasks.
- BR-00008 (VERIFIED): The system shall allow an authorized administrator to configure custom fields and task types for a business.
- BR-00010 (VERIFIED): The system shall allow an authorized user to share a work item with another permitted participant.
- BR-00011 (VERIFIED): The system shall allow permitted participants to send an internal team message about work.
- BR-00013 (VERIFIED): The system shall allow an authorized user to attach a file or comment to a work item.
- BR-00014 (VERIFIED): The system shall allow a permitted user to follow a work item and receive its updates.
- BR-00016 (VERIFIED): The system shall allow an authorized user to import work items from a spreadsheet into the permitted business.
- BR-00019 (VERIFIED): The system shall allow an authorized user to assign a shift task list to the employees covered by that shift.
- BR-00021 (VERIFIED): The system shall allow a permitted user to track time against a work item.
- BR-00036 (VERIFIED): The system shall allow an authorized administrator to define custom task types for a business.
- BR-00037 (VERIFIED): The system shall allow an authorized user to add and complete checklist items on a task.
- BR-00038 (VERIFIED): The system shall allow a permitted participant to comment on a work item.
- BR-00041 (VERIFIED): The system shall allow an authorized user to assign a work item to one or more people.
- BR-00052 (PROPOSED): The system shall allow an authorized user to set a task priority and deadline.
- BR-00053 (PROPOSED): The system shall allow an authorized approver to approve or reject a task when approval is required.
- BR-00054 (PROPOSED): The system shall allow an authorized user to reassign a task and shall record the previous and new assignees.
- BR-00055 (PROPOSED): The system shall escalate a task when its deadline passes without the required completion or approval.
- BR-00056 (PROPOSED): The system shall allow an authorized user to complete a task and, where permitted, reopen a completed task.
- BR-00057 (PROPOSED): The system shall allow a task to be assigned across businesses only when an explicit cross-business grant exists.
- BR-00082 (PROPOSED): The system shall allow an authorized user to record that one task depends on another task.
- BR-00085 (PROPOSED): The system shall produce task reports for the business context the requester is permitted to see, and consolidated task reports only when a parent-level grant exists.

## Exceptions and error scenarios

Inactive module, unauthorized assignee, open blocking dependency, and report request outside the permitted business.

## Audit requirements

Record create, update, assignment, status, approval, reassignment, escalation, completion, and reopening.

## Reporting requirements

Business task reports cover status, overdue work, and assignee load. Consolidated reports require a parent-level grant.

## Acceptance criteria

- AC-000005: An authorized actor can complete the behavior in FR-000005, and an unauthorized actor or wrong business context is refused. Given Create and update a work item is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000006: An authorized actor can complete the behavior in FR-000006, and an unauthorized actor or wrong business context is refused. Given Break work into subtasks and checklists is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000008: An authorized actor can complete the behavior in FR-000008, and an unauthorized actor or wrong business context is refused. Given Configure custom fields and task types is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000010: An authorized actor can complete the behavior in FR-000010, and an unauthorized actor or wrong business context is refused. Given Share a work item is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000011: An authorized actor can complete the behavior in FR-000011, and an unauthorized actor or wrong business context is refused. Given Send internal team messages is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000013: An authorized actor can complete the behavior in FR-000013, and an unauthorized actor or wrong business context is refused. Given Attach files and comments to a work item is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000014: An authorized actor can complete the behavior in FR-000014, and an unauthorized actor or wrong business context is refused. Given Follow a work item is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000016: An authorized actor can complete the behavior in FR-000016, and an unauthorized actor or wrong business context is refused. Given Import work items from a spreadsheet is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000019: An authorized actor can complete the behavior in FR-000019, and an unauthorized actor or wrong business context is refused. Given Assign a shift task list is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000021: An authorized actor can complete the behavior in FR-000021, and an unauthorized actor or wrong business context is refused. Given Track time against work items is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000036: An authorized actor can complete the behavior in FR-000036, and an unauthorized actor or wrong business context is refused. Given Define custom task types is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000037: An authorized actor can complete the behavior in FR-000037, and an unauthorized actor or wrong business context is refused. Given Use a task checklist is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000038: An authorized actor can complete the behavior in FR-000038, and an unauthorized actor or wrong business context is refused. Given Comment on a work item is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000041: An authorized actor can complete the behavior in FR-000041, and an unauthorized actor or wrong business context is refused. Given Assign a work item to one or more people is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000052: An authorized actor can complete the behavior in FR-000052, and an unauthorized actor or wrong business context is refused. Given Set task priority and deadline is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000053: An authorized actor can complete the behavior in FR-000053, and an unauthorized actor or wrong business context is refused. Given Approve or reject a task is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000054: An authorized actor can complete the behavior in FR-000054, and an unauthorized actor or wrong business context is refused. Given Reassign a task is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000055: An authorized actor can complete the behavior in FR-000055, and an unauthorized actor or wrong business context is refused. Given Escalate an overdue task is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000056: An authorized actor can complete the behavior in FR-000056, and an unauthorized actor or wrong business context is refused. Given Complete and reopen a task is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000057: An authorized actor can complete the behavior in FR-000057, and an unauthorized actor or wrong business context is refused. Given Assign a task across authorized businesses is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000082: An authorized actor can complete the behavior in FR-000082, and an unauthorized actor or wrong business context is refused. Given Record a task dependency is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000085: An authorized actor can complete the behavior in FR-000085, and an unauthorized actor or wrong business context is refused. Given Produce task reports is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
