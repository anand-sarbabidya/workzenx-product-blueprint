# MOD-037 Expense management

Status: tranche_5 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Expense Management captures employee expense reports, lines, receipt references, and approval. Reimbursement readiness is recorded. Payroll calculation and tax treatment are not decided here.

## Submodule inventory

- [SUB-0057 Expense reports](submodules/SUB-0057-expense-reports.md)

## Applicable business types and settings

Applicable to hotel and non-hotel employees. Expense categories and approval routing are business-specific. The employee identity may be shared at tenant level under unresolved MBD-004.

## Integration dependencies

Optional links to employee records, accounting, and payment. Expense management can record a report without those products.

## Standalone operation

Can operate without Hotel PMS and without payroll. Minimum master data is business, claimant, and expense category.

## Unresolved decisions

Mileage rates, per-diem law, and tax treatment are not invented. Reimbursement through payroll remains a later stakeholder decision.
