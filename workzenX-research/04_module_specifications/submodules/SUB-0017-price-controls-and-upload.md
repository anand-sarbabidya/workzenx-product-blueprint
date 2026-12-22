# SUB-0017 Price controls and upload

Status: tranche_6 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-010 Revenue management

## Feature inventory

- FEAT-00108 Set a base price and upload prices (PARTIALLY VERIFIED). FR-000345: The system shall allow an authorized user to set a base price and upload prices.
- FEAT-00386 Approve a price set (PROPOSED). FR-000368: The system shall allow an authorized approver to approve a submitted price set.
- FEAT-00387 Release approved prices (PROPOSED). FR-000369: The system shall release an approved price set for selling use.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000345 (PARTIALLY VERIFIED): The system shall allow an authorized user to set a base price and upload prices.
- FR-000368 (PROPOSED): The system shall allow an authorized approver to approve a submitted price set.
- FR-000369 (PROPOSED): The system shall release an approved price set for selling use.

## Actors and responsibilities

Revenue manager sets a base price and uploads a price set. Approver releases a price change when approval is configured.

## Master data requirements

Business, product, date, base price, uploaded price set, and price state.

## Preconditions and triggers

Revenue management is active. Trigger is base-price save, upload, approval, or release.

## Inputs and outputs

Inputs are product, dates, and prices. Outputs are stored prices and release state.

## Business processing logic

Store the base price for the business. An upload creates a price set. Release makes the set available to dependent selling modules. An unreleased set does not change selling prices.

## Validation requirements

Product, date, and a non-negative price are required. A negative price is refused.

## Configuration options

Whether price release needs approval is business configuration.

## Statuses and state transitions

Price draft, submitted, approved, or released.

## Approval and rejection mechanisms

Approval applies only when the business configures price approval.

## Permissions and data visibility

Revenue users see prices for authorized businesses only.

## Notifications and escalations

Notify the approver when a price set is submitted.

## Exception handling

Missing product, negative price, and wrong business are refused.

## Audit requirements

Record base price, upload, approval, and release.

## Reporting requirements

Released prices by date are reported for the permitted business.

## Business rules

- BR-00350 (confirmed_constraint): A base price and an uploaded price set belong to one business. Upload does not release prices unless the business configuration says so.
- BR-00373 (configurable_policy): When price approval is configured, an unapproved set cannot be released.
- BR-00374 (confirmed_constraint): Only a released price set is available to dependent selling modules.

## Acceptance criteria

- AC-000355: FR-000345 / FEAT-00108: Revenue manager sets Harbor deluxe base price to an illustrative amount and uploads a price set. The set is stored. Quay prices are unchanged. This is a draft acceptance criterion, not an executed software test.
- AC-000378: FR-000368 / FEAT-00386: Approver approves Harbor price set PS-10. The set becomes approved. The uploader cannot approve the same set in this draft. This is a draft acceptance criterion, not an executed software test.
- AC-000379: FR-000369 / FEAT-00387: Manager releases PS-10. Harbor selling prices use the released set. An unreleased set is not used for sale. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Revenue management can store prices without Hotel PMS or channel management.

## Unresolved decisions

Pricing method and automated recommendation remain unresolved.
