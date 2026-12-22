# SUB-0004 Room availability and restrictions

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-002 Room management

## Feature inventory

- FEAT-00066 Set availability, restrictions, and sell limits (VERIFIED). FR-000153: The system shall allow an authorized user to set availability, restrictions, and sell limits for a property.
- FEAT-00177 Review property availability (VERIFIED). FR-000180: The system shall allow an authorized user to review property availability.
- FEAT-00190 Maintain sell limits (VERIFIED). FR-000186: The system shall allow an authorized user to maintain sell limits.
- FEAT-00191 Apply a temporary room condition (VERIFIED). FR-000187: The system shall allow an authorized user to apply a temporary room condition.
- FEAT-00273 Report room availability (PROPOSED). FR-000210: The system shall report room availability for a property.
- FEAT-00274 Distinguish sellable availability from physical inventory (PROPOSED). FR-000211: The system shall calculate sellable availability separately from physical room inventory.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000153 (VERIFIED): The system shall allow an authorized user to set availability, restrictions, and sell limits for a property.
- FR-000180 (VERIFIED): The system shall allow an authorized user to review property availability.
- FR-000186 (VERIFIED): The system shall allow an authorized user to maintain sell limits.
- FR-000187 (VERIFIED): The system shall allow an authorized user to apply a temporary room condition.
- FR-000210 (PROPOSED): The system shall report room availability for a property.
- FR-000211 (PROPOSED): The system shall calculate sellable availability separately from physical room inventory.

## Operational behavior

Revenue or rooms controller sets restrictions and sell limits, reviews availability, applies temporary conditions, and reports availability. Sellable availability excludes restricted and unsellable rooms.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00158 (configurable_policy): Availability restrictions and sell limits are property configuration. No sponsor-approved numeric sell limit is fixed by this draft.
- BR-00185 (confirmed_constraint): A property availability review shows sellable availability for the selected property and does not expose another property's inventory.
- BR-00191 (configurable_policy): A sell limit caps how many rooms of a type may be sold. The limit value is configuration.
- BR-00192 (configurable_policy): A temporary room condition applies for its recorded period and then expires or is cleared by an authorized user.
- BR-00215 (confirmed_constraint): An availability report distinguishes physical rooms, sellable rooms, assigned rooms, and restricted rooms.
- BR-00216 (confirmed_constraint): Sellable availability excludes rooms that restrictions, blocks, or sell limits remove from sale, even when those rooms physically exist.

## Acceptance criteria

- AC-000163: FR-000153 / FEAT-00066: Revenue clerk sets a Harbor sell limit for king rooms on an illustrative date. A later availability search uses that limit. Quay availability is unchanged. The numeric limit is an example, not an approved policy. This is a draft acceptance criterion, not an executed software test.
- AC-000190: FR-000180 / FEAT-00177: Reservation agent reviews Harbor availability for an illustrative arrival date. The result shows Harbor room types only. Quay rooms are absent. A closed sell limit reduces the displayed sellable count. This is a draft acceptance criterion, not an executed software test.
- AC-000196: FR-000186 / FEAT-00190: Clerk lowers the Harbor king-room sell limit to an illustrative number. New reservations cannot exceed that limit. Existing reservations are not cancelled by the limit change unless a later confirmed policy says so. That cancellation behavior remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000197: FR-000187 / FEAT-00191: Agent applies a temporary condition to Harbor room 209 for one illustrative night. Assignment checks see the condition during that period. After the period, the condition no longer blocks assignment unless it is extended. This is a draft acceptance criterion, not an executed software test.
- AC-000220: FR-000210 / FEAT-00273: Manager runs the Harbor availability report. The report shows physical count, sellable count, assigned count, and restricted count as separate figures. This is a draft acceptance criterion, not an executed software test.
- AC-000221: FR-000211 / FEAT-00274: Harbor has 10 physical king rooms. Two are out of order and the sell limit leaves 7 sellable. Availability search uses 7, not 10. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Room Management may operate with minimum property and room master data. Reservation, housekeeping, and maintenance integrations are optional. Commercial standalone viability still requires additional evidence.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.

## Entity states

A room condition is available, restricted, held, or temporarily conditioned. Sellable availability is calculated from those conditions and is not the same record as physical inventory.
