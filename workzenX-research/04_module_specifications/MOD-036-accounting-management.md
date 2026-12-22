# MOD-036 Accounting management

Status: tranche_5 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Accounting Management records receivables, invoices, receipts, journals, and imported actuals for one business. It does not calculate jurisdiction tax and does not replace payment-provider processing.

## Submodule inventory

- [SUB-0055 Invoices and receivables](submodules/SUB-0055-invoices-and-receivables.md)
- [SUB-0056 Accounting actuals](submodules/SUB-0056-accounting-actuals.md)
- [SUB-0085 Journals, payables, and cash](submodules/SUB-0085-journals-payables-and-cash.md)

## Applicable business types and settings

Applicable to hotel and non-hotel businesses that keep books. Chart, period, and approval settings are business-specific. Tenant user identity is shared. Accounting roles are business-scoped.

## Integration dependencies

Optional links to guest folio, procurement, expenses, payments, and budgeting. Identity, roles, notifications, and audit are required shared services. Hotel PMS is optional.

## Standalone operation

Can operate without Hotel PMS and without unrelated products. Minimum master data is business, billing account, and account code. Currency conversion is not assumed.

## Unresolved decisions

FSEED-057, FSEED-060, FSEED-063, FSEED-066, FSEED-068, and FSEED-148 remain unresolved. No tax rate, fiscal document, or statutory close rule is invented. MBD-005 and MBD-008 remain unresolved.
