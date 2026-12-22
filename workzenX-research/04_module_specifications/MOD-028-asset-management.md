# MOD-028 Asset management

Status: tranche_4 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Asset Management registers assets and their location, condition, and maintenance links. It does not own work orders or accounting depreciation.

## Submodule inventory

- [SUB-0042 Asset register](submodules/SUB-0042-asset-register.md)

## Applicable business types and settings

Applicable wherever assets are maintained. Asset records are business-specific. Tenant user identity is shared.

## Integration dependencies

Maintenance may reference assets. Accounting fixed-asset records remain a separate unresolved area.

## Standalone operation

Can operate without Hotel PMS and without maintenance. Minimum master data is business and asset identifier.

## Unresolved decisions

FSEED-069 remains unresolved.
