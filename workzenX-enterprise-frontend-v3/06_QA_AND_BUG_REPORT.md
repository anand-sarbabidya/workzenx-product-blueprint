# V3 QA and bug report

Date: 2026-12-24
Build: workzenX Enterprise Frontend V3, targeted audit corrections
Stack for this prototype only: React, TypeScript, and Ant Design. This does not approve the production stack.

## Automated results

- Stage 13 regression in `../prototype`: 40 passed.
- The same 40 checks against the V3 simulation: 40 passed.
- V3 interaction checks: 8 passed.
- Audit correction checks: 7 passed.
  - Suspended user cannot read or search operational records
  - Disabled customer cannot search or open approvals
  - Software guide invites a member before readiness
  - Hotel with Attendance added exposes that hotel's employees and attendance
  - Catalog returns 59 modules, 86 submodules, and 443 features
  - Check-in updates the selected arriving reservation
  - New-customer journeys for hotel, restaurant, software, and attendance reach the first operation
- Production build passed.
- Static export was refreshed in `export/`.

## Browser results

Passed:

- Catalog feature pages reach FEAT-00443
- Check-in of a selected arriving guest updates that stay and room
- Attendance added to Northline Hotel shows employee and attendance rows labeled with that hotel
- Suspended Front desk cannot open People, rooms, or search results
- Disabled customer blocks operational records and search
- Software guide asks to invite Farhan Islam before readiness
- Front desk still cannot switch to the kitchen

## Defects found and retested

| ID | Defect | Correction | Retest |
| --- | --- | --- | --- |
| V3-D1 | Guided Continue blanked the page | Customer registration opens SaaS configuration | Passed |
| V3-D2 | Selected sidebar item was unreadable | Selected item uses light text on rust | Passed |
| V3-D3 | Screens showed unrelated actions | Actions follow the current screen | Passed |
| V3-D4 | Duplicate Catalog navigation | Superadmin keeps one Catalog entry | Passed |
| V3-D5 | Notifications mixed businesses | Limited to the current business | Passed |
| V3-D6 | Workflow role failure was unclear | Screen directs the reviewer to Manager | Passed |
| V3-A1 | Suspended users and disabled customers could still read records | Read, search, inbox, and activity require an active account and an active customer | Passed |
| V3-A2 | Software guide checked readiness before inviting a member | Guide invites and activates required members before readiness | Passed |
| V3-A3 | Hotel operations ignored an activated Attendance module | Shared workforce records follow activated modules | Passed |
| V3-A4 | Catalog search stopped at 40 records | Full catalog is searchable and paginated | Passed |
| V3-A5 | Seeded reservations, kitchen items, and tasks were not actionable | Selected records can be checked in, prepared, or completed | Passed |
| V3-A6 | Disabled or suspended users could still see admin lists | People and platform screens refuse those roles | Passed |

## Remaining issues

- Harbor Group reuses the same fictional people and operational counts as Northline.
- The prototype holds one active demonstration tenant at a time.
- Workflow templates remain demonstration definitions, not a full workflow designer.
- Adding a horizontal module to an active business is a labeled demonstration assumption. MBD-009 remains open.
- Employee data scope in this prototype limits the Employee role to Sohana Akter's rows. Unnamed permission scopes remain unspecified.
- Dense tables scroll sideways on tablet and mobile.
- Folio, statutory payroll, and channel distribution remain documentation-only.
- Stage 16 detailed engineering design and production implementation remain unauthorized.
