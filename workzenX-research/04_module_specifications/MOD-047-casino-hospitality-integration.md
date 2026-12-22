# MOD-047 Casino hospitality integration

Status: tranche_7 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Casino Hospitality Integration exchanges guest data between casino and hotel hospitality records. It does not operate gaming.

## Submodule inventory

- [SUB-0071 Casino and hotel data exchange](submodules/SUB-0071-casino-and-hotel-data-exchange.md)

## Applicable business types and settings

Applicable only where a business has both casino and hospitality operations. Exchange scope is business-specific.

## Integration dependencies

Optional hotel guest profile and integration gateway. The exchange record can be stored locally when the gateway is inactive, and then remains pending.

## Standalone operation

Cannot operate as a gaming system. It can operate without the full PMS bundle if both sides provide guest references. Minimum master data is business, casino guest reference, and hospitality guest reference.

## Unresolved decisions

Gaming licensing, privacy, and comp rules are not invented. GAP-0020 remains open.
