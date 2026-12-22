# SUB-0055 Invoices and receivables

Status: tranche_5 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-036 Accounting management

## Feature inventory

- FEAT-00076 Manage accounts receivable (VERIFIED). FR-000301: The system shall record a customer receivable and its outstanding balance.
- FEAT-00112 Create and send an accounting invoice (PARTIALLY VERIFIED). FR-000302: The system shall allow an authorized user to create and issue an accounting invoice.
- FEAT-00350 Maintain a billing account (PROPOSED). FR-000310: The system shall allow an authorized user to maintain a billing account for a business.
- FEAT-00351 Allocate a receipt to a receivable (PROPOSED). FR-000311: The system shall allocate a recorded receipt to an open receivable.
- FEAT-00352 Issue a credit note (PROPOSED). FR-000312: The system shall allow an authorized user to issue a credit note against an issued invoice.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000301 (VERIFIED): The system shall record a customer receivable and its outstanding balance.
- FR-000302 (PARTIALLY VERIFIED): The system shall allow an authorized user to create and issue an accounting invoice.
- FR-000310 (PROPOSED): The system shall allow an authorized user to maintain a billing account for a business.
- FR-000311 (PROPOSED): The system shall allocate a recorded receipt to an open receivable.
- FR-000312 (PROPOSED): The system shall allow an authorized user to issue a credit note against an issued invoice.

## Actors and responsibilities

Billing clerk creates invoices and maintains receivables. Cash clerk records receipts. Credit controller reviews overdue balances. A customer or company account is the billed party.

## Master data requirements

Business, billing account, invoice, invoice line, receipt, and outstanding balance.

## Preconditions and triggers

Accounting is active for the business. Trigger is invoice creation, invoice issue, receipt, or credit note.

## Inputs and outputs

Inputs are billed party, lines, amounts, and receipt allocation. Outputs are invoice state, receivable balance, and audit entry.

## Business processing logic

Create the invoice as draft in one business. Issue freezes the billed amount. A receipt reduces the outstanding balance of the same business. A credit note reduces the receivable only after it is issued.

## Validation requirements

Billed party and at least one line are required. A receipt cannot exceed the outstanding balance. An invoice for another business is refused.

## Configuration options

Invoice numbering, whether a draft may be deleted, and credit-note approval are business configuration. No numbering scheme is approved as statutory.

## Statuses and state transitions

Invoice draft, issued, partially paid, paid, or credited. Receivable open or settled.

## Approval and rejection mechanisms

Issuing a credit note may require credit-controller authority. Ordinary receipt recording does not.

## Permissions and data visibility

Billing clerks see invoices for authorized businesses. A clerk cannot open a Quay invoice while working only for Harbor.

## Notifications and escalations

Notify the billing clerk when a receipt settles an invoice. Notify the credit controller when an issued invoice remains unpaid past the configured review point.

## Exception handling

Missing billed party, over-allocation, inactive module, and wrong business are refused.

## Audit requirements

Record create, issue, receipt, allocation, and credit note with actor and time.

## Reporting requirements

Open receivables and issued invoices are reported for the permitted business.

## Business rules

- BR-00306 (confirmed_constraint): A receivable belongs to one business and one billing account. Its outstanding balance changes only by an issued invoice, an allocated receipt, or an issued credit note.
- BR-00307 (confirmed_constraint): An issued invoice is no longer an editable draft. Issue does not itself record payment.
- BR-00315 (confirmed_constraint): A billing account belongs to one business and can hold invoices for that business only.
- BR-00316 (confirmed_constraint): A receipt allocation reduces only the receivable in the same business and cannot exceed the outstanding balance.
- BR-00317 (configurable_policy): A credit note reduces the receivable only after issue. Whether credit-note issue needs approval is business configuration.

## Acceptance criteria

- AC-000311: FR-000301 / FEAT-00076: Harbor issues invoice INV-10 for 120 illustrative currency units to account Northwind. The Harbor receivable shows 120 outstanding. A Quay clerk cannot see INV-10. This is a draft acceptance criterion, not an executed software test.
- AC-000312: FR-000302 / FEAT-00112: Billing clerk issues INV-10. INV-10 becomes issued and the outstanding balance is stored. Editing the issued amount is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000320: FR-000310 / FEAT-00350: Clerk creates billing account Northwind for Harbor. Invoices can name Northwind. The same account identifier cannot be reused in Harbor. This is a draft acceptance criterion, not an executed software test.
- AC-000321: FR-000311 / FEAT-00351: Cash clerk allocates a 50 illustrative receipt to INV-10. Outstanding falls from 120 to 70. An allocation of 80 is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000322: FR-000312 / FEAT-00352: Credit controller issues credit note CN-10 for 20 illustrative units against INV-10. Outstanding falls by 20. A credit note against a draft invoice is refused. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Receivables can be kept without Hotel PMS. A folio charge can optionally become an invoice line when folio is active.

## Unresolved decisions

Tax on an invoice may be entered as an amount. Calculation rules remain unresolved under FSEED-063. Multi-currency invoicing remains unresolved under FSEED-148.
