# SUB-0060 Payment fraud review

Status: tranche_5 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-039 Payment management

## Feature inventory

- FEAT-00135 Score card-authorization fraud risk (PARTIALLY VERIFIED). FR-000305: The system shall record a card-authorization risk result for a payment.
- FEAT-00370 Hold a payment for fraud review (PROPOSED). FR-000330: The system shall place a payment on fraud-review hold.
- FEAT-00371 Release or reject a held payment (PROPOSED). FR-000331: The system shall allow an authorized reviewer to release or reject a held payment.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000305 (PARTIALLY VERIFIED): The system shall record a card-authorization risk result for a payment.
- FR-000330 (PROPOSED): The system shall place a payment on fraud-review hold.
- FR-000331 (PROPOSED): The system shall allow an authorized reviewer to release or reject a held payment.

## Actors and responsibilities

Reviewer inspects a payment placed on fraud review. Cashier cannot release their own held payment.

## Master data requirements

Business, payment, risk result, hold reason, and review decision.

## Preconditions and triggers

Fraud review is active. Trigger is a risk result or a manual hold.

## Inputs and outputs

Inputs are payment, risk result, and decision. Outputs are hold, release, or rejection.

## Business processing logic

A held payment is not captured by the hold itself. Release allows capture to continue. Rejection stops the payment.

## Validation requirements

A decision is required to leave hold. Release without review authority is refused.

## Configuration options

Whether a risk result places an automatic hold is business configuration. No score threshold is approved.

## Statuses and state transitions

Clear, held, released, or rejected.

## Approval and rejection mechanisms

Release and rejection are review decisions.

## Permissions and data visibility

Reviewers see held payments for authorized businesses. Risk detail visibility is limited to reviewers.

## Notifications and escalations

Notify the reviewer when a payment is held. Notify the cashier of release or rejection.

## Exception handling

Missing decision, wrong business, and release by an unauthorized cashier are refused.

## Audit requirements

Record hold, reviewer, decision, and time.

## Reporting requirements

Held and rejected payments are reported for the permitted business.

## Business rules

- BR-00310 (configurable_policy): A risk result is stored on the payment. Whether that result places a hold is business configuration. No score threshold is approved by this draft.
- BR-00335 (configurable_policy): A held payment cannot be captured until a reviewer releases it.
- BR-00336 (confirmed_constraint): Release returns the payment to the capture path. Rejection stops the payment and records the reason.

## Acceptance criteria

- AC-000315: FR-000305 / FEAT-00135: Harbor payment PAY-12 receives an illustrative risk result. The result is stored. Automatic hold occurs only if Harbor configuration enables it. This is a draft acceptance criterion, not an executed software test.
- AC-000340: FR-000330 / FEAT-00370: Reviewer places PAY-12 on hold. Capture is refused while the hold is active. The hold is visible to Harbor reviewers only. This is a draft acceptance criterion, not an executed software test.
- AC-000341: FR-000331 / FEAT-00371: Reviewer releases PAY-12. Capture may continue. Rejection without a reason is refused. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Fraud review can operate without Hotel PMS. It depends on a payment record.

## Unresolved decisions

Score thresholds and card-fraud obligations remain unresolved. GAP-0003 remains open.
