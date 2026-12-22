# SUB-0010 Folio charges and adjustments

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-005 Guest folio and billing

## Feature inventory

- FEAT-00010 Open and manage a guest folio (PARTIALLY VERIFIED). FR-000134: The system shall allow an authorized user to open and manage a guest folio.
- FEAT-00038 Post a reservation charge (VERIFIED). FR-000140: The system shall allow an authorized user to post a reservation charge.
- FEAT-00039 Adjust a reservation charge (VERIFIED). FR-000141: The system shall allow an authorized user to adjust a reservation charge.
- FEAT-00040 Transfer reservation charges (VERIFIED). FR-000142: The system shall allow an authorized user to transfer reservation charges.
- FEAT-00089 Split a bill and adjust folio lines (VERIFIED). FR-000161: The system shall allow an authorized user to split a bill and adjust folio lines.
- FEAT-00302 Create multiple folio windows (PROPOSED). FR-000239: The system shall allow a folio to hold more than one window.
- FEAT-00303 Configure charge types (PROPOSED). FR-000240: The system shall allow an authorized user to configure charge types.
- FEAT-00304 Post a room charge (PROPOSED). FR-000241: The system shall post a room charge to the guest folio.
- FEAT-00305 Post an ancillary charge (PROPOSED). FR-000242: The system shall post an ancillary charge to the guest folio.
- FEAT-00306 Apply a folio discount (PROPOSED). FR-000243: The system shall allow an authorized user to apply a folio discount.
- FEAT-00307 Post a deposit to a folio (PROPOSED). FR-000244: The system shall post a recorded deposit to the guest folio.
- FEAT-00308 Route charges to corporate billing (PROPOSED). FR-000245: The system shall route designated charges to a corporate billing folio.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000134 (PARTIALLY VERIFIED): The system shall allow an authorized user to open and manage a guest folio.
- FR-000140 (VERIFIED): The system shall allow an authorized user to post a reservation charge.
- FR-000141 (VERIFIED): The system shall allow an authorized user to adjust a reservation charge.
- FR-000142 (VERIFIED): The system shall allow an authorized user to transfer reservation charges.
- FR-000161 (VERIFIED): The system shall allow an authorized user to split a bill and adjust folio lines.
- FR-000239 (PROPOSED): The system shall allow a folio to hold more than one window.
- FR-000240 (PROPOSED): The system shall allow an authorized user to configure charge types.
- FR-000241 (PROPOSED): The system shall post a room charge to the guest folio.
- FR-000242 (PROPOSED): The system shall post an ancillary charge to the guest folio.
- FR-000243 (PROPOSED): The system shall allow an authorized user to apply a folio discount.
- FR-000244 (PROPOSED): The system shall post a recorded deposit to the guest folio.
- FR-000245 (PROPOSED): The system shall route designated charges to a corporate billing folio.

## Operational behavior

Folio clerk opens a folio and windows, configures charge types, posts room, ancillary, deposit, discount, adjustment, transfer, split, and corporate-routed charges.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00139 (confirmed_constraint): A guest folio belongs to one stay and one property.
- BR-00145 (confirmed_constraint): A charge posts to the folio of the reservation and cannot be posted to a settled folio unless the folio is reopened by an authorized action.
- BR-00146 (confirmed_constraint): A charge adjustment records the original charge, the adjustment, and the actor. It does not delete the original posting.
- BR-00147 (confirmed_constraint): A charge transfer moves the charge between folios in the same property and records both sides of the transfer.
- BR-00166 (confirmed_constraint): A bill split allocates selected lines to another folio window or folio and leaves the unselected lines on the original folio.
- BR-00244 (confirmed_constraint): Each folio window keeps its own lines. The folio balance is the sum of its windows.
- BR-00245 (configurable_policy): Charge types are property configuration. A posting must use an active charge type.
- BR-00246 (confirmed_constraint): A room charge posts for an in-house stay according to the stored rate. Night audit may post the charge when front desk and folio are both active.
- BR-00247 (confirmed_constraint): An ancillary charge uses an active charge type and posts to the selected folio window.
- BR-00248 (configurable_policy): Discount eligibility and amount limits are property policy. No discount percentage is approved by this draft.
- BR-00249 (confirmed_constraint): A deposit posting reduces the amount due and remains linked to the reservation guarantee.
- BR-00250 (configurable_policy): Corporate routing applies only to charge types the reservation or company profile designates.

## Acceptance criteria

- AC-000144: FR-000134 / FEAT-00010: Check-in of R-100 opens folio F-100 for Harbor. Charges and payments on F-100 stay on that folio. A Quay user cannot open F-100. This is a draft acceptance criterion, not an executed software test.
- AC-000150: FR-000140 / FEAT-00038: Agent posts an illustrative room charge to folio F-100. The folio balance increases. The amount is an example. Posting to a settled folio is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000151: FR-000141 / FEAT-00039: Supervisor adjusts an illustrative charge on F-100. The original line remains and the adjustment is stored. An adjustment without a reason is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000152: FR-000142 / FEAT-00040: Agent transfers an illustrative charge from F-100 to F-101 at Harbor. F-100 balance falls and F-101 balance rises. A transfer to a Quay folio is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000171: FR-000161 / FEAT-00089: Agent splits F-100 so the illustrative restaurant line moves to a second window and the room line stays on the first window. The two windows together equal the original charges. This is a draft acceptance criterion, not an executed software test.
- AC-000249: FR-000239 / FEAT-00302: Agent opens window 2 on folio F-100 and moves the illustrative incidental line there. Window 1 keeps the room line. This is a draft acceptance criterion, not an executed software test.
- AC-000250: FR-000240 / FEAT-00303: Manager configures Harbor charge type Room. A posting uses Room. An inactive charge type is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000251: FR-000241 / FEAT-00304: Night audit posts the illustrative room charge for in-house R-100 to F-100. The amount comes from the stored rate, which is an example. This is a draft acceptance criterion, not an executed software test.
- AC-000252: FR-000242 / FEAT-00305: Agent posts an illustrative restaurant charge to window 2 of F-100. The room window is unchanged. This is a draft acceptance criterion, not an executed software test.
- AC-000253: FR-000243 / FEAT-00306: Supervisor applies an illustrative discount to F-100 with a reason. The discount line is stored. A discount without authority is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000254: FR-000244 / FEAT-00307: Cashier posts the illustrative deposit recorded on R-100 to F-100. The folio shows the deposit. Payment gateway capture is not performed here. This is a draft acceptance criterion, not an executed software test.
- AC-000255: FR-000245 / FEAT-00308: Corporate reservation R-140 routes room charges to company folio C-10 and leaves incidentals on the guest folio. An undesignated charge stays on the guest folio. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Guest folio depends on a stay context. It records payments and refunds. Accounting, payment management, and payment integration are separate and are not specified here.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.

## Entity states

A folio is open, settled, or closed. A charge is posted, adjusted, transferred, or reversed. Settlement is a folio outcome and is not a room-assignment state.
