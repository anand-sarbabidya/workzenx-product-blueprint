# SUB-0075 Shared workflow execution service operations

Status: Phase 4 submodule specification draft. Not implementation-ready.
Parent module: MOD-051 Shared workflow execution service

## Feature inventory

- FEAT-00153 Use a shared workflow runtime inside business modules (PROPOSED). FR-000035: The system shall allow a business module to start and advance a workflow instance through the shared workflow runtime.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000035 (PROPOSED): The system shall allow a business module to start and advance a workflow instance through the shared workflow runtime.

## User roles and actors

A business module requests execution. The runtime advances the instance. Approvers and employees act on assigned steps.

## Required master data

Published workflow version and workflow instance.

## Preconditions and triggers

- Preconditions: A published definition exists and is not deactivated for new instances.
- Trigger: A business module starts an instance or a participant completes a step.

## Inputs and outputs

- Inputs: Definition version, business, calling record, and step outcome.
- Outputs: Instance state, step outcome, and audit entry.

## Processing rules

Start the instance from the published version. Keep execution separate from later design edits. Return completion, rejection, or escalation to the calling module.

## Statuses and transitions

Instance started, waiting, completed, rejected, escalated, or cancelled.

## Validation requirements

An unpublished or deactivated definition cannot start a new instance. A step outcome must come from an authorized participant.

## Configuration requirements

Runtime uses the published business definition. It does not impose one workflow per tenant.

## Permissions

Only authorized participants complete a step. The calling module cannot bypass business authorization.

## Approval and rejection rules

Approval steps wait for the configured approver. Rejection follows the definition.

## Notifications

Notify the next participant when a step becomes available.

## Business rules

Design changes create versions. Running instances keep their starting version unless a recorded migration occurs.

- BR-00035 (PROPOSED): The system shall allow a business module to start and advance a workflow instance through the shared workflow runtime.

## Exceptions and error scenarios

Missing published version, unauthorized step completion, and calling module inactive.

## Audit requirements

Record instance start, each step outcome, and completion.

## Reporting requirements

Calling modules may report instance aging for the permitted business.

## Acceptance criteria

- AC-000035: An authorized actor can complete the behavior in FR-000035, and an unauthorized actor or wrong business context is refused. Given Use a shared workflow runtime inside business modules is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
