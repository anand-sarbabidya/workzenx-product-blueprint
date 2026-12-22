# SUB-0042 Asset register

Status: tranche_4 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-028 Asset management

## Feature inventory

- FEAT-00052 Register assets for maintenance (VERIFIED). FR-000274: The system shall allow an authorized user to register an asset for maintenance.
- FEAT-00337 Record asset location and condition (PROPOSED). FR-000287: The system shall record the location and condition of a registered asset.
- FEAT-00338 Link an asset to a work order (PROPOSED). FR-000288: The system shall link a registered asset to a maintenance work order.
- FEAT-00339 Retire an asset (PROPOSED). FR-000289: The system shall allow an authorized user to retire an asset.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000274 (VERIFIED): The system shall allow an authorized user to register an asset for maintenance.
- FR-000287 (PROPOSED): The system shall record the location and condition of a registered asset.
- FR-000288 (PROPOSED): The system shall link a registered asset to a maintenance work order.
- FR-000289 (PROPOSED): The system shall allow an authorized user to retire an asset.

## Actors and responsibilities

Asset clerk registers assets, records location and condition, links assets to work orders, and retires assets.

## Master data requirements

Business, asset identifier, location, condition, and status.

## Preconditions and triggers

Asset management is active. Trigger is registration, condition change, work-order link, or retirement.

## Inputs and outputs

Inputs are asset identity, location, and condition. Outputs are the asset record and history.

## Business processing logic

Register the asset in one business. Location and condition updates stay on that asset. Retirement blocks new work-order links.

## Validation requirements

Asset identifier must be unique in the business. A retired asset cannot receive a new link.

## Configuration options

Condition values and location lists are business configuration.

## Statuses and state transitions

Active or retired. Condition is a recorded value, not a financial status.

## Approval and rejection mechanisms

Retirement requires asset-clerk authority. No accounting approval is specified here.

## Permissions and data visibility

Clerks see assets in authorized businesses. Maintenance users may see linked asset identity without editing the register unless granted.

## Notifications and escalations

Notify the clerk when a linked asset is retired while work remains open.

## Exception handling

Duplicate identifier, wrong business, and link to a retired asset are refused.

## Audit requirements

Record registration, condition, link, and retirement.

## Reporting requirements

Asset lists and condition reports stay inside the permitted business.

## Business rules

- BR-00279 (confirmed_constraint): An asset record belongs to one business and can be referenced by maintenance when maintenance is active.
- BR-00292 (confirmed_constraint): Asset location and condition belong to the business that owns the asset.
- BR-00293 (confirmed_constraint): An asset link does not transfer ownership of the work order from maintenance management.
- BR-00294 (confirmed_constraint): A retired asset cannot be linked to a new work order. Accounting retirement remains outside this module.

## Acceptance criteria

- AC-000284: FR-000274 / FEAT-00052: Asset clerk registers boiler B-1 for Harbor. The asset is available for a Harbor work order. The same asset identifier cannot be registered again in Harbor. This is a draft acceptance criterion, not an executed software test.
- AC-000297: FR-000287 / FEAT-00337: Clerk records boiler B-1 in Harbor plant room with condition serviceable. The location and condition are stored on B-1. A Quay location cannot be assigned to the Harbor asset. This is a draft acceptance criterion, not an executed software test.
- AC-000298: FR-000288 / FEAT-00338: WO-10 is linked to boiler B-1. The asset history shows WO-10. Maintenance remains the owner of the work order. This is a draft acceptance criterion, not an executed software test.
- AC-000299: FR-000289 / FEAT-00339: Clerk retires boiler B-0. New work cannot be linked to B-0. Historical work remains visible. No accounting journal is created by this draft. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Asset management can operate without Hotel PMS and without maintenance. Fixed-asset accounting is not part of this module.

## Unresolved decisions

FSEED-069 fixed-asset accounting remains unresolved. This draft does not create accounting entries.
