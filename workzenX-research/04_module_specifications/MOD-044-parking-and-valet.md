# MOD-044 Parking and valet

Status: tranche_7 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Parking and Valet records vehicle entry, parking payment, and exit. It does not own hotel folio settlement.

## Submodule inventory

- [SUB-0066 Parking access](submodules/SUB-0066-parking-access.md)

## Applicable business types and settings

Applicable to hotel and standalone parking businesses. Rate rules are business-specific.

## Integration dependencies

Optional payment and guest stay. Parking can record a ticket without Hotel PMS.

## Standalone operation

Can operate without Hotel PMS. Minimum master data is business, parking location, and ticket or vehicle reference.

## Unresolved decisions

Parking tax and municipal rules are not invented.
