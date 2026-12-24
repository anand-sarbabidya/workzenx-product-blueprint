# Procurement and inventory contracts

Date: 2026-12-24
Status: Developer-level specification for review. Not implementation.
Shared rules: `00_SHARED_RULES.md`.

Procurement can record suppliers, requisitions, purchase orders, approval, and receipt. Inventory can hold storerooms, on-hand quantity, issues, transfers, and counts. Accounting posting and jurisdiction valuation are not specified here.

## FEAT-00340 Maintain a supplier record

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-041

1. Business objective: Maintain the supplier a purchase order references.
2. Actor: Procurement administrator.
3. Permission and scope: Controlled recommendation `procurement.supplier.manage`, business scope.
4. Entry point: Suppliers. Proposed operation `POST /suppliers`.
5. Inputs: supplier name, supplier code, active flag.
6. Preconditions: MOD-041 active.
7. Business rules: Supplier code unique in the business. An inactive supplier cannot be placed on a new purchase order. History remains.
8. Validation: Missing name 422. Duplicate code 409.
9. Success: Supplier stored.
10. State change: Supplier active or inactive.
11. Records: Supplier owned by MOD-041.
12. Cross-module effects: Purchase orders reference the supplier.
13. Notification and audit: Supplier change audited.
14. API: `POST /suppliers`.
15. Failure: No supplier stored.
16. Recovery: Retry with a unique code.
17. Acceptance: A purchase order for an inactive supplier is refused.
18. Sources: MOD-041 feature inventory.
19. Unresolved: None for the supplier identity.
20. Dependencies: FEAT-00220 for MOD-041.

## FEAT-00114 Create a requisition or purchase order

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-041

1. Business objective: Create a requisition or a purchase order draft for requested goods.
2. Actor: Requester or buyer.
3. Permission and scope: Controlled recommendation `procurement.document.create`.
4. Entry point: Procurement document. Proposed operation `POST /purchase-requisitions` or `POST /purchase-orders`.
5. Inputs: supplier when the document is a purchase order, lines with item and quantity, business.
6. Preconditions: MOD-041 active. Quantity greater than zero. Supplier active for a purchase order.
7. Business rules: A requisition requests goods. A purchase order commits the order to a supplier. Creating either document does not receive stock. The catalog feature covers both documents; the command names which document is created.
8. Validation: Quantity not greater than zero 422. Inactive supplier 422.
9. Success: Document draft or submitted according to the create action.
10. State change: None to draft, or draft to submitted.
11. Records: Requisition or purchase order owned by MOD-041.
12. Cross-module effects: None until approval and receipt.
13. Notification and audit: Creation audited.
14. API: Create operations above. S14A-SHR-IDEMPOTENCY.
15. Failure: No document stored.
16. Recovery: Correct lines and retry.
17. Acceptance: A purchase order line with quantity zero is refused.
18. Sources: MOD-041 feature inventory.
19. Unresolved: None for create.
20. Dependencies: FEAT-00340 for purchase orders.

## FEAT-00173 Create and post a purchase order

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-041

1. Business objective: Post an approved purchase order so goods can be received against it.
2. Actor: Buyer.
3. Permission and scope: Purchase order post authority.
4. Entry point: Purchase order. Proposed operation `POST /purchase-orders/{id}/post`.
5. Inputs: purchase order identifier.
6. Preconditions: Purchase order approved when approval is required. Supplier active. Lines present.
7. Business rules: Posting does not receive goods and does not increase stock. An unapproved purchase order cannot be posted when approval is required.
8. Validation: Unapproved order 409. No lines 422.
9. Success: Purchase order posted.
10. State change: Approved to posted.
11. Records: Purchase order owned by MOD-041.
12. Cross-module effects: Receipt may reference the posted order.
13. Notification and audit: Posting audited.
14. API: `POST /purchase-orders/{id}/post`.
15. Failure: Order remains unposted.
16. Recovery: Complete approval, then post.
17. Acceptance: Posting a purchase order does not increase stock on hand.
18. Sources: MOD-041 feature inventory.
19. Unresolved: None for posting.
20. Dependencies: FEAT-00114, FEAT-00118.

## FEAT-00118 Approve a procurement document

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-041

1. Business objective: Approve a submitted requisition or purchase order.
2. Actor: Procurement approver.
3. Permission and scope: `*.approve` where the original pattern applies. Approval does not grant receipt execution. Controlled recommendation `procurement.document.approve`.
4. Entry point: Procurement approval. Proposed operation `POST /procurement-documents/{id}/approve`.
5. Inputs: document, decision, comment on rejection.
6. Preconditions: Document submitted. Approver is not the requester when self-approval is forbidden.
7. Business rules: Approval does not post the purchase order and does not receive goods. Rejection requires a comment.
8. Validation: Rejection without comment 422. Second decision 409.
9. Success: Document approved or rejected.
10. State change: Submitted to approved, or submitted to rejected.
11. Records: Approval owned by MOD-041.
12. Cross-module effects: Posting reads approval.
13. Notification and audit: Decision audited and requester notified.
14. API: `POST /procurement-documents/{id}/approve`.
15. Failure: Document remains submitted.
16. Recovery: Retry the decision.
17. Acceptance: Approving a document does not increase inventory.
18. Sources: MOD-041 approval feature; approval separation rule.
19. Unresolved: None.
20. Dependencies: FEAT-00114.

## FEAT-00342 Reject a procurement document

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-041

1. Business objective: Reject a submitted procurement document with a reason.
2. Actor: Procurement approver.
3. Permission and scope: Procurement approval authority.
4. Entry point: Procurement rejection. Proposed operation `POST /procurement-documents/{id}/reject`.
5. Inputs: document, rejection reason.
6. Preconditions: Document submitted.
7. Business rules: Rejection is the reject path of the approval decision. It is not a delete. The document remains visible with the reason. A rejected document cannot be posted.
8. Validation: Missing reason 422.
9. Success: Document rejected.
10. State change: Submitted to rejected.
11. Records: Rejection owned by MOD-041.
12. Cross-module effects: None on inventory.
13. Notification and audit: Rejection audited and requester notified.
14. API: `POST /procurement-documents/{id}/reject`.
15. Failure: Document remains submitted.
16. Recovery: Requester may create a corrected document. The rejected document stays rejected.
17. Acceptance: Rejecting without a reason is refused.
18. Sources: MOD-041 feature inventory.
19. Unresolved: None.
20. Dependencies: FEAT-00118.

## FEAT-00341 Receive goods against a purchase order

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-041

1. Business objective: Receive goods against a posted purchase order and hand the received quantity to inventory when inventory is active.
2. Actor: Receiver.
3. Permission and scope: Controlled recommendation `procurement.receipt.execute`.
4. Entry point: Goods receipt. Proposed operation `POST /purchase-orders/{id}/receipts`.
5. Inputs: purchase order, lines, received quantity, storeroom when inventory is active.
6. Preconditions: Purchase order posted. Received quantity greater than zero and not greater than the open ordered quantity.
7. Business rules: Receipt records what arrived. If MOD-042 is active, on-hand quantity increases through FEAT-00343. If inventory is inactive, the receipt remains a procurement record and no stock balance is invented. Over-receipt is refused.
8. Validation: Quantity above open quantity 422. Unposted order 409.
9. Success: Receipt recorded. Purchase order partially or fully received.
10. State change: Posted to partially received or received.
11. Records: Receipt owned by MOD-041. Stock movement owned by MOD-042 when inventory is active.
12. Cross-module effects: Inventory on-hand increases only when MOD-042 accepts the movement.
13. Notification and audit: Receipt audited.
14. API: `POST /purchase-orders/{id}/receipts`. Same idempotency key returns the original receipt.
15. Failure: No receipt stored. Stock unchanged.
16. Recovery: Retry with the same key. Do not receive the same quantity twice.
17. Acceptance: Receiving more than the open ordered quantity is refused. A repeated receipt key creates one receipt.
18. Sources: Purchase receipt operation; MOD-041 feature inventory.
19. Unresolved: None for the receipt quantity rule.
20. Dependencies: FEAT-00173, FEAT-00113 when inventory is active.

## FEAT-00113 Create a storeroom or inventory site

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-042

1. Business objective: Create a storeroom that can hold stock.
2. Actor: Inventory administrator.
3. Permission and scope: Controlled recommendation `inventory.storeroom.manage`.
4. Entry point: Storerooms. Proposed operation `POST /storerooms`.
5. Inputs: storeroom code, name, site, business.
6. Preconditions: MOD-042 active. Site belongs to the business.
7. Business rules: Storeroom code unique in the business. An inactive storeroom cannot receive a new stock movement.
8. Validation: Duplicate code 409. Site outside business 422.
9. Success: Storeroom active.
10. State change: None to active.
11. Records: Storeroom owned by MOD-042.
12. Cross-module effects: Receipts, issues, and transfers reference the storeroom.
13. Notification and audit: Storeroom creation audited.
14. API: `POST /storerooms`.
15. Failure: No storeroom stored.
16. Recovery: Retry with a unique code.
17. Acceptance: A stock receipt into an inactive storeroom is refused.
18. Sources: MOD-042 feature inventory.
19. Unresolved: None.
20. Dependencies: FEAT-00231, FEAT-00220 for MOD-042.

## FEAT-00343 Record stock on hand

- Classification: Developer contract for review
- Operation class: Read-only query, and the balance result of accepted stock movements
- Module: MOD-042

1. Business objective: Show quantity on hand for an item in a storeroom.
2. Actor: Inventory clerk or authorized operational user.
3. Permission and scope: Inventory read scope.
4. Entry point: Stock on hand. Proposed operation `GET /storerooms/{id}/stock`.
5. Inputs: storeroom, item.
6. Preconditions: Storeroom exists.
7. Business rules: On-hand quantity changes only through an accepted movement: receipt, issue, transfer, or count variance. A read does not change quantity. Negative on-hand is refused unless a later policy explicitly allows it; Stage 14A refuses negative on-hand.
8. Validation: Unknown item 422.
9. Success: On-hand quantity returned.
10. State change: None on read.
11. Records: Stock balance owned by MOD-042.
12. Cross-module effects: Procurement receipt and maintenance parts may create movements.
13. Notification and audit: Denied read audited.
14. API: `GET /storerooms/{id}/stock`.
15. Failure: 403 or 422.
16. Recovery: None for a read.
17. Acceptance: Reading stock on hand does not change the quantity.
18. Sources: MOD-042 feature inventory.
19. Unresolved: Valuation method is not specified.
20. Dependencies: FEAT-00113.

## FEAT-00344 Issue stock from a storeroom

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-042

1. Business objective: Issue stock from a storeroom and reduce on-hand quantity.
2. Actor: Inventory clerk.
3. Permission and scope: Controlled recommendation `inventory.stock.issue`.
4. Entry point: Stock issue. Proposed operation `POST /storerooms/{id}/issues`.
5. Inputs: storeroom, item, quantity, reason, optional work order.
6. Preconditions: Quantity greater than zero. On-hand quantity is sufficient.
7. Business rules: Issue reduces on-hand. Insufficient quantity is refused. A maintenance parts issue references the work order when MOD-027 is active. DEP-0059: parts do not reduce stock when inventory is inactive; that fallback belongs to the work-order parts rule.
8. Validation: Insufficient quantity 409. Quantity not greater than zero 422.
9. Success: Issue recorded. On-hand reduced.
10. State change: Stock balance decreased.
11. Records: Issue movement and balance owned by MOD-042.
12. Cross-module effects: Work order parts may reference the issue.
13. Notification and audit: Issue audited.
14. API: `POST /storerooms/{id}/issues`.
15. Failure: Quantity unchanged.
16. Recovery: Reduce the requested quantity or receive stock, then retry.
17. Acceptance: Issuing more than on-hand quantity is refused.
18. Sources: MOD-042 feature inventory; DEP-0059.
19. Unresolved: None for the quantity rule.
20. Dependencies: FEAT-00343.

## FEAT-00345 Transfer stock between storerooms

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-042

1. Business objective: Move stock from one storeroom to another in the same business.
2. Actor: Inventory clerk.
3. Permission and scope: Inventory transfer authority.
4. Entry point: Stock transfer. Proposed operation `POST /stock-transfers`.
5. Inputs: source storeroom, destination storeroom, item, quantity.
6. Preconditions: Both storerooms active and in the same business. Source quantity sufficient.
7. Business rules: Transfer decreases the source and increases the destination by the same quantity. Cross-business transfer is refused. The two balance changes succeed or fail together.
8. Validation: Same source and destination 422. Cross-business destination 403. Insufficient quantity 409.
9. Success: Transfer completed.
10. State change: Source balance down. Destination balance up.
11. Records: Transfer movement owned by MOD-042.
12. Cross-module effects: None.
13. Notification and audit: Transfer audited.
14. API: `POST /stock-transfers`.
15. Failure: Both balances unchanged.
16. Recovery: Retry. Same idempotency key does not move the quantity twice.
17. Acceptance: A transfer to a storeroom in another business is refused.
18. Sources: MOD-042 feature inventory.
19. Unresolved: MBD-004.
20. Dependencies: FEAT-00113, FEAT-00343.

## FEAT-00346 Count stock and record a variance

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-042

1. Business objective: Count stock and record the variance between counted quantity and on-hand quantity.
2. Actor: Inventory clerk. Variance acceptance may require a supervisor when the business configures that control.
3. Permission and scope: Inventory count authority.
4. Entry point: Stock count. Proposed operation `POST /storerooms/{id}/counts`.
5. Inputs: storeroom, item, counted quantity, count time.
6. Preconditions: Storeroom active. Counted quantity zero or greater.
7. Business rules: Variance equals counted quantity minus on-hand quantity at count time. Recording the count does not by itself change on-hand until the variance is accepted. Acceptance writes the adjustment. A negative counted quantity is refused.
8. Validation: Negative count 422.
9. Success: Count and variance recorded. On-hand changes only after acceptance.
10. State change: Count open to accepted. Balance adjusted on acceptance.
11. Records: Count and variance owned by MOD-042.
12. Cross-module effects: None.
13. Notification and audit: Count and adjustment audited with before and after quantity.
14. API: `POST /storerooms/{id}/counts`.
15. Failure: On-hand unchanged.
16. Recovery: Recount and submit a new count. Do not edit the accepted count silently.
17. Acceptance: Recording a count does not change on-hand until the variance is accepted.
18. Sources: MOD-042 feature inventory.
19. Unresolved: Valuation of variance is not specified.
20. Dependencies: FEAT-00343.
