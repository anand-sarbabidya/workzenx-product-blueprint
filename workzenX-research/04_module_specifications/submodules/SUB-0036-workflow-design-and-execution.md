# SUB-0036 Workflow design and execution

Status: Phase 4 submodule specification draft. Not implementation-ready.
Parent module: MOD-025 Configurable workflow management

## Feature inventory

- FEAT-00033 Automate a workflow from a trigger (VERIFIED). FR-000007: The system shall start or advance an automated workflow when its configured trigger occurs.
- FEAT-00097 Run a workflow instance (VERIFIED). FR-000023: The system shall run a workflow instance for an authorized business operation.
- FEAT-00099 Configure conditional workflow logic (VERIFIED). FR-000025: The system shall evaluate configured conditional workflow logic when an instance reaches that decision.
- FEAT-00210 Define workflow stages, statuses, and transitions (PROPOSED). FR-000058: The system shall allow a workflow designer to define stages, statuses, and transition rules.
- FEAT-00211 Publish a workflow definition (PROPOSED). FR-000059: The system shall require a workflow definition to be published before a new instance can use it.
- FEAT-00212 Deactivate a workflow definition (PROPOSED). FR-000060: The system shall allow an authorized user to deactivate a workflow definition so that new instances cannot start from it.
- FEAT-00213 Run different workflows in the same business (PROPOSED). FR-000061: The system shall allow one business, and one tenant, to run more than one workflow definition at the same time.
- FEAT-00233 Create and customize a workflow template (PROPOSED). FR-000081: The system shall allow a workflow designer to create a workflow template and customize it for a business.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000007 (VERIFIED): The system shall start or advance an automated workflow when its configured trigger occurs.
- FR-000023 (VERIFIED): The system shall run a workflow instance for an authorized business operation.
- FR-000025 (VERIFIED): The system shall evaluate configured conditional workflow logic when an instance reaches that decision.
- FR-000058 (PROPOSED): The system shall allow a workflow designer to define stages, statuses, and transition rules.
- FR-000059 (PROPOSED): The system shall require a workflow definition to be published before a new instance can use it.
- FR-000060 (PROPOSED): The system shall allow an authorized user to deactivate a workflow definition so that new instances cannot start from it.
- FR-000061 (PROPOSED): The system shall allow one business, and one tenant, to run more than one workflow definition at the same time.
- FR-000081 (PROPOSED): The system shall allow a workflow designer to create a workflow template and customize it for a business.

## User roles and actors

Workflow designer creates templates and definitions. Authorized users start instances. The shared runtime executes published versions.

## Required master data

Workflow template, definition, stage, status, transition, and condition.

## Preconditions and triggers

- Preconditions: Workflow management is active. The designer holds the design permission for the business.
- Trigger: Template creation, definition change, publication, instance start, or deactivation.

## Inputs and outputs

- Inputs: Template, stages, statuses, transitions, conditions, trigger, and business.
- Outputs: Draft definition, published definition, running instance, or refusal.

## Processing rules

Customize a template for the business. Define stages, statuses, and transitions. Evaluate conditions. Publish before new instances start. Allow more than one workflow in the same business. Deactivation stops new instances.

## Statuses and transitions

Definition draft, published, or deactivated. Instance running, completed, or cancelled.

## Validation requirements

A transition must name existing statuses. An unpublished definition cannot start a new instance. Deactivation does not rewrite instances already running unless the designer records that choice.

## Configuration requirements

Business-specific templates, statuses, and triggers. A tenant is not limited to one workflow.

## Permissions

Design, publication, and instance start are separate permissions.

## Approval and rejection rules

Publication may require an approver when the business configures that control.

## Notifications

Notify the designer when publication succeeds or fails. Notify participants when an instance starts.

## Business rules

A hotel workflow and a software-company workflow may differ inside one tenant. One business may run both a task workflow and an attendance-correction workflow.

- BR-00007 (VERIFIED): The system shall start or advance an automated workflow when its configured trigger occurs.
- BR-00023 (VERIFIED): The system shall run a workflow instance for an authorized business operation.
- BR-00025 (VERIFIED): The system shall evaluate configured conditional workflow logic when an instance reaches that decision.
- BR-00058 (PROPOSED): The system shall allow a workflow designer to define stages, statuses, and transition rules.
- BR-00059 (PROPOSED): The system shall require a workflow definition to be published before a new instance can use it.
- BR-00060 (PROPOSED): The system shall allow an authorized user to deactivate a workflow definition so that new instances cannot start from it.
- BR-00061 (PROPOSED): The system shall allow one business, and one tenant, to run more than one workflow definition at the same time.
- BR-00081 (PROPOSED): The system shall allow a workflow designer to create a workflow template and customize it for a business.

## Exceptions and error scenarios

Invalid transition, unpublished start, deactivated definition, and unauthorized design change.

## Audit requirements

Record template, definition, publication, deactivation, and instance start.

## Reporting requirements

Designers can list definitions and instance counts for the permitted business.

## Acceptance criteria

- AC-000007: An authorized actor can complete the behavior in FR-000007, and an unauthorized actor or wrong business context is refused. Given Automate a workflow from a trigger is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000023: An authorized actor can complete the behavior in FR-000023, and an unauthorized actor or wrong business context is refused. Given Run a workflow instance is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000025: An authorized actor can complete the behavior in FR-000025, and an unauthorized actor or wrong business context is refused. Given Configure conditional workflow logic is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000058: An authorized actor can complete the behavior in FR-000058, and an unauthorized actor or wrong business context is refused. Given Define workflow stages, statuses, and transitions is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000059: An authorized actor can complete the behavior in FR-000059, and an unauthorized actor or wrong business context is refused. Given Publish a workflow definition is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000060: An authorized actor can complete the behavior in FR-000060, and an unauthorized actor or wrong business context is refused. Given Deactivate a workflow definition is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000061: An authorized actor can complete the behavior in FR-000061, and an unauthorized actor or wrong business context is refused. Given Run different workflows in the same business is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000081: An authorized actor can complete the behavior in FR-000081, and an unauthorized actor or wrong business context is refused. Given Create and customize a workflow template is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
