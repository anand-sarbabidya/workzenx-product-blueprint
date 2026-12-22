# MOD-015 Guest communication and concierge

Status: tranche_6 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Guest Communication and Concierge sends guest messages, schedules wake-up calls, records ancillary offers, and maintains a shared itinerary.

## Submodule inventory

- [SUB-0023 Guest messages and concierge](submodules/SUB-0023-guest-messages-and-concierge.md)

## Applicable business types and settings

Applicable to lodging and guest-service businesses. Message templates and wake-up windows are business-specific.

## Integration dependencies

Optional reservations, CRM, and notification service. A message can be recorded without Hotel PMS when the guest contact is stored locally.

## Standalone operation

Can operate without front desk. Minimum master data is business, guest contact, and message or wake-up request.

## Unresolved decisions

Consent and privacy rules for messaging remain open under GAP-0020. FSEED-108 remains unresolved.
