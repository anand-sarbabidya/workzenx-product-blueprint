# MOD-018 Point of sale

Status: tranche_7 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Point of Sale maintains menu items, opens checks, takes outlet payment, and archives menu items. It does not own restaurant table service.

## Submodule inventory

- [SUB-0026 Outlet checks and menu](submodules/SUB-0026-outlet-checks-and-menu.md)

## Applicable business types and settings

Applicable to restaurant, retail, and other outlet businesses. Tender types are business-specific. FSEED-099 retail management remains unresolved.

## Integration dependencies

Optional restaurant tickets, payment management, and inventory. A check can be settled without Hotel PMS.

## Standalone operation

Can operate without Hotel PMS. Minimum master data is business, outlet, menu item, and price.

## Unresolved decisions

FSEED-099 remains unresolved. Tax on a check is an entered amount only. Fiscal receipt rules are not invented.
