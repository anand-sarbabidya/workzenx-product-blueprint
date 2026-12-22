# SUB-0086 Recipes, food cost, and outlet exceptions

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-017 Restaurant management

## Feature inventory

- FEAT-00407 Maintain a recipe reference (PROPOSED). FR-000407: The system shall maintain a recipe reference for a menu item.
- FEAT-00408 Record an intended food cost (PROPOSED). FR-000408: The system shall record an intended food-cost amount for a menu item.
- FEAT-00409 Record outlet waste (PROPOSED). FR-000409: The system shall record outlet waste for a business.
- FEAT-00410 Record a room-service order (PROPOSED). FR-000410: The system shall record a room-service order.
- FEAT-00411 Record a minibar posting (PROPOSED). FR-000411: The system shall record a minibar posting.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000407 (PROPOSED): The system shall maintain a recipe reference for a menu item.
- FR-000408 (PROPOSED): The system shall record an intended food-cost amount for a menu item.
- FR-000409 (PROPOSED): The system shall record outlet waste for a business.
- FR-000410 (PROPOSED): The system shall record a room-service order.
- FR-000411 (PROPOSED): The system shall record a minibar posting.

## Actors and responsibilities

Chef maintains a recipe reference. Cost clerk records an intended food cost. Manager records waste, room service, or minibar as unresolved intended functions.

## Master data requirements

Business, recipe reference, ingredient, food-cost amount, waste record, room-service order, and minibar posting.

## Preconditions and triggers

Restaurant management is active. Trigger is recipe save, cost record, waste record, room-service order, or minibar posting.

## Inputs and outputs

Inputs are recipe, ingredients, amounts, room, and items. Outputs are the intended operational records.

## Business processing logic

Store the intended record for one business. None of these records closes its mandate seed. A room-service order can reference a room without requiring Hotel PMS. Minibar posting can remain an outlet charge reference.

## Validation requirements

Business and item identity are required. A food-cost amount must be non-negative.

## Configuration options

Whether recipes are required before sale is business configuration. No costing method is approved.

## Statuses and state transitions

Recipe draft or active. Waste recorded. Room-service order open or delivered. Minibar posting recorded.

## Approval and rejection mechanisms

Waste above a configured quantity may require manager authority. No quantity is approved.

## Permissions and data visibility

Chefs see recipes for authorized outlets. Cost amounts are visible to roles granted cost visibility.

## Notifications and escalations

Notify the manager when waste is recorded.

## Exception handling

Missing item, negative cost, and wrong business are refused.

## Audit requirements

Record recipe, cost, waste, room service, and minibar entries.

## Reporting requirements

Open room-service orders and recorded waste are reported for the permitted business.

## Business rules

- BR-00412 (unresolved_decision): Recipe management remains an unresolved mandate seed. A recipe reference does not close FSEED-087.
- BR-00413 (unresolved_decision): Food cost management remains an unresolved mandate seed. The stored amount is not an approved costing method.
- BR-00414 (unresolved_decision): Waste management remains an unresolved mandate seed. A waste record does not close FSEED-082.
- BR-00415 (unresolved_decision): Room service remains an unresolved mandate seed. The order stores a room reference and does not close FSEED-090.
- BR-00416 (unresolved_decision): Minibar management remains an unresolved mandate seed. The posting does not close FSEED-091.

## Acceptance criteria

- AC-000417: FR-000407 / FEAT-00407: Chef records recipe RC-10 for Harbor soup with illustrative ingredients. The reference is stored. FSEED-087 remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000418: FR-000408 / FEAT-00408: Cost clerk records an illustrative food cost for Harbor soup. The amount is stored. FSEED-088 remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000419: FR-000409 / FEAT-00409: Manager records illustrative waste of soup at Harbor. The record is stored. FSEED-082 remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000420: FR-000410 / FEAT-00410: Server records room-service order RS-10 for Harbor room 210. The order is stored. FSEED-090 remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000421: FR-000411 / FEAT-00411: Attendant records minibar posting MB-10 for Harbor room 210. The posting is stored. FSEED-091 remains unresolved. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

These records can be kept without Hotel PMS. Room service stores a room reference locally when rooms are not active.

## Unresolved decisions

FSEED-082, FSEED-087, FSEED-088, FSEED-090, and FSEED-091 remain unresolved.
