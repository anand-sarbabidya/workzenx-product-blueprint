# MOD-039 Payment management

Status: tranche_5 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Payment Management records business payment requests, refunds, voids, and fraud review. Provider communication belongs to the payment integration service.

## Submodule inventory

- [SUB-0059 Payment capture and refund](submodules/SUB-0059-payment-capture-and-refund.md)
- [SUB-0060 Payment fraud review](submodules/SUB-0060-payment-fraud-review.md)

## Applicable business types and settings

Applicable wherever a business takes payment. Payment methods and review thresholds are business-specific. Card data handling rules are not invented.

## Integration dependencies

Optional payment integration, folio, point of sale, and accounting. A business payment record can exist while provider integration is inactive, and then remains pending external confirmation.

## Standalone operation

Can operate without Hotel PMS. Minimum master data is business, payer reference, and amount. Payment integration is required only to exchange with a provider.

## Unresolved decisions

PCI obligations, card-data storage, and fraud-score thresholds are not invented. GAP-0003 remains open.
