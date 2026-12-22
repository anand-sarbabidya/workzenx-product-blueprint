# SUB-0058 Budgets and forecasts

Status: tranche_5 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-038 Budgeting and forecasting

## Feature inventory

- FEAT-00146 Create a budget and rolling forecast (PARTIALLY VERIFIED). FR-000306: The system shall allow an authorized user to create a budget and a rolling forecast.
- FEAT-00364 Create a budget version (PROPOSED). FR-000324: The system shall allow an authorized user to create a budget version.
- FEAT-00365 Approve a budget version (PROPOSED). FR-000325: The system shall allow an authorized approver to approve a submitted budget version.
- FEAT-00366 Compare budget with actuals (PROPOSED). FR-000326: The system shall compare an approved budget with imported actuals for the same business and period.
- FEAT-00367 Revise a rolling forecast (PROPOSED). FR-000327: The system shall allow an authorized user to revise a rolling forecast.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000306 (PARTIALLY VERIFIED): The system shall allow an authorized user to create a budget and a rolling forecast.
- FR-000324 (PROPOSED): The system shall allow an authorized user to create a budget version.
- FR-000325 (PROPOSED): The system shall allow an authorized approver to approve a submitted budget version.
- FR-000326 (PROPOSED): The system shall compare an approved budget with imported actuals for the same business and period.
- FR-000327 (PROPOSED): The system shall allow an authorized user to revise a rolling forecast.

## Actors and responsibilities

Budget owner creates a budget or forecast. Approver decides a submitted version. Analyst compares approved budget with actuals when actuals exist.

## Master data requirements

Business, budget version, period, budget line, forecast line, and optional actual amount.

## Preconditions and triggers

Budgeting is active. Trigger is budget creation, version submission, approval, forecast revision, or variance review.

## Inputs and outputs

Inputs are period, lines, amounts, and decision. Outputs are version state, forecast state, and variance when actuals exist.

## Business processing logic

A budget version stays draft until submitted. Approval freezes that version. A rolling forecast may be revised without rewriting an approved budget. Variance is calculated only when an actual for the same business and period exists.

## Validation requirements

Period and at least one line are required. A variance review without actuals is refused as unavailable, not reported as zero. Cross-business lines are refused.

## Configuration options

Budget calendar, version naming, and whether approval is required are business configuration.

## Statuses and state transitions

Budget draft, submitted, approved, or superseded. Forecast current or revised.

## Approval and rejection mechanisms

Approval is required before a version becomes the approved budget when approval is configured.

## Permissions and data visibility

Budget owners see budgets for authorized businesses. Analysts with report permission see variance for those businesses.

## Notifications and escalations

Notify the approver when a version is submitted. Notify the owner of the decision.

## Exception handling

Missing period, empty version, and wrong business are refused.

## Audit requirements

Record version create, submit, approve, forecast revision, and variance review.

## Reporting requirements

Approved budget, current forecast, and variance where actuals exist are reported for the permitted business.

## Business rules

- BR-00311 (confirmed_constraint): A budget and a rolling forecast are separate records for one business. Revising the forecast does not rewrite an approved budget.
- BR-00329 (confirmed_constraint): A budget version belongs to one business. Only one version is the approved budget for a period unless a later decision allows otherwise.
- BR-00330 (configurable_policy): When approval is configured, a draft version is not the approved budget. The owner who submitted the version cannot approve it in this draft.
- BR-00331 (confirmed_constraint): Variance is shown only when actuals exist for that business and period. Missing actuals are reported as unavailable.
- BR-00332 (confirmed_constraint): A forecast revision records the new amounts and keeps the previous forecast history.

## Acceptance criteria

- AC-000316: FR-000306 / FEAT-00146: Budget owner creates Harbor budget B-10 and rolling forecast F-10. Both are stored for Harbor. Revising F-10 leaves approved budget amounts unchanged. This is a draft acceptance criterion, not an executed software test.
- AC-000334: FR-000324 / FEAT-00364: Owner creates version B-10-v2 for Harbor period P-12. The version is draft. Quay users cannot open it. This is a draft acceptance criterion, not an executed software test.
- AC-000335: FR-000325 / FEAT-00365: Approver approves B-10-v2. It becomes the approved Harbor budget for P-12. The owner cannot approve the same version. This is a draft acceptance criterion, not an executed software test.
- AC-000336: FR-000326 / FEAT-00366: Analyst compares Harbor P-12 budget with imported actuals and sees the variance. A period with no actuals shows variance unavailable, not zero. This is a draft acceptance criterion, not an executed software test.
- AC-000337: FR-000327 / FEAT-00367: Owner revises Harbor forecast F-10 for the next illustrative month. The revision is stored. Approved budget B-10-v2 is unchanged. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Budgeting can operate without Hotel PMS and without accounting. Variance then remains unavailable until actuals are imported.

## Unresolved decisions

Forecast method and consolidated tenant budgets remain unresolved.
