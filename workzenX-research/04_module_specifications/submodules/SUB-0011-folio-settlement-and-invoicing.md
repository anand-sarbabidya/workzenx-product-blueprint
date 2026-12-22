# SUB-0011 Folio settlement and invoicing

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-005 Guest folio and billing

## Feature inventory

- FEAT-00041 Post a folio payment (PARTIALLY VERIFIED). FR-000143: The system shall allow an authorized user to post a folio payment.
- FEAT-00042 Generate a folio or invoice (VERIFIED). FR-000144: The system shall allow an authorized user to generate a folio or invoice.
- FEAT-00064 Keep a folio open after departure (VERIFIED). FR-000152: The system shall allow an authorized user to keep a folio open after departure.
- FEAT-00074 Export folio or fiscal supporting documents (VERIFIED). FR-000158: The system shall allow an authorized user to export folio or fiscal supporting documents.
- FEAT-00090 Refund a folio payment (VERIFIED). FR-000162: The system shall allow an authorized user to refund a folio payment.
- FEAT-00179 Maintain fiscal supporting documents (VERIFIED). FR-000181: The system shall allow an authorized user to maintain fiscal supporting documents.
- FEAT-00309 Request and approve a refund (PROPOSED). FR-000246: The system shall require approval before a refund is completed when refund approval is configured.
- FEAT-00310 Settle a folio (PROPOSED). FR-000247: The system shall settle a folio when the balance is cleared.
- FEAT-00311 Configure tax and service charge display (PROPOSED). FR-000248: The system shall allow a property to configure tax and service charge display from stored configuration.
- FEAT-00312 Reconcile folio postings (PROPOSED). FR-000249: The system shall reconcile folio postings for the business date.
- FEAT-00313 Retain folio history (PROPOSED). FR-000250: The system shall retain folio history for authorized review.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000143 (PARTIALLY VERIFIED): The system shall allow an authorized user to post a folio payment.
- FR-000144 (VERIFIED): The system shall allow an authorized user to generate a folio or invoice.
- FR-000152 (VERIFIED): The system shall allow an authorized user to keep a folio open after departure.
- FR-000158 (VERIFIED): The system shall allow an authorized user to export folio or fiscal supporting documents.
- FR-000162 (VERIFIED): The system shall allow an authorized user to refund a folio payment.
- FR-000181 (VERIFIED): The system shall allow an authorized user to maintain fiscal supporting documents.
- FR-000246 (PROPOSED): The system shall require approval before a refund is completed when refund approval is configured.
- FR-000247 (PROPOSED): The system shall settle a folio when the balance is cleared.
- FR-000248 (PROPOSED): The system shall allow a property to configure tax and service charge display from stored configuration.
- FR-000249 (PROPOSED): The system shall reconcile folio postings for the business date.
- FR-000250 (PROPOSED): The system shall retain folio history for authorized review.

## Operational behavior

Cashier posts payments, requests refunds, settles folios, generates invoices, exports stored documents, reconciles postings, and retains history. Tax display uses stored configuration only. Jurisdiction rates are not invented. Accounting, payment management, and payment integration remain separate modules.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00148 (confirmed_constraint): A folio payment records the amount and tender on the folio. Card authorization and payment-gateway execution remain outside this module.
- BR-00149 (confirmed_constraint): A folio or invoice is generated from the stored folio lines and identifies the property and stay.
- BR-00157 (configurable_policy): A folio may remain open after check-out when property policy allows post-stay charging.
- BR-00163 (unresolved_decision): Fiscal document content and retention remain unresolved under GAP-0015, GAP-0016, and GAP-0022. Export returns only documents the property has stored.
- BR-00167 (confirmed_constraint): A refund cannot exceed the refundable payment amount recorded on the folio.
- BR-00186 (unresolved_decision): Which fiscal supporting documents are required remains unresolved until jurisdiction evidence is confirmed.
- BR-00251 (configurable_policy): Refund approval is separate from refund recording. Whether approval is required is property policy.
- BR-00252 (configurable_policy): Settlement closes the folio for ordinary posting. A zero balance is required unless property policy allows another settlement state.
- BR-00253 (unresolved_decision): Tax and service-charge rules remain unresolved under GAP-0015, GAP-0016, and GAP-0022. The system stores configuration and does not invent a jurisdiction rate.
- BR-00254 (confirmed_constraint): Folio reconciliation compares posted charges, payments, and refunds for the property business date.
- BR-00255 (unresolved_decision): Folio history retention period remains unresolved under GAP-0020.

## Acceptance criteria

- AC-000153: FR-000143 / FEAT-00041: Cashier posts an illustrative payment to F-100. The folio balance falls. The payment record does not itself call a payment gateway. Payment integration remains a separate module. This is a draft acceptance criterion, not an executed software test.
- AC-000154: FR-000144 / FEAT-00042: Agent generates a folio for F-100. The document lists the stored charges and payments. It does not invent tax lines that the property has not configured. This is a draft acceptance criterion, not an executed software test.
- AC-000162: FR-000152 / FEAT-00064: R-100 is checked out and policy allows an open folio. A late illustrative charge posts to F-100. If policy closes the folio at departure, the late charge is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000168: FR-000158 / FEAT-00074: Agent exports the stored folio document for F-100. The export contains the stored document only. No jurisdiction fiscal format is invented by this draft. This is a draft acceptance criterion, not an executed software test.
- AC-000172: FR-000162 / FEAT-00090: Supervisor refunds an illustrative amount that is within the payment on F-100. The refund is stored. A refund larger than the refundable amount is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000191: FR-000181 / FEAT-00179: Agent attaches a stored supporting document to F-100. The document is retained with the folio history. The draft does not declare that document legally sufficient. This is a draft acceptance criterion, not an executed software test.
- AC-000256: FR-000246 / FEAT-00309: Cashier requests a refund on F-100. Approver approves it and the refund completes. A refund completed without the required approval is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000257: FR-000247 / FEAT-00310: Cashier settles F-100 after the illustrative balance is zero. The folio becomes settled. Settlement with a remaining balance is refused under the illustrative policy. This is a draft acceptance criterion, not an executed software test.
- AC-000258: FR-000248 / FEAT-00311: Manager stores an illustrative tax label for Harbor. A folio shows that configured label only. No statutory rate is asserted. This is a draft acceptance criterion, not an executed software test.
- AC-000259: FR-000249 / FEAT-00312: Auditor reconciles Harbor folio postings for the business date. An unmatched payment is listed as an exception. This is a draft acceptance criterion, not an executed software test.
- AC-000260: FR-000250 / FEAT-00313: Auditor opens history for F-100 and sees postings, adjustments, and settlement. The draft does not set a retention duration. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Guest folio depends on a stay context. It records payments and refunds. Accounting, payment management, and payment integration are separate and are not specified here.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.
