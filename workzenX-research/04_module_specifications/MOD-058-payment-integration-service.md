# MOD-058 Payment integration service

Status: tranche_5 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Payment Integration Service connects a business to a payment provider, submits authorization and refund requests, and records provider results. It does not own the business payment decision.

## Submodule inventory

- [SUB-0082 Payment integration service operations](submodules/SUB-0082-payment-integration-service-operations.md)

## Applicable business types and settings

Shared service for hotel and non-hotel businesses that take provider payments. Provider connection settings are business-specific.

## Integration dependencies

Requires payment management for the business payment record. Does not require Hotel PMS.

## Standalone operation

Shared service, not a standalone business product. Payment management can keep a pending business record when this service is inactive.

## Unresolved decisions

Provider selection, credential storage, and PCI obligations remain unresolved. GAP-0003 remains open.
