# SUB-0049 Leave approval

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-032 Leave management

## Feature inventory

- FEAT-00054 Approve or decline time off (VERIFIED). FR-000094: The system shall allow an authorized approver to approve or decline time off.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000094 (VERIFIED): The system shall allow an authorized approver to approve or decline time off.

## User roles and actors

Leave approver approves or declines a submitted request. Employee receives the outcome.

## Required master data

Submitted leave request, balance, policy, and approver identity.

## Preconditions and triggers

- Preconditions: The request is submitted in the approver's business. The approver holds leave approval permission.
- Trigger: The approver opens a submitted request.

## Inputs and outputs

- Inputs: Request, decision, and decline reason when declining.
- Outputs: Approved or declined request, balance change on approval where policy requires it, and notice to the employee.

## Processing rules

Check balance and policy. Record the approver and time. A decline requires a reason and does not change the balance.

## Statuses and transitions

Submitted to approved or declined.

## Validation requirements

Only a submitted request can be decided. Decline without a reason is refused.

## Configuration requirements

Which role approves leave is business configuration. This draft does not fix a statutory approver.

## Permissions

Approver sees requests awaiting that approver. The employee cannot approve their own request unless a later stakeholder decision allows it. That self-approval question remains unresolved.

## Approval and rejection rules

Approval or decline is required for a submitted request.

## Notifications

Notify the employee of approval or decline. A delivery failure does not reverse the decision.

## Exceptions and error scenarios

Missing reason, request from another business, and request that is no longer submitted.

## Audit requirements

Record the decision, approver, time, reason, and balance change.

## Reporting requirements

Approval reports stay in the permitted business.

## Business rules

- BR-00099 (confirmed_constraint): A leave rejection requires a reason. Approval records the approver and time.

## Acceptance criteria

- AC-000104: FR-000094 / FEAT-00054: Approver declines leave with a reason. The request becomes declined and the balance is unchanged. Decline without a reason is refused. This is a draft acceptance criterion, not an executed software test. Initial data and state: Approver declines leave with a reason. The request becomes declined and the balance is unchanged. Decline without a reason is refused. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00054. Expected result: The system shall allow an authorized approver to approve or decline time off. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

Leave approval does not require payroll to be purchased or active.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
