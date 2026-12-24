# Project and task execution contracts

Date: 2026-12-24
Status: Developer-level specification for review. Not implementation.
Shared rules: `00_SHARED_RULES.md`.

Task management can operate without hotel modules, attendance, payroll, or HRM when a minimum assignee identity exists. Configurable workflow is optional. When MOD-025 is inactive, task approval uses the task-type approval flag.

Future catalog features FEAT-00035 and FEAT-00060 are not given developer contracts here. Their distinct behavior is recorded in the feature register and the backlog.

Each task feature below has its own behavior. Shared access checks are cited, not copied as the feature rule.

## FEAT-00030 Create and update a work item

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Create a work item in the current business and update its editable fields before completion.
2. Actor: Task creator.
3. Permission and scope: `tasks.task.create` for create. Update uses the same create authority or the assignee execute authority for fields the assignee may change.
4. Entry point: Create or execute task. Proposed operation `POST /tasks` and `PATCH /tasks/{id}`.
5. Inputs: title maximum 220, description, priority, site when used, start, due, task type.
6. Preconditions: MOD-023 active. Title present. Due not before start.
7. Business rules: The work item belongs to the current business. A client business identifier is not authorization. Update does not complete the task.
8. Validation: Title longer than 220 returns 422. Due before start returns 422.
9. Success: Work item open.
10. State change: None to open on create. Update keeps the current state.
11. Records: Work item owned by MOD-023.
12. Cross-module effects: None required.
13. Notification and audit: Create and update audited.
14. API: `POST /tasks`. Same idempotency key returns the original task.
15. Failure: 422 or 403. No task stored.
16. Recovery: Correct fields and retry.
17. Acceptance: A task with due time before start is refused.
18. Sources: Task field specification; FR-000005.
19. Unresolved: AR-DEC-003 where COMPANY scope is used.
20. Dependencies: FEAT-00220 for MOD-023, assignee identity.

## FEAT-00155 Define custom task types

- Classification: Developer contract for review
- Operation class: Configuration change
- Module: MOD-023

1. Business objective: Define task types for one business, including whether that type requires approval.
2. Actor: Task administrator.
3. Permission and scope: Task configuration authority. Controlled recommendation `tasks.type.manage`.
4. Entry point: Task types. Proposed operation `POST /task-types`.
5. Inputs: type name, approval required flag, default priority.
6. Preconditions: MOD-023 active.
7. Business rules: Type name unique in the business. Approval required means completion waits for FEAT-00205. This default path does not require MOD-025.
8. Validation: Duplicate name 409.
9. Success: Task type stored.
10. State change: Configuration.
11. Records: Task type owned by MOD-023.
12. Cross-module effects: Work items reference the type.
13. Notification and audit: Type change audited.
14. API: `POST /task-types`.
15. Failure: Prior types unchanged.
16. Recovery: Retry with a unique name.
17. Acceptance: A task type in one business is not offered in another business.
18. Sources: FR-000036.
19. Unresolved: None for type definition.
20. Dependencies: FEAT-00220 for MOD-023.

## FEAT-00034 Configure custom fields and task types

- Classification: Developer contract for review
- Operation class: Configuration change
- Module: MOD-023

1. Business objective: Attach custom field definitions to task types.
2. Actor: Task administrator.
3. Permission and scope: Custom-field configuration authority from FEAT-00062, plus task type authority.
4. Entry point: Task type fields. Proposed operation `POST /task-types/{id}/custom-fields`.
5. Inputs: task type, field key, label, type, required rule.
6. Preconditions: Task type exists. Actor may configure custom fields.
7. Business rules: This feature configures fields on task types. FEAT-00155 defines the type. FEAT-00062 restricts who may configure fields. A required custom field blocks completion when empty.
8. Validation: Duplicate field key on the type 409. Operator without configuration permission 403.
9. Success: Field definition attached to the task type.
10. State change: Configuration.
11. Records: Task custom field definition owned by MOD-023.
12. Cross-module effects: None.
13. Notification and audit: Field definition audited.
14. API: `POST /task-types/{id}/custom-fields`.
15. Failure: Prior definition remains.
16. Recovery: Correct the field and retry.
17. Acceptance: An assignee cannot add a custom field definition.
18. Sources: FR-000008; FEAT-00062.
19. Unresolved: MBD-005 if fields are later proposed as tenant-shared.
20. Dependencies: FEAT-00155, FEAT-00062.

## FEAT-00185 Assign a work item to one or more people

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Assign an open work item to one or more active people in scope.
2. Actor: Task assigner.
3. Permission and scope: `tasks.task.create` or assignment authority. Assignees must be in scope.
4. Entry point: Task assignment. Proposed operation `POST /tasks/{id}/assignments`.
5. Inputs: task, assignee identifiers.
6. Preconditions: Task open or in progress. Each assignee active and in the business.
7. Business rules: Multiple assignees are allowed. An assignee outside the business is refused. Assignment does not complete the task.
8. Validation: Inactive assignee 422. Empty assignee list 422.
9. Success: Assignees recorded.
10. State change: Open to assigned when at least one assignee is stored.
11. Records: Assignment owned by MOD-023.
12. Cross-module effects: Assignees are notified.
13. Notification and audit: Assignment audited.
14. API: `POST /tasks/{id}/assignments`.
15. Failure: Prior assignees remain.
16. Recovery: Correct the assignee list and retry.
17. Acceptance: Assigning a person from another business is refused.
18. Sources: FR-000041; task field assignee rule.
19. Unresolved: MBD-004.
20. Dependencies: FEAT-00030, active person record.

## FEAT-00206 Reassign a task

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Replace assignees and keep the previous and new assignees in history.
2. Actor: Task assigner.
3. Permission and scope: Assignment authority.
4. Entry point: Task reassignment. Proposed operation `POST /tasks/{id}/reassignment`.
5. Inputs: task, new assignees, reason.
6. Preconditions: Task assigned or in progress. New assignees active and in scope.
7. Business rules: Reassignment records previous and new assignees. It does not reset completed checklist items. A completed task must be reopened before reassignment.
8. Validation: Completed task 409. Missing reason 422.
9. Success: New assignees stored.
10. State change: Assignees change. Task state remains assigned or in progress.
11. Records: Assignment history owned by MOD-023.
12. Cross-module effects: Previous assignee loses execute authority for that task. New assignee gains it.
13. Notification and audit: Reassignment audited and notified.
14. API: `POST /tasks/{id}/reassignment`.
15. Failure: Prior assignees remain.
16. Recovery: Retry reassignment.
17. Acceptance: Reassignment history shows the previous assignee.
18. Sources: FR-000054.
19. Unresolved: None.
20. Dependencies: FEAT-00185.

## FEAT-00204 Set task priority and deadline

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Set priority and deadline on a work item.
2. Actor: Task creator or authorized updater.
3. Permission and scope: `tasks.task.create` or update authority.
4. Entry point: Task form.
5. Inputs: priority LOW, MEDIUM, HIGH, or CRITICAL; due time.
6. Preconditions: Task exists and is not completed.
7. Business rules: Deadline is the due time used by overdue escalation. Changing priority does not change assignees.
8. Validation: Unknown priority 422. Due before start 422.
9. Success: Priority and deadline stored.
10. State change: Task content only.
11. Records: Work item owned by MOD-023.
12. Cross-module effects: Escalation reads the deadline. FEAT-00207.
13. Notification and audit: Change audited.
14. API: `PATCH /tasks/{id}`.
15. Failure: Prior values remain.
16. Recovery: Resubmit valid values.
17. Acceptance: An unknown priority is refused.
18. Sources: Task field priority; FR-000052.
19. Unresolved: None.
20. Dependencies: FEAT-00030.

## FEAT-00031 Break work into subtasks and checklists

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Add subtasks under a parent work item.
2. Actor: Task creator or assignee.
3. Permission and scope: `tasks.task.create` or `tasks.task.execute` on the parent.
4. Entry point: Task detail. Proposed operation `POST /tasks/{id}/subtasks`.
5. Inputs: parent task, subtask title.
6. Preconditions: Parent task exists and is not cancelled.
7. Business rules: A subtask belongs to the same business as the parent. Completing the parent is blocked while a required subtask is incomplete. Checklist items are FEAT-00156 and are not the same record as a subtask.
8. Validation: Missing title 422. Parent in another business 403.
9. Success: Subtask created.
10. State change: Subtask open. Parent state unchanged.
11. Records: Subtask owned by MOD-023.
12. Cross-module effects: None.
13. Notification and audit: Subtask creation audited.
14. API: `POST /tasks/{id}/subtasks`.
15. Failure: No subtask stored.
16. Recovery: Retry.
17. Acceptance: Completing a parent with an incomplete required subtask is refused.
18. Sources: FR-000006.
19. Unresolved: None.
20. Dependencies: FEAT-00030.

## FEAT-00156 Use a task checklist

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Add checklist items to a task and complete those items.
2. Actor: Assignee or task creator.
3. Permission and scope: `tasks.task.execute` or `tasks.task.create`.
4. Entry point: Task checklist.
5. Inputs: task, checklist item text, required flag, completion flag.
6. Preconditions: Task exists.
7. Business rules: A required checklist item that is incomplete blocks task completion. Completing a checklist item does not complete the task.
8. Validation: Empty item text 422.
9. Success: Checklist item stored or completed.
10. State change: Checklist item incomplete to complete. Task state unchanged.
11. Records: Checklist item owned by MOD-023.
12. Cross-module effects: Completion command reads required items.
13. Notification and audit: Checklist completion audited.
14. API: `POST /tasks/{id}/checklist-items`.
15. Failure: Prior checklist remains.
16. Recovery: Retry the item update.
17. Acceptance: Task completion with a failed required checklist item returns 422.
18. Sources: FR-000037; task completion acceptance.
19. Unresolved: None.
20. Dependencies: FEAT-00030.

## FEAT-00058 Attach files and comments to a work item

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Attach a file to a work item. Comments are FEAT-00157.
2. Actor: Permitted participant.
3. Permission and scope: Task read and execute scope. Attachment follows the task's visibility.
4. Entry point: Task attachments. Proposed operation `POST /tasks/{id}/attachments`.
5. Inputs: task, file, file name.
6. Preconditions: Caller can see the task. File policy accepts the file.
7. Business rules: This feature owns file attachment. A comment is a separate feature. An attachment does not change task state.
8. Validation: File rejected by file policy 422. Caller cannot see task 403.
9. Success: Attachment stored.
10. State change: None on the task lifecycle.
11. Records: Attachment owned by MOD-023.
12. Cross-module effects: None.
13. Notification and audit: Attachment audited.
14. API: `POST /tasks/{id}/attachments`.
15. Failure: No attachment stored.
16. Recovery: Upload a permitted file.
17. Acceptance: A user who cannot see the task cannot attach a file.
18. Sources: FR-000013.
19. Unresolved: File retention period.
20. Dependencies: FEAT-00030.

## FEAT-00157 Comment on a work item

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Add a comment to a work item the participant may see.
2. Actor: Permitted participant.
3. Permission and scope: Task visibility scope.
4. Entry point: Task comments. Proposed operation `POST /tasks/{id}/comments`.
5. Inputs: task, comment text.
6. Preconditions: Caller can see the task.
7. Business rules: A comment does not change task state. Empty comment is refused. Comment edit history is retained if a comment is later corrected.
8. Validation: Empty text 422.
9. Success: Comment stored.
10. State change: None on the task lifecycle.
11. Records: Comment owned by MOD-023.
12. Cross-module effects: Followers may be notified. FEAT-00059.
13. Notification and audit: Comment audited.
14. API: `POST /tasks/{id}/comments`.
15. Failure: No comment stored.
16. Recovery: Resubmit the comment.
17. Acceptance: Commenting does not complete the task.
18. Sources: FR-000038.
19. Unresolved: None.
20. Dependencies: FEAT-00030.

## FEAT-00049 Send internal team messages

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Send an internal message about work to permitted team participants.
2. Actor: Team participant.
3. Permission and scope: Team scope. The message does not widen task visibility.
4. Entry point: Team messages. Proposed operation `POST /task-messages`.
5. Inputs: business, recipients, message text, optional task reference.
6. Preconditions: Sender and recipients are members of the business.
7. Business rules: A team message is not a task comment. Referencing a task does not grant the recipient access the recipient does not already have. Recipients outside the business are refused.
8. Validation: Empty message 422. Recipient outside business 403.
9. Success: Message stored and recipients notified.
10. State change: Message sent. Task state unchanged.
11. Records: Internal message owned by MOD-023.
12. Cross-module effects: Notification delivery. FEAT-00193.
13. Notification and audit: Message audited.
14. API: `POST /task-messages`.
15. Failure: No message stored.
16. Recovery: Resend. Same idempotency key does not create a second message.
17. Acceptance: A message cannot be sent to a user outside the business.
18. Sources: FR-000011.
19. Unresolved: None.
20. Dependencies: FEAT-00218 membership, FEAT-00193.

## FEAT-00036 Share a work item

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Share a work item with another permitted participant in the same business.
2. Actor: Task creator or current assignee with share authority.
3. Permission and scope: Task share authority, business scope.
4. Entry point: Task share. Proposed operation `POST /tasks/{id}/shares`.
5. Inputs: task, participant.
6. Preconditions: Participant is an active member of the same business.
7. Business rules: Share grants visibility. It does not assign execution. Cross-business share is refused while MBD-004 and MBD-005 are open.
8. Validation: Participant outside business 403.
9. Success: Share recorded.
10. State change: Participant gains visibility. Task assignment unchanged.
11. Records: Share grant owned by MOD-023.
12. Cross-module effects: Shared participant can read the task.
13. Notification and audit: Share audited.
14. API: `POST /tasks/{id}/shares`.
15. Failure: No share stored.
16. Recovery: Retry with a permitted participant.
17. Acceptance: Sharing does not make the recipient the assignee.
18. Sources: FR-000010.
19. Unresolved: MBD-004, MBD-005.
20. Dependencies: FEAT-00030.

## FEAT-00059 Follow a work item

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Let a permitted user follow a work item and receive its updates.
2. Actor: Permitted user.
3. Permission and scope: Task visibility. A user cannot follow a task they cannot see.
4. Entry point: Task follow. Proposed operation `POST /tasks/{id}/followers`.
5. Inputs: task.
6. Preconditions: Caller can see the task.
7. Business rules: Following does not assign the task. Unfollow stops later notices and keeps history of prior notices.
8. Validation: Invisible task 403.
9. Success: Follower recorded.
10. State change: Not following to following.
11. Records: Follower owned by MOD-023.
12. Cross-module effects: Later task notices include the follower.
13. Notification and audit: Follow audited.
14. API: `POST /tasks/{id}/followers`.
15. Failure: Not following remains.
16. Recovery: Retry follow.
17. Acceptance: Following a task does not grant execute permission.
18. Sources: FR-000014.
19. Unresolved: None.
20. Dependencies: FEAT-00030, FEAT-00193.

## FEAT-00061 Import work items from a spreadsheet

- Classification: Developer contract for review
- Operation class: Background job started by a command
- Module: MOD-023

1. Business objective: Import work items from a spreadsheet into the current business.
2. Actor: Task administrator.
3. Permission and scope: `tasks.task.create`, business scope.
4. Entry point: Task import. Proposed operation `POST /tasks/import`.
5. Inputs: spreadsheet file, business.
6. Preconditions: MOD-023 active. File readable.
7. Business rules: Each row is validated. A rejected row does not create a task. Accepted rows create open tasks. Import does not assign a person who is inactive. The import job does not write across businesses.
8. Validation: Missing title on a row rejects that row. Invalid due date rejects that row.
9. Success: Import result lists accepted and rejected rows.
10. State change: Accepted rows become open tasks.
11. Records: Import job and created tasks owned by MOD-023.
12. Cross-module effects: None.
13. Notification and audit: Import result audited.
14. API: `POST /tasks/import`.
15. Failure: Unreadable file 422. No tasks created.
16. Recovery: Correct rejected rows and import those rows again. Accepted identifiers are not duplicated when the import key is retried.
17. Acceptance: A row with due time before start is rejected and does not create a task.
18. Sources: FR-000016; MOD-023 import requirement.
19. Unresolved: Spreadsheet column mapping is a configuration of the import, not a second task lifecycle.
20. Dependencies: FEAT-00030.

## FEAT-00079 Assign a shift task list

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Assign a list of tasks to the employees covered by a shift.
2. Actor: Task assigner or shift supervisor.
3. Permission and scope: Assignment authority. Shift read when MOD-033 is active.
4. Entry point: Shift task list. Proposed operation `POST /shifts/{id}/task-list`.
5. Inputs: shift or local shift reference, task identifiers, employees.
6. Preconditions: Tasks exist in the business. Employees active.
7. Business rules: When scheduling is inactive, the command uses the attendance or business shift reference supplied by the caller and does not require MOD-033. Assignment uses FEAT-00185 for each task. A missing shift reference is refused.
8. Validation: Task outside business 403. Empty task list 422.
9. Success: Tasks assigned to the covered employees.
10. State change: Each task follows FEAT-00185.
11. Records: Shift task list owned by MOD-023.
12. Cross-module effects: MOD-033 is optional.
13. Notification and audit: List assignment audited.
14. API: `POST /shifts/{id}/task-list`.
15. Failure: No partial silent assignment. The result lists refusals.
16. Recovery: Correct refused rows and retry.
17. Acceptance: Assigning a shift task list does not require hotel modules.
18. Sources: FR-000019.
19. Unresolved: WFM-DEC-003 when scheduling ownership is involved.
20. Dependencies: FEAT-00185.

## FEAT-00085 Track time against work items

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Record time spent on a work item.
2. Actor: Assignee.
3. Permission and scope: `tasks.task.execute`, OWN or ASSIGNED.
4. Entry point: Task time. Proposed operation `POST /tasks/{id}/time-entries`.
5. Inputs: task, start, end or duration, note.
6. Preconditions: Caller is an assignee. Duration greater than zero.
7. Business rules: Task time is not an attendance clock event. It does not create payroll. End before start is refused.
8. Validation: Duration not greater than zero 422. Non-assignee 403.
9. Success: Time entry stored.
10. State change: None on task lifecycle.
11. Records: Time entry owned by MOD-023.
12. Cross-module effects: Attendance remains separate. Task reports may sum time.
13. Notification and audit: Time entry audited.
14. API: `POST /tasks/{id}/time-entries`.
15. Failure: No time entry stored.
16. Recovery: Correct the duration and retry.
17. Acceptance: A non-assignee cannot record time on the task.
18. Sources: FR-000021.
19. Unresolved: None for recording duration.
20. Dependencies: FEAT-00185.

## FEAT-00234 Record a task dependency

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Record that one task depends on another task in the same business.
2. Actor: Task creator.
3. Permission and scope: `tasks.task.create`.
4. Entry point: Task dependency. Proposed operation `POST /tasks/{id}/dependencies`.
5. Inputs: successor task, predecessor task.
6. Preconditions: Both tasks belong to the same business.
7. Business rules: A task cannot depend on itself. A cycle is refused. The successor cannot complete while a required predecessor is incomplete.
8. Validation: Self-dependency 422. Cycle 409. Cross-business predecessor 403.
9. Success: Dependency stored.
10. State change: Dependency recorded. Task states unchanged.
11. Records: Dependency owned by MOD-023.
12. Cross-module effects: Completion reads dependencies.
13. Notification and audit: Dependency audited.
14. API: `POST /tasks/{id}/dependencies`.
15. Failure: No dependency stored.
16. Recovery: Remove the cycle and retry.
17. Acceptance: Completing a task whose required predecessor is open is refused.
18. Sources: FR-000082.
19. Unresolved: None.
20. Dependencies: FEAT-00030.

## FEAT-00208 Complete and reopen a task

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Complete assigned work, and reopen a completed task when permitted.
2. Actor: Assignee completes. Authorized reopener reopens.
3. Permission and scope: `tasks.task.execute`, OWN or ASSIGNED, for completion.
4. Entry point: Task complete. Proposed operation `POST /tasks/{id}/actions/complete` and `POST /tasks/{id}/actions/reopen`.
5. Inputs: task, reopen reason when reopening.
6. Preconditions: Task assigned or in progress for completion. Required checklist items complete. Required subtasks complete. Required predecessors complete. Required custom fields present.
7. Business rules: An assignee cannot complete another person's unassigned task. If the task type requires approval, completion moves to verification pending rather than closed. Reopen requires a reason and returns the task to in progress.
8. Validation: Required checklist failure 422. Wrong assignee 403.
9. Success: Task completed, verification pending, or reopened.
10. State change: Assigned or in progress to completed or verification pending. Completed to in progress on reopen.
11. Records: Work item owned by MOD-023.
12. Cross-module effects: Approver notified when approval is required.
13. Notification and audit: Completion or reopen audited.
14. API: Complete and reopen operations.
15. Failure: Prior state remains.
16. Recovery: Complete the missing checklist item and retry.
17. Acceptance: Completion with a failed required checklist item returns 422.
18. Sources: FR-000056; task acceptance.
19. Unresolved: None for the default path.
20. Dependencies: FEAT-00156, FEAT-00185, FEAT-00155.

## FEAT-00205 Approve or reject a task

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-023

1. Business objective: Approve or reject a task whose type requires approval.
2. Actor: Task approver.
3. Permission and scope: Approval authority. Approval does not grant `tasks.task.execute`.
4. Entry point: Task verification. Proposed operation `POST /tasks/{id}/decision`.
5. Inputs: decision APPROVE or REJECT, comment required on rejection.
6. Preconditions: Task verification pending. Approver authorized. Approver is not the completing assignee when self-approval is forbidden.
7. Business rules: Approval closes the task. Rejection returns the task to in progress and requires a comment. A second decision returns 409. When MOD-025 is active, a published workflow may replace this default path for the configured task type.
8. Validation: Rejection without comment 422.
9. Success: Task approved or rejected.
10. State change: Verification pending to completed, or verification pending to in progress.
11. Records: Task decision owned by MOD-023.
12. Cross-module effects: Assignee notified.
13. Notification and audit: Decision audited.
14. API: `POST /tasks/{id}/decision`.
15. Failure: Task remains verification pending.
16. Recovery: Retry the decision.
17. Acceptance: Rejecting a task without a comment is refused.
18. Sources: FR-000053; default approval path.
19. Unresolved: None for the default path.
20. Dependencies: FEAT-00208, FEAT-00155.

## FEAT-00207 Escalate an overdue task

- Classification: Developer contract for review
- Operation class: Background job
- Module: MOD-023

1. Business objective: Escalate a task whose deadline passed without the required completion or approval.
2. Actor: System job. Recipient is the configured supervisor or task administrator.
3. Permission and scope: Job runs in the task business.
4. Entry point: Scheduled evaluation.
5. Inputs: task deadline, current state.
6. Preconditions: Task has a deadline. Task is not completed. Deadline has passed.
7. Business rules: Escalation notifies and records the overdue state. It does not complete, approve, or reassign the task. A completed task is not escalated.
8. Validation: No deadline means no escalation.
9. Success: Escalation recorded.
10. State change: Task marked overdue. Lifecycle state otherwise unchanged.
11. Records: Escalation owned by MOD-023.
12. Cross-module effects: Notice queued.
13. Notification and audit: Escalation audited.
14. API: Task read shows overdue.
15. Failure: Job retry. No silent approval.
16. Recovery: Retry the job. Duplicate escalation for the same deadline is not created twice.
17. Acceptance: An overdue task remains incomplete after escalation.
18. Sources: FR-000055.
19. Unresolved: Background job architecture.
20. Dependencies: FEAT-00204, FEAT-00193.

## FEAT-00209 Assign a task across authorized businesses

- Classification: Decision-dependent
- Operation class: State-changing command, refused until decided
- Module: MOD-023

1. Business objective: Record that cross-business assignment is requested and is refused without an approved grant model.
2. Actor: Task assigner.
3. Permission and scope: Assignment authority plus a cross-business grant that is not approved.
4. Entry point: Task assignment.
5. Inputs: task, assignee in another business.
6. Preconditions: Not satisfied while MBD-004 is open.
7. Business rules: Cross-business assignment is refused. MBD-004. No grant is invented.
8. Validation: Assignee outside the task business returns 403 or 409 naming MBD-004.
9. Success: Not available.
10. State change: None.
11. Records: Refusal audited.
12. Cross-module effects: None.
13. Notification and audit: Refusal audited.
14. API: Assignment operation refuses the cross-business assignee.
15. Failure: 403 or 409.
16. Recovery: Assign a person in the same business.
17. Acceptance: Assigning a task to a person who belongs only to another business is refused.
18. Sources: FR-000057; MBD-004.
19. Unresolved: MBD-004.
20. Dependencies: Stakeholder decision.

## FEAT-00237 Produce task reports

- Classification: Specified with open limitation
- Operation class: Reporting operation
- Module: MOD-023

1. Business objective: Produce task counts and lists for the caller's permitted business scope.
2. Actor: Task manager or assignee for own tasks.
3. Permission and scope: Same scope as the tasks being reported.
4. Entry point: Task reports. Proposed operation `GET /reports/tasks`.
5. Inputs: status, assignee, overdue filters inside scope.
6. Preconditions: Caller authorized.
7. Business rules: The report does not change tasks. Consolidated task reports across businesses require a parent-level grant. MBD-008 remains open, so consolidated reports are refused.
8. Validation: Scope widening 403.
9. Success: Report returned.
10. State change: None.
11. Records: Read only.
12. Cross-module effects: None.
13. Notification and audit: Report access audited when it includes other people's tasks.
14. API: `GET /reports/tasks`.
15. Failure: 403.
16. Recovery: Narrow the filter.
17. Acceptance: A consolidated task report without a parent-level grant is refused.
18. Sources: FR-000085; MBD-008.
19. Unresolved: MBD-008.
20. Dependencies: FEAT-00030.

## FEAT-00238 Create and update a project

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-024

1. Business objective: Create a project that can hold task work for one business.
2. Actor: Project manager.
3. Permission and scope: Controlled recommendation `projects.project.manage`.
4. Entry point: Project. Proposed operation `POST /projects`.
5. Inputs: project name, business, start, end.
6. Preconditions: MOD-024 active. Catalog coverage for MOD-024 is future. This contract specifies the minimum project record needed for task execution and does not mark the module implementation-ready.
7. Business rules: Project name required. End before start is refused. Creating a project does not create tasks.
8. Validation: Missing name 422.
9. Success: Project open.
10. State change: None to open.
11. Records: Project owned by MOD-024.
12. Cross-module effects: Tasks may reference the project when both modules are active.
13. Notification and audit: Project creation audited.
14. API: `POST /projects`.
15. Failure: No project stored.
16. Recovery: Retry.
17. Acceptance: Creating a project does not activate hotel modules.
18. Sources: MOD-024 feature inventory. Coverage remains future.
19. Unresolved: Future catalog coverage for the wider project module.
20. Dependencies: FEAT-00217.

## FEAT-00102 Create a project workspace

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-024

1. Business objective: Create the project workspace membership boundary for one project.
2. Actor: Project manager.
3. Permission and scope: `projects.project.manage`.
4. Entry point: Project workspace. Proposed operation `POST /projects/{id}/workspace`.
5. Inputs: project identifier.
6. Preconditions: Project exists.
7. Business rules: The project workspace is not the business workspace used by S14A-CAP-003. It holds project membership. It does not activate modules.
8. Validation: Project missing 422.
9. Success: Project workspace created.
10. State change: Project gains a workspace.
11. Records: Project workspace owned by MOD-024.
12. Cross-module effects: Member assignment uses this workspace.
13. Notification and audit: Creation audited.
14. API: `POST /projects/{id}/workspace`.
15. Failure: No workspace stored.
16. Recovery: Retry.
17. Acceptance: Creating a project workspace does not change business module activation.
18. Sources: MOD-024 feature inventory.
19. Unresolved: Future coverage.
20. Dependencies: FEAT-00238.

## FEAT-00239 Assign project members

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-024

1. Business objective: Add an active business member to a project.
2. Actor: Project manager.
3. Permission and scope: `projects.project.manage`.
4. Entry point: Project members. Proposed operation `POST /projects/{id}/members`.
5. Inputs: project, member, project role.
6. Preconditions: Member belongs to the business.
7. Business rules: A person outside the business cannot be added while MBD-004 is open. Project membership does not replace business membership.
8. Validation: Outside member 403.
9. Success: Member added.
10. State change: Membership added.
11. Records: Project member owned by MOD-024.
12. Cross-module effects: Member may be assigned project tasks.
13. Notification and audit: Membership audited.
14. API: `POST /projects/{id}/members`.
15. Failure: Membership unchanged.
16. Recovery: Retry with a business member.
17. Acceptance: Adding a person from another business is refused.
18. Sources: MOD-024 feature inventory.
19. Unresolved: MBD-004. Future coverage.
20. Dependencies: FEAT-00102.

## FEAT-00240 Close and reopen a project

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-024

1. Business objective: Close a project and reopen it when further work is authorized.
2. Actor: Project manager.
3. Permission and scope: `projects.project.manage`.
4. Entry point: Project close. Proposed operation `POST /projects/{id}/close` and `POST /projects/{id}/reopen`.
5. Inputs: project, reason.
6. Preconditions: Project open for close. Project closed for reopen.
7. Business rules: Closing a project stops new task creation on that project. Existing open tasks remain visible and are not silently completed. Reopen requires a reason.
8. Validation: Missing reason 422.
9. Success: Project closed or reopened.
10. State change: Open to closed. Closed to open.
11. Records: Project owned by MOD-024.
12. Cross-module effects: Task create on a closed project is refused.
13. Notification and audit: Close or reopen audited.
14. API: Close and reopen operations.
15. Failure: Prior project state remains.
16. Recovery: Retry.
17. Acceptance: Closing a project does not complete its open tasks.
18. Sources: MOD-024 feature inventory.
19. Unresolved: Future coverage.
20. Dependencies: FEAT-00238.
