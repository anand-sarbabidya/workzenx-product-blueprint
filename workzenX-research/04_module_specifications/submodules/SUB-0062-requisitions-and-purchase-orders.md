# SUB-0062 Requisitions and purchase orders

Status: tranche_4 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-041 Procurement management

## Feature inventory

- FEAT-00114 Create a requisition or purchase order (PARTIALLY VERIFIED). FR-000277: The system shall allow an authorized user to create a requisition or purchase order.
- FEAT-00173 Create and post a purchase order (VERIFIED). FR-000281: The system shall allow an authorized user to create and post a purchase order.
- FEAT-00340 Maintain a supplier record (PROPOSED). FR-000290: The system shall allow an authorized user to maintain a supplier record for procurement.
- FEAT-00341 Receive goods against a purchase order (PROPOSED). FR-000291: The system shall record goods received against a posted purchase order.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000277 (PARTIALLY VERIFIED): The system shall allow an authorized user to create a requisition or purchase order.
- FR-000281 (VERIFIED): The system shall allow an authorized user to create and post a purchase order.
- FR-000290 (PROPOSED): The system shall allow an authorized user to maintain a supplier record for procurement.
- FR-000291 (PROPOSED): The system shall record goods received against a posted purchase order.

## Actors and responsibilities

Buyer maintains suppliers, creates requisitions and purchase orders, and posts orders. Storekeeper records receipts.

## Master data requirements

Business, supplier, requisition, purchase order, order lines, and receipt quantities.

## Preconditions and triggers

Procurement is active. Trigger is document creation, posting, or receipt.

## Inputs and outputs

Inputs are supplier, lines, quantities, and receipt quantity. Outputs are document state and received quantity.

## Business processing logic

Create the document in one business. Posting freezes the order. Receipt increases received quantity and does not exceed ordered quantity.

## Validation requirements

Supplier, lines, and quantities are required. Receipt above ordered quantity is refused. Draft orders cannot be received.

## Configuration options

Whether a requisition is required before a purchase order is business configuration.

## Statuses and state transitions

Draft, submitted, approved, rejected, posted, partially received, or received.

## Approval and rejection mechanisms

Submission may route to procurement approval. Posting is not itself approval.

## Permissions and data visibility

Buyers see procurement documents for authorized businesses. Storekeepers see posted orders awaiting receipt.

## Notifications and escalations

Notify the approver when a document is submitted. Notify the buyer when goods are received.

## Exception handling

Missing supplier, unposted order, and over-receipt are refused.

## Audit requirements

Record create, post, and receipt.

## Reporting requirements

Open orders and receipt status are reported for the business.

## Business rules

- BR-00282 (confirmed_constraint): A requisition or purchase order belongs to one business and remains draft until submitted.
- BR-00286 (confirmed_constraint): A posted purchase order is no longer an editable draft. Posting does not itself receive the goods.
- BR-00295 (unresolved_decision): Supplier master management remains an unresolved mandate seed. This draft specifies the intended procurement supplier record and does not close FSEED-075.
- BR-00296 (unresolved_decision): Goods receiving procedure remains an unresolved mandate seed. Received quantity cannot exceed the posted order quantity unless a later confirmed policy allows over-receipt.

## Acceptance criteria

- AC-000287: FR-000277 / FEAT-00114: Buyer creates requisition RQ-10 for Harbor linen. The requisition is stored as draft for Harbor. A Software-B buyer cannot submit the Harbor requisition. This is a draft acceptance criterion, not an executed software test.
- AC-000291: FR-000281 / FEAT-00173: Buyer posts purchase order PO-10 for Harbor. PO-10 becomes posted. Quantity received remains zero until a receipt is recorded. This is a draft acceptance criterion, not an executed software test.
- AC-000300: FR-000290 / FEAT-00340: Buyer records supplier Northwind for Harbor procurement. A purchase order can name Northwind. The mandate seed remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000301: FR-000291 / FEAT-00341: Storekeeper receives 8 of 10 ordered lamps against PO-10. Received quantity becomes 8. Receiving 11 is refused. FSEED-076 remains unresolved. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Procurement can operate without Hotel PMS and without inventory. Receipt can be recorded even when inventory is absent.

## Unresolved decisions

FSEED-075 and FSEED-076 remain unresolved. Supplier and receiving behavior is intended functionality, not a closed seed.
