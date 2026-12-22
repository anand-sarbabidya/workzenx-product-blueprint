# SUB-0002 Room inventory and status

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-002 Room management

## Feature inventory

- FEAT-00008 Review and update room status (PARTIALLY VERIFIED). FR-000132: The system shall allow an authorized user to review and update room status for a room in the active property.
- FEAT-00044 Take a room out of order or out of service (VERIFIED). FR-000146: The system shall allow an authorized user to take a room out of order or out of service.
- FEAT-00159 Take a room out of service (VERIFIED). FR-000170: The system shall allow an authorized user to take a room out of service separately from an out-of-order condition.
- FEAT-00263 Define room types and categories (PROPOSED). FR-000200: The system shall allow an authorized user to define room types and categories.
- FEAT-00264 Maintain physical room inventory (PROPOSED). FR-000201: The system shall maintain the physical room inventory of a property.
- FEAT-00265 Configure room amenities (PROPOSED). FR-000202: The system shall allow an authorized user to configure room amenities.
- FEAT-00266 Set room occupancy capacity (PROPOSED). FR-000203: The system shall store occupancy capacity for a room or room type.
- FEAT-00267 Reconcile room occupancy (PROPOSED). FR-000204: The system shall reconcile physical occupancy with front-office occupancy.
- FEAT-00268 Record housekeeping status on a room (PROPOSED). FR-000205: The system shall store housekeeping status separately from front-office occupancy.
- FEAT-00269 Record a room inspection result (PROPOSED). FR-000206: The system shall record a room inspection result against the room.
- FEAT-00270 Apply a maintenance restriction to a room (PROPOSED). FR-000207: The system shall apply a maintenance restriction to room availability.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000132 (PARTIALLY VERIFIED): The system shall allow an authorized user to review and update room status for a room in the active property.
- FR-000146 (VERIFIED): The system shall allow an authorized user to take a room out of order or out of service.
- FR-000170 (VERIFIED): The system shall allow an authorized user to take a room out of service separately from an out-of-order condition.
- FR-000200 (PROPOSED): The system shall allow an authorized user to define room types and categories.
- FR-000201 (PROPOSED): The system shall maintain the physical room inventory of a property.
- FR-000202 (PROPOSED): The system shall allow an authorized user to configure room amenities.
- FR-000203 (PROPOSED): The system shall store occupancy capacity for a room or room type.
- FR-000204 (PROPOSED): The system shall reconcile physical occupancy with front-office occupancy.
- FR-000205 (PROPOSED): The system shall store housekeeping status separately from front-office occupancy.
- FR-000206 (PROPOSED): The system shall record a room inspection result against the room.
- FR-000207 (PROPOSED): The system shall apply a maintenance restriction to room availability.

## Operational behavior

Room manager maintains room types, physical inventory, amenities, capacity, room status, out-of-order and out-of-service conditions, housekeeping status, inspection results, maintenance restrictions, and occupancy reconciliation. Physical inventory is not sellable availability.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00137 (confirmed_constraint): A room-status change applies only to the physical room in the property that owns it and does not by itself change sellable availability.
- BR-00151 (confirmed_constraint): A room that is out of order or out of service is not available for assignment while that condition remains active.
- BR-00175 (configurable_policy): Out of service and out of order are distinct room conditions. Whether each condition removes the room from sellable inventory is property configuration and is not a fixed approved rule.
- BR-00205 (confirmed_constraint): A room type is a sellable classification. A physical room may belong to one room type in its property.
- BR-00206 (confirmed_constraint): Physical inventory is the set of rooms that exist at the property. It is distinct from sellable availability.
- BR-00207 (configurable_policy): Amenities describe a room or room type. They do not change occupancy by themselves.
- BR-00208 (configurable_policy): A reservation or check-in that exceeds configured occupancy capacity is refused or flagged according to property policy.
- BR-00209 (confirmed_constraint): An occupancy mismatch is recorded as a discrepancy and is not silently overwritten.
- BR-00210 (confirmed_constraint): Housekeeping status and front-office occupancy are separate room states.
- BR-00211 (confirmed_constraint): A failed inspection keeps the room unavailable for release until rework and a later pass, unless an authorized override is recorded.
- BR-00212 (confirmed_constraint): An active maintenance restriction removes the room from assignment until the restriction is cleared.

## Acceptance criteria

- AC-000142: FR-000132 / FEAT-00008: Room 204 at Harbor is vacant and dirty. Housekeeping supervisor updates the room status to vacant clean. The physical room record changes. The reservation assignment is unchanged. A user limited to property Quay cannot update Harbor room 204. This is a draft acceptance criterion, not an executed software test.
- AC-000156: FR-000146 / FEAT-00044: Maintenance restriction is recorded on Harbor room 210. The room manager sets the room out of order. The room cannot be assigned to arrival R-110. Returning the room to service requires an authorized release. The out-of-order reason is stored. This is a draft acceptance criterion, not an executed software test.
- AC-000180: FR-000170 / FEAT-00159: Harbor room 211 is set out of service for a linen delay. The room record stores out of service, not out of order. Illustrative property setting: out of service is unsellable. A different property may configure a different sellable effect. That effect remains proposed. This is a draft acceptance criterion, not an executed software test.
- AC-000210: FR-000200 / FEAT-00263: Manager defines Harbor room type King and category Deluxe. Room 204 is classified as King. The type is not a physical room. This is a draft acceptance criterion, not an executed software test.
- AC-000211: FR-000201 / FEAT-00264: Manager adds physical room 212 to Harbor. The room exists in inventory. It is not sellable until availability rules allow it. This is a draft acceptance criterion, not an executed software test.
- AC-000212: FR-000202 / FEAT-00265: Manager records that Harbor room 204 has an illustrative amenity set. The amenity list is stored. Availability is unchanged. This is a draft acceptance criterion, not an executed software test.
- AC-000213: FR-000203 / FEAT-00266: Room 204 capacity is an illustrative 2 adults. A stay for 3 adults is refused under the illustrative policy that capacity is enforced. The capacity number is an example. This is a draft acceptance criterion, not an executed software test.
- AC-000214: FR-000204 / FEAT-00267: Front office shows room 204 vacant and housekeeping shows occupied. Reconciliation records the mismatch. Neither status is discarded until an authorized resolution. This is a draft acceptance criterion, not an executed software test.
- AC-000215: FR-000205 / FEAT-00268: Room 204 is vacant in the front office and dirty in housekeeping. Both states are stored. Marking the room clean does not check a guest in. This is a draft acceptance criterion, not an executed software test.
- AC-000216: FR-000206 / FEAT-00269: Inspector fails room 204. The room is not released to sellable clean. A later pass can release it. This is a draft acceptance criterion, not an executed software test.
- AC-000217: FR-000207 / FEAT-00270: Maintenance marks Harbor room 210 restricted. Assignment of room 210 is refused. Clearing the restriction restores assignment eligibility if no other block remains. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Room Management may operate with minimum property and room master data. Reservation, housekeeping, and maintenance integrations are optional. Commercial standalone viability still requires additional evidence.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.
