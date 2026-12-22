# SUB-0009 Night audit and cashier close

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-004 Front desk and night audit

## Feature inventory

- FEAT-00011 Close the business date (PARTIALLY VERIFIED). FR-000135: The system shall allow an authorized user to close the business date.
- FEAT-00045 Close a cashier shift (VERIFIED). FR-000147: The system shall allow an authorized user to close a cashier shift.
- FEAT-00295 Open a cashier shift (PROPOSED). FR-000232: The system shall allow an authorized cashier to open a cashier shift.
- FEAT-00296 Hand over a front-desk shift (PROPOSED). FR-000233: The system shall allow an authorized user to hand over a front-desk shift.
- FEAT-00297 Reconcile reservations and occupancy (PROPOSED). FR-000234: The system shall reconcile reservation status with room occupancy before business-date close.
- FEAT-00298 Run night audit checks (PROPOSED). FR-000235: The system shall run night audit checks for the property business date.
- FEAT-00299 Advance the business date (PROPOSED). FR-000236: The system shall advance the property business date after a successful close.
- FEAT-00300 Record a night-audit exception (PROPOSED). FR-000237: The system shall record a night-audit exception.
- FEAT-00301 Produce front-desk operational reports (PROPOSED). FR-000238: The system shall produce front-desk operational reports for the property.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000135 (PARTIALLY VERIFIED): The system shall allow an authorized user to close the business date.
- FR-000147 (VERIFIED): The system shall allow an authorized user to close a cashier shift.
- FR-000232 (PROPOSED): The system shall allow an authorized cashier to open a cashier shift.
- FR-000233 (PROPOSED): The system shall allow an authorized user to hand over a front-desk shift.
- FR-000234 (PROPOSED): The system shall reconcile reservation status with room occupancy before business-date close.
- FR-000235 (PROPOSED): The system shall run night audit checks for the property business date.
- FR-000236 (PROPOSED): The system shall advance the property business date after a successful close.
- FR-000237 (PROPOSED): The system shall record a night-audit exception.
- FR-000238 (PROPOSED): The system shall produce front-desk operational reports for the property.

## Operational behavior

Cashier opens and closes a shift. Front-desk supervisor hands over the shift. Night auditor reconciles occupancy, runs night-audit checks, records exceptions, closes the business date, and advances the date. Night audit is not specified as a standalone product.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00140 (confirmed_constraint): The business date closes only when required night-audit checks for that property are complete or an authorized exception is recorded.
- BR-00152 (confirmed_constraint): A cashier shift closes only for the cashier and property that opened it, and the close records the counted amounts.
- BR-00237 (confirmed_constraint): A cashier may have only one open shift at a property.
- BR-00238 (confirmed_constraint): Front-desk handover records open arrivals, departures, and cashier exceptions for the incoming shift.
- BR-00239 (confirmed_constraint): A reservation and occupancy mismatch is an audit exception and blocks date close until resolved or authorized as an exception.
- BR-00240 (confirmed_constraint): Night audit is a front-desk business-date process. This draft does not treat night audit as a standalone commercial product.
- BR-00241 (confirmed_constraint): Business-date advancement occurs only after the property close succeeds.
- BR-00242 (confirmed_constraint): An authorized night-audit exception records why a failed check did not block close.
- BR-00243 (confirmed_constraint): Front-desk reports cover arrivals, in-house stays, departures, and cashier status for the selected property.

## Acceptance criteria

- AC-000145: FR-000135 / FEAT-00011: Night auditor closes Harbor business date 2026-12-22 after required checks pass. The date advances. Quay business date is unchanged. Close is refused while a required check remains failed and no exception is recorded. This is a draft acceptance criterion, not an executed software test.
- AC-000157: FR-000147 / FEAT-00045: Cashier opens shift C-4 at Harbor and later closes it with illustrative counted amounts. The shift becomes closed. Another cashier cannot close C-4. The counted amounts are examples. This is a draft acceptance criterion, not an executed software test.
- AC-000242: FR-000232 / FEAT-00295: Cashier opens shift C-4 at Harbor. A second open shift for the same cashier at Harbor is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000243: FR-000233 / FEAT-00296: Outgoing agent records queued arrival R-100 in the Harbor handover. The incoming agent sees the queued arrival. The handover does not check the guest in. This is a draft acceptance criterion, not an executed software test.
- AC-000244: FR-000234 / FEAT-00297: R-100 is in-house but room 204 shows vacant. Night audit records the mismatch. Business-date close is refused until the mismatch is resolved or an authorized exception is recorded. This is a draft acceptance criterion, not an executed software test.
- AC-000245: FR-000235 / FEAT-00298: Night auditor runs Harbor night audit. Checks include open cashiers, occupancy mismatches, and unposted room charges where folio is active. Failed checks are listed. This is a draft acceptance criterion, not an executed software test.
- AC-000246: FR-000236 / FEAT-00299: Harbor close succeeds and the business date advances by one day. A failed close leaves the business date unchanged. This is a draft acceptance criterion, not an executed software test.
- AC-000247: FR-000237 / FEAT-00300: Auditor records an exception for a failed illustrative check and closes the date. The exception stores the actor, reason, and check name. This is a draft acceptance criterion, not an executed software test.
- AC-000248: FR-000238 / FEAT-00301: Manager runs the Harbor in-house report and sees Harbor stays only. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Front desk and night audit depend on reservation and room context. Night audit is a business-date process inside this module, not a standalone product.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.

## Entity states

A cashier shift is open, handed over, or closed. The property business date is open, under night-audit check, or closed. A failed check records an exception and does not advance the business date.
