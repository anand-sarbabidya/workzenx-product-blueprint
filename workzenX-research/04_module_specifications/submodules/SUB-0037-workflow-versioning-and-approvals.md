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

Role-based workflow access is business-scoped unless a tenant grant says otherwise.

- BR-00024 (VERIFIED): The system shall allow a workflow definition to include an approval step.
- BR-00032 (VERIFIED): The system shall retain workflow versions and identify which version an instance is running.
- BR-00062 (PROPOSED): The system shall escalate a workflow step when its deadline passes.
- BR-00063 (PROPOSED): The system shall restrict workflow design, publication, and approval to the roles granted those actions.

## Exceptions and error scenarios

Missing approver, overdue step with no escalation recipient, and access by an unauthorized role.

## Audit requirements

Record versions, approvals, rejections, escalations, and access changes.

## Reporting requirements

Administrators can review approval aging and escalations for the permitted business.

## Acceptance criteria

- AC-000024: An authorized actor can complete the behavior in FR-000024, and an unauthorized actor or wrong business context is refused. Given Add an approval step to a workflow is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000032: An authorized actor can complete the behavior in FR-000032, and an unauthorized actor or wrong business context is refused. Given Enable workflow version control is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000062: An authorized actor can complete the behavior in FR-000062, and an unauthorized actor or wrong business context is refused. Given Escalate a workflow step when a deadline passes is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000063: An authorized actor can complete the behavior in FR-000063, and an unauthorized actor or wrong business context is refused. Given Restrict workflow access by role is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
