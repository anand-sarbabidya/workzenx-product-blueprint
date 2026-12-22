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

When Configurable Workflow Management is not activated for the business, this default task behaviour applies. The task type decides whether approval is required. A published configurable workflow is used only when that separately sold module is activated. Absence of Configurable Workflow Management does not block task creation, assignment, completion, or the default approval flag.

## Notifications

Notify assignees, approvers, and escalation recipients.

## Business rules

- BR-00005 (confirmed_constraint): A work item belongs to exactly one business. An update cannot move the work item to another business.
- BR-00006 (confirmed_constraint): A subtask belongs to its parent work item and to the same business as that parent.
- BR-00008 (confirmed_constraint): Custom fields and task types configured for one business are not available in another business unless an explicit share exists.
- BR-00010 (confirmed_constraint): A work item may be shared only with a participant who is authorized for the owning business, unless a cross-business grant exists.
- BR-00011 (confirmed_constraint): An internal team message is visible only to permitted participants in the business context of the related work.
- BR-00013 (configurable_policy): An attachment is accepted only when its type and size meet the business configuration. Rejected attachments are not stored as task content.
- BR-00014 (confirmed_constraint): Following a work item does not grant permission to change it.
- BR-00016 (confirmed_constraint): A spreadsheet import writes work items only into the selected business. Rows that fail validation are rejected and reported.
- BR-00019 (confirmed_constraint): A shift task list may be assigned only to employees covered by that shift in the same business.
- BR-00021 (configurable_policy): Time tracked against a work item is recorded in the work item's business and does not by itself approve attendance or payroll.
- BR-00036 (configurable_policy): A task type is available only in the business that defined it, unless that type is explicitly shared.
- BR-00037 (confirmed_constraint): Completing a checklist item does not complete the parent task unless the business policy says checklist completion is sufficient.
- BR-00038 (confirmed_constraint): A comment is stored on the work item and remains subject to the same business visibility as the work item.
- BR-00041 (confirmed_constraint): Every assignee must be eligible in the task's business, or covered by an explicit cross-business grant.
- BR-00052 (configurable_policy): Whether priority and deadline are mandatory is a business task policy. When a deadline is set, escalation uses that deadline.
- BR-00053 (configurable_policy): When the task type requires approval, completion is not final until an authorized approver approves it. Rejection requires a reason.
- BR-00054 (confirmed_constraint): Reassignment records the previous assignees, the new assignees, the actor, and the time. The previous assignee loses execution rights unless retained.
- BR-00055 (configurable_policy): A task escalates when its deadline passes without the completion or approval required by the business policy. The escalation recipient is configured by the business.
- BR-00056 (configurable_policy): A completed task may be reopened only by an actor whose role permits reopening. Reopening records the actor and returns the task to an open state.
- BR-00057 (unresolved_decision): Cross-business task assignment is refused unless an explicit grant exists. The grant model remains unresolved under MBD-004.
- BR-00082 (configurable_policy): A task with an open blocking dependency cannot be completed unless an authorized override is recorded. Whether a dependency is blocking is configured on the dependency.
- BR-00085 (confirmed_constraint): A business task report excludes other businesses. A consolidated task report is produced only when the requester holds the consolidated reporting grant.
- BR-00088 (confirmed_constraint): Purchase of Attendance Management is not required to assign a task when a minimum assignee record exists.

## Exceptions and error scenarios

Inactive module, unauthorized assignee, open blocking dependency, and report request outside the permitted business.

## Audit requirements

Record create, update, assignment, status, approval, reassignment, escalation, completion, and reopening.

## Reporting requirements

Business task reports cover status, overdue work, and assignee load. Consolidated reports require a parent-level grant.

## Acceptance criteria

- AC-000005: FR-000005 / FEAT-00030: The work item is stored in Hotel-A with the new title. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A has task type 'Guest follow-up'. Configuration: Task management active in Hotel-A. Actor and permission scope: Task manager of Hotel-A. Action or trigger: Create a work item and then update its title. Expected result: The work item is stored in Hotel-A with the new title. Expected state transition or data change: Work item created, then updated. Alternative outcome: Manager cancels the update and the previous title remains. Failure and exception behavior: A Software-B user cannot update the Hotel-A work item. Example values are illustrative.
- AC-000006: FR-000006 / FEAT-00031: The subtask is linked to T-10 in Hotel-A. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A work item T-10 exists. Configuration: Task management active. Actor and permission scope: Task manager of Hotel-A. Action or trigger: Add subtask T-10.1. Expected result: The subtask is linked to T-10 in Hotel-A. Expected state transition or data change: Parent gains one subtask. Alternative outcome: Manager deletes the unused subtask before work starts, if the business policy allows deletion. Failure and exception behavior: A subtask cannot be attached to a work item in another business. Example values are illustrative.
- AC-000008: FR-000008 / FEAT-00034: Both are available on Hotel-A tasks. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A has no custom field 'Room'. Configuration: Task management active. Actor and permission scope: Business administrator of Hotel-A. Action or trigger: Create custom field Room and task type Guest follow-up. Expected result: Both are available on Hotel-A tasks. Expected state transition or data change: Configuration records created for Hotel-A. Alternative outcome: Administrator retires an unused task type. Failure and exception behavior: Software-B tasks do not show the Hotel-A field. Example values are illustrative.
- AC-000010: FR-000010 / FEAT-00036: U-2 can open T-10. This is a draft acceptance criterion, not an executed software test. Initial data and state: Work item T-10 is in Hotel-A. User U-2 is a Hotel-A member. User U-9 is not. Configuration: No cross-business grant. Actor and permission scope: Task manager of Hotel-A. Action or trigger: Share T-10 with U-2. Expected result: U-2 can open T-10. Expected state transition or data change: Share record created. Alternative outcome: Manager removes the share. Failure and exception behavior: Share with U-9 is refused. Example values are illustrative.
- AC-000011: FR-000011 / FEAT-00049: Permitted participants can read the message. This is a draft acceptance criterion, not an executed software test. Initial data and state: U-2 and the task manager are permitted Hotel-A participants. Configuration: Task management active. Actor and permission scope: Task manager. Action or trigger: Send an internal message about T-10. Expected result: Permitted participants can read the message. Expected state transition or data change: Message stored on the work context. Alternative outcome: Sender edits the message only if the business policy allows edits. Failure and exception behavior: A Software-B user cannot read the Hotel-A message. Example values are illustrative.
- AC-000013: FR-000013 / FEAT-00058: The file and comment are stored on T-10. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-10 is open. Illustrative attachment limit is configured by the business. Configuration: Attachment type PDF allowed. Actor and permission scope: Assignee of T-10. Action or trigger: Attach a permitted file and add a comment. Expected result: The file and comment are stored on T-10. Expected state transition or data change: Work item gains attachment and comment. Alternative outcome: User removes an attachment they are allowed to remove. Failure and exception behavior: A disallowed file type is refused and not stored. Example values are illustrative.
- AC-000014: FR-000014 / FEAT-00059: U-2 receives later updates. This is a draft acceptance criterion, not an executed software test. Initial data and state: U-2 can view T-10 but cannot edit it. Configuration: Follow enabled. Actor and permission scope: User U-2. Action or trigger: Follow T-10. Expected result: U-2 receives later updates. Expected state transition or data change: Follow record created. Alternative outcome: U-2 unfollows. Failure and exception behavior: Following does not allow U-2 to edit T-10. Example values are illustrative.
- AC-000016: FR-000016 / FEAT-00061: Two work items are created. The invalid row is rejected and reported. This is a draft acceptance criterion, not an executed software test. Initial data and state: Import file has two valid rows and one row missing a title. Illustrative file only. Configuration: Task management active in Hotel-A. Actor and permission scope: Task manager of Hotel-A. Action or trigger: Import the spreadsheet into Hotel-A. Expected result: Two work items are created. The invalid row is rejected and reported. Expected state transition or data change: Hotel-A work-item count increases by two. Alternative outcome: Manager corrects the file and imports the rejected row. Failure and exception behavior: Import into Software-B by a Hotel-A-only manager is refused. Example values are illustrative.
- AC-000019: FR-000019 / FEAT-00079: E-100 receives the list. E-200 does not. This is a draft acceptance criterion, not an executed software test. Initial data and state: Shift S-1 in Hotel-A covers E-100 and not E-200. Configuration: Shift context available. Actor and permission scope: Task manager. Action or trigger: Assign shift task list L-1 to S-1. Expected result: E-100 receives the list. E-200 does not. Expected state transition or data change: Assignments created for covered employees. Alternative outcome: Manager removes the list before the shift starts. Failure and exception behavior: Assignment to an employee outside the shift is refused. Example values are illustrative.
- AC-000021: FR-000021 / FEAT-00085: The time entry is stored on T-10. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-10 is assigned to E-100. Configuration: Time tracking enabled. Illustrative duration 30 minutes. Actor and permission scope: Employee E-100. Action or trigger: Record time against T-10. Expected result: The time entry is stored on T-10. Expected state transition or data change: Work item time total increases. Alternative outcome: Employee corrects an unapproved time entry. Failure and exception behavior: Time tracking does not mark attendance as approved. Example values are illustrative.
- AC-000036: FR-000036 / FEAT-00155: The new type can be selected on Hotel-A tasks. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A has task type Guest follow-up. Configuration: Task management active. Actor and permission scope: Business administrator. Action or trigger: Define task type Maintenance follow-up. Expected result: The new type can be selected on Hotel-A tasks. Expected state transition or data change: Task type stored. Alternative outcome: Administrator retires an unused type. Failure and exception behavior: Software-B cannot select the Hotel-A type unless it is shared. Example values are illustrative.
- AC-000037: FR-000037 / FEAT-00156: Checklist items are complete. T-10 remains open. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-10 has a checklist with two items. Configuration: Checklist completion does not auto-complete the task. Actor and permission scope: Assignee. Action or trigger: Complete both checklist items. Expected result: Checklist items are complete. T-10 remains open. Expected state transition or data change: Checklist items open to complete. Alternative outcome: Assignee reopens a checklist item. Failure and exception behavior: Checklist completion alone does not complete T-10 under this configuration. Example values are illustrative.
- AC-000038: FR-000038 / FEAT-00157: The comment is stored on T-10. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-10 is visible to the assignee. Configuration: Task management active. Actor and permission scope: Assignee. Action or trigger: Add a comment. Expected result: The comment is stored on T-10. Expected state transition or data change: Comment count increases. Alternative outcome: Author edits the comment if policy allows. Failure and exception behavior: A user who cannot see T-10 cannot comment. Example values are illustrative.
- AC-000041: FR-000041 / FEAT-00185: Both assignees are stored. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-10 is in Hotel-A. E-100 and E-101 belong to Hotel-A. Configuration: Task management active. Actor and permission scope: Task manager. Action or trigger: Assign T-10 to E-100 and E-101. Expected result: Both assignees are stored. Expected state transition or data change: Task gains two assignees. Alternative outcome: Manager removes one assignee. Failure and exception behavior: Assignment to a Software-B-only person is refused without a grant. Example values are illustrative.
- AC-000052: FR-000052 / FEAT-00204: T-10 stores both values. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-10 has no priority or deadline. Configuration: Business policy requires both. Illustrative priority High and deadline date only. Actor and permission scope: Task manager. Action or trigger: Set priority and deadline. Expected result: T-10 stores both values. Expected state transition or data change: Task updated. Alternative outcome: Manager changes the deadline. Failure and exception behavior: Save is refused if the business policy requires a deadline and none is set. Example values are illustrative.
- AC-000053: FR-000053 / FEAT-00205: Rejection returns T-10. Approval completes it. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-10 requires approval and is awaiting approval. Configuration: Approval required for the task type. Actor and permission scope: Task approver. Action or trigger: Reject with a reason, then approve a resubmission. Expected result: Rejection returns T-10. Approval completes it. Expected state transition or data change: Awaiting approval to rejected to awaiting approval to completed. Alternative outcome: Approver approves the first submission. Failure and exception behavior: Completion without required approval is refused. Example values are illustrative.
- AC-000054: FR-000054 / FEAT-00206: E-101 is the assignee. E-100 is recorded as previous assignee. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-10 is assigned to E-100. Configuration: Task management active. Actor and permission scope: Task manager. Action or trigger: Reassign T-10 to E-101. Expected result: E-101 is the assignee. E-100 is recorded as previous assignee. Expected state transition or data change: Assignment changes. Alternative outcome: Manager reassigns back to E-100. Failure and exception behavior: Reassignment to an ineligible person is refused. Example values are illustrative.
- AC-000055: FR-000055 / FEAT-00207: T-10 is escalated and the recipient is notified. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-10 is open and its deadline has passed. Illustrative deadline only. Configuration: Escalation recipient configured. Actor and permission scope: Scheduled deadline check. Action or trigger: The deadline passes without required completion. Expected result: T-10 is escalated and the recipient is notified. Expected state transition or data change: Open to escalated. Alternative outcome: Task completed before the deadline and no escalation occurs. Failure and exception behavior: Escalation is not recorded as completion. Example values are illustrative.
- AC-000056: FR-000056 / FEAT-00208: T-10 is open again. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-10 is completed. Configuration: Reopening permitted for the task manager role. Actor and permission scope: Task manager. Action or trigger: Reopen T-10. Expected result: T-10 is open again. Expected state transition or data change: Completed to open. Alternative outcome: Manager leaves T-10 completed. Failure and exception behavior: An employee without reopen permission cannot reopen it. Example values are illustrative.
- AC-000057: FR-000057 / FEAT-00209: The assignment is refused. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-10 belongs to Hotel-A. E-200 belongs only to Software-B. Configuration: No cross-business grant. Actor and permission scope: Hotel-A task manager. Action or trigger: Assign T-10 to E-200. Expected result: The assignment is refused. Expected state transition or data change: Assignees unchanged. Alternative outcome: Assignment succeeds after an explicit grant is recorded. Failure and exception behavior: The grant model remains unresolved under MBD-004. Example values are illustrative.
- AC-000082: FR-000082 / FEAT-00234: Completion is refused. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-11 depends on T-10. T-10 is still open. Dependency is blocking. Configuration: Task management active. Actor and permission scope: Assignee of T-11. Action or trigger: Attempt to complete T-11. Expected result: Completion is refused. Expected state transition or data change: T-11 remains open. Alternative outcome: Completion succeeds after T-10 is completed, or after an authorized override. Failure and exception behavior: A non-blocking dependency does not prevent completion. Example values are illustrative.
- AC-000085: FR-000085 / FEAT-00237: Only Hotel-A tasks are returned. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A and Software-B both have tasks. Configuration: Requester is Hotel-A task manager without consolidated grant. Actor and permission scope: Hotel-A task manager. Action or trigger: Run the task report. Expected result: Only Hotel-A tasks are returned. Expected state transition or data change: No data change. Alternative outcome: Granted parent-level manager runs a consolidated report. Failure and exception behavior: Hotel-A manager request for Software-B tasks is refused. Example values are illustrative.
- AC-000094: Concrete task assignment case: assign two eligible employees. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-10 is unassigned in Hotel-A. E-100 and E-101 belong to Hotel-A. E-200 belongs only to Software-B. Configuration: task management active; no cross-business grant. Actor and permission scope: Hotel-A task manager. Action or trigger: assign T-10 to E-100 and E-101, then attempt E-200. Expected result: first assignment stored and E-200 refused. Expected state transition or data change: assignee list becomes E-100 and E-101. Alternative outcome: E-200 assignment succeeds only after an explicit grant. Failure and exception behavior: the refusal is audited. Example values are illustrative.
- AC-000095: Concrete task completion case: approval then completion, and reopening. This is a draft acceptance criterion, not an executed software test. Initial data and state: T-10 is awaiting approval. Configuration: the task type requires approval and the manager may reopen. Actor and permission scope: task approver, then task manager. Action or trigger: approve T-10, then reopen it. Expected result: T-10 completes, then returns to open. Expected state transition or data change: awaiting approval to completed to open. Alternative outcome: rejection with a reason returns T-10 to the assignees. Failure and exception behavior: completion before required approval is refused. Example values are illustrative.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
