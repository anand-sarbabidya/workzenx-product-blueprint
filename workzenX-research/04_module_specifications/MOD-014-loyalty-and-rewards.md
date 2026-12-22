# MOD-014 Loyalty and rewards

Status: tranche_6 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Loyalty and Rewards enrolls members, records claims, tiers, awards, and redemptions. Point valuation and tax treatment are not decided.

## Submodule inventory

- [SUB-0022 Tiers, awards, and claims](submodules/SUB-0022-tiers-awards-and-claims.md)

## Applicable business types and settings

Applicable to businesses that run a loyalty program. Tier rules are business-specific. Tenant-wide loyalty remains unresolved under MBD-005.

## Integration dependencies

Optional CRM profile and payment or folio activity. Loyalty can enroll a member from a local profile reference.

## Standalone operation

Can operate without Hotel PMS. Minimum master data is business, member, and program.

## Unresolved decisions

Point expiry law, tax on awards, and cross-business earning remain unresolved.
