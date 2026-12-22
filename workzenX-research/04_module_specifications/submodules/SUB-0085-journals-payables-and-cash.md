# SUB-0085 Journals, payables, and cash

Status: tranche_5 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-036 Accounting management

## Feature inventory

- FEAT-00353 Maintain a chart of accounts (PROPOSED). FR-000313: The system shall allow an authorized user to maintain account codes for a business.
- FEAT-00354 Post a balanced journal (PROPOSED). FR-000314: The system shall post a journal only when its lines balance.
- FEAT-00355 Record a supplier payable (PROPOSED). FR-000315: The system shall record a supplier invoice as a payable for a business.
- FEAT-00356 Record a cash or bank movement (PROPOSED). FR-000316: The system shall record a cash or bank movement for a business.
- FEAT-00357 Record a reconciliation difference (PROPOSED). FR-000317: The system shall record a reconciliation difference between a stored balance and a compared amount.
- FEAT-00358 Classify a posting by cost center (PROPOSED). FR-000318: The system shall allow an authorized user to classify a posting by cost center when cost centers are active.
- FEAT-00359 Close an accounting period (PROPOSED). FR-000319: The system shall allow an authorized controller to close an accounting period.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000313 (PROPOSED): The system shall allow an authorized user to maintain account codes for a business.
- FR-000314 (PROPOSED): The system shall post a journal only when its lines balance.
- FR-000315 (PROPOSED): The system shall record a supplier invoice as a payable for a business.
- FR-000316 (PROPOSED): The system shall record a cash or bank movement for a business.
- FR-000317 (PROPOSED): The system shall record a reconciliation difference between a stored balance and a compared amount.
- FR-000318 (PROPOSED): The system shall allow an authorized user to classify a posting by cost center when cost centers are active.
- FR-000319 (PROPOSED): The system shall allow an authorized controller to close an accounting period.

## Actors and responsibilities

Accountant maintains the chart and posts journals. Payables clerk records supplier invoices. Cash clerk records cash and bank movements. Controller closes a period.

## Master data requirements

Business, account code, journal, journal line, supplier invoice, cash movement, and accounting period.

## Preconditions and triggers

Accounting is active. Trigger is chart maintenance, journal post, supplier invoice, cash movement, reconciliation difference, or period close.

## Inputs and outputs

Inputs are accounts, amounts, period, and supplier or cash reference. Outputs are posted journals, payable or cash records, and period state.

## Business processing logic

A posted journal must balance. A supplier invoice creates a payable record without paying it. A cash movement records an amount and does not by itself reconcile a bank statement. Period close blocks new posts to that period.

## Validation requirements

Journal lines must balance. An unbalanced journal is refused. A post to a closed period is refused. Cross-business accounts are refused.

## Configuration options

Cost-center use, reconciliation matching, and cash-account structure are configuration. None of these closes the related mandate seeds.

## Statuses and state transitions

Journal draft or posted. Payable open or recorded as settled by a later payment reference. Period open or closed.

## Approval and rejection mechanisms

Period close and reopening require controller authority. Ordinary journal post does not.

## Permissions and data visibility

Accountants see journals and periods for authorized businesses. Cash details are visible only to roles granted cash visibility.

## Notifications and escalations

Notify the controller when period close is requested. Notify the accountant when a journal is refused as unbalanced.

## Exception handling

Unbalanced journal, closed period, missing account, and wrong business are refused.

## Audit requirements

Record chart change, journal post, payable entry, cash movement, reconciliation difference, and period close.

## Reporting requirements

Trial listing of posted journals and open payables is reported for the permitted business. This is an operational listing, not a statutory statement.

## Business rules

- BR-00318 (confirmed_constraint): An account code belongs to one business and cannot be posted after it is inactive.
- BR-00319 (confirmed_constraint): A posted journal cannot be edited. A correcting journal is a new record.
- BR-00320 (unresolved_decision): Accounts payable procedure remains an unresolved mandate seed. Recording a payable does not pay the supplier.
- BR-00321 (unresolved_decision): Cash and bank management remains an unresolved mandate seed. A recorded movement does not itself reconcile a statement.
- BR-00322 (unresolved_decision): Financial reconciliation remains an unresolved mandate seed. A difference does not change the stored balance until an authorized adjustment is posted.
- BR-00323 (unresolved_decision): Cost center management remains an unresolved mandate seed. Cost-center use is business configuration and is not required for standalone accounting.
- BR-00324 (confirmed_constraint): A closed period refuses new posts. Reopening requires controller authority and an audit record. No statutory close calendar is defined.

## Acceptance criteria

- AC-000323: FR-000313 / FEAT-00353: Accountant adds account 4000 Room revenue for Harbor. A journal can use 4000. An inactive Harbor account is refused on a new journal. This is a draft acceptance criterion, not an executed software test.
- AC-000324: FR-000314 / FEAT-00354: Accountant posts journal JE-10 with equal illustrative debit and credit. JE-10 becomes posted. An unbalanced journal is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000325: FR-000315 / FEAT-00355: Payables clerk records supplier invoice SI-10 for Harbor. The payable is open. No payment is created. FSEED-057 remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000326: FR-000316 / FEAT-00356: Cash clerk records a Harbor bank receipt of 50 illustrative units. The movement is stored. No statement match is claimed. FSEED-060 remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000327: FR-000317 / FEAT-00357: Accountant records a Harbor difference of 5 illustrative units. The difference stays open. The stored balance is unchanged. FSEED-066 remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000328: FR-000318 / FEAT-00358: Accountant classifies JE-10 to Harbor cost center HK. The classification is stored. Quay cost centers cannot be used on a Harbor journal. FSEED-068 remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000329: FR-000319 / FEAT-00359: Controller closes Harbor period P-12. A new Harbor journal for P-12 is refused. Quay period P-12 remains open. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Journals and cash records can be kept without Hotel PMS. Payment integration is not required to record a cash movement.

## Unresolved decisions

FSEED-057 accounts payable, FSEED-060 cash and bank, FSEED-066 reconciliation, and FSEED-068 cost centers remain unresolved. Intended records are specified. No bank format, tax posting, or statutory close is invented.
