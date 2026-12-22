# MOD-007 Channel management

Status: tranche_6 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Channel Management publishes rates, availability, restrictions, and sell limits to connected channels. It does not own the hotel reservation record.

## Submodule inventory

- [SUB-0014 Channel inventory publication](submodules/SUB-0014-channel-inventory-publication.md)

## Applicable business types and settings

Applicable to lodging businesses that sell through channels. Channel mappings and sell limits are business-specific. Multi-property distribution remains subject to unresolved MBD-002 and MBD-003.

## Integration dependencies

Optional room inventory, rate plans, and the integration gateway. A channel update can be prepared without Hotel PMS, using the availability the business stores in this module.

## Standalone operation

Can operate without a full PMS bundle when the business maintains its own availability and rates. Minimum master data is business, channel, room type or sellable product, and rate.

## Unresolved decisions

Channel contract terms and parity obligations are not invented. Failed publication handling depends on the integration gateway when an external channel is connected.
