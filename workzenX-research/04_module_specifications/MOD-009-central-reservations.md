# MOD-009 Central reservations

Status: tranche_6 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Central Reservations creates, guides, modifies, and cancels reservations that may later be delivered to a property. It does not own room assignment.

## Submodule inventory

- [SUB-0016 Central reservation intake](submodules/SUB-0016-central-reservation-intake.md)

## Applicable business types and settings

Applicable to lodging groups and central reservation offices. Queue and script settings are business-specific. Cross-property hierarchy remains unresolved under MBD-003.

## Integration dependencies

Optional property reservation management and guest profiles. Central reservations can store a reservation without Hotel PMS front desk.

## Standalone operation

Can operate without front desk, housekeeping, or folio. Minimum master data is business or reservation office, guest, stay dates, and product.

## Unresolved decisions

FSEED-114 travel agent management remains unresolved. MBD-003 remains unresolved for property nesting.
