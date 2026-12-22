# SUB-0035 Dependencies, statuses, and delivery

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-024 Project management

## Feature inventory

- FEAT-00057 Define task dependencies (VERIFIED). FR-000096: The system shall allow an authorized user to define a dependency between project tasks.
- FEAT-00101 Configure statuses and workflow transitions (VERIFIED). FR-000104: The system shall allow an authorized administrator to configure project statuses and transitions.
- FEAT-00150 Support software delivery and testing statuses (PROPOSED). FR-000106: The system shall support software delivery and testing statuses where the business configures them.
- FEAT-00240 Close and reopen a project (PROPOSED). FR-000114: The system shall allow an authorized user to close a project and, where permitted, reopen it.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000096 (VERIFIED): The system shall allow an authorized user to define a dependency between project tasks.
- FR-000104 (VERIFIED): The system shall allow an authorized administrator to configure project statuses and transitions.
- FR-000106 (PROPOSED): The system shall support software delivery and testing statuses where the business configures them.
- FR-000114 (PROPOSED): The system shall allow an authorized user to close a project and, where permitted, reopen it.

## User roles and actors

Project administrator configures statuses and delivery statuses. Project member records dependencies and moves work.

## Required master data

Project, work item, status set, transition, and dependency.

## Preconditions and triggers

- Preconditions: The project is open in the owning business. The actor is a permitted project participant.
- Trigger: Status configuration, dependency recording, status change, or project close or reopen.

## Inputs and outputs

- Inputs: Project, work item, dependency, target status, and close or reopen request.
- Outputs: Updated status, dependency, or project lifecycle state.

## Processing rules

Apply the business status set. Block completion while a blocking dependency remains open, unless an authorized override is recorded. Software delivery statuses apply only when configured.

## Statuses and transitions

Configured work statuses. Project open or closed.

## Validation requirements

A status must belong to the project business configuration. A closed project accepts no new work.

## Configuration requirements

Status names, transitions, dependency blocking, and software delivery statuses are business configuration.

## Permissions

Administrator configures statuses. Members move permitted work. Close and reopen require project management permission.

## Approval and rejection rules

Status movement does not require approval unless the business configures an approval. This draft does not require one.

## Notifications

Notify the project manager when a blocking dependency prevents completion.

## Exceptions and error scenarios

Unknown status, open blocking dependency, closed project, and wrong business.

## Audit requirements

Record status configuration, dependency changes, completion refusals, close, and reopen.

## Reporting requirements

Delivery status reports use the project business only.

## Business rules

- BR-00101 (configurable_policy): A project task with an open blocking dependency cannot be completed unless an authorized override is recorded.
- BR-00109 (configurable_policy): Project statuses and transitions are business configuration. No single status set is mandatory for every business.
- BR-00111 (configurable_policy): Software delivery and testing statuses apply only when the business configures them. A hotel project is not required to use them.
- BR-00119 (configurable_policy): A closed project accepts no new work unless an authorized user reopens it.

## Acceptance criteria

- AC-000106: FR-000096 / FEAT-00057: Task T-2 depends on open task T-1. Completing T-2 is refused until T-1 is complete or an authorized override is recorded. This is a draft acceptance criterion, not an executed software test. Initial data and state: Task T-2 depends on open task T-1. Completing T-2 is refused until T-1 is complete or an authorized override is recorded. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00057. Expected result: The system shall allow an authorized user to define a dependency between project tasks. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000114: FR-000104 / FEAT-00101: Hotel-A configures statuses Planned and Done. Software-B keeps a different status set. Changing Hotel-A statuses does not change Software-B. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A configures statuses Planned and Done. Software-B keeps a different status set. Changing Hotel-A statuses does not change Software-B. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00101. Expected result: The system shall allow an authorized administrator to configure project statuses and transitions. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000116: FR-000106 / FEAT-00150: Software-B enables testing status In Test. Hotel-A does not enable it. A Hotel-A project is not forced to use In Test. This is a draft acceptance criterion, not an executed software test. Initial data and state: Software-B enables testing status In Test. Hotel-A does not enable it. A Hotel-A project is not forced to use In Test. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00150. Expected result: The system shall support software delivery and testing statuses where the business configures them. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000124: FR-000114 / FEAT-00240: Project manager closes P-10. New work is refused. An authorized reopen returns P-10 to open. This is a draft acceptance criterion, not an executed software test. Initial data and state: Project manager closes P-10. New work is refused. An authorized reopen returns P-10 to open. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00240. Expected result: The system shall allow an authorized user to close a project and, where permitted, reopen it. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

Project delivery does not require Hotel PMS or software-company testing statuses.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
