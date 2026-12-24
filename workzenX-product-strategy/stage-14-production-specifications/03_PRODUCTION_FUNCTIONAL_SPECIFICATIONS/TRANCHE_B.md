# Tranche B production functional specifications

Date: 2026-12-24
Status: Functional specification for review. Not implementation approval. Not production-ready.
Existing drafts are reused by reference. This tranche adds operating rules, refusals, permissions, and acceptance.

## MOD-023 Task management

Domain: R3D-05. Tranche: B. Catalog coverage: interactive.
Specification status: Functionally specified for review. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-023-*.md.

### 1. Business purpose
Create, assign, execute, review, and verify work items inside one business.

### 2. Target customers and industries
Hospitality, software, facilities, and any business that activates task management.

### 3. Module boundaries
Owns tasks, assignments, checklists, comments, and task verification. Hotel service requests stay in MOD-026. Facility work orders stay in MOD-027. Meetings have no canonical owner.

### 4. Owned data and operational records
Task, assignment, checklist item, comment, attachment, dependency. States: open, assigned, in progress, complete, verification pending, verified, reopened.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Creator with tasks.task.create. Assignee with tasks.task.execute and OWN/ASSIGNED scope. Verifier uses configured verification authority.

### 6. Submodules and features
- SUB-0032 Work items and assignment (interactive)
  - FEAT-00030 [interactive; Functionally specified for review]: Create and update a work item
    Operating rule: FEAT-00030 Create and update a work item. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: A new owning record is created in its initial state for: Create and update a work item. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00031 [documentation-only; Functionally specified for review]: Break work into subtasks and checklists
    Operating rule: FEAT-00031 Break work into subtasks and checklists. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00034 [documentation-only; Functionally specified for review]: Configure custom fields and task types
    Operating rule: FEAT-00034 Configure custom fields and task types. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00036 [documentation-only; Functionally specified for review]: Share a work item
    Operating rule: FEAT-00036 Share a work item. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00049 [documentation-only; Functionally specified for review]: Send internal team messages
    Operating rule: FEAT-00049 Send internal team messages. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00058 [documentation-only; Functionally specified for review]: Attach files and comments to a work item
    Operating rule: FEAT-00058 Attach files and comments to a work item. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00059 [documentation-only; Functionally specified for review]: Follow a work item
    Operating rule: FEAT-00059 Follow a work item. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00061 [documentation-only; Functionally specified for review]: Import work items from a spreadsheet
    Operating rule: FEAT-00061 Import work items from a spreadsheet. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00079 [documentation-only; Functionally specified for review]: Assign a shift task list
    Operating rule: FEAT-00079 Assign a shift task list. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00085 [documentation-only; Functionally specified for review]: Track time against work items
    Operating rule: FEAT-00085 Track time against work items. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00155 [documentation-only; Functionally specified for review]: Define custom task types
    Operating rule: FEAT-00155 Define custom task types. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00156 [documentation-only; Functionally specified for review]: Use a task checklist
    Operating rule: FEAT-00156 Use a task checklist. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00157 [documentation-only; Functionally specified for review]: Comment on a work item
    Operating rule: FEAT-00157 Comment on a work item. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00185 [interactive; Functionally specified for review]: Assign a work item to one or more people
    Operating rule: FEAT-00185 Assign a work item to one or more people. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00204 [documentation-only; Functionally specified for review]: Set task priority and deadline
    Operating rule: FEAT-00204 Set task priority and deadline. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00205 [documentation-only; Functionally specified for review]: Approve or reject a task
    Operating rule: FEAT-00205 Approve or reject a task. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The decision is recorded. Execution authority is not granted by the approval alone. Action: Approve or reject a task. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00206 [documentation-only; Functionally specified for review]: Reassign a task
    Operating rule: FEAT-00206 Reassign a task. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00207 [documentation-only; Functionally specified for review]: Escalate an overdue task
    Operating rule: FEAT-00207 Escalate an overdue task. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00208 [interactive; Functionally specified for review]: Complete and reopen a task
    Operating rule: FEAT-00208 Complete and reopen a task. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00209 [documentation-only; Functionally specified for review]: Assign a task across authorized businesses
    Operating rule: FEAT-00209 Assign a task across authorized businesses. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00234 [documentation-only; Functionally specified for review]: Record a task dependency
    Operating rule: FEAT-00234 Record a task dependency. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: A new owning record is created in its initial state for: Record a task dependency. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00237 [documentation-only; Functionally specified for review]: Produce task reports
    Operating rule: FEAT-00237 Produce task reports. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: The Task management record reaches the next allowed state for this action and the change is audited. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0033 Task templates and recurring work (future)
  - FEAT-00035 [future; Deferred]: Create recurring work
    Operating rule: FEAT-00035 Create recurring work. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: Minimum contract only: A new owning record is created in its initial state for: Create recurring work. Implementation of this catalog coverage class remains deferred. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00060 [future; Deferred]: Save and apply a task template
    Operating rule: FEAT-00060 Save and apply a task template. Actor authority: tasks.task.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open. Success: Minimum contract only: The Task management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Identity, roles, business context, activation, notifications, audit, reporting.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0006: depends on MOD-048 (required). If absent: Block the operation and record the missing dependency.
- DEP-0007: depends on MOD-049 (required). If absent: Block the operation and record the missing dependency.
- DEP-0008: depends on MOD-050 (required). If absent: Block the operation and record the missing dependency.
- DEP-0018: depends on MOD-052 (required). If absent: Keep the task change and retry notification.
- DEP-0019: depends on MOD-053 (required). If absent: Block completion if the audit entry cannot be recorded.
- DEP-0020: depends on MOD-055 (required). If absent: Allow manual task creation if import is unavailable.
- DEP-0021: depends on MOD-057 (required). If absent: Block the operation and record the missing dependency.

### 9. Optional dependencies
- DEP-0009: MOD-025 is optional. Fallback: Use the default Task Management path with business task types, statuses, assignment, and the task-type approval flag.

### 10. Standalone operation
Tasks operate without attendance, hotel, payroll, or workflow modules. A minimum assignee identity is required. HRM purchase is not required.
Minimum master data: the records named in section 4. Required shared services: Identity, roles, business context, activation, notifications, audit, reporting.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Task types, priorities LOW MEDIUM HIGH CRITICAL, verification flag, custom fields restricted by role.

### 12. Business-specific policies
When MOD-025 is absent, the task type approval flag is the default path. DEP-0009. Cross-business assignment requires an explicit grant and remains MBD-004.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-023.md.

### 14. Rules and validation
Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC.
The client may validate. The server revalidates.

### 15. Statuses and transitions
open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open.

### 16. Permissions
Primary permission used by this specification: `tasks.task.create`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open, overdue, verification pending, completed today, within scope.

### 19. Failure and recovery
Completion is blocked if audit cannot be recorded. Import failure allows manual creation. Notification failure keeps the task change and retries.

### 20. Audit requirements
Create, assign, complete, verify, reopen, with actor and prior state.

### 21. Acceptance criteria
Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task.

### 22. Implementation limitations
Recurrence, templates, and list/board/timeline views remain future catalog coverage. Cross-business rules remain open.
Open decisions: MBD-004, AR-DEC-005
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-024 Project management

Domain: R3D-05. Tranche: B. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-024-*.md.

### 1. Business purpose
Create a project, attach work, and complete the project only after its work is verified.

### 2. Target customers and industries
Software delivery and other project-based businesses.

### 3. Module boundaries
Owns the project and project membership. Task execution stays in MOD-023 when that module is active.

### 4. Owned data and operational records
Project, project member, minimum work record. States: active, complete, reopened.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Project manager creates and assigns members. Completion requires the work verification rule.

### 6. Submodules and features
- SUB-0034 Projects and workspaces (future)
  - FEAT-00032 [future; Deferred]: View work in list, board, and timeline forms
    Operating rule: FEAT-00032 View work in list, board, and timeline forms. Actor authority: project.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> complete. Reopen returns complete to active. Success: Minimum contract only: The Project management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A member must belong to the business. A project name is required. Completion before verification is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00084 [future; Deferred]: Create project documents and dashboards
    Operating rule: FEAT-00084 Create project documents and dashboards. Actor authority: project.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> complete. Reopen returns complete to active. Success: Minimum contract only: A new owning record is created in its initial state for: Create project documents and dashboards. Implementation of this catalog coverage class remains deferred. Refusal: A member must belong to the business. A project name is required. Completion before verification is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00102 [future; Deferred]: Create a project workspace
    Operating rule: FEAT-00102 Create a project workspace. Actor authority: project.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> complete. Reopen returns complete to active. Success: Minimum contract only: A new owning record is created in its initial state for: Create a project workspace. Implementation of this catalog coverage class remains deferred. Refusal: A member must belong to the business. A project name is required. Completion before verification is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00175 [future; Deferred]: Create a project dashboard
    Operating rule: FEAT-00175 Create a project dashboard. Actor authority: project.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> complete. Reopen returns complete to active. Success: Minimum contract only: A new owning record is created in its initial state for: Create a project dashboard. Implementation of this catalog coverage class remains deferred. Refusal: A member must belong to the business. A project name is required. Completion before verification is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00238 [future; Deferred]: Create and update a project
    Operating rule: FEAT-00238 Create and update a project. Actor authority: project.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> complete. Reopen returns complete to active. Success: Minimum contract only: A new owning record is created in its initial state for: Create and update a project. Implementation of this catalog coverage class remains deferred. Refusal: A member must belong to the business. A project name is required. Completion before verification is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00239 [future; Deferred]: Assign project members
    Operating rule: FEAT-00239 Assign project members. Actor authority: project.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> complete. Reopen returns complete to active. Success: Minimum contract only: The Project management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A member must belong to the business. A project name is required. Completion before verification is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0035 Dependencies, statuses, and delivery (future)
  - FEAT-00057 [future; Deferred]: Define task dependencies
    Operating rule: FEAT-00057 Define task dependencies. Actor authority: project.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> complete. Reopen returns complete to active. Success: Minimum contract only: The Project management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A member must belong to the business. A project name is required. Completion before verification is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00101 [future; Deferred]: Configure statuses and workflow transitions
    Operating rule: FEAT-00101 Configure statuses and workflow transitions. Actor authority: project.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> complete. Reopen returns complete to active. Success: Minimum contract only: The Project management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A member must belong to the business. A project name is required. Completion before verification is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00150 [future; Deferred]: Support software delivery and testing statuses
    Operating rule: FEAT-00150 Support software delivery and testing statuses. Actor authority: project.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> complete. Reopen returns complete to active. Success: Minimum contract only: The Project management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A member must belong to the business. A project name is required. Completion before verification is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00240 [future; Deferred]: Close and reopen a project
    Operating rule: FEAT-00240 Close and reopen a project. Actor authority: project.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> complete. Reopen returns complete to active. Success: Minimum contract only: The Project management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A member must belong to the business. A project name is required. Completion before verification is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Identity, business context, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0025: depends on MOD-048 (required). If absent: Block the operation and record the missing dependency.
- DEP-0026: depends on MOD-050 (required). If absent: Block the operation and record the missing dependency.

### 9. Optional dependencies
- DEP-0027: MOD-023 is optional. Fallback: Hold a minimum work record on the project.

### 10. Standalone operation
If task management is absent, the project keeps a minimum work record. DEP-0027. Attendance and hotel modules are not required.
Minimum master data: the records named in section 4. Required shared services: Identity, business context, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: active -> complete. Reopen returns complete to active.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Project name, members, statuses. Custom status configuration is future coverage.

### 12. Business-specific policies
Project completion is refused while a project task is unverified.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-024.md.

### 14. Rules and validation
A member must belong to the business. A project name is required. Completion before verification is refused.
The client may validate. The server revalidates.

### 15. Statuses and transitions
active -> complete. Reopen returns complete to active.

### 16. Permissions
Primary permission used by this specification: `project.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Active projects and unverified work.

### 19. Failure and recovery
A failed completion leaves the project active.

### 20. Audit requirements
Create, member change, complete, reopen.

### 21. Acceptance criteria
A project with an unverified task cannot be completed. A person outside the business cannot be added.

### 22. Implementation limitations
Board, timeline, dependencies, and software delivery statuses remain future coverage.
Open decisions: MBD-004
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-029 Human resource and employee management

Domain: R3D-06. Tranche: B. Catalog coverage: documentation-only.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-029-*.md.

### 1. Business purpose
Maintain the employee record separately from the user account, including hire, assignment, and termination.

### 2. Target customers and industries
HR administrators and managers in any business that uses workforce records.

### 3. Module boundaries
Owns employee, department, and team records. Login and roles belong to MOD-048 and MOD-049. Attendance events belong to MOD-031.

### 4. Owned data and operational records
Employee. Status: pending, active, on leave, suspended, terminated.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
HR with workforce.employee.create and workforce.employee.update. Scope COMPANY/SITE pending AR-DEC-003.

### 6. Submodules and features
- SUB-0043 Employee records and organization membership (documentation-only)
  - FEAT-00148 [documentation-only; Specified with open limitation]: Configure location and workforce settings
    Operating rule: FEAT-00148 Configure location and workforce settings. Actor authority: workforce.employee.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> active -> on leave or suspended -> terminated. Success: The Human resource and employee management record reaches the next allowed state for this action and the change is audited. Refusal: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00224 [documentation-only; Specified with open limitation]: Create and maintain an employee record
    Operating rule: FEAT-00224 Create and maintain an employee record. Actor authority: workforce.employee.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> active -> on leave or suspended -> terminated. Success: A new owning record is created in its initial state for: Create and maintain an employee record. Refusal: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00225 [documentation-only; Specified with open limitation]: Assign an employee to one or more businesses
    Operating rule: FEAT-00225 Assign an employee to one or more businesses. Actor authority: workforce.employee.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> active -> on leave or suspended -> terminated. Success: The Human resource and employee management record reaches the next allowed state for this action and the change is audited. Refusal: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00226 [documentation-only; Specified with open limitation]: Onboard and offboard an employee
    Operating rule: FEAT-00226 Onboard and offboard an employee. Actor authority: workforce.employee.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> active -> on leave or suspended -> terminated. Success: The Human resource and employee management record reaches the next allowed state for this action and the change is audited. Refusal: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0044 HR approvals and self-service (documentation-only)
  - FEAT-00082 [documentation-only; Specified with open limitation]: Send a team announcement
    Operating rule: FEAT-00082 Send a team announcement. Actor authority: workforce.employee.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> active -> on leave or suspended -> terminated. Success: The Human resource and employee management record reaches the next allowed state for this action and the change is audited. Refusal: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00104 [documentation-only; Specified with open limitation]: Configure an HR approval process
    Operating rule: FEAT-00104 Configure an HR approval process. Actor authority: workforce.employee.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> active -> on leave or suspended -> terminated. Success: The Human resource and employee management record reaches the next allowed state for this action and the change is audited. Refusal: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00183 [documentation-only; Specified with open limitation]: Automate an HR workflow
    Operating rule: FEAT-00183 Automate an HR workflow. Actor authority: workforce.employee.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> active -> on leave or suspended -> terminated. Success: The Human resource and employee management record reaches the next allowed state for this action and the change is audited. Refusal: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Organization context, audit, import.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0011: depends on MOD-050 (required). If absent: Block the operation and record the missing dependency.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Attendance and leave may use a minimum employee record when this module is absent. This module itself needs business context.
Minimum master data: the records named in section 4. Required shared services: Organization context, audit, import.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: pending -> active -> on leave or suspended -> terminated.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Employment type, attendance required flag, department and team.

### 12. Business-specific policies
Minimum employee fields remain provisional under WFM-DEC-002.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-029.md.

### 14. Rules and validation
Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate.
The client may validate. The server revalidates.

### 15. Statuses and transitions
pending -> active -> on leave or suspended -> terminated.

### 16. Permissions
Primary permission used by this specification: `workforce.employee.update`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Active headcount in scope.

### 19. Failure and recovery
A duplicate employee number is refused. A failed import row is reported and not saved.

### 20. Audit requirements
Create, update, status change, business assignment.

### 21. Acceptance criteria
Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee.

### 22. Implementation limitations
Minimum employee record is not confirmed. Department and team administration fields are only partly specified in the original guide.
Open decisions: WFM-DEC-002, AR-DEC-003, MBD-004
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-030 Recruitment

Domain: R3D-06. Tranche: B. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-030-*.md.

### 1. Business purpose
Record a job, application, interview outcome, and hiring decision.

### 2. Target customers and industries
Businesses that activate recruitment.

### 3. Module boundaries
Owns jobs, applications, and hiring decisions. Access provisioning stays in MOD-048. Employee creation stays in MOD-029 or a minimum record.

### 4. Owned data and operational records
Job, application. States: applied, interviewing, offered, hired, rejected.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Recruiter posts jobs and records decisions.

### 6. Submodules and features
- SUB-0045 Job posting and hiring intake (research backlog)
  - FEAT-00083 [research backlog; Deferred]: Post a job and collect hiring intake
    Operating rule: FEAT-00083 Post a job and collect hiring intake. Actor authority: recruitment.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by applied -> interviewing -> offered -> hired or rejected. Success: Minimum contract only: A new owning record is created in its initial state for: Post a job and collect hiring intake. Implementation of this catalog coverage class remains deferred. Refusal: An application needs a job and candidate identity. A hiring decision is an explicit action. Rejected applications cannot be hired without a new decision. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00241 [research backlog; Deferred]: Record a candidate application
    Operating rule: FEAT-00241 Record a candidate application. Actor authority: recruitment.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by applied -> interviewing -> offered -> hired or rejected. Success: Minimum contract only: A new owning record is created in its initial state for: Record a candidate application. Implementation of this catalog coverage class remains deferred. Refusal: An application needs a job and candidate identity. A hiring decision is an explicit action. Rejected applications cannot be hired without a new decision. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00242 [research backlog; Deferred]: Move an application through hiring statuses
    Operating rule: FEAT-00242 Move an application through hiring statuses. Actor authority: recruitment.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by applied -> interviewing -> offered -> hired or rejected. Success: Minimum contract only: The Recruitment record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: An application needs a job and candidate identity. A hiring decision is an explicit action. Rejected applications cannot be hired without a new decision. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00243 [research backlog; Deferred]: Record an interview outcome
    Operating rule: FEAT-00243 Record an interview outcome. Actor authority: recruitment.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by applied -> interviewing -> offered -> hired or rejected. Success: Minimum contract only: A new owning record is created in its initial state for: Record an interview outcome. Implementation of this catalog coverage class remains deferred. Refusal: An application needs a job and candidate identity. A hiring decision is an explicit action. Rejected applications cannot be hired without a new decision. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00244 [research backlog; Deferred]: Record a hiring decision
    Operating rule: FEAT-00244 Record a hiring decision. Actor authority: recruitment.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by applied -> interviewing -> offered -> hired or rejected. Success: Minimum contract only: A new owning record is created in its initial state for: Record a hiring decision. Implementation of this catalog coverage class remains deferred. Refusal: An application needs a job and candidate identity. A hiring decision is an explicit action. Rejected applications cannot be hired without a new decision. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, audit, notifications.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0028: depends on MOD-050 (required). If absent: Block the operation and record the missing dependency.

### 9. Optional dependencies
- DEP-0029: MOD-029 is optional. Fallback: Create a minimum employee record after hire.

### 10. Standalone operation
After hire, a minimum employee record can be created if HR is absent. DEP-0029.
Minimum master data: the records named in section 4. Required shared services: Business context, audit, notifications.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: applied -> interviewing -> offered -> hired or rejected.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Job title, intake fields.

### 12. Business-specific policies
A hire does not create login access until invitation succeeds.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-030.md.

### 14. Rules and validation
An application needs a job and candidate identity. A hiring decision is an explicit action. Rejected applications cannot be hired without a new decision.
The client may validate. The server revalidates.

### 15. Statuses and transitions
applied -> interviewing -> offered -> hired or rejected.

### 16. Permissions
Primary permission used by this specification: `recruitment.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open jobs and applications by status.

### 19. Failure and recovery
A failed hire leaves the application in its prior status.

### 20. Audit requirements
Application status, interview outcome, hiring decision.

### 21. Acceptance criteria
A hire does not activate a user account. A rejected application is not hired by an ordinary edit.

### 22. Implementation limitations
Catalog coverage is research backlog. The minimum contract is recorded for review and implementation remains deferred.
Open decisions: WFM-DEC-002
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-031 Attendance and time management

Domain: R3D-06. Tranche: B. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-031-*.md.

### 1. Business purpose
Record clock events, exceptions, corrections, and timesheet approval without editing the original event in place.

### 2. Target customers and industries
Employees and attendance managers in hospitality, software, and other employers.

### 3. Module boundaries
Owns clock events, attendance records, correction requests, and timesheet approval. Does not calculate pay. Scheduling is optional.

### 4. Owned data and operational records
Minimum employee record when HR is absent, clock event, correction, timesheet. Sequence: clocked out, clocked in, on break, clocked out.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Employee clocks with attendance.clock.execute and OWN scope. Approver uses attendance.correction.approve. Timesheet approval is separate from correction.

### 6. Submodules and features
- SUB-0046 Clock events (interactive)
  - FEAT-00023 [interactive; Specified with open limitation]: Clock in and clock out
    Operating rule: FEAT-00023 Clock in and clock out. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: The Attendance and time management record reaches the next allowed state for this action and the change is audited. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00024 [documentation-only; Specified with open limitation]: Apply location controls to clock events
    Operating rule: FEAT-00024 Apply location controls to clock events. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: The Attendance and time management record reaches the next allowed state for this action and the change is audited. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00196 [interactive; Specified with open limitation]: Register or import the minimum employee data required for attendance
    Operating rule: FEAT-00196 Register or import the minimum employee data required for attendance. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: A new owning record is created in its initial state for: Register or import the minimum employee data required for attendance. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00197 [documentation-only; Specified with open limitation]: Configure attendance policies
    Operating rule: FEAT-00197 Configure attendance policies. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: The Attendance and time management record reaches the next allowed state for this action and the change is audited. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00198 [documentation-only; Specified with open limitation]: Record mobile attendance
    Operating rule: FEAT-00198 Record mobile attendance. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: A new owning record is created in its initial state for: Record mobile attendance. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00227 [documentation-only; Specified with open limitation]: Apply shift rules to attendance without requiring workforce scheduling
    Operating rule: FEAT-00227 Apply shift rules to attendance without requiring workforce scheduling. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: The Attendance and time management record reaches the next allowed state for this action and the change is audited. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00236 [documentation-only; Specified with open limitation]: Record web attendance
    Operating rule: FEAT-00236 Record web attendance. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: A new owning record is created in its initial state for: Record web attendance. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0047 Time-card and timesheet approval (interactive)
  - FEAT-00056 [interactive; Specified with open limitation]: Review a time card
    Operating rule: FEAT-00056 Review a time card. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: The Attendance and time management record reaches the next allowed state for this action and the change is audited. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00105 [interactive; Specified with open limitation]: Approve a timesheet
    Operating rule: FEAT-00105 Approve a timesheet. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: The decision is recorded. Execution authority is not granted by the approval alone. Action: Approve a timesheet. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00199 [documentation-only; Specified with open limitation]: Record late arrival and early departure
    Operating rule: FEAT-00199 Record late arrival and early departure. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: A new owning record is created in its initial state for: Record late arrival and early departure. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00200 [interactive; Specified with open limitation]: Resolve missing attendance entries
    Operating rule: FEAT-00200 Resolve missing attendance entries. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: The Attendance and time management record reaches the next allowed state for this action and the change is audited. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00201 [documentation-only; Specified with open limitation]: Correct attendance with approval
    Operating rule: FEAT-00201 Correct attendance with approval. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: The Attendance and time management record reaches the next allowed state for this action and the change is audited. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00202 [documentation-only; Specified with open limitation]: Produce attendance reports
    Operating rule: FEAT-00202 Produce attendance reports. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: The Attendance and time management record reaches the next allowed state for this action and the change is audited. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00203 [documentation-only; Specified with open limitation]: Export approved time for optional payroll integration
    Operating rule: FEAT-00203 Export approved time for optional payroll integration. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: The Attendance and time management record reaches the next allowed state for this action and the change is audited. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00228 [documentation-only; Specified with open limitation]: Record overtime against attendance
    Operating rule: FEAT-00228 Record overtime against attendance. Actor authority: attendance.clock.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved. Success: A new owning record is created in its initial state for: Record overtime against attendance. Refusal: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Identity, roles, business context, activation, notifications, audit, import, reporting.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0001: depends on MOD-048 (required). If absent: Block the operation and record the missing dependency.
- DEP-0002: depends on MOD-049 (required). If absent: Block the operation and record the missing dependency.
- DEP-0003: depends on MOD-050 (required). If absent: Block the operation and record the missing dependency.
- DEP-0004: depends on MOD-057 (required). If absent: Block the operation and record the missing dependency.
- DEP-0013: depends on MOD-052 (required). If absent: Queue the notice for later delivery and keep the business transaction.
- DEP-0014: depends on MOD-053 (required). If absent: Block approval if the audit entry cannot be recorded.
- DEP-0015: depends on MOD-055 (required). If absent: Allow manual employee entry if import is unavailable.
- DEP-0016: depends on MOD-056 (required). If absent: Provide the business attendance list if reporting service is unavailable.

### 9. Optional dependencies
- DEP-0005: MOD-029 is optional. Fallback: Use the minimum local employee record.
- DEP-0017: MOD-059 is optional. Fallback: Web attendance remains available.

### 10. Standalone operation
Attendance operates without payroll, scheduling, tasks, or hotel modules. Minimum employee record is required when HR is absent. FEAT-00196. Manual entry remains if import is unavailable.
Minimum master data: the records named in section 4. Required shared services: Identity, roles, business context, activation, notifications, audit, import, reporting.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Attendance policy, location policy, shift rule when used. Grace periods are not invented. WFM-DEC-008.

### 12. Business-specific policies
Correction is a request and an approval. Original event remains. Payroll export is optional. WFM-DEC-005 remains open for dispute blocking.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-031.md.

### 14. Rules and validation
The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock.
The client may validate. The server revalidates.

### 15. Statuses and transitions
Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved.

### 16. Permissions
Primary permission used by this specification: `attendance.clock.execute`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Present, missing checkout, pending corrections. Late and absent formulas that need a grace period stay undefined.

### 19. Failure and recovery
Duplicate clock retry with the same idempotency key creates one event. Rejected correction leaves the original event unchanged. Approval is refused if audit cannot be recorded.

### 20. Audit requirements
Event type, accepted time, source, site, correction before and after, rejection reason.

### 21. Acceptance criteria
A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive.

### 22. Implementation limitations
Jurisdiction break and overtime rules are not invented. Minimum employee fields remain provisional.
Open decisions: WFM-DEC-002, WFM-DEC-005, WFM-DEC-008
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-032 Leave management

Domain: R3D-06. Tranche: B. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-032-*.md.

### 1. Business purpose
Request, approve, decline, or cancel leave and keep the balance visible.

### 2. Target customers and industries
Employees and leave approvers.

### 3. Module boundaries
Owns leave requests and balances. Does not calculate payroll. Scheduling consumes approved leave when active.

### 4. Owned data and operational records
Leave request, balance. States: pending, approved, declined, cancelled.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Employee requests own leave. Approver decides. Approval and request stay separate.

### 6. Submodules and features
- SUB-0048 Leave requests and balances (interactive)
  - FEAT-00026 [interactive; Specified with open limitation]: Record time off on the schedule
    Operating rule: FEAT-00026 Record time off on the schedule. Actor authority: leave.request plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> approved or declined. Approved -> cancelled when policy allows. Success: A new owning record is created in its initial state for: Record time off on the schedule. Refusal: A request needs dates and leave type. End date is not before start. A second request cannot replace an approved request by an ordinary edit. Cancellation is an explicit action. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00053 [interactive; Specified with open limitation]: Request time off
    Operating rule: FEAT-00053 Request time off. Actor authority: leave.request plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> approved or declined. Approved -> cancelled when policy allows. Success: The Leave management record reaches the next allowed state for this action and the change is audited. Refusal: A request needs dates and leave type. End date is not before start. A second request cannot replace an approved request by an ordinary edit. Cancellation is an explicit action. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00055 [documentation-only; Specified with open limitation]: Maintain leave balances and policies
    Operating rule: FEAT-00055 Maintain leave balances and policies. Actor authority: leave.request plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> approved or declined. Approved -> cancelled when policy allows. Success: The Leave management record reaches the next allowed state for this action and the change is audited. Refusal: A request needs dates and leave type. End date is not before start. A second request cannot replace an approved request by an ordinary edit. Cancellation is an explicit action. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00245 [documentation-only; Specified with open limitation]: Cancel a leave request
    Operating rule: FEAT-00245 Cancel a leave request. Actor authority: leave.request plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> approved or declined. Approved -> cancelled when policy allows. Success: The explicit terminal or hold action is recorded and new use of the record is stopped. Action: Cancel a leave request. Refusal: A request needs dates and leave type. End date is not before start. A second request cannot replace an approved request by an ordinary edit. Cancellation is an explicit action. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00246 [interactive; Specified with open limitation]: Operate leave without payroll
    Operating rule: FEAT-00246 Operate leave without payroll. Actor authority: leave.request plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> approved or declined. Approved -> cancelled when policy allows. Success: The Leave management record reaches the next allowed state for this action and the change is audited. Refusal: A request needs dates and leave type. End date is not before start. A second request cannot replace an approved request by an ordinary edit. Cancellation is an explicit action. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0049 Leave approval (interactive)
  - FEAT-00054 [interactive; Specified with open limitation]: Approve or decline time off
    Operating rule: FEAT-00054 Approve or decline time off. Actor authority: leave.request plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> approved or declined. Approved -> cancelled when policy allows. Success: The decision is recorded. Execution authority is not granted by the approval alone. Action: Approve or decline time off. Refusal: A request needs dates and leave type. End date is not before start. A second request cannot replace an approved request by an ordinary edit. Cancellation is an explicit action. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Minimum employee identity, audit, notifications.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0030: MOD-029 is optional. Fallback: Use the minimum employee record.
- DEP-0031: MOD-034 is optional. Fallback: Leave operates without a payroll run.
- DEP-0032: MOD-033 is optional. Fallback: Approved leave remains stored when scheduling is absent.

### 10. Standalone operation
Leave operates without payroll. Approved leave remains stored when scheduling is absent. DEP-0031 and DEP-0032.
Minimum master data: the records named in section 4. Required shared services: Minimum employee identity, audit, notifications.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: pending -> approved or declined. Approved -> cancelled when policy allows.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Leave types and balances. Accrual rules that depend on jurisdiction are not invented.

### 12. Business-specific policies
Whether approval requires a shift decision when scheduling is active remains WFM-DEC-004. Until decided, the shift decision is an optional policy.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-032.md.

### 14. Rules and validation
A request needs dates and leave type. End date is not before start. A second request cannot replace an approved request by an ordinary edit. Cancellation is an explicit action.
The client may validate. The server revalidates.

### 15. Statuses and transitions
pending -> approved or declined. Approved -> cancelled when policy allows.

### 16. Permissions
Primary permission used by this specification: `leave.request`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Employees on approved leave for a day.

### 19. Failure and recovery
A declined request leaves the balance unchanged.

### 20. Audit requirements
Request, decision, balance before and after.

### 21. Acceptance criteria
Leave can be requested and approved with payroll inactive. An overlapping replacement of an approved request is refused.

### 22. Implementation limitations
Statutory leave rules are jurisdiction-dependent.
Open decisions: WFM-DEC-004, WFM-DEC-008
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-033 Workforce scheduling

Domain: R3D-06. Tranche: B. Catalog coverage: interactive.
Specification status: Functionally specified for review. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-033-*.md.

### 1. Business purpose
Plan, assign, and publish shifts. A recommended schedule stays a draft until publication.

### 2. Target customers and industries
Workforce managers.

### 3. Module boundaries
Owns shift plans and published shifts. Attendance may use a shift rule without requiring this module.

### 4. Owned data and operational records
Shift, assignment, draft recommendation. States: draft, published.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Scheduler publishes. Employee sees own published shifts.

### 6. Submodules and features
- SUB-0050 Shift planning and publication (interactive)
  - FEAT-00025 [documentation-only; Functionally specified for review]: Create and publish shifts
    Operating rule: FEAT-00025 Create and publish shifts. Actor authority: schedule.publish plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> published. A published shift is changed by a new explicit action. Success: A new owning record is created in its initial state for: Create and publish shifts. Refusal: A recommended schedule is not published by generation. Publication is an explicit action. Overlap for the same employee is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00028 [documentation-only; Functionally specified for review]: Generate a draft or recommended schedule
    Operating rule: FEAT-00028 Generate a draft or recommended schedule. Actor authority: schedule.publish plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> published. A published shift is changed by a new explicit action. Success: The Workforce scheduling record reaches the next allowed state for this action and the change is audited. Refusal: A recommended schedule is not published by generation. Publication is an explicit action. Overlap for the same employee is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00189 [documentation-only; Functionally specified for review]: Generate a recommended weekly schedule
    Operating rule: FEAT-00189 Generate a recommended weekly schedule. Actor authority: schedule.publish plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> published. A published shift is changed by a new explicit action. Success: The Workforce scheduling record reaches the next allowed state for this action and the change is audited. Refusal: A recommended schedule is not published by generation. Publication is an explicit action. Overlap for the same employee is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00247 [documentation-only; Functionally specified for review]: Configure a business-specific shift policy
    Operating rule: FEAT-00247 Configure a business-specific shift policy. Actor authority: schedule.publish plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> published. A published shift is changed by a new explicit action. Success: The Workforce scheduling record reaches the next allowed state for this action and the change is audited. Refusal: A recommended schedule is not published by generation. Publication is an explicit action. Overlap for the same employee is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00248 [documentation-only; Functionally specified for review]: Assign an employee to a shift
    Operating rule: FEAT-00248 Assign an employee to a shift. Actor authority: schedule.publish plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> published. A published shift is changed by a new explicit action. Success: The Workforce scheduling record reaches the next allowed state for this action and the change is audited. Refusal: A recommended schedule is not published by generation. Publication is an explicit action. Overlap for the same employee is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0051 Labor forecast (future)
  - FEAT-00027 [future; Deferred]: Forecast labor for a schedule
    Operating rule: FEAT-00027 Forecast labor for a schedule. Actor authority: schedule.publish plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> published. A published shift is changed by a new explicit action. Success: Minimum contract only: The Workforce scheduling record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A recommended schedule is not published by generation. Publication is an explicit action. Overlap for the same employee is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, minimum employee identity, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0033: depends on MOD-050 (required). If absent: Block the operation and record the missing dependency.

### 9. Optional dependencies
- DEP-0034: MOD-032 is optional. Fallback: Publish shifts without leave records.

### 10. Standalone operation
Scheduling is optional for attendance and leave. DEP-0034.
Minimum master data: the records named in section 4. Required shared services: Business context, minimum employee identity, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: draft -> published. A published shift is changed by a new explicit action.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Business-specific shift policy.

### 12. Business-specific policies
Publishing an overlapping assignment for the same employee is refused. Leave records are optional.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-033.md.

### 14. Rules and validation
A recommended schedule is not published by generation. Publication is an explicit action. Overlap for the same employee is refused.
The client may validate. The server revalidates.

### 15. Statuses and transitions
draft -> published. A published shift is changed by a new explicit action.

### 16. Permissions
Primary permission used by this specification: `schedule.publish`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Upcoming published shifts.

### 19. Failure and recovery
A failed publication leaves the previous published schedule.

### 20. Audit requirements
Assignment, publication, overlap refusal.

### 21. Acceptance criteria
A draft recommendation is not visible as the published schedule. An overlapping publish is refused.

### 22. Implementation limitations
Labor forecast remains future coverage.
Open decisions: WFM-DEC-003, WFM-DEC-004
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-034 Payroll management

Domain: R3D-06. Tranche: B. Catalog coverage: decision-blocked.
Specification status: Decision-dependent. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-034-*.md.

### 1. Business purpose
Prepare a payroll run from approved or imported time and hand off hours. Statutory pay and tax are not calculated in this specification.

### 2. Target customers and industries
Businesses that later activate payroll, after jurisdiction decisions.

### 3. Module boundaries
Owns payroll run preparation and handoff records. Does not own attendance events.

### 4. Owned data and operational records
Payroll run, time handoff. States: draft, blocked, handed off.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Payroll administrator prepares the run. No authority may invent a tax rule.

### 6. Submodules and features
- SUB-0052 Regular and multi-location payroll (decision-blocked)
  - FEAT-00029 [decision-blocked; Decision-dependent]: Run payroll across locations
    Operating rule: FEAT-00029 Run payroll across locations. Actor authority: payroll.prepare plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> handed off when inputs are present. Blocked when inputs or jurisdiction rules are missing. Success: Approved or imported time can be handed off. No statutory pay or tax result is calculated. Refusal: A request to invent a payroll or tax rule is refused. WFM-DEC-008 remains open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00080 [decision-blocked; Decision-dependent]: Run a regular payroll from time records
    Operating rule: FEAT-00080 Run a regular payroll from time records. Actor authority: payroll.prepare plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> handed off when inputs are present. Blocked when inputs or jurisdiction rules are missing. Success: Approved or imported time can be handed off. No statutory pay or tax result is calculated. Refusal: A request to invent a payroll or tax rule is refused. WFM-DEC-008 remains open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00249 [decision-blocked; Decision-dependent]: Configure payroll calculation inputs
    Operating rule: FEAT-00249 Configure payroll calculation inputs. Actor authority: payroll.prepare plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> handed off when inputs are present. Blocked when inputs or jurisdiction rules are missing. Success: Approved or imported time can be handed off. No statutory pay or tax result is calculated. Refusal: A request to invent a payroll or tax rule is refused. WFM-DEC-008 remains open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00250 [decision-blocked; Decision-dependent]: Record unresolved jurisdiction payroll obligations
    Operating rule: FEAT-00250 Record unresolved jurisdiction payroll obligations. Actor authority: payroll.prepare plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> handed off when inputs are present. Blocked when inputs or jurisdiction rules are missing. Success: Approved or imported time can be handed off. No statutory pay or tax result is calculated. Refusal: A request to invent a payroll or tax rule is refused. WFM-DEC-008 remains open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00251 [decision-blocked; Decision-dependent]: Run payroll from imported time without leave management
    Operating rule: FEAT-00251 Run payroll from imported time without leave management. Actor authority: payroll.prepare plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> handed off when inputs are present. Blocked when inputs or jurisdiction rules are missing. Success: Approved or imported time can be handed off. No statutory pay or tax result is calculated. Refusal: A request to invent a payroll or tax rule is refused. WFM-DEC-008 remains open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0053 Off-cycle payroll (decision-blocked)
  - FEAT-00081 [decision-blocked; Decision-dependent]: Run an off-cycle payroll
    Operating rule: FEAT-00081 Run an off-cycle payroll. Actor authority: payroll.prepare plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> handed off when inputs are present. Blocked when inputs or jurisdiction rules are missing. Success: Approved or imported time can be handed off. No statutory pay or tax result is calculated. Refusal: A request to invent a payroll or tax rule is refused. WFM-DEC-008 remains open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Import, approved time when attendance is active, localization placeholder.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0035: depends on MOD-055 (required). If absent: Allow manual time entry if import is unavailable.
- DEP-0038: depends on MOD-059 (required). If absent: Record jurisdiction obligations as unresolved localization requirements.

### 9. Optional dependencies
- DEP-0036: MOD-032 is optional. Fallback: Run payroll from imported time.
- DEP-0037: MOD-031 is optional. Fallback: Run payroll from imported time.

### 10. Standalone operation
Payroll is decision-blocked. Standalone attendance does not require payroll.
Minimum master data: the records named in section 4. Required shared services: Import, approved time when attendance is active, localization placeholder.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: draft -> handed off when inputs are present. Blocked when inputs or jurisdiction rules are missing.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Calculation inputs can be recorded. Jurisdiction obligations are recorded as unresolved.

### 12. Business-specific policies
A run without approved or imported time is refused. A second handoff is refused. Dispute blocking remains WFM-DEC-005.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-034.md.

### 14. Rules and validation
Do not invent statutory pay, tax, or grace rules. WFM-DEC-008. Payroll can use imported time when attendance or leave is absent.
The client may validate. The server revalidates.

### 15. Statuses and transitions
draft -> handed off when inputs are present. Blocked when inputs or jurisdiction rules are missing.

### 16. Permissions
Primary permission used by this specification: `payroll.prepare`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Handoff status. No statutory result totals are invented.

### 19. Failure and recovery
A refused run creates no pay result. A duplicate handoff is refused.

### 20. Audit requirements
Run preparation, block reason, handoff.

### 21. Acceptance criteria
A request to calculate tax without a jurisdiction rule is refused. A second handoff is refused.

### 22. Implementation limitations
Module coverage is decision-blocked. Implementation remains deferred until jurisdiction and payroll decisions.
Open decisions: WFM-DEC-005, WFM-DEC-008
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-035 Learning management

Domain: R3D-06. Tranche: B. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-035-*.md.

### 1. Business purpose
Maintain a training course, assign training, and record completion or overdue status.

### 2. Target customers and industries
Businesses that activate learning.

### 3. Module boundaries
Owns courses and assignments. Learner identity may be a local reference.

### 4. Owned data and operational records
Course, assignment. States: assigned, complete, overdue.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Training administrator assigns. Learner completes own assignment.

### 6. Submodules and features
- SUB-0054 Training assignment (research backlog)
  - FEAT-00137 [research backlog; Deferred]: Assign hospitality training
    Operating rule: FEAT-00137 Assign hospitality training. Actor authority: learning.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> complete. Overdue is a derived condition, not a silent completion. Success: Minimum contract only: The Learning management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: An assignment needs a learner and a course. Overdue is assigned work past the due date that is not complete. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00429 [research backlog; Deferred]: Maintain a training course
    Operating rule: FEAT-00429 Maintain a training course. Actor authority: learning.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> complete. Overdue is a derived condition, not a silent completion. Success: Minimum contract only: The Learning management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: An assignment needs a learner and a course. Overdue is assigned work past the due date that is not complete. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00430 [research backlog; Deferred]: Record training completion
    Operating rule: FEAT-00430 Record training completion. Actor authority: learning.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> complete. Overdue is a derived condition, not a silent completion. Success: Minimum contract only: A new owning record is created in its initial state for: Record training completion. Implementation of this catalog coverage class remains deferred. Refusal: An assignment needs a learner and a course. Overdue is assigned work past the due date that is not complete. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00431 [research backlog; Deferred]: Identify overdue training
    Operating rule: FEAT-00431 Identify overdue training. Actor authority: learning.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> complete. Overdue is a derived condition, not a silent completion. Success: Minimum contract only: The Learning management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: An assignment needs a learner and a course. Overdue is assigned work past the due date that is not complete. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0089: MOD-023 is optional. Fallback: Assign training to a local learner reference.

### 10. Standalone operation
Training may use a local learner reference if tasks are absent. DEP-0089.
Minimum master data: the records named in section 4. Required shared services: Business context, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: assigned -> complete. Overdue is a derived condition, not a silent completion.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Course, due date.

### 12. Business-specific policies
Completion without an assignment is refused.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-035.md.

### 14. Rules and validation
An assignment needs a learner and a course. Overdue is assigned work past the due date that is not complete.
The client may validate. The server revalidates.

### 15. Statuses and transitions
assigned -> complete. Overdue is a derived condition, not a silent completion.

### 16. Permissions
Primary permission used by this specification: `learning.assign`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Overdue training.

### 19. Failure and recovery
A failed completion leaves the assignment open.

### 20. Audit requirements
Assignment and completion.

### 21. Acceptance criteria
Completion without an assignment is refused. Overdue work remains visible.

### 22. Implementation limitations
Catalog coverage is research backlog. Minimum contract recorded. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.
