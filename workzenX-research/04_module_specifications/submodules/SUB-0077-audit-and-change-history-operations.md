# SUB-0077 Audit and change history operations

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-053 Audit and change history

## Feature inventory

- FEAT-00070 Review an operational change log (VERIFIED). FR-000097: The system shall allow an authorized user to review an operational change log.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000097 (VERIFIED): The system shall allow an authorized user to review an operational change log.

## User roles and actors

The system captures the change. An authorized auditor reviews permitted history.

## Required master data

Actor, time, business, action, before state, and after state.

## Preconditions and triggers

- Preconditions: A protected change occurred.
- Trigger: A protected create, update, approval, or refusal.

## Inputs and outputs

- Inputs: Change details from the originating action.
- Outputs: Stored change-history entry and an authorized review result.

## Processing rules

Store the history entry. Show the reviewer only businesses in the reviewer scope.

## Statuses and transitions

History recorded.

## Validation requirements

Actor, time, business, and action are required.

## Configuration requirements

Retention period is unresolved and is not fixed by this draft.

## Permissions

Auditor reviews only permitted businesses.

## Approval and rejection rules

History review has no approval step.

## Notifications

No notice is required for ordinary history capture.

## Exceptions and error scenarios

Reviewer requests another business without a grant.

## Audit requirements

The history record is the audit record.

## Reporting requirements

History reports stay inside the reviewer scope.

## Business rules

- BR-00102 (confirmed_constraint): A change-log reviewer sees only businesses included in the reviewer scope.

## Acceptance criteria

- AC-000107: FR-000097 / FEAT-00070: Auditor opens the Hotel-A change log and sees Hotel-A changes only. Software-B changes are hidden. This is a draft acceptance criterion, not an executed software test. Initial data and state: Auditor opens the Hotel-A change log and sees Hotel-A changes only. Software-B changes are hidden. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00070. Expected result: The system shall allow an authorized user to review an operational change log. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

Shared service. Retention and privacy rules remain unresolved under GAP-0020.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
