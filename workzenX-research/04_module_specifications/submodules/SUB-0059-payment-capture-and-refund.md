# SUB-0059 Payment capture and refund

Status: tranche_5 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-039 Payment management

## Feature inventory

- FEAT-00116 Take a hospitality payment (PARTIALLY VERIFIED). FR-000303: The system shall record a hospitality payment request and its business state.
- FEAT-00154 Separate business payment management from payment integration (PROPOSED). FR-000308: The system shall keep business payment management separate from payment-provider integration.
- FEAT-00368 Refund a captured payment (PROPOSED). FR-000328: The system shall allow an authorized user to refund a captured payment.
- FEAT-00369 Void an uncaptured payment (PROPOSED). FR-000329: The system shall allow an authorized user to void a payment that has not been captured.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000303 (PARTIALLY VERIFIED): The system shall record a hospitality payment request and its business state.
- FR-000308 (PROPOSED): The system shall keep business payment management separate from payment-provider integration.
- FR-000328 (PROPOSED): The system shall allow an authorized user to refund a captured payment.
- FR-000329 (PROPOSED): The system shall allow an authorized user to void a payment that has not been captured.

## Actors and responsibilities

Cashier records a payment request. Supervisor refunds or voids when authorized. Payment integration returns provider results when that service is active.

## Master data requirements

Business, payment request, amount, method reference, refund, and void.

## Preconditions and triggers

Payment management is active. Trigger is payment capture, refund, or void.

## Inputs and outputs

Inputs are payer reference, amount, and method reference. Outputs are payment state and audit entry.

## Business processing logic

Create the payment in one business. A successful provider result marks the payment captured when integration is active. A refund references the captured payment. A void applies only before capture.

## Validation requirements

Amount must be positive. A refund cannot exceed the captured amount. A void of a captured payment is refused.

## Configuration options

Allowed methods and whether refund needs approval are business configuration.

## Statuses and state transitions

Requested, pending provider, captured, failed, voided, or refunded.

## Approval and rejection mechanisms

Refund may require supervisor authority. Capture does not.

## Permissions and data visibility

Cashiers see payments for authorized businesses. Provider secrets are not shown.

## Notifications and escalations

Notify the cashier when a provider result fails. Notify the supervisor when a refund is requested and approval is configured.

## Exception handling

Zero amount, over-refund, void after capture, and wrong business are refused.

## Audit requirements

Record request, provider result, refund, and void.

## Reporting requirements

Captured, failed, and refunded payments are reported for the permitted business.

## Business rules

- BR-00308 (confirmed_constraint): A payment record belongs to one business. Capture is recorded only after a successful provider result when payment integration is active.
- BR-00313 (confirmed_constraint): Payment management owns the business payment state. Payment integration owns the provider exchange. A provider failure does not delete the business payment request.
- BR-00333 (confirmed_constraint): A refund references a captured payment and cannot exceed the captured amount.
- BR-00334 (confirmed_constraint): A captured payment cannot be voided. A refund is the separate correction after capture.

## Acceptance criteria

- AC-000313: FR-000303 / FEAT-00116: Cashier records Harbor payment PAY-10 for 80 illustrative units. PAY-10 is requested. It becomes captured only after a successful provider result. A Quay cashier cannot open PAY-10. This is a draft acceptance criterion, not an executed software test.
- AC-000318: FR-000308 / FEAT-00154: Provider exchange for PAY-10 fails. PAY-10 remains recorded as failed or pending. The business request is not deleted. The integration record remains separate. This is a draft acceptance criterion, not an executed software test.
- AC-000338: FR-000328 / FEAT-00368: Supervisor refunds 20 illustrative units of PAY-10. The refund is recorded against PAY-10. A refund of 90 is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000339: FR-000329 / FEAT-00369: Cashier voids PAY-11 before capture. PAY-11 becomes voided. Void of captured PAY-10 is refused. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Payment records can be kept without Hotel PMS. Without payment integration, the business record stays pending and is not marked captured by this module alone.

## Unresolved decisions

Card-data storage and PCI obligations remain unresolved. FSEED-003 style evidence limits remain.
