# SUB-0001 Property operating controls

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-001 Hotel property management

## Feature inventory

- FEAT-00192 Coordinate property stay operations (PARTIALLY VERIFIED). FR-000188: The system shall coordinate a lodging stay across the modules activated for the property without taking over room, reservation, front-desk, folio, or housekeeping ownership.
- FEAT-00252 Configure a hotel property (PROPOSED). FR-000189: The system shall allow an authorized user to configure a hotel property.
- FEAT-00253 Manage multiple properties in one tenant (PROPOSED). FR-000190: The system shall allow an authorized tenant to operate more than one hotel property.
- FEAT-00254 Maintain property operational settings and policies (PROPOSED). FR-000191: The system shall allow an authorized user to maintain property operational settings and policies.
- FEAT-00255 Maintain the property business date (PROPOSED). FR-000192: The system shall maintain a business date for each hotel property.
- FEAT-00256 Define accommodation types (PROPOSED). FR-000193: The system shall allow an authorized user to define accommodation types for a property.
- FEAT-00257 Show a property operational dashboard (PROPOSED). FR-000194: The system shall show an operational dashboard for the selected property.
- FEAT-00258 Coordinate activated lodging modules (PROPOSED). FR-000195: The system shall coordinate reservations, rooms, front desk, folios, and housekeeping when those modules are activated for the property.
- FEAT-00259 Control multi-property and multi-business access (PROPOSED). FR-000196: The system shall restrict hotel operations to the properties and businesses the user is authorized to access.
- FEAT-00260 Produce property operational reports (PROPOSED). FR-000197: The system shall produce operational reports for the selected property.
- FEAT-00261 Synchronize cross-module stay status (PROPOSED). FR-000198: The system shall synchronize stay status across activated lodging modules.
- FEAT-00262 Record property configuration exceptions (PROPOSED). FR-000199: The system shall record exceptions when property configuration or cross-module synchronization fails.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000188 (PARTIALLY VERIFIED): The system shall coordinate a lodging stay across the modules activated for the property without taking over room, reservation, front-desk, folio, or housekeeping ownership.
- FR-000189 (PROPOSED): The system shall allow an authorized user to configure a hotel property.
- FR-000190 (PROPOSED): The system shall allow an authorized tenant to operate more than one hotel property.
- FR-000191 (PROPOSED): The system shall allow an authorized user to maintain property operational settings and policies.
- FR-000192 (PROPOSED): The system shall maintain a business date for each hotel property.
- FR-000193 (PROPOSED): The system shall allow an authorized user to define accommodation types for a property.
- FR-000194 (PROPOSED): The system shall show an operational dashboard for the selected property.
- FR-000195 (PROPOSED): The system shall coordinate reservations, rooms, front desk, folios, and housekeeping when those modules are activated for the property.
- FR-000196 (PROPOSED): The system shall restrict hotel operations to the properties and businesses the user is authorized to access.
- FR-000197 (PROPOSED): The system shall produce operational reports for the selected property.
- FR-000198 (PROPOSED): The system shall synchronize stay status across activated lodging modules.
- FR-000199 (PROPOSED): The system shall record exceptions when property configuration or cross-module synchronization fails.

## Operational behavior

Property manager configures the property, business date, accommodation types, policies, dashboard, module coordination, access, reports, synchronization, and configuration exceptions. Tenant, business, legal entity, property, location, and department stay distinct. MBD-002 and MBD-003 remain unresolved.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00193 (configurable_policy): A stay coordination view may read reservation, room, front-desk, folio, and housekeeping status. It does not rewrite those records unless the owning module accepts the change.
- BR-00194 (confirmed_constraint): A property configuration belongs to one business and one property. Tenant, legal entity, location, and department remain distinct concepts.
- BR-00195 (unresolved_decision): One tenant may hold more than one hotel property. Whether each property is its own business remains unresolved under MBD-002 and MBD-003.
- BR-00196 (configurable_policy): Check-in, check-out, hold, and sell-limit policies are property settings. No numeric policy value is approved by this draft.
- BR-00197 (confirmed_constraint): Each property has its own business date. Advancing one property date does not advance another property date.
- BR-00198 (confirmed_constraint): An accommodation type belongs to one property and is distinct from a physical room.
- BR-00199 (confirmed_constraint): A property dashboard reads arrivals, departures, occupancy, and open exceptions for the selected property only.
- BR-00200 (confirmed_constraint): Coordination uses the owning module's record. An inactive module is omitted from coordination and is not simulated as purchased.
- BR-00201 (unresolved_decision): A hotel role applies in the property and business where it is assigned. Cross-business hotel access remains subject to MBD-004.
- BR-00202 (confirmed_constraint): A property report excludes other properties. A consolidated hotel report requires an explicit grant.
- BR-00203 (confirmed_constraint): A status change in the owning module is published to dependent modules. A failed synchronization is recorded and retried or left as an exception.
- BR-00204 (confirmed_constraint): A configuration or synchronization exception remains open until an authorized user resolves it.

## Acceptance criteria

- AC-000198: FR-000188 / FEAT-00192: Property Harbor has reservations, rooms, front desk, folio, and housekeeping active. The duty manager opens the stay view for reservation R-100. The view shows the reservation, assigned room 204, in-house status, folio balance, and housekeeping status. A Software-B user cannot open Harbor stay records. The coordination view does not itself check the guest out. This is a draft acceptance criterion, not an executed software test.
- AC-000199: FR-000189 / FEAT-00252: Property manager configures Harbor as a hotel property in the hotel business. The configuration stores the property identity. A software business in the same tenant is not given hotel property settings. This is a draft acceptance criterion, not an executed software test.
- AC-000200: FR-000190 / FEAT-00253: Tenant operates Harbor and Quay. A user authorized for both can switch property context. A Harbor-only user cannot open Quay operations. This is a draft acceptance criterion, not an executed software test.
- AC-000201: FR-000191 / FEAT-00254: Manager sets Harbor early check-in as allowed after an illustrative hour. Quay keeps a different setting. The hour is an example. This is a draft acceptance criterion, not an executed software test.
- AC-000202: FR-000192 / FEAT-00255: Harbor business date is 2026-12-22 and Quay business date is 2026-12-21. Closing Harbor advances Harbor only. This is a draft acceptance criterion, not an executed software test.
- AC-000203: FR-000193 / FEAT-00256: Manager defines Harbor accommodation type King. Physical room 204 may be classified as King. Quay does not inherit the Harbor type. This is a draft acceptance criterion, not an executed software test.
- AC-000204: FR-000194 / FEAT-00257: Duty manager opens the Harbor dashboard and sees Harbor arrivals and open exceptions. Quay figures are absent unless a consolidated grant exists. This is a draft acceptance criterion, not an executed software test.
- AC-000205: FR-000195 / FEAT-00258: Harbor has reservations and rooms active and housekeeping inactive. The stay view shows reservation and room status and does not invent housekeeping completion. This is a draft acceptance criterion, not an executed software test.
- AC-000206: FR-000196 / FEAT-00259: Front-desk agent assigned to Harbor opens Harbor arrivals. The same user cannot open the software business task list unless separately granted. This is a draft acceptance criterion, not an executed software test.
- AC-000207: FR-000197 / FEAT-00260: Manager runs the Harbor arrival report and sees Harbor arrivals only. A consolidated report without the grant is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000208: FR-000198 / FEAT-00261: Check-out of R-100 publishes departure to housekeeping. Housekeeping receives the vacant-dirty condition. A failed publication is listed as a synchronization exception. This is a draft acceptance criterion, not an executed software test.
- AC-000209: FR-000199 / FEAT-00262: Harbor sell-limit configuration fails validation. The exception is stored and the previous valid setting remains in force. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Hotel Property Management is an industry solution bundle. It coordinates activated lodging modules and does not replace their ownership.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.

## Entity states

Property configuration is draft or active. The property business date is open until a successful close advances it. Stay coordination uses the stay states owned by reservation and front desk. This submodule does not concatenate those lodging states into one lifecycle.
