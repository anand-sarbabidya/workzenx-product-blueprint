# SUB-0084 Stock movements and counts

Status: tranche_4 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-042 Inventory and warehouse management

## Feature inventory

- FEAT-00343 Record stock on hand (PROPOSED). FR-000293: The system shall record stock on hand for an item in a storeroom.
- FEAT-00344 Issue stock from a storeroom (PROPOSED). FR-000294: The system shall issue stock from a storeroom and reduce the stock balance.
- FEAT-00345 Transfer stock between storerooms (PROPOSED). FR-000295: The system shall transfer stock between storerooms in the same business.
- FEAT-00346 Count stock and record a variance (PROPOSED). FR-000296: The system shall record a stock count and the variance from the stored balance.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000293 (PROPOSED): The system shall record stock on hand for an item in a storeroom.
- FR-000294 (PROPOSED): The system shall issue stock from a storeroom and reduce the stock balance.
- FR-000295 (PROPOSED): The system shall transfer stock between storerooms in the same business.
- FR-000296 (PROPOSED): The system shall record a stock count and the variance from the stored balance.

## Actors and responsibilities

Storekeeper records stock on hand, issues stock, transfers stock, and records counts and variances.

## Master data requirements

Storeroom, item, quantity, and count record.

## Preconditions and triggers

The storeroom and item exist. Trigger is balance entry, issue, transfer, or count.

## Inputs and outputs

Inputs are item, storeroom, and quantity. Outputs are balances, movement records, and variances.

## Business processing logic

An issue reduces one storeroom. A transfer reduces the source and increases the destination in the same business. A variance does not change the balance until adjustment.

## Validation requirements

Quantity must be positive. An issue or transfer cannot exceed stock on hand. Cross-business transfer is refused.

## Configuration options

Whether negative stock is allowed is configuration. This draft refuses negative stock.

## Statuses and state transitions

Balance current. Movement posted. Count open or adjusted.

## Approval and rejection mechanisms

Variance adjustment requires storekeeper supervisor authority.

## Permissions and data visibility

Storekeepers see stock for authorized businesses only.

## Notifications and escalations

Notify the supervisor when a count variance is recorded.

## Exception handling

Insufficient stock, wrong business, and unadjusted variance treated as a balance change are refused.

## Audit requirements

Record balance, issue, transfer, count, and adjustment.

## Reporting requirements

Stock balance and variance reports stay in the permitted business.

## Business rules

- BR-00298 (confirmed_constraint): Stock on hand belongs to one item and one storeroom in one business.
- BR-00299 (unresolved_decision): Stock consumption procedure remains an unresolved mandate seed. An issue cannot exceed stock on hand.
- BR-00300 (unresolved_decision): Stock transfer procedure remains an unresolved mandate seed. A transfer reduces the source balance and increases the destination balance.
- BR-00301 (unresolved_decision): Stock reconciliation procedure remains an unresolved mandate seed. A variance does not change the balance until an authorized adjustment is recorded.

## Acceptance criteria

- AC-000303: FR-000293 / FEAT-00343: Storekeeper records 20 illustrative lamps in Harbor storeroom MAIN. The balance is stored. Quay stock is unchanged. This is a draft acceptance criterion, not an executed software test.
- AC-000304: FR-000294 / FEAT-00344: Storekeeper issues 2 lamps from MAIN to maintenance. Balance falls from 20 to 18. An issue of 19 is refused. FSEED-078 remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000305: FR-000295 / FEAT-00345: Storekeeper transfers 3 lamps from MAIN to FLOOR at Harbor. MAIN decreases by 3 and FLOOR increases by 3. A transfer to a Quay storeroom is refused. FSEED-077 remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000306: FR-000296 / FEAT-00346: Count of lamps in MAIN is 17 against a stored balance of 18. The variance is recorded. The balance stays 18 until an authorized adjustment. FSEED-079 remains unresolved. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Inventory stock control can operate without Hotel PMS. Procurement receipt integration is optional.

## Unresolved decisions

FSEED-077, FSEED-078, and FSEED-079 remain unresolved.
