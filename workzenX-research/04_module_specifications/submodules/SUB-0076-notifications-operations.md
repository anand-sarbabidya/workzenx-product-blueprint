# SUB-0076 Notifications operations

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-052 Notifications

## Feature inventory

- FEAT-00193 Deliver operational notifications (PROPOSED). FR-000110: The system shall deliver an operational notification to the intended recipient.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000110 (PROPOSED): The system shall deliver an operational notification to the intended recipient.

## User roles and actors

The system receives a business event and delivers a notice. The recipient reads it. An administrator does not rewrite the originating transaction from the notice.

## Required master data

Business event, recipient, notice, and delivery result.

## Preconditions and triggers

- Preconditions: The originating module produced an event that requires a notice.
- Trigger: Assignment, approval, rejection, escalation, or status change.

## Inputs and outputs

- Inputs: Event, intended recipient, and business.
- Outputs: Delivered notice or recorded delivery failure.

## Processing rules

Send only to the intended recipient. A delivery failure does not reverse the originating transaction unless that transaction requires delivery.

## Statuses and transitions

Queued, delivered, or failed.

## Validation requirements

Recipient and business are required. A notice is not sent to a user outside the permitted business.

## Configuration requirements

Which events notify which recipients is business configuration.

## Permissions

A user sees notices addressed to that user in the permitted business.

## Approval and rejection rules

Notification delivery has no approval step.

## Notifications

This submodule is the notification service.

## Exceptions and error scenarios

Missing recipient and delivery failure.

## Audit requirements

Record recipient, event, and delivery result.

## Reporting requirements

Delivery failure counts may be reported for the permitted business.

## Business rules

- BR-00115 (confirmed_constraint): A notification is sent only to the intended recipient. Delivery failure does not reverse the originating business transaction unless that transaction requires delivery.

## Acceptance criteria

- AC-000120: FR-000110 / FEAT-00193: Leave approval creates a notice for E-100. A delivery failure is recorded and does not reverse the approval. This is a draft acceptance criterion, not an executed software test. Initial data and state: Leave approval creates a notice for E-100. A delivery failure is recorded and does not reverse the approval. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00193. Expected result: The system shall deliver an operational notification to the intended recipient. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

Shared service used by standalone modules. Not a standalone business product.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
