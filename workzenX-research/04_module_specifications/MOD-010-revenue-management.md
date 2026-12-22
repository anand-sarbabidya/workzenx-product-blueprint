# MOD-010 Revenue management

Status: tranche_6 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Revenue Management sets base prices, uploads prices, and controls price publication. It does not itself publish channel inventory.

## Submodule inventory

- [SUB-0017 Price controls and upload](submodules/SUB-0017-price-controls-and-upload.md)

## Applicable business types and settings

Applicable to lodging businesses that control prices. Price rules are business-specific.

## Integration dependencies

Optional channel management and reservation rates. Revenue management can store prices without those modules.

## Standalone operation

Can operate without Hotel PMS. Minimum master data is business, sellable product, date, and price.

## Unresolved decisions

No approved pricing algorithm or competitor-matching rule is selected.
