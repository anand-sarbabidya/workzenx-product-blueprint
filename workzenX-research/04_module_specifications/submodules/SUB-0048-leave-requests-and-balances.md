# SUB-0048 Leave requests and balances

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-032 Leave management

## Feature inventory

- FEAT-00026 Record time off on the schedule (VERIFIED). FR-000088: The system shall show approved time off on the schedule when scheduling context is available.
- FEAT-00053 Request time off (VERIFIED). FR-000093: The system shall allow an employee to request time off.
- FEAT-00055 Maintain leave balances and policies (VERIFIED). FR-000095: The system shall maintain leave balances and policies for a business.
- FEAT-00245 Cancel a leave request (PROPOSED). FR-000119: The system shall allow a leave request to be cancelled according to the business leave policy.
- FEAT-00246 Operate leave without payroll (PROPOSED). FR-000120: The system shall allow leave management to operate when payroll is not purchased.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000088 (VERIFIED): The system shall show approved time off on the schedule when scheduling context is available.
- FR-000093 (VERIFIED): The system shall allow an employee to request time off.
- FR-000095 (VERIFIED): The system shall maintain leave balances and policies for a business.
- FR-000119 (PROPOSED): The system shall allow a leave request to be cancelled according to the business leave policy.
- FR-000120 (PROPOSED): The system shall allow leave management to operate when payroll is not purchased.

## User roles and actors

Employee requests and, where policy allows, cancels own leave. Leave administrator maintains balances and policy. Schedule display uses the approved request.

## Required master data

Business, minimum employee record, leave policy, balance, and leave request.

## Preconditions and triggers

- Preconditions: Leave management is active. Payroll is not required. The employee record exists.
- Trigger: Balance maintenance, leave request, cancellation, or schedule display of approved leave.

## Inputs and outputs

- Inputs: Employee, business, leave dates, leave type, and cancellation request.
- Outputs: Submitted, cancelled, or refused request, and updated balance where policy requires it.

## Processing rules

Check the business policy and balance. Submit the request for approval. Show approved leave on the schedule only for the owning business. Do not require payroll.

## Statuses and transitions

Draft, submitted, approved, declined, or cancelled.

## Validation requirements

Dates are required. A request is accepted for review only when the balance is sufficient or the business policy allows a negative or unpaid request.

## Configuration requirements

Accrual, balance, negative-balance, and cancellation rules are business policy. No accrual number is approved by this draft.

## Permissions

Employee sees and changes only own leave. Administrator maintains policy and balances for the business.

## Approval and rejection rules

Submission routes to leave approval. Request and cancellation themselves are not the approval step.

## Notifications

Notify the approver when a request is submitted. Notify the employee when the request is cancelled.

## Exceptions and error scenarios

Insufficient balance where policy refuses it, policy that forbids cancellation, inactive employee, and wrong business.

## Audit requirements

Record policy, balance, request, and cancellation changes.

## Reporting requirements

Leave balance and request reports stay in the permitted business.

## Business rules

- BR-00093 (confirmed_constraint): Approved time off appears on the schedule only for the business that owns the leave request.
- BR-00098 (configurable_policy): A leave request is accepted for review only when the employee has the required balance or the business policy allows a negative or unpaid request.
- BR-00100 (configurable_policy): Leave balances and accrual values are business policy. No sponsor-approved accrual number is fixed by this draft.
- BR-00124 (configurable_policy): Cancellation rules, including whether approved leave can be cancelled, are business policy.
- BR-00125 (confirmed_constraint): Leave approval does not require payroll to be purchased or active.

## Acceptance criteria

- AC-000098: FR-000088 / FEAT-00026: Approved leave for E-100 appears on the Hotel-A schedule. Software-B schedule does not show that leave. This is a draft acceptance criterion, not an executed software test. Initial data and state: Approved leave for E-100 appears on the Hotel-A schedule. Software-B schedule does not show that leave. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00026. Expected result: The system shall show approved time off on the schedule when scheduling context is available. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000103: FR-000093 / FEAT-00053: E-100 requests two days of leave. Illustrative balance is sufficient under the business policy. The request is submitted. A request that the policy refuses is not submitted. This is a draft acceptance criterion, not an executed software test. Initial data and state: E-100 requests two days of leave. Illustrative balance is sufficient under the business policy. The request is submitted. A request that the policy refuses is not submitted. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00053. Expected result: The system shall allow an employee to request time off. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000105: FR-000095 / FEAT-00055: Leave administrator sets Hotel-A annual balance policy. The number is business configuration, not a sponsor-approved statutory balance. Software-B balance is unchanged. This is a draft acceptance criterion, not an executed software test. Initial data and state: Leave administrator sets Hotel-A annual balance policy. The number is business configuration, not a sponsor-approved statutory balance. Software-B balance is unchanged. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00055. Expected result: The system shall maintain leave balances and policies for a business. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000129: FR-000119 / FEAT-00245: E-100 cancels a submitted leave request where Hotel-A policy allows cancellation. The request becomes cancelled. A policy that forbids cancellation refuses the action. This is a draft acceptance criterion, not an executed software test. Initial data and state: E-100 cancels a submitted leave request where Hotel-A policy allows cancellation. The request becomes cancelled. A policy that forbids cancellation refuses the action. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00245. Expected result: The system shall allow a leave request to be cancelled according to the business leave policy. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000130: FR-000120 / FEAT-00246: Payroll is not entitled. E-100 requests leave and the approver approves it. Leave completes without a payroll run. This is a draft acceptance criterion, not an executed software test. Initial data and state: Payroll is not entitled. E-100 requests leave and the approver approves it. Leave completes without a payroll run. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00246. Expected result: The system shall allow leave management to operate when payroll is not purchased. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

Leave operates when payroll is not purchased. A minimum employee record is sufficient when HRM is not purchased.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
