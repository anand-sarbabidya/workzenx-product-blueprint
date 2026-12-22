# SUB-0056 Accounting actuals

Status: tranche_5 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-036 Accounting management

## Feature inventory

- FEAT-00147 Import accounting actuals (VERIFIED). FR-000307: The system shall import accounting actuals for a business and period.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000307 (VERIFIED): The system shall import accounting actuals for a business and period.

## Actors and responsibilities

Accountant imports actuals and reviews the import result. The import does not create operational hotel records.

## Master data requirements

Business, import batch, account code, period, and actual amount.

## Preconditions and triggers

Accounting is active. Trigger is an authorized actuals import.

## Inputs and outputs

Inputs are period, account codes, and amounts. Outputs are stored actuals and an import result.

## Business processing logic

Validate each row against the business chart when a chart exists. Store accepted rows. Rejected rows remain listed and do not change stored actuals.

## Validation requirements

Period, account code, and amount are required. A row for another business is refused. A duplicate import of the same batch reference is refused.

## Configuration options

Whether an unknown account code blocks the whole batch or only that row is business configuration.

## Statuses and state transitions

Import received, accepted, partially accepted, or rejected.

## Approval and rejection mechanisms

Actuals import does not require a second approval in this draft. Period close is specified with journals.

## Permissions and data visibility

Accountants see actuals for authorized businesses only.

## Notifications and escalations

Notify the accountant when an import finishes with rejected rows.

## Exception handling

Missing period, unknown required account, and wrong business are refused or listed as rejected rows according to configuration.

## Audit requirements

Record importer, batch reference, accepted rows, and rejected rows.

## Reporting requirements

Imported actuals by period are reported for the permitted business.

## Business rules

- BR-00312 (confirmed_constraint): Imported actuals belong to one business and one period. A rejected row does not overwrite a previously accepted actual.

## Acceptance criteria

- AC-000317: FR-000307 / FEAT-00147: Accountant imports Harbor period P-12 actuals. Accepted rows are stored for Harbor. A rejected row is listed and does not change the stored actual. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Actuals import can run without Hotel PMS. Budget comparison is optional when budgeting is inactive.

## Unresolved decisions

The source system and file layout are not selected. FSEED-066 reconciliation remains unresolved.
