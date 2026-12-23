# Reusable enterprise systems assessment

Date: 2026-12-23
Status: Targeted assessment. Not an exhaustive enterprise-product study.
Track: C.
Rule: preserve historical modules and features. Do not add canonical modules.

## Priority rule

This assessment covers systems that support more than one business type, can be selected independently, are dependencies of other systems, resolve a documented operational handoff, or affect a cross-module workflow. Lower-priority areas are listed for the backlog.

## Inventory Management — MOD-042

Classification: independent module. Viable standalone candidate. SUB-0064 and SUB-0084. WF-00151.

Verified handoff: Odoo confirms a purchase order, creates a receipt, and moves goods into stock when the receipt is validated. Received quantity then matches the order. PX-SRC-007.

Reused restaurant evidence: Restaurant365 inventory, waste, and purchase orders are location-based. MarketMan warns that waste must not be entered twice if the point of sale already recorded it. These findings stay with the accepted restaurant tranche.

Functional boundary: inventory owns stock balances, receipts, issues, transfers, and counts. A restaurant or hotel may consume stock. The point of sale does not become the inventory module.

Standalone: inventory can operate without procurement, using stock movements and counts. Receiving against a purchase order needs procurement.

## Procurement and Supplier Management — MOD-041

Classification: independent module. Viable standalone candidate. SUB-0062 and SUB-0063. WF-00158.

Verified boundary: a purchase order can exist before goods are received. Receipt is a later inventory action. PX-SRC-007.

Functional boundary: procurement owns requisition, purchase order, and approval. It does not own the stock balance.

Dependency: receiving into stock needs MOD-042 if the business tracks inventory. A business that only records purchase documents can keep inventory inactive.

## Finance and Accounting — MOD-036, with MOD-037 and MOD-038

Classification: MOD-036 independent module. MOD-037 independent. MOD-038 candidate requiring additional evidence. WF-00150.

Verified access boundary: a Xero organisation user is invited with a role and must accept. PX-SRC-022. Invoice procedure was not opened in this tranche. FEAT-00112 remains partial.

Functional boundary: accounting owns invoices, receivables, journals, payables, and actuals. Operational modules may produce a charge. They do not post accounting records unless accounting is active and the handoff is accepted.

Standalone: accounting can operate without Hotel PMS. WF-00150.

Expense and budgeting stay in the historical baseline. They were not re-examined in depth.

## Billing and Payment Management — MOD-039 and MOD-058

Classification: MOD-039 dependent component. MOD-058 shared payment integration service.

Functional boundary: payment management records business-facing payments, refunds, and fraud review. The payment integration service connects a provider and does not own the business payment process.

Reused evidence: restaurant settlement, void, and refund remain the accepted restaurant findings. Hotel folio settlement remains the accepted hospitality finding. This tranche does not reopen those studies.

GAP-0003 payment-card standard text remains unretrieved. No compliance claim is made.

## Customer Relationship Management — MOD-013

Classification: independent module. Viable standalone candidate. SUB-0020 and SUB-0021. WF-00078.

Verified start: a HubSpot contact needs a first and last name, or an email. Email is recommended for deduplication and company association. PX-SRC-023.

Functional boundary: CRM owns customer and account profiles. A hotel guest, restaurant customer, or software-company client may later link to a CRM profile. The operational stay or check does not require CRM.

Guest-profile hierarchy evidence remains partial. FEAT-00125.

## Asset and Maintenance Management — MOD-027 and MOD-028

Classification: MOD-027 independent. MOD-028 candidate requiring additional evidence. SUB-0040, SUB-0041, SUB-0042. WF-00159, WF-00154.

Verified start: a MaintainX work order requires a title. Location, asset, assignee, and due date can be recorded. PX-SRC-024. Completion and asset retirement were not examined.

Functional boundary: maintenance owns the work order. Asset management owns the asset register. A hotel room restriction remains a hotel inventory rule. Completing a work order does not by itself release a room.

## Reporting and Analytics — MOD-056 and MOD-040

Classification: MOD-056 shared reporting service. MOD-040 candidate requiring additional evidence. WF-00153.

Functional boundary: reporting returns business-scoped results by default. Consolidated results need an explicit grant. MBD-008 remains open.

This tranche did not open a new analytics product procedure. Reporting needs follow from onboarding, access, and operational close. They do not create a new module.

## Notifications and Communication — MOD-052

Classification: shared platform service. SUB-0076.

Functional boundary: notifications deliver invitation, assignment, approval, and escalation notices. A delivery failure does not reverse a completed business transaction unless that action requires the notice.

Invitation resend is part of onboarding recovery. PX-SRC-002, PX-SRC-012, PX-SRC-022.

## Integration Management — MOD-054

Classification: shared platform service. SUB-0078. FEAT-00117.

Functional boundary: integration records an external result. A local change that still needs an external update stays pending until that result is recorded. This reuses the accepted hospitality channel finding.

No new integration product was examined in this tranche.

## Other canonical capabilities

| Capability | Disposition |
| --- | --- |
| MOD-014 Loyalty | Backlog. Not required for onboarding or first operation |
| MOD-015 Guest communication | Backlog for this tranche. Hospitality evidence remains partial |
| MOD-016 Reputation | Backlog |
| MOD-035 Learning | Backlog |
| MOD-043 to MOD-047 | Backlog. Remain preserved |
| MOD-055 Import and export | Shared service. Needed when onboarding imports employees or master data. Procedure not newly examined |
| MOD-059 Localization | Shared service. Jurisdiction rules not researched |

## Cross-module requirements from Track C

- A purchase receipt and a stock balance are different records.
- A customer profile is not required to complete a first attendance, restaurant, hotel, or task operation.
- A work order completion is not a room release.
- Payment capture is not accounting posting.
- Reporting isolation remains open under MBD-008.

## Backlog

- Xero invoice and payment posting procedure.
- MaintainX work-order completion and asset lifecycle.
- HubSpot company association beyond contact creation.
- Procurement approval procedure beyond the existing partial feature record.
- QuickBooks, UpKeep, and NetSuite finance procedures.
- Loyalty, learning, and guest-technology modules.
- Evidence for consolidated reporting across businesses.
