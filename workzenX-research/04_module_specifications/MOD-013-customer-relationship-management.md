# MOD-013 Customer relationship management

Status: tranche_6 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Customer Relationship Management maintains customer and account profiles, guest-profile unification, pipelines, and sales activity.

## Submodule inventory

- [SUB-0020 Customer and account profiles](submodules/SUB-0020-customer-and-account-profiles.md)
- [SUB-0021 Pipelines, campaigns, and sales activity](submodules/SUB-0021-pipelines-campaigns-and-sales-activity.md)

## Applicable business types and settings

Applicable to hotel and non-hotel businesses. Pipeline stages are business-specific. Whether profiles are shared across businesses remains unresolved under MBD-005.

## Integration dependencies

Optional reservations, events, and loyalty. CRM can maintain a profile without those modules.

## Standalone operation

Can operate without Hotel PMS. Minimum master data is business and customer profile.

## Unresolved decisions

MBD-005 profile sharing, FSEED-112 personalization, and FSEED-114 travel agents remain unresolved. Privacy handling remains open under GAP-0020.
