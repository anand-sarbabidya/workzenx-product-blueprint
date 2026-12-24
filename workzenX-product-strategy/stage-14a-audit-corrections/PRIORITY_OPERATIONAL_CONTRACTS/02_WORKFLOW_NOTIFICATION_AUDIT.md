# Workflow, notification, and audit contracts

Date: 2026-12-24
Status: Developer-level specification for review. Not implementation.
Shared rules: `00_SHARED_RULES.md`.

MOD-025 owns workflow definition and published version. MOD-051 owns the running instance. A module default path, such as task approval when MOD-025 is inactive, is not a published configurable workflow.

## FEAT-00233 Create and customize a workflow template

- Classification: Specified with open limitation
- Operation class: Configuration change
- Module: MOD-025

1. Business objective: Create a reusable workflow template that a business can copy into a draft definition.
2. Actor: Workflow designer.
3. Permission and scope: Controlled recommendation `workflow.design`, business scope. This code is not an original stakeholder code.
4. Entry point: Workflow templates. Proposed operation `POST /workflow-templates`.
5. Inputs: template name, source definition or blank template, business.
6. Preconditions: MOD-025 active. Designer authorized.
7. Business rules: A template is not a published version and cannot be executed. Customizing a template does not change running instances. Whether templates are platform-supplied, business-supplied, or both remains MBD-007. Stage 14A allows a business to customize a template into its own draft and does not decide platform template authority.
8. Validation: Template name unique in the business.
9. Success: Template stored as draft template.
10. State change: Template created. No instance starts.
11. Records: Workflow template owned by MOD-025.
12. Cross-module effects: None until a definition is created from the template and published.
13. Notification and audit: Template creation audited.
14. API: `POST /workflow-templates`.
15. Failure: Duplicate name 409. Inactive module 403.
16. Recovery: Failed create stores no template.
17. Acceptance: Starting an instance from an unpublished template is refused.
18. Sources: MOD-025 draft; MBD-007.
19. Unresolved: MBD-007.
20. Dependencies: FEAT-00220 for MOD-025, MOD-051 available for later execution.

## FEAT-00210 Define workflow stages, statuses, and transitions

- Classification: Developer contract for review
- Operation class: Configuration change
- Module: MOD-025

1. Business objective: Define the stages, statuses, and allowed transitions of a draft workflow definition.
2. Actor: Workflow designer.
3. Permission and scope: `workflow.design`, business scope.
4. Entry point: Workflow definition editor. Proposed operation `PUT /workflows/{id}/definition`.
5. Inputs: stages, statuses, transitions, initial status, terminal statuses.
6. Preconditions: Definition is draft. Published versions are immutable.
7. Business rules: A transition names from-status, to-status, and the action that requests it. A status with no path to a terminal status is refused at publication, not silently accepted. Editing a draft does not change a published version.
8. Validation: Duplicate status name 422. Transition to an unknown status 422.
9. Success: Draft definition stored.
10. State change: Draft definition content updated. Definition state remains draft.
11. Records: Workflow definition owned by MOD-025.
12. Cross-module effects: None until publication and instance start.
13. Notification and audit: Definition edit audited.
14. API: `PUT /workflows/{id}/definition`.
15. Failure: Published definition edit returns 409.
16. Recovery: Create a new draft version path through FEAT-00123 rather than editing the published version.
17. Acceptance: Saving a transition to a missing status is refused.
18. Sources: MOD-025 draft functional scope.
19. Unresolved: MBD-006 for cross-business workflows. Instances stay inside one business.
20. Dependencies: FEAT-00233 optional, MOD-025 active.

## FEAT-00099 Configure conditional workflow logic

- Classification: Developer contract for review
- Operation class: Configuration change
- Module: MOD-025

1. Business objective: Attach a condition to a draft transition so the transition is allowed only when the condition is true.
2. Actor: Workflow designer.
3. Permission and scope: `workflow.design`.
4. Entry point: Workflow definition editor. Proposed operation `PUT /workflows/{id}/conditions`.
5. Inputs: transition, condition field, operator, comparison value.
6. Preconditions: Definition is draft. Condition field exists on the record type the workflow will run against.
7. Business rules: A condition does not by itself move state. At runtime, a false condition refuses the transition and leaves the instance unchanged. Conditions cannot read another business's records.
8. Validation: Unknown field 422. Unsupported operator 422.
9. Success: Condition stored on the draft transition.
10. State change: Draft only.
11. Records: Condition owned by MOD-025 as part of the definition.
12. Cross-module effects: Runtime evaluation is performed by MOD-051 when the instance runs.
13. Notification and audit: Condition change audited.
14. API: `PUT /workflows/{id}/conditions`.
15. Failure: Published definition 409.
16. Recovery: Prior draft condition remains if save fails.
17. Acceptance: A runtime action whose condition is false returns 422 and does not advance the instance.
18. Sources: MOD-025 feature inventory.
19. Unresolved: None that blocks the draft condition rule. Cross-business condition data remains refused under MBD-004.
20. Dependencies: FEAT-00210.

## FEAT-00098 Add an approval step to a workflow

- Classification: Developer contract for review
- Operation class: Configuration change
- Module: MOD-025

1. Business objective: Add an approval step that a named role must decide before the instance can continue.
2. Actor: Workflow designer.
3. Permission and scope: `workflow.design`.
4. Entry point: Workflow definition editor. Proposed operation `POST /workflows/{id}/approval-steps`.
5. Inputs: step name, approver role, rejection target status, whether comment is required on rejection.
6. Preconditions: Definition is draft. Approver role exists in the business.
7. Business rules: Approval permission does not grant the execution permission of the underlying business record. The requester cannot approve their own step when the definition marks self-approval forbidden. Rejection requires a comment when configured. An overdue approval escalates and does not silently approve. FEAT-00214.
8. Validation: Unknown role 422. Missing rejection target 422.
9. Success: Approval step stored on the draft.
10. State change: Draft only.
11. Records: Approval step definition owned by MOD-025.
12. Cross-module effects: The business record waits in its own pending state until the instance approval is decided.
13. Notification and audit: Step definition audited. Runtime approval notice is FEAT-00193.
14. API: `POST /workflows/{id}/approval-steps`.
15. Failure: 422 or 409.
16. Recovery: Draft remains unchanged if the add fails.
17. Acceptance: Publishing a workflow with an approval step whose role does not exist is refused.
18. Sources: MOD-025 draft; approval separation rule.
19. Unresolved: None for the step definition itself.
20. Dependencies: FEAT-00013, FEAT-00210.

## FEAT-00215 Restrict workflow access by role

- Classification: Developer contract for review
- Operation class: Configuration change
- Module: MOD-025

1. Business objective: Restrict who may start a workflow and who may act on each step.
2. Actor: Workflow designer.
3. Permission and scope: `workflow.design`.
4. Entry point: Workflow access rules. Proposed operation `PUT /workflows/{id}/access`.
5. Inputs: start roles, step roles.
6. Preconditions: Definition is draft. Roles exist.
7. Business rules: A user without the start role cannot start an instance. A user without the step role cannot complete that step. Role restriction is checked in addition to business membership. FEAT-00223.
8. Validation: Unknown role 422.
9. Success: Access rules stored on the draft.
10. State change: Draft only.
11. Records: Workflow access rule owned by MOD-025.
12. Cross-module effects: Runtime refusals are enforced by MOD-051.
13. Notification and audit: Access rule change audited.
14. API: `PUT /workflows/{id}/access`.
15. Failure: 422 or 409.
16. Recovery: Prior access rules remain.
17. Acceptance: A user outside the step role receives 403 and the instance stays on the same step.
18. Sources: MOD-025 feature inventory.
19. Unresolved: MBD-006.
20. Dependencies: FEAT-00013, FEAT-00210.

## FEAT-00211 Publish a workflow definition

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-025

1. Business objective: Publish an immutable workflow version from a complete draft.
2. Actor: Workflow designer.
3. Permission and scope: `workflow.design`.
4. Entry point: Workflow definition. Proposed operation `POST /workflows/{id}/publish`.
5. Inputs: definition identifier, draft version.
6. Preconditions: Draft has an initial status, at least one terminal status, and valid transitions. Approval roles exist.
7. Business rules: Publication creates a version. The version cannot be edited. A draft cannot be executed. Repeat publication of the same draft version returns the original published version.
8. Validation: Incomplete definition 422.
9. Success: Published version exists.
10. State change: Draft to published. A new draft may be opened later without changing this version.
11. Records: Published workflow version owned by MOD-025.
12. Cross-module effects: MOD-051 may start instances of this version.
13. Notification and audit: Publication audited.
14. API: `POST /workflows/{id}/publish`. S14A-SHR-IDEMPOTENCY.
15. Failure: Prior published version remains current for new instances. The failed draft stays draft.
16. Recovery: Correct the draft and publish again.
17. Acceptance: Running an instance against the draft is refused.
18. Sources: MOD-025 draft; Stage 14 definition, version, and instance distinction.
19. Unresolved: PX-DEC-004 is not required.
20. Dependencies: FEAT-00210, FEAT-00098 when approval is used.

## FEAT-00123 Enable workflow version control

- Classification: Developer contract for review
- Operation class: Configuration and state-changing command
- Module: MOD-025

1. Business objective: Keep published versions distinct so a new draft can be prepared without rewriting the version already in use.
2. Actor: Workflow designer.
3. Permission and scope: `workflow.design`.
4. Entry point: Workflow versions. Proposed operation `POST /workflows/{id}/versions`.
5. Inputs: workflow identifier, source published version.
6. Preconditions: A published version exists.
7. Business rules: Creating a new draft version copies the published version into an editable draft. Running instances keep the version they started with. New instances use the latest published version only after that new version is published.
8. Validation: Source version must belong to the same workflow and business.
9. Success: New draft version exists. Published version unchanged.
10. State change: New draft created. No instance changes version.
11. Records: Workflow version owned by MOD-025. Instance version reference owned by MOD-051.
12. Cross-module effects: In-flight approvals continue on the original version.
13. Notification and audit: Version creation audited.
14. API: `POST /workflows/{id}/versions`.
15. Failure: 409 if a draft version is already open.
16. Recovery: Continue the existing draft.
17. Acceptance: Publishing version 2 does not change an instance started on version 1.
18. Sources: MOD-025 draft; Stage 6 template and version separation.
19. Unresolved: None for version retention.
20. Dependencies: FEAT-00211.

## FEAT-00212 Deactivate a workflow definition

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-025

1. Business objective: Stop new instances of a workflow without rewriting instances already running.
2. Actor: Workflow designer.
3. Permission and scope: `workflow.design`.
4. Entry point: Workflow definition. Proposed operation `POST /workflows/{id}/deactivate`.
5. Inputs: workflow identifier, reason.
6. Preconditions: Workflow is published.
7. Business rules: Deactivation stops new instances. Running instances continue on their published version. Deactivation does not delete history.
8. Validation: Reason required.
9. Success: Definition deactivated.
10. State change: Published to deactivated.
11. Records: Workflow definition state owned by MOD-025.
12. Cross-module effects: Start commands for new instances return 409.
13. Notification and audit: Deactivation audited.
14. API: `POST /workflows/{id}/deactivate`.
15. Failure: Already deactivated 409.
16. Recovery: History and running instances remain.
17. Acceptance: After deactivation, a new instance is refused and a running instance can still complete its current step.
18. Sources: Stage 14 workflow rule; S14A-SHR-HISTORY.
19. Unresolved: None for this deactivation rule.
20. Dependencies: FEAT-00211.

## FEAT-00097 Run a workflow instance

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-025 for the start request. MOD-051 owns the instance.

1. Business objective: Start a running instance from a published workflow version.
2. Actor: User whose role is allowed to start the workflow.
3. Permission and scope: Controlled recommendation `workflow.execute`, plus the business record permission required by the workflow's subject.
4. Entry point: Subject record or workflow start. Proposed operation `POST /workflows/{id}/instances`.
5. Inputs: workflow identifier, subject record, idempotency key.
6. Preconditions: Published version exists. Workflow is not deactivated. Subject record belongs to the same business. Start role matches.
7. Business rules: A draft cannot be executed. The instance stores the published version identifier. The instance stays inside one business. MBD-006.
8. Validation: Missing subject 422. Deactivated workflow 409.
9. Success: Instance running at the initial status.
10. State change: Instance created in running state.
11. Records: Workflow instance owned by MOD-051. Subject record remains with its owning module.
12. Cross-module effects: Subject record may move to the pending state defined by its own module.
13. Notification and audit: Start audited. First step notice queued.
14. API: `POST /workflows/{id}/instances`. Same key returns the original instance.
15. Failure: 403, 422, or 409. No instance created.
16. Recovery: Retry with the same key.
17. Acceptance: Starting from a draft returns 409. A repeated start key creates one instance.
18. Sources: MOD-025 draft; MOD-051 runtime ownership.
19. Unresolved: MBD-006.
20. Dependencies: FEAT-00211, FEAT-00153, FEAT-00215.

## FEAT-00033 Automate a workflow from a trigger

- Classification: Specified with open limitation
- Operation class: Integration event that may start a command
- Module: MOD-025

1. Business objective: Start a workflow instance when a named business event occurs, without treating the event as a manual start.
2. Actor: System, using the trigger registration created by a workflow designer.
3. Permission and scope: Trigger registration uses `workflow.design`. The started instance still checks the workflow start rules.
4. Entry point: Trigger registration. Proposed operation `POST /workflows/{id}/triggers`. Runtime start is an internal event handler.
5. Inputs: event name, workflow, condition.
6. Preconditions: Workflow published. Event name is a known committed domain event.
7. Business rules: The trigger fires only after the source transaction commits. A failed source command does not start an instance. The same source event and workflow start at most one instance. Cross-business triggers are refused. MBD-006. The job and event mechanism is not an architecture selection.
8. Validation: Unknown event 422.
9. Success: Trigger registered. Later matching event starts one instance.
10. State change: Registration is configuration. Instance start is the same state change as FEAT-00097.
11. Records: Trigger registration owned by MOD-025. Instance owned by MOD-051.
12. Cross-module effects: Source module is unchanged by registration.
13. Notification and audit: Trigger registration audited. Instance start audited.
14. API: `POST /workflows/{id}/triggers`.
15. Failure: Duplicate source event returns the original instance.
16. Recovery: Replay of the same event does not create a second instance.
17. Acceptance: A refused source command does not start the workflow.
18. Sources: MOD-025 feature inventory; integration after-commit rule.
19. Unresolved: Event catalog for every module is not closed. Background processing architecture is open.
20. Dependencies: FEAT-00211, FEAT-00097.

## FEAT-00213 Run different workflows in the same business

- Classification: Specified with open limitation
- Operation class: Configuration and start rule
- Module: MOD-025

1. Business objective: Allow one business to publish and run more than one workflow.
2. Actor: Workflow designer and authorized starter.
3. Permission and scope: `workflow.design` and start role.
4. Entry point: Workflow list and start.
5. Inputs: workflow identifier selected for the subject.
6. Preconditions: Each workflow is published separately.
7. Business rules: One workflow per tenant is not required. Two workflows in the same business keep separate definitions, versions, and instances. A subject record follows the workflow selected for it and does not inherit another workflow's status names. Cross-business workflow remains refused. MBD-006.
8. Validation: Start must name the workflow. An ambiguous default is refused.
9. Success: The selected workflow instance runs.
10. State change: As FEAT-00097.
11. Records: Separate workflow definitions and instances.
12. Cross-module effects: Task approval may use one workflow while another process uses a different workflow.
13. Notification and audit: Start audited with the workflow identifier.
14. API: Start operation includes workflow identifier.
15. Failure: Missing workflow identifier 422.
16. Recovery: No instance is guessed.
17. Acceptance: Two published workflows in one business can each start an instance.
18. Sources: MOD-025 draft; stakeholder rejection of one workflow per tenant.
19. Unresolved: MBD-006 cross-business workflow.
20. Dependencies: FEAT-00211.

## FEAT-00214 Escalate a workflow step when a deadline passes

- Classification: Developer contract for review
- Operation class: Background job
- Module: MOD-025

1. Business objective: Escalate an overdue workflow step without approving it.
2. Actor: System job. Escalation recipient is the role named on the step.
3. Permission and scope: Job runs inside the instance business. Recipient still needs step authority to decide.
4. Entry point: Not a user edit. Scheduled evaluation of open steps.
5. Inputs: instance, step, deadline.
6. Preconditions: Step is open and the deadline has passed.
7. Business rules: Escalation records the overdue step and notifies the escalation recipient. It does not approve, reject, or advance the instance. A completed step is not escalated.
8. Validation: Deadline must be after step start.
9. Success: Escalation record written. Instance remains on the same step.
10. State change: Step marked escalated. Instance status unchanged.
11. Records: Escalation owned by MOD-051 with the instance. Definition deadline owned by MOD-025.
12. Cross-module effects: None on the subject record status.
13. Notification and audit: Escalation notice queued. Escalation audited.
14. API: No user success endpoint is required. A read of the instance shows the escalation.
15. Failure: Job failure leaves the step unescalated and retries. It does not approve.
16. Recovery: Retry the job. Duplicate escalation for the same step and deadline is not created twice.
17. Acceptance: An overdue approval remains pending after escalation.
18. Sources: Stage 14 workflow refusal rule; MOD-025 feature inventory.
19. Unresolved: Background job architecture.
20. Dependencies: FEAT-00098, FEAT-00193, FEAT-00153.

## FEAT-00153 Use a shared workflow runtime inside business modules

- Classification: Developer contract for review
- Operation class: State-changing command executed by the runtime
- Module: MOD-051

1. Business objective: Execute published workflow steps for a business module through one runtime, without letting the runtime own the business record.
2. Actor: Authorized step actor. Runtime enforces the transition.
3. Permission and scope: Step role plus the subject module permission.
4. Entry point: Step action. Proposed operation `POST /workflow-instances/{id}/actions/{action}`.
5. Inputs: instance, action, comment when required, idempotency key.
6. Preconditions: Instance running. Current step allows the action. Actor authorized. Condition true.
7. Business rules: The runtime validates the published version's transition. It asks the owning module to apply the subject record change. If the subject change fails, the instance does not advance. MOD-025 deactivation does not rewrite the running instance.
8. Validation: Action not allowed in current status returns 409. Missing rejection comment returns 422.
9. Success: Instance moves to the resulting status. Subject record changes as its module contract requires.
10. State change: Instance step transition.
11. Records: Instance and step history owned by MOD-051. Subject record owned by the business module.
12. Cross-module effects: Subject module commit and instance transition succeed or fail together.
13. Notification and audit: Transition audited. Next actor notified.
14. API: `POST /workflow-instances/{id}/actions/{action}`.
15. Failure: Prior instance status and subject state remain.
16. Recovery: Retry with the same idempotency key.
17. Acceptance: A failed subject update leaves the workflow instance on the previous step.
18. Sources: MOD-025 and MOD-051 ownership split; DEP-0010.
19. Unresolved: Runtime architecture is not selected.
20. Dependencies: FEAT-00211, FEAT-00223.

## FEAT-00193 Deliver operational notifications

- Classification: Developer contract for review
- Operation class: Background job and integration event. Reading a notification is a query.
- Module: MOD-052

1. Business objective: Deliver a notice after a committed operational event, without reversing that event if delivery fails.
2. Actor: System for delivery. Recipient reads own notices.
3. Permission and scope: Recipient sees notices addressed to that user in the current business. No original notification permission code exists.
4. Entry point: Notification inbox for reads. Delivery is internal.
5. Inputs: recipient, business, event type, subject record, message.
6. Preconditions: Source transaction committed. Recipient is an active member.
7. Business rules: Notification is queued after commit. Delivery failure does not roll back the source command. A notice does not grant permission to open a record the recipient cannot read. Duplicate delivery of the same event and recipient is suppressed.
8. Validation: Recipient outside the business is not queued.
9. Success: Notice stored and delivery attempted.
10. State change: Notice unread to read when the recipient opens it. Source record unchanged.
11. Records: Notification owned by MOD-052.
12. Cross-module effects: None on the source transaction.
13. Notification and audit: Delivery failure audited. Read of another user's notice is refused.
14. API: `GET /notifications` is a query. Mark read is `POST /notifications/{id}/read`.
15. Failure: Delivery failure leaves the notice queued or failed. Source remains committed.
16. Recovery: Retry delivery. Do not recreate the source record.
17. Acceptance: A failed invitation email does not delete the invitation. The failure is visible to an administrator.
18. Sources: Stage 14 notification rule; MOD-052 placement.
19. Unresolved: Channel providers are not selected.
20. Dependencies: MOD-048 recipient identity.

## FEAT-00070 Review an operational change log

- Classification: Specified with open limitation
- Operation class: Read-only query. Export is a separate reporting operation and remains limited.
- Module: MOD-053

1. Business objective: Let an authorized reviewer read operational change history without changing those records.
2. Actor: Security / Audit Admin.
3. Permission and scope: `audit.view`. Scope follows the reviewer's business and site grant.
4. Entry point: Audit review. Proposed operation `GET /audit-events`.
5. Inputs: filters for time, actor, record, action. Filters cannot widen scope.
6. Preconditions: Reviewer authorized.
7. Business rules: The query returns committed audit events in scope. It does not edit operational records. Denied actions are visible to the authorized reviewer. Export permission remains AR-DEC-006; Stage 14A allows on-screen review and refuses export until that decision.
8. Validation: Filter outside scope returns 403. Invalid time range returns 422.
9. Success: Matching events returned.
10. State change: None.
11. Records: Audit events owned by MOD-053.
12. Cross-module effects: None.
13. Notification and audit: The review query itself is audited.
14. API: `GET /audit-events`.
15. Failure: 403 or 422. No operational change.
16. Recovery: Correct filters and query again.
17. Acceptance: A denied clock attempt appears for an authorized audit reviewer. A reviewer without `audit.view` receives 403. Export is refused while AR-DEC-006 is open.
18. Sources: Original audit permission; reporting specification.
19. Unresolved: AR-DEC-006.
20. Dependencies: Audit writing required by S14A-SHR-AUDIT.
