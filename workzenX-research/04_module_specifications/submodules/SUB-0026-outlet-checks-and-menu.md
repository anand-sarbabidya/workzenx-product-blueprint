# SUB-0026 Outlet checks and menu

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-018 Point of sale

## Feature inventory

- FEAT-00111 Take an outlet payment and maintain menu items (VERIFIED). FR-000386: The system shall take an outlet payment and maintain menu items.
- FEAT-00168 Add or archive a menu item (VERIFIED). FR-000401: The system shall add or archive a menu item.
- FEAT-00412 Open an outlet check (PROPOSED). FR-000412: The system shall open an outlet check.
- FEAT-00413 Add an item to a check (PROPOSED). FR-000413: The system shall add an active menu item to an open check.
- FEAT-00414 Void an outlet check (PROPOSED). FR-000414: The system shall allow an authorized user to void an outlet check.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000386 (VERIFIED): The system shall take an outlet payment and maintain menu items.
- FR-000401 (VERIFIED): The system shall add or archive a menu item.
- FR-000412 (PROPOSED): The system shall open an outlet check.
- FR-000413 (PROPOSED): The system shall add an active menu item to an open check.
- FR-000414 (PROPOSED): The system shall allow an authorized user to void an outlet check.

## Actors and responsibilities

Cashier opens a check, adds items, and takes payment. Menu manager adds or archives menu items.

## Master data requirements

Business, outlet, menu item, price, check, check line, and payment reference.

## Preconditions and triggers

Point of sale is active. Trigger is menu change, check open, item add, payment, or void.

## Inputs and outputs

Inputs are item, quantity, price, and payment reference. Outputs are check state and payment state.

## Business processing logic

Open the check for one outlet. Add active menu items at the stored price. Take payment through payment management when active. Archive removes an item from new sales and keeps history.

## Validation requirements

Item, quantity, and price are required. An archived item cannot be added to a new check. Payment must equal the amount due unless partial payment is configured.

## Configuration options

Whether partial payment is allowed is business configuration. This draft requires the due amount unless configuration allows partial payment.

## Statuses and state transitions

Check open, paid, or voided. Menu item active or archived.

## Approval and rejection mechanisms

Void of a paid check may require manager authority.

## Permissions and data visibility

Cashiers see checks for authorized outlets only.

## Notifications and escalations

Notify the manager when a paid check is voided.

## Exception handling

Archived item, inactive outlet, and wrong business are refused.

## Audit requirements

Record menu change, check open, item add, payment, and void.

## Reporting requirements

Open and paid checks are reported for the permitted outlet.

## Business rules

- BR-00391 (confirmed_constraint): An outlet payment belongs to one check and one business. Menu items used on a check retain their sale history.
- BR-00406 (confirmed_constraint): An archived menu item cannot be added to a new check. Historical check lines remain.
- BR-00417 (confirmed_constraint): A check belongs to one outlet and remains open until paid or voided.
- BR-00418 (confirmed_constraint): A check line stores the item and the price used at the time of sale.
- BR-00419 (confirmed_constraint): A void retains the check history and does not delete the lines.

## Acceptance criteria

- AC-000396: FR-000386 / FEAT-00111: Cashier takes payment for Harbor check CK-10. The check becomes paid. The menu items remain in sale history. This is a draft acceptance criterion, not an executed software test.
- AC-000411: FR-000401 / FEAT-00168: Menu manager archives Harbor item soup. A new check cannot add soup. CK-10 still shows the earlier soup line. This is a draft acceptance criterion, not an executed software test.
- AC-000422: FR-000412 / FEAT-00412: Cashier opens Harbor check CK-10. CK-10 is open. A Quay cashier cannot open CK-10. This is a draft acceptance criterion, not an executed software test.
- AC-000423: FR-000413 / FEAT-00413: Cashier adds soup to CK-10. The line is stored. Adding archived soup is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000424: FR-000414 / FEAT-00414: Manager voids CK-11. CK-11 becomes voided. The lines remain visible in history. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Point of sale can operate without Hotel PMS and without restaurant table service.

## Unresolved decisions

Retail management FSEED-099 and fiscal receipt rules remain unresolved.
