# SUB-0053 Off-cycle payroll

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-034 Payroll management

## Feature inventory

- FEAT-00081 Run an off-cycle payroll (VERIFIED). FR-000100: The system shall allow an authorized user to run an off-cycle payroll.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000100 (VERIFIED): The system shall allow an authorized user to run an off-cycle payroll.

## User roles and actors

Payroll administrator selects employees, enters off-cycle inputs, reviews the separate run, and completes it.

## Required master data

Completed regular run reference, employees, off-cycle inputs, and off-cycle run.

## Preconditions and triggers

- Preconditions: Payroll is active. The administrator is authorized for the business.
- Trigger: The administrator starts an off-cycle payroll.

## Inputs and outputs

- Inputs: Employees, off-cycle amounts or time adjustments, and business.
- Outputs: Completed off-cycle run.

## Processing rules

Create a separate run. Do not rewrite a completed regular run.

## Statuses and transitions

Draft, reviewed, or completed off-cycle run.

## Validation requirements

Employees and business are required. A completed regular run remains unchanged.

## Configuration requirements

Which adjustments may be paid off cycle is business configuration. Jurisdiction rules remain unresolved.

## Permissions

Payroll administrator for the permitted business.

## Approval and rejection rules

The administrator reviews the separate run before completion. No statutory approval sequence is invented.

## Notifications

Notify the reviewer when the off-cycle run is ready.

## Exceptions and error scenarios

Attempt to edit a completed regular run, unauthorized employee, and inactive module.

## Audit requirements

Record the off-cycle run separately from the regular run.

## Reporting requirements

Off-cycle results are reported as a separate run.

## Business rules

- BR-00105 (confirmed_constraint): An off-cycle payroll is a separate run and does not rewrite a completed regular run.

## Acceptance criteria

- AC-000110: FR-000100 / FEAT-00081: Payroll administrator completes an off-cycle run for E-100. The completed regular run is unchanged. This is a draft acceptance criterion, not an executed software test. Initial data and state: Payroll administrator completes an off-cycle run for E-100. The completed regular run is unchanged. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00081. Expected result: The system shall allow an authorized user to run an off-cycle payroll. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

Off-cycle payroll does not require leave management.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
