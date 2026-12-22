# MOD-042 Inventory and warehouse management

Status: tranche_4 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Inventory and Warehouse Management holds storerooms and stock movements. SUB-0084 was added because storeroom creation alone does not specify stock control.

## Submodule inventory

- [SUB-0064 Storerooms and sites](submodules/SUB-0064-storerooms-and-sites.md)
- [SUB-0084 Stock movements and counts](submodules/SUB-0084-stock-movements-and-counts.md)

## Applicable business types and settings

Applicable to hotel storerooms and non-hotel warehouses. Stock is business-specific unless a later MBD-005 decision shares it.

## Integration dependencies

Optional procurement receipt and maintenance issue. Hotel PMS is not required.

## Standalone operation

Can operate without Hotel PMS and without procurement. Minimum master data is business, storeroom, and item. Procurement receipt may increase stock when procurement is active. Stock issue, transfer, and count are separate operations from storeroom creation. This draft does not prove commercial standalone viability.

## Unresolved decisions

FSEED-077, FSEED-078, and FSEED-079 remain unresolved.
