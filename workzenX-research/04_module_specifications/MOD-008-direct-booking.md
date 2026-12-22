# MOD-008 Direct booking

Status: tranche_6 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Direct Booking presents a booking widget and hospitality website content that can create a direct reservation request. It does not replace reservation management.

## Submodule inventory

- [SUB-0015 Booking engine](submodules/SUB-0015-booking-engine.md)

## Applicable business types and settings

Applicable to lodging businesses that accept direct bookings. Widget and website settings are business-specific.

## Integration dependencies

Optional reservation management and channel availability. Direct booking can show a request form without Hotel PMS, and the request then waits for reservation handling.

## Standalone operation

Can operate without the full PMS bundle as a request and content surface. Minimum master data is business, sellable product, and public rate or request path.

## Unresolved decisions

FSEED-108 guest portal remains unresolved. A booking widget is not treated as a guest portal.
