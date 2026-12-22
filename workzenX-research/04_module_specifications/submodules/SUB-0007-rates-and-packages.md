# SUB-0007 Rates and packages

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-003 Reservation management

## Feature inventory

- FEAT-00092 Create a rate plan (VERIFIED). FR-000164: The system shall allow an authorized user to create a rate plan.
- FEAT-00284 Attach a package to a rate plan (PROPOSED). FR-000221: The system shall allow an authorized user to attach a package to a rate plan.
- FEAT-00285 Produce reservation reports (PROPOSED). FR-000222: The system shall produce reservation reports for the selected property.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000164 (VERIFIED): The system shall allow an authorized user to create a rate plan.
- FR-000221 (PROPOSED): The system shall allow an authorized user to attach a package to a rate plan.
- FR-000222 (PROPOSED): The system shall produce reservation reports for the selected property.

## Operational behavior

Revenue clerk creates rate plans, attaches packages, and produces reservation reports. Amounts are configuration, not approved prices.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00169 (configurable_policy): A rate plan belongs to one property. Rate amounts are configuration and are not approved prices.
- BR-00226 (configurable_policy): A package adds configured inclusions to a rate plan. Package prices are configuration, not approved commercial prices.
- BR-00227 (confirmed_constraint): A reservation report includes only reservations of the permitted property.

## Acceptance criteria

- AC-000174: FR-000164 / FEAT-00092: Revenue clerk creates rate plan BAR-1 for Harbor with an illustrative amount. The plan can be selected on a Harbor reservation. Quay does not receive BAR-1. The amount is an example, not a commercial price. This is a draft acceptance criterion, not an executed software test.
- AC-000231: FR-000221 / FEAT-00284: Clerk attaches breakfast package PKG-1 to Harbor rate plan BAR-1. A reservation on BAR-1 with PKG-1 stores the package. The inclusion list is an example. This is a draft acceptance criterion, not an executed software test.
- AC-000232: FR-000222 / FEAT-00285: Manager runs the Harbor arrival report. Quay reservations are excluded. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Reservation Management is a viable standalone candidate when it holds its own availability view or receives availability from Room Management.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.

## Entity states

A rate plan is draft, active, or inactive. A package attachment belongs to an active rate plan. Deactivating a rate plan does not rewrite historical reservations.
