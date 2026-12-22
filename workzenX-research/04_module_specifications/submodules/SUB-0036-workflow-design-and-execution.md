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

- BR-00007 (configurable_policy): An automated workflow starts only when its configured trigger occurs and the definition is published and not deactivated.
- BR-00023 (confirmed_constraint): A workflow instance runs against the published version that was current when the instance started, unless a recorded migration changes that version.
- BR-00025 (configurable_policy): Conditional routing uses only the conditions stored on the published definition. An unmatched condition follows the definition's configured fallback, or the instance waits if no fallback is configured.
- BR-00058 (confirmed_constraint): A transition may name only statuses that exist on the same workflow definition. A transition to an unknown status is rejected.
- BR-00059 (confirmed_constraint): A draft or deactivated workflow definition cannot start a new instance.
- BR-00060 (configurable_policy): Deactivating a workflow stops new instances. Open instances continue on their starting version unless the designer records a different disposition.
- BR-00061 (confirmed_constraint): A tenant and a business may run more than one workflow at the same time. A one-workflow-per-tenant restriction is not permitted.
- BR-00081 (unresolved_decision): A customized template belongs to the business that customized it unless a tenant share is recorded. Template authority remains unresolved under MBD-007.
- BR-00089 (confirmed_constraint): A one-workflow-per-tenant restriction is not a permitted business rule.

## Exceptions and error scenarios

Invalid transition, unpublished start, deactivated definition, and unauthorized design change.

## Audit requirements

Record template, definition, publication, deactivation, and instance start.

## Reporting requirements

Designers can list definitions and instance counts for the permitted business.

## Acceptance criteria

- AC-000007: FR-000007 / FEAT-00033: An instance starts from the published version. This is a draft acceptance criterion, not an executed software test. Initial data and state: Published workflow 'Correction review' has trigger 'correction submitted'. Configuration: Workflow management active. Actor and permission scope: Employee submits a correction. Action or trigger: The configured trigger occurs. Expected result: An instance starts from the published version. Expected state transition or data change: Definition remains published. Instance moves to running. Alternative outcome: No instance starts if the trigger condition is not met. Failure and exception behavior: A deactivated definition does not start an instance. Example values are illustrative.
- AC-000023: FR-000023 / FEAT-00097: The instance runs on version 1. This is a draft acceptance criterion, not an executed software test. Initial data and state: Published workflow version 1 is available. Configuration: Calling module active. Actor and permission scope: Authorized business user. Action or trigger: Start an instance. Expected result: The instance runs on version 1. Expected state transition or data change: Instance created in running state. Alternative outcome: User cancels before the first step if the definition allows cancellation. Failure and exception behavior: An unpublished definition cannot start an instance. Example values are illustrative.
- AC-000025: FR-000025 / FEAT-00099: The instance follows the approval path. This is a draft acceptance criterion, not an executed software test. Initial data and state: Published definition routes 'amount above configured limit' to approval. Illustrative limit only. Configuration: Condition configured. Actor and permission scope: Workflow instance. Action or trigger: The instance reaches the decision with a value above the limit. Expected result: The instance follows the approval path. Expected state transition or data change: Instance moves to the approval stage. Alternative outcome: A value within the limit follows the other configured path. Failure and exception behavior: If no path matches and no fallback exists, the instance waits and is flagged. Example values are illustrative.
- AC-000058: FR-000058 / FEAT-00210: The transition is stored. This is a draft acceptance criterion, not an executed software test. Initial data and state: Draft definition has statuses Draft and Published. Configuration: Workflow design permitted. Actor and permission scope: Workflow designer. Action or trigger: Add a transition from Draft to Published. Expected result: The transition is stored. Expected state transition or data change: Definition gains a transition. Alternative outcome: Designer removes an unused transition. Failure and exception behavior: A transition to an unknown status is rejected. Example values are illustrative.
- AC-000059: FR-000059 / FEAT-00211: The instance starts only after publication. This is a draft acceptance criterion, not an executed software test. Initial data and state: Definition D-1 is still a draft. Configuration: Publication permitted. Actor and permission scope: Workflow designer. Action or trigger: Publish D-1, then start an instance. Expected result: The instance starts only after publication. Expected state transition or data change: Draft to published. Instance running. Alternative outcome: Designer leaves D-1 as draft. Failure and exception behavior: Starting an instance from the draft is refused. Example values are illustrative.
- AC-000060: FR-000060 / FEAT-00212: New instances cannot start. I-1 continues on its version. This is a draft acceptance criterion, not an executed software test. Initial data and state: Definition D-1 is published. Instance I-1 is already running. Configuration: Deactivation permitted. Actor and permission scope: Workflow designer. Action or trigger: Deactivate D-1. Expected result: New instances cannot start. I-1 continues on its version. Expected state transition or data change: Published to deactivated. Alternative outcome: Designer reactivates D-1 if the business policy allows reactivation. Failure and exception behavior: A new start after deactivation is refused. Example values are illustrative.
- AC-000061: FR-000061 / FEAT-00213: Both workflows can run. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A already runs workflow W-1. Configuration: Workflow management active. Actor and permission scope: Workflow designer. Action or trigger: Publish and start workflow W-2 in Hotel-A. Expected result: Both workflows can run. Expected state transition or data change: Second definition published and instance started. Alternative outcome: Designer uses W-2 only for a different task type. Failure and exception behavior: The system does not reject W-2 because W-1 already exists. Example values are illustrative.
- AC-000081: FR-000081 / FEAT-00233: Hotel-A has its own template copy. This is a draft acceptance criterion, not an executed software test. Initial data and state: Platform or blank template 'Standard task' exists. Illustrative template only. Configuration: Workflow design permitted in Hotel-A. Actor and permission scope: Hotel-A workflow designer. Action or trigger: Customize the template for Hotel-A. Expected result: Hotel-A has its own template copy. Expected state transition or data change: Business template created. Alternative outcome: Designer leaves the original template unchanged. Failure and exception behavior: Software-B does not receive the Hotel-A customization unless shared. Template authority remains unresolved. Example values are illustrative.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
