# SUB-0080 Reporting services operations

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-056 Reporting services

## Feature inventory

- FEAT-00194 Produce operational and consolidated reports (PROPOSED). FR-000111: The system shall produce operational reports for the permitted business and consolidated reports only with a grant.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000111 (PROPOSED): The system shall produce operational reports for the permitted business and consolidated reports only with a grant.

## User roles and actors

Business manager runs a business report. Parent-level manager runs a consolidated report only with the grant.

## Required master data

Business, report definition, and permitted rows.

## Preconditions and triggers

- Preconditions: The requester is authorized for the report scope.
- Trigger: The manager selects a report.

## Inputs and outputs

- Inputs: Report, business scope, and optional consolidated grant.
- Outputs: Business rows or consolidated rows.

## Processing rules

Return only the permitted business by default. Return consolidated rows only when the grant exists.

## Statuses and transitions

Report produced or refused.

## Validation requirements

A business report excludes other businesses.

## Configuration requirements

Available reports depend on activated modules.

## Permissions

Business report permission and consolidated report permission are separate.

## Approval and rejection rules

Report production has no approval step.

## Notifications

No notice is required for an ordinary report.

## Exceptions and error scenarios

Consolidated request without the grant, and wrong business.

## Audit requirements

Record who ran a consolidated report.

## Reporting requirements

This submodule produces the reports.

## Business rules

- BR-00116 (confirmed_constraint): A business report excludes other businesses. A consolidated report requires the consolidated reporting grant.

## Acceptance criteria

- AC-000121: FR-000111 / FEAT-00194: Hotel-A manager runs a leave report and sees Hotel-A only. A consolidated report requires the parent-level grant. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A manager runs a leave report and sees Hotel-A only. A consolidated report requires the parent-level grant. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00194. Expected result: The system shall produce operational reports for the permitted business and consolidated reports only with a grant. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

A standalone module can produce its business report without consolidated reporting.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
