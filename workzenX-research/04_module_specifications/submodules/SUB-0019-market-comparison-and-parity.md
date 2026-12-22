# SUB-0019 Market comparison and parity

Status: tranche_6 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-012 Market intelligence and rate parity

## Feature inventory

- FEAT-00127 Review market rates and parity violations (PARTIALLY VERIFIED). FR-000350: The system shall review market rates and parity differences.
- FEAT-00139 Bid and match metasearch prices (PARTIALLY VERIFIED). FR-000355: The system shall record a metasearch bid or price match action.
- FEAT-00390 Record a market rate observation (PROPOSED). FR-000372: The system shall record a market rate observation for a business product and date.
- FEAT-00391 Close a parity difference review (PROPOSED). FR-000373: The system shall allow an authorized user to record the review outcome of a parity difference.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000350 (PARTIALLY VERIFIED): The system shall review market rates and parity differences.
- FR-000355 (PARTIALLY VERIFIED): The system shall record a metasearch bid or price match action.
- FR-000372 (PROPOSED): The system shall record a market rate observation for a business product and date.
- FR-000373 (PROPOSED): The system shall allow an authorized user to record the review outcome of a parity difference.

## Actors and responsibilities

Analyst records market observations and reviews parity differences. Revenue user records a metasearch bid or match action.

## Master data requirements

Business, comparison source, product, date, observed rate, own rate, and parity difference.

## Preconditions and triggers

Market intelligence is active. Trigger is observation entry, parity review, or metasearch action.

## Inputs and outputs

Inputs are source, product, date, and rates. Outputs are observation, difference, and action record.

## Business processing logic

Store the observation for one business. Compare it with the business rate when that rate exists. Record a parity difference when the rates differ. A bid or match action is recorded and does not itself change the stored rate.

## Validation requirements

Source, product, date, and observed rate are required. Comparison without an own rate is recorded as unavailable.

## Configuration options

Comparison sources and difference tolerance are business configuration. No tolerance is approved.

## Statuses and state transitions

Observation recorded. Difference open or reviewed. Metasearch action recorded.

## Approval and rejection mechanisms

Closing a parity difference may require analyst authority.

## Permissions and data visibility

Analysts see observations for authorized businesses only.

## Notifications and escalations

Notify the revenue user when a parity difference exceeds the configured tolerance.

## Exception handling

Missing source, missing own rate treated as a match, and wrong business are refused.

## Audit requirements

Record observation, difference, review, and metasearch action.

## Reporting requirements

Open parity differences are reported for the permitted business.

## Business rules

- BR-00355 (confirmed_constraint): A parity review compares an observed market rate with the business rate for the same product and date. A missing business rate is unavailable, not a match.
- BR-00360 (configurable_policy): A bid or match action is recorded for the business. It does not change the stored rate unless a separate revenue release does so.
- BR-00377 (confirmed_constraint): An observation belongs to one business, source, product, and date.
- BR-00378 (confirmed_constraint): Closing a review records the outcome and does not delete the observation.

## Acceptance criteria

- AC-000360: FR-000350 / FEAT-00127: Analyst reviews Harbor deluxe for an illustrative date. The observed rate and Harbor rate differ. The difference is recorded. A date with no Harbor rate shows comparison unavailable. This is a draft acceptance criterion, not an executed software test.
- AC-000365: FR-000355 / FEAT-00139: Revenue user records a Harbor metasearch match action for deluxe. The action is stored. The released Harbor rate is unchanged by the action itself. This is a draft acceptance criterion, not an executed software test.
- AC-000382: FR-000372 / FEAT-00390: Analyst records observed rate for Harbor deluxe from source MS-1. The observation is stored. Quay observations are separate. This is a draft acceptance criterion, not an executed software test.
- AC-000383: FR-000373 / FEAT-00391: Analyst closes the Harbor difference with outcome rate corrected later. The observation remains. Closing without an outcome is refused. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Market review can operate without Hotel PMS.

## Unresolved decisions

Contractual parity obligations are not invented.
