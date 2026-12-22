# SUB-0040 Work orders

Status: tranche_4 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-027 Maintenance management and CMMS

## Feature inventory

- FEAT-00019 Create a maintenance request from housekeeping (VERIFIED). FR-000270: The system shall create a maintenance request from a housekeeping finding.
- FEAT-00051 Prioritize maintenance by room occupancy (VERIFIED). FR-000273: The system shall prioritize maintenance work by room occupancy.
- FEAT-00120 Create, start, and complete a work order (VERIFIED). FR-000280: The system shall allow an authorized user to create, start, and complete a work order.
- FEAT-00332 Assign a work order to a technician (PROPOSED). FR-000282: The system shall assign a work order to an eligible technician.
- FEAT-00333 Record work-order labor and parts (PROPOSED). FR-000283: The system shall record labor and parts used on a work order.
- FEAT-00334 Restrict a room from a maintenance work order (PROPOSED). FR-000284: The system shall restrict a room when a maintenance work order requires the room to be unavailable.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000270 (VERIFIED): The system shall create a maintenance request from a housekeeping finding.
- FR-000273 (VERIFIED): The system shall prioritize maintenance work by room occupancy.
- FR-000280 (VERIFIED): The system shall allow an authorized user to create, start, and complete a work order.
- FR-000282 (PROPOSED): The system shall assign a work order to an eligible technician.
- FR-000283 (PROPOSED): The system shall record labor and parts used on a work order.
- FR-000284 (PROPOSED): The system shall restrict a room when a maintenance work order requires the room to be unavailable.

## Actors and responsibilities

Requester raises work. Maintenance supervisor assigns and prioritizes. Technician starts, records labor and parts, and completes the work order.

## Master data requirements

Business, work order, location or room, optional asset, optional parts, and technician eligibility.

## Preconditions and triggers

Maintenance is active for the business. Trigger is a request, a housekeeping finding, or a supervisor creating a work order.

## Inputs and outputs

Inputs are location, description, priority, assignee, labor, and parts. Outputs are the work-order state, optional room restriction, and audit entry.

## Business processing logic

Create the work order in the owning business. Prioritize by occupancy when that configuration is enabled. Assignment, start, and completion are separate steps. A room restriction is released only by an authorized action.

## Validation requirements

Description and business are required. Completion is refused if the work order was not started. Assignment to an ineligible technician is refused.

## Configuration options

Occupancy priority order, whether a room restriction is applied, and completion fields are business configuration.

## Statuses and state transitions

Created, assigned, started, completed, or cancelled. A room restriction is active or released.

## Approval and rejection mechanisms

Ordinary work-order completion does not require a separate approval. A room-release override requires supervisor authority.

## Permissions and data visibility

Technicians see assigned work orders. Supervisors see work orders in authorized businesses. A technician cannot open another business.

## Notifications and escalations

Notify the assignee when a work order is assigned. Notify the supervisor when occupied-room work is created.

## Exception handling

Missing location, inactive module, wrong business, and completion before start are refused.

## Audit requirements

Record create, assign, start, parts, restriction, and completion with actor and time.

## Reporting requirements

Open and completed work orders are reported for the permitted business.

## Business rules

- BR-00275 (confirmed_constraint): A housekeeping maintenance request creates a maintenance record. It does not by itself complete the housekeeping task.
- BR-00278 (configurable_policy): Occupied, arrival, and vacant rooms may receive different maintenance priority. The priority order is business configuration.
- BR-00285 (confirmed_constraint): A work order moves from created to started to completed. Completion requires the work record and does not delete the request history.
- BR-00287 (confirmed_constraint): A technician may be assigned only in a business where that person is eligible for maintenance work.
- BR-00288 (confirmed_constraint): Parts recorded on a work order reduce inventory only when inventory management is active. Otherwise the parts remain a maintenance record.
- BR-00289 (confirmed_constraint): A room restriction from maintenance remains active until the work order releases it or an authorized user clears it.

## Acceptance criteria

- AC-000280: FR-000270 / FEAT-00019: Housekeeping at Harbor finds a broken lamp in room 210 and raises a maintenance request. Work order WO-10 is created for Harbor. The cleaning task stays open. A Quay user cannot open WO-10. This is a draft acceptance criterion, not an executed software test.
- AC-000283: FR-000273 / FEAT-00051: WO-10 is for occupied room 204 and WO-11 is for vacant room 212. Harbor priority configuration places the occupied room first. The illustrative order is configuration, not an approved fixed rule. This is a draft acceptance criterion, not an executed software test.
- AC-000290: FR-000280 / FEAT-00120: Technician starts WO-10 and later completes it with the repair note. WO-10 becomes completed. Completing a work order that was never started is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000292: FR-000282 / FEAT-00332: Supervisor assigns WO-10 to technician Karim at Harbor. Karim sees WO-10. A technician who belongs only to Quay cannot be assigned. This is a draft acceptance criterion, not an executed software test.
- AC-000293: FR-000283 / FEAT-00333: Karim records 1 illustrative hour and one lamp on WO-10. The usage is stored. Inventory is not purchased, so no stock balance is reduced. This is a draft acceptance criterion, not an executed software test.
- AC-000294: FR-000284 / FEAT-00334: WO-12 requires Harbor room 210 to be unavailable. Maintenance records the restriction. Room assignment is refused while the restriction is active. Hotel PMS is not required to store the restriction. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Maintenance can operate without Hotel PMS, using a location or room identifier. Housekeeping and room integrations are optional. Minimum master data is business, location, and technician.

## Unresolved decisions

Response-time targets and statutory maintenance obligations are not invented. MBD decisions remain unresolved.
