# MOD-045 Guest technology and access

Status: tranche_7 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Guest Technology and Access encodes room keys, manages guest and staff access, and controls guest Wi-Fi and in-room media.

## Submodule inventory

- [SUB-0067 Digital keys and access](submodules/SUB-0067-digital-keys-and-access.md)
- [SUB-0068 Guest Wi-Fi and in-room media](submodules/SUB-0068-guest-wi-fi-and-in-room-media.md)

## Applicable business types and settings

Applicable to lodging and other access-controlled businesses. Access zones and Wi-Fi rules are business-specific.

## Integration dependencies

Optional room management and reservations. A key or access grant can use a local room or door reference.

## Standalone operation

Can operate without the full PMS bundle when a room or door reference is maintained locally. Minimum master data is business, access point, and credential holder.

## Unresolved decisions

FSEED-109 self-service kiosk remains unresolved. Lock hardware architecture is not selected.
