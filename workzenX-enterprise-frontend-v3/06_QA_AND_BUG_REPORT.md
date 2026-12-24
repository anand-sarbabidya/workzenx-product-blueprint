# V3 QA and bug report

Date: 2026-12-24
Build: workzenX Enterprise Frontend V3
Stack for this prototype only: React, TypeScript, and Ant Design. This does not approve the production stack.

## Automated results

- Stage 13 regression in `../prototype`: 40 passed.
- The same 40 checks against the V3 simulation: 40 passed.
- V3 interaction checks: 8 passed.
  - Custom customer name and name validation
  - Checkout creates housekeeping work
  - Purchase receipt updates inventory
  - Leave approval updates the inbox
  - Search and audit respect membership
  - Workflow stage actor and version pinning
  - Harbor scenario renames the tenant
  - Business switch revalidates the role
- Production build passed.
- Static export opened from `export/` and served its script with HTTP 200.

## Browser results

Desktop, tablet at about 820px, and mobile at about 390px were exercised.

Passed after correction:

- Shell, search, notifications, approval inbox, and role selector
- Rooms table search, filter, pagination, and record drawer
- Kitchen overview after a permitted business switch
- Front desk refusal when opening the kitchen
- Guided journey stays on the registration screen when Continue is pressed before registration
- Workflow stage refusal and employee recovery
- Notification list limited to the current business
- Reset restores Northline Hotel
- Mobile bottom navigation and menu

## Defects found and retested

| ID | Defect | Correction | Retest |
| --- | --- | --- | --- |
| V3-D1 | Guided Continue opened an unrendered customer view and blanked the page | Customer registration now opens the SaaS configuration screen | Passed |
| V3-D2 | Selected sidebar item was unreadable | Selected item uses light text on the rust background | Passed |
| V3-D3 | Hotel and restaurant screens showed unrelated actions | Each screen shows the actions for that work | Passed |
| V3-D4 | Catalog appeared twice in navigation | Superadmin keeps Catalog under Platform only | Passed |
| V3-D5 | Hotel notifications included other businesses | Notifications and activity are limited to the current business and platform events | Passed |
| V3-D6 | Tenant administrator workflow actions failed without a clear next step | Workflow screen tells the reviewer to switch to Manager | Passed |

## Remaining issues

- Harbor Group reuses the same fictional people and operational counts as Northline. The customer and business names change.
- The prototype holds one active demonstration tenant at a time.
- Workflow templates are demonstration definitions. They are not the full Stage 14A workflow catalog.
- Dense tables scroll sideways on tablet and mobile. A scroll hint is shown.
- Ant Design reports deprecated `Alert` message and `Drawer` width properties. The controls still open.
- Folio, statutory payroll, and channel distribution remain documentation-only.
- Stage 16 detailed engineering design and production implementation remain unauthorized.
