# MOD-040 Business intelligence

Status: tranche_5 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Business Intelligence runs operational reports and controlled report definitions. It reads business records and does not change the source transactions.

## Submodule inventory

- [SUB-0061 Operational performance reporting](submodules/SUB-0061-operational-performance-reporting.md)

## Applicable business types and settings

Applicable to hotel and non-hotel businesses. Report definitions may be business-specific. Consolidated reporting access remains unresolved under MBD-008.

## Integration dependencies

Reads records from active modules. A report for an inactive module is unavailable. Identity and permissions are required.

## Standalone operation

Can run a report for an active source module without Hotel PMS. Minimum master data is business, report definition, and the source records being reported.

## Unresolved decisions

MBD-008 consolidated reporting access remains unresolved. No executive KPI target is approved.
