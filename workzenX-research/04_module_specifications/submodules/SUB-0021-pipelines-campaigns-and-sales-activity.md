# SUB-0021 Pipelines, campaigns, and sales activity

Status: tranche_6 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-013 Customer relationship management

## Feature inventory

- FEAT-00121 Create and customize a CRM pipeline (VERIFIED). FR-000347: The system shall allow an authorized user to create and customize a CRM pipeline.
- FEAT-00393 Create a sales opportunity (PROPOSED). FR-000375: The system shall allow an authorized user to create a sales opportunity in a pipeline.
- FEAT-00394 Record a sales activity (PROPOSED). FR-000376: The system shall record a sales activity against an opportunity or profile.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000347 (VERIFIED): The system shall allow an authorized user to create and customize a CRM pipeline.
- FR-000375 (PROPOSED): The system shall allow an authorized user to create a sales opportunity in a pipeline.
- FR-000376 (PROPOSED): The system shall record a sales activity against an opportunity or profile.

## Actors and responsibilities

Sales user creates a pipeline and moves opportunities through stages. Campaign user records a campaign activity.

## Master data requirements

Business, pipeline, stage, opportunity, and activity.

## Preconditions and triggers

CRM is active. Trigger is pipeline create, opportunity create, stage change, or activity record.

## Inputs and outputs

Inputs are pipeline name, stages, opportunity, and activity note. Outputs are pipeline and opportunity state.

## Business processing logic

Create the pipeline for one business. An opportunity moves only to a configured stage. An activity is recorded against the opportunity or profile.

## Validation requirements

Pipeline and at least one stage are required. A stage outside the pipeline is refused.

## Configuration options

Stage names and required fields are business configuration.

## Statuses and state transitions

Opportunity open, won, lost, or cancelled.

## Approval and rejection mechanisms

Winning an opportunity does not require approval unless the business configures it.

## Permissions and data visibility

Sales users see pipelines for authorized businesses only.

## Notifications and escalations

Notify the owner when an opportunity changes stage.

## Exception handling

Missing stage, wrong business, and movement of a closed opportunity are refused.

## Audit requirements

Record pipeline change, stage change, and activity.

## Reporting requirements

Open opportunities by stage are reported for the permitted business.

## Business rules

- BR-00352 (configurable_policy): Pipeline stages are business configuration. An opportunity uses only the stages of its pipeline.
- BR-00380 (confirmed_constraint): An opportunity belongs to one pipeline and one business.
- BR-00381 (confirmed_constraint): An activity retains the actor, time, and related opportunity or profile.

## Acceptance criteria

- AC-000357: FR-000347 / FEAT-00121: Sales user creates Harbor pipeline Corporate with illustrative stages inquiry and proposal. An opportunity can move to proposal. A stage from another pipeline is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000385: FR-000375 / FEAT-00393: Sales user creates Harbor opportunity OP-10 in pipeline Corporate. OP-10 starts in inquiry. Quay users cannot open OP-10. This is a draft acceptance criterion, not an executed software test.
- AC-000386: FR-000376 / FEAT-00394: Sales user records a call activity on OP-10. The activity is stored on OP-10. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Pipelines can operate without Hotel PMS.

## Unresolved decisions

No sales commission rule is invented.
