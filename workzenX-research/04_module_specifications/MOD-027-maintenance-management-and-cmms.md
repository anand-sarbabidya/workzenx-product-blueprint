# MOD-027 Maintenance management and CMMS

Status: tranche_4 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Maintenance Management plans and completes work orders and preventive maintenance for hotel and non-hotel businesses.

## Submodule inventory

- [SUB-0040 Work orders](submodules/SUB-0040-work-orders.md)
- [SUB-0041 Preventive maintenance](submodules/SUB-0041-preventive-maintenance.md)

## Applicable business types and settings

Applicable to hotels, software companies, and other operating businesses. Settings for priority, intervals, and deferral are business-specific. Tenant identity is shared. Roles are business-scoped.

## Integration dependencies

Optional links to housekeeping, rooms, assets, and inventory. Identity, roles, notifications, and audit are required shared services.

## Standalone operation

Can operate without Hotel PMS. Minimum master data is business, location, and technician. Unrelated products are not required. Work-order completion requires a prior start. Inventory reduction occurs only when inventory is active. Housekeeping and room modules are optional integrations, not mandatory purchases. This draft does not prove commercial standalone viability.

## Unresolved decisions

Statutory maintenance obligations and response-time promises are not invented.
