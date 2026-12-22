# SUB-0070 Sustainability records

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-046 Sustainability and energy

## Feature inventory

- FEAT-00144 Collect hotel sustainability data (PARTIALLY VERIFIED). FR-000397: The system shall collect hotel sustainability data.
- FEAT-00441 Correct a sustainability reading (PROPOSED). FR-000441: The system shall correct a sustainability reading while retaining the previous value.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000397 (PARTIALLY VERIFIED): The system shall collect hotel sustainability data.
- FR-000441 (PROPOSED): The system shall correct a sustainability reading while retaining the previous value.

## Actors and responsibilities

Sustainability clerk records a meter reading or sustainability data point.

## Master data requirements

Business, meter or data category, period, and value.

## Preconditions and triggers

Sustainability records are active. Trigger is reading entry or correction.

## Inputs and outputs

Inputs are category, period, and value. Outputs are stored data point.

## Business processing logic

Store the reading for one business and period. A correction creates a new record and keeps the previous value.

## Validation requirements

Category, period, and value are required.

## Configuration options

Data categories are business configuration. No reporting framework is approved.

## Statuses and state transitions

Reading current or superseded.

## Approval and rejection mechanisms

Correction may require clerk authority.

## Permissions and data visibility

Clerks see readings for authorized businesses only.

## Notifications and escalations

Notify the clerk when a required configured reading is missing.

## Exception handling

Missing value and wrong business are refused.

## Audit requirements

Record reading and correction.

## Reporting requirements

Readings by category and period are reported for the permitted business.

## Business rules

- BR-00402 (confirmed_constraint): A sustainability data point belongs to one business, category, and period.
- BR-00446 (confirmed_constraint): A correction supersedes the previous reading and does not delete it.

## Acceptance criteria

- AC-000407: FR-000397 / FEAT-00144: Clerk records Harbor electricity reading for an illustrative period. The reading is stored for Harbor. This is a draft acceptance criterion, not an executed software test.
- AC-000451: FR-000441 / FEAT-00441: Clerk corrects the Harbor electricity reading. The previous value remains in history. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Sustainability records can be kept without Hotel PMS.

## Unresolved decisions

No environmental disclosure obligation is invented.
