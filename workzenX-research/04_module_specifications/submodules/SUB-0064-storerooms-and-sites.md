# SUB-0064 Storerooms and sites

Status: tranche_4 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-042 Inventory and warehouse management

## Feature inventory

- FEAT-00113 Create a storeroom or inventory site (VERIFIED). FR-000276: The system shall allow an authorized user to create a storeroom or inventory site.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000276 (VERIFIED): The system shall allow an authorized user to create a storeroom or inventory site.

## Actors and responsibilities

Storekeeper creates storerooms and inventory sites for a business.

## Master data requirements

Business, storeroom identifier, and site name.

## Preconditions and triggers

Inventory is active. Trigger is storeroom creation.

## Inputs and outputs

Inputs are business and storeroom identity. Outputs are the storeroom record.

## Business processing logic

Create the storeroom in one business. Stock operations use the storeroom but are specified in the stock submodule.

## Validation requirements

Storeroom identifier must be unique in the business.

## Configuration options

Storeroom naming is business configuration.

## Statuses and state transitions

Storeroom active or inactive.

## Approval and rejection mechanisms

Storeroom creation does not require approval.

## Permissions and data visibility

Storekeepers see storerooms in authorized businesses.

## Notifications and escalations

No notice is required for ordinary storeroom creation.

## Exception handling

Duplicate identifier and wrong business are refused.

## Audit requirements

Record storeroom creation and inactivation.

## Reporting requirements

Storeroom lists are reported for the business.

## Business rules

- BR-00281 (confirmed_constraint): A storeroom belongs to one business. Stock balances are held against that storeroom.

## Acceptance criteria

- AC-000286: FR-000276 / FEAT-00113: Storekeeper creates storeroom MAIN for Harbor. MAIN can hold stock. A Quay storeroom is not visible to the Harbor storekeeper. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Inventory can operate without Hotel PMS, procurement, or maintenance.

## Unresolved decisions

Whether storerooms are shared across businesses remains unresolved under MBD-005.
