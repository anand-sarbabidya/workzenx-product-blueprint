# SUB-0006 Group and block reservations

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-003 Reservation management

## Feature inventory

- FEAT-00004 Create and manage group blocks (VERIFIED). FR-000128: The system shall allow an authorized user to create and manage a group block.
- FEAT-00283 Apply group overbooking and sell-limit policy (PROPOSED). FR-000220: The system shall apply overbooking and sell-limit policy to group inventory.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000128 (VERIFIED): The system shall allow an authorized user to create and manage a group block.
- FR-000220 (PROPOSED): The system shall apply overbooking and sell-limit policy to group inventory.

## Operational behavior

Sales agent creates and manages group blocks and applies the property overbooking and sell-limit policy. No overbooking percentage is approved.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00133 (confirmed_constraint): A group block holds inventory for the group inside one property until rooms are picked up or the block is released.
- BR-00225 (configurable_policy): Overbooking and sell limits are property configuration. No overbooking percentage is approved by this draft.

## Acceptance criteria

- AC-000138: FR-000128 / FEAT-00004: Sales agent creates group block G-10 at Harbor for an illustrative room count. The held rooms are not available to ordinary individual sale beyond the block rules. Releasing the block returns unpicked rooms to availability. This is a draft acceptance criterion, not an executed software test.
- AC-000230: FR-000220 / FEAT-00283: Group block G-10 is created within the illustrative Harbor sell limit. A block above the configured limit is refused. The limit is an example. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Reservation Management is a viable standalone candidate when it holds its own availability view or receives availability from Room Management.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.

## Entity states

A group block is draft, held, released, or cancelled. Pickup reduces the held quantity. A sell-limit refusal leaves the block unchanged.
