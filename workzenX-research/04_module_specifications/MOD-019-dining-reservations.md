# MOD-019 Dining reservations

Status: tranche_7 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Dining Reservations books, modifies, cancels, and seats dining reservations. It does not own the restaurant check.

## Submodule inventory

- [SUB-0027 Dining booking](submodules/SUB-0027-dining-booking.md)

## Applicable business types and settings

Applicable to restaurant businesses and hotel outlets. Booking windows are business-specific.

## Integration dependencies

Optional restaurant tables and guest profiles. A dining reservation can be stored without Hotel PMS.

## Standalone operation

Can operate without Hotel PMS and without point of sale. Minimum master data is business, outlet, date, time, and party size.

## Unresolved decisions

Deposit and cancellation-fee rules are not invented.
