# MOD-017 Restaurant management

Status: tranche_7 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Restaurant Management covers outlet service beyond the register: tables, service periods, kitchen tickets, and intended recipe and food-cost records. Point of sale remains the check and payment surface.

## Submodule inventory

- [SUB-0025 Restaurant operations](submodules/SUB-0025-restaurant-operations.md)
- [SUB-0086 Recipes, food cost, and outlet exceptions](submodules/SUB-0086-recipes-food-cost-and-outlet-exceptions.md)

## Applicable business types and settings

Applicable to restaurant businesses and hotel outlets. Menu service settings are business-specific. A restaurant may operate without Hotel PMS.

## Integration dependencies

Optional point of sale, inventory, and reservations. Restaurant service can record a table and kitchen ticket without those modules.

## Standalone operation

Can operate without Hotel PMS and without unrelated products. Minimum master data is business, outlet, table or service point, and menu item reference.

Restaurant service, recipe maintenance, food-cost recording, waste recording, room-service orders, and minibar postings are separate operational processes. They are not one mandatory sequence. The restaurant server role may seat tables and send kitchen tickets. Voiding a sent ticket remains manager authority. Commercial standalone viability is not proven by this draft.

## Unresolved decisions

FSEED-082, FSEED-085, FSEED-087, FSEED-088, FSEED-090, and FSEED-091 remain unresolved. Intended kitchen, recipe, food-cost, room-service, minibar, and waste functions are specified without closing those seeds.
