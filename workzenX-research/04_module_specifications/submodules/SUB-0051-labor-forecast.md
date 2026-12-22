# SUB-0051 Labor forecast

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-033 Workforce scheduling

## Feature inventory

- FEAT-00027 Forecast labor for a schedule (VERIFIED). FR-000089: The system shall forecast labor for a schedule.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000089 (VERIFIED): The system shall forecast labor for a schedule.

## User roles and actors

Scheduler enters forecast inputs and generates the forecast. Business manager reviews it before the draft schedule uses it.

## Required master data

Business, forecast inputs, and forecast result.

## Preconditions and triggers

- Preconditions: Scheduling is active. Forecast inputs required by the business configuration are present.
- Trigger: The scheduler requests a labor forecast.

## Inputs and outputs

- Inputs: Business, date range, and configured forecast inputs.
- Outputs: Forecast result attached to the draft schedule context.

## Processing rules

Calculate from the configured inputs. Do not treat the forecast method as an approved architecture decision. Employees are not assigned by the forecast alone.

## Statuses and transitions

Forecast generated or refused.

## Validation requirements

Required configured inputs must be present. A missing input refuses the forecast rather than inventing demand.

## Configuration requirements

Forecast inputs and method selection are business configuration.

## Permissions

Scheduler generates the forecast. Manager reviews it for the permitted business.

## Approval and rejection rules

Forecast generation does not require approval.

## Notifications

Notify the manager when a forecast is ready for review.

## Exceptions and error scenarios

Missing inputs, inactive module, and wrong business.

## Audit requirements

Record forecast generation and the inputs used.

## Reporting requirements

Forecast reports stay in the permitted business.

## Business rules

- BR-00094 (configurable_policy): Labor forecast uses the inputs configured for the business. Forecast method is not an approved architecture decision.

## Acceptance criteria

- AC-000099: FR-000089 / FEAT-00027: Scheduler enters forecast inputs and generates a labor forecast. The forecast method remains configuration, not approved architecture. This is a draft acceptance criterion, not an executed software test. Initial data and state: Scheduler enters forecast inputs and generates a labor forecast. The forecast method remains configuration, not approved architecture. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00027. Expected result: The system shall forecast labor for a schedule. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

Labor forecast does not require Hotel PMS.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
