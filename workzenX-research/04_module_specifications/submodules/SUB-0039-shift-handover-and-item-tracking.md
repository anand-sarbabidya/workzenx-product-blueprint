# SUB-0039 Shift handover and item tracking

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-026 Hotel service requests

## Feature inventory

- FEAT-00071 Record a shift handover (VERIFIED). FR-000156: The system shall allow an authorized user to record a shift handover.
- FEAT-00072 Track parcels, valet, baggage, or lost items (VERIFIED). FR-000157: The system shall allow an authorized user to track parcels, valet, baggage, or lost items.
- FEAT-00331 Report hotel service requests (PROPOSED). FR-000268: The system shall report hotel service requests for the selected property.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000156 (VERIFIED): The system shall allow an authorized user to record a shift handover.
- FR-000157 (VERIFIED): The system shall allow an authorized user to track parcels, valet, baggage, or lost items.
- FR-000268 (PROPOSED): The system shall report hotel service requests for the selected property.

## Operational behavior

Shift supervisor records handover and tracks parcels, valet, baggage, and lost items, and reports hotel service requests.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00161 (confirmed_constraint): A shift handover records open items for the outgoing and incoming shift at one property.
- BR-00162 (confirmed_constraint): A tracked item record belongs to one property and stores its current holding state.
- BR-00273 (confirmed_constraint): A service report includes only requests of the permitted property.

## Acceptance criteria

- AC-000166: FR-000156 / FEAT-00071: Outgoing supervisor records open request S-10 in the Harbor handover. The incoming supervisor sees S-10. The handover does not close the request. This is a draft acceptance criterion, not an executed software test.
- AC-000167: FR-000157 / FEAT-00072: Agent records a parcel for guest Asha at Harbor. The parcel is marked held. Release is recorded when the guest collects it. A Quay agent cannot release the Harbor parcel. This is a draft acceptance criterion, not an executed software test.
- AC-000278: FR-000268 / FEAT-00331: Manager runs the Harbor open-request report. Quay requests are excluded. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Hotel service requests depend on property context. They may reuse task and workflow services without transferring ownership of the hotel request.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.
