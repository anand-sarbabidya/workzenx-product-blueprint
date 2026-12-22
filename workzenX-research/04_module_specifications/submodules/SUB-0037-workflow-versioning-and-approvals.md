# SUB-0037 Workflow versioning and approvals

Status: Phase 4 submodule specification draft. Not implementation-ready.
Parent module: MOD-025 Configurable workflow management

## Feature inventory

- FEAT-00098 Add an approval step to a workflow (VERIFIED). FR-000024: The system shall allow a workflow definition to include an approval step.
- FEAT-00123 Enable workflow version control (VERIFIED). FR-000032: The system shall retain workflow versions and identify which version an instance is running.
- FEAT-00214 Escalate a workflow step when a deadline passes (PROPOSED). FR-000062: The system shall escalate a workflow step when its deadline passes.
- FEAT-00215 Restrict workflow access by role (PROPOSED). FR-000063: The system shall restrict workflow design, publication, and approval to the roles granted those actions.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000024 (VERIFIED): The system shall allow a workflow definition to include an approval step.
- FR-000032 (VERIFIED): The system shall retain workflow versions and identify which version an instance is running.
- FR-000062 (PROPOSED): The system shall escalate a workflow step when its deadline passes.
- FR-000063 (PROPOSED): The system shall restrict workflow design, publication, and approval to the roles granted those actions.

## User roles and actors

Workflow designer adds approval steps and versions. Approver decides a step. The system escalates an overdue step.

## Required master data

Workflow version, approval step, role access, and deadline.

## Preconditions and triggers

- Preconditions: A workflow definition exists. The actor is authorized for the version or the approval.
- Trigger: Version save, approval request, deadline, or role-access change.

## Inputs and outputs

- Inputs: Version content, approver role, decision, reason, and deadline.
- Outputs: New version, approval or rejection, escalation, and audit entry.

## Processing rules

Save a new version without silently changing a running instance. Route the approval step to the configured role. Escalate when the deadline passes. Refuse workflow access to roles without the grant.

## Statuses and transitions

Version draft or published. Approval pending, approved, rejected, or escalated.

## Validation requirements

Rejection requires a reason. An escalated step remains visible to the escalation recipient. A running instance stays on its starting version unless a recorded migration is approved.

## Configuration requirements

Versioning, approval roles, deadlines, and escalation recipient.

## Permissions

Only granted roles design, publish, approve, or view a workflow.

## Approval and rejection rules

Approval and rejection are recorded. Escalation does not itself approve the step.

## Notifications

Notify the approver, the requester, and the escalation recipient.

## Business rules

- BR-00024 (configurable_policy): When a definition includes an approval step, the instance cannot pass that step until an authorized approver approves or rejects it.
- BR-00032 (confirmed_constraint): Publishing a new workflow version does not change the version already running on an open instance.
- BR-00062 (configurable_policy): When an approval or work step passes its configured deadline, the step is escalated and is not treated as approved.
- BR-00063 (confirmed_constraint): Workflow design, publication, execution, and approval are separate permissions. Holding one does not grant the others.

## Exceptions and error scenarios

Missing approver, overdue step with no escalation recipient, and access by an unauthorized role.

## Audit requirements

Record versions, approvals, rejections, escalations, and access changes.

## Reporting requirements

Administrators can review approval aging and escalations for the permitted business.

## Acceptance criteria

- AC-000024: FR-000024 / FEAT-00098: The instance moves past the approval step. This is a draft acceptance criterion, not an executed software test. Initial data and state: Definition version 1 contains an approval step. Configuration: Approver role assigned in the business. Actor and permission scope: Approver. Action or trigger: Approve the waiting step. Expected result: The instance moves past the approval step. Expected state transition or data change: Step pending to approved. Alternative outcome: Approver rejects with a reason and the instance follows the rejection path. Failure and exception behavior: A user without approval permission cannot approve the step. Example values are illustrative.
- AC-000032: FR-000032 / FEAT-00123: I-1 remains on version 1. New instances use version 2. This is a draft acceptance criterion, not an executed software test. Initial data and state: Instance I-1 is running on workflow version 1. Configuration: Version control enabled. Actor and permission scope: Workflow designer. Action or trigger: Publish version 2. Expected result: I-1 remains on version 1. New instances use version 2. Expected state transition or data change: Definition current version becomes 2. Instance version stays 1. Alternative outcome: Designer keeps version 1 published and does not publish version 2. Failure and exception behavior: An open instance is not silently moved to version 2. Example values are illustrative.
- AC-000062: FR-000062 / FEAT-00214: The step is escalated and remains unapproved. This is a draft acceptance criterion, not an executed software test. Initial data and state: Approval step on instance I-1 is past its deadline. Configuration: Escalation recipient configured. Illustrative deadline only. Actor and permission scope: Scheduled deadline check. Action or trigger: The deadline passes with no decision. Expected result: The step is escalated and remains unapproved. Expected state transition or data change: Pending to escalated. Alternative outcome: Approver decides before the deadline and no escalation occurs. Failure and exception behavior: Escalation does not approve the step. Example values are illustrative.
- AC-000063: FR-000063 / FEAT-00215: Publication is refused. This is a draft acceptance criterion, not an executed software test. Initial data and state: User U-4 may execute workflow steps but may not publish. Configuration: Role permissions assigned. Actor and permission scope: User U-4. Action or trigger: Attempt to publish a definition. Expected result: Publication is refused. Expected state transition or data change: Definition remains unpublished. Alternative outcome: A publisher can publish it. Failure and exception behavior: Execution permission does not grant publication. Example values are illustrative.
- AC-000091: Concrete workflow case: publication and versioning. This is a draft acceptance criterion, not an executed software test. Initial data and state: definition D-1 is draft. Later, instance I-1 is running on version 1. Configuration: version control enabled. Actor and permission scope: workflow designer of Hotel-A. Action or trigger: publish version 1, start I-1, then publish version 2. Expected result: I-1 stays on version 1 and a new instance uses version 2. Expected state transition or data change: draft to published; current version becomes 2; I-1 version remains 1. Alternative outcome: a draft start is refused. Failure and exception behavior: publication by a user without publication permission is refused. Example values are illustrative.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
