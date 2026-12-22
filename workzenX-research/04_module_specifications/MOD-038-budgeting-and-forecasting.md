# MOD-038 Budgeting and forecasting

Status: tranche_5 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Budgeting and Forecasting creates budget versions and rolling forecasts and compares them with imported actuals. It does not own the accounting ledger.

## Submodule inventory

- [SUB-0058 Budgets and forecasts](submodules/SUB-0058-budgets-and-forecasts.md)

## Applicable business types and settings

Applicable to hotel and non-hotel businesses. Budget calendars and approval are business-specific. Consolidated tenant budgets remain unresolved under MBD-008.

## Integration dependencies

Optional accounting actuals. Budgeting can store a budget without actuals, and variance comparison then remains unavailable.

## Standalone operation

Can operate without Hotel PMS. Minimum master data is business, budget period, and budget line.

## Unresolved decisions

No standard chart or forecast method is approved. Consolidated budgeting remains unresolved under MBD-008.
