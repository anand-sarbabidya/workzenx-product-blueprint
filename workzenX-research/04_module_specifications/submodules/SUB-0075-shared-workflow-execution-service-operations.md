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

- BR-00035 (confirmed_constraint): The shared runtime may start an instance only from a published definition supplied by an active calling module.

## Exceptions and error scenarios

Missing published version, unauthorized step completion, and calling module inactive.

## Audit requirements

Record instance start, each step outcome, and completion.

## Reporting requirements

Calling modules may report instance aging for the permitted business.

## Acceptance criteria

- AC-000035: FR-000035 / FEAT-00153: The runtime creates the instance and returns its identifier. This is a draft acceptance criterion, not an executed software test. Initial data and state: Task module requests a workflow instance. Configuration: Published definition available. Actor and permission scope: Task module as caller. Action or trigger: Start the instance through the shared runtime. Expected result: The runtime creates the instance and returns its identifier. Expected state transition or data change: Instance running. Alternative outcome: Caller cancels the business action before start. Failure and exception behavior: Runtime refuses a start from an inactive calling module. Example values are illustrative.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
