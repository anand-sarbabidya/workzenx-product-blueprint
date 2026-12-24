# Visual maturity QA

Date: 2026-12-24
Checkpoint before this redesign: tag `prototype-before-visual-maturity` at `2bd5678`
Previous checkpoint: tag `prototype-before-ui-redesign` at `65b1d2a`

This pass changes the prototype interface. The simulation engine, corrected business rules, canonical catalog, research evidence, and open decisions were preserved. Research was not restarted. The OZ Workforce HTML was used only as a visual and UX maturity reference. Its branding, palette, layout, source, and fictional dataset were not copied.

All records remain fictional. This is not a production system.

## What changed

- A first visit opens the populated Northline Hotel workspace. Storage key is `workzenx-prototype-v4`.
- The shell uses a light collapsible sidebar with icons, a workspace switcher, breadcrumb header, search, notifications, and a simulated role control.
- Operational pages use metrics derived from the connected records, filter chips, tables, boards, room cards, and record drawers.
- Page toolbars show the action that belongs to the current screen and simulated role.
- Guided demonstration remains available as a slim handoff on the same screens. It is not the default experience.
- Evidence stays in a contextual drawer.
- Hotel room states now follow the fictional reservations and housekeeping tasks, while room 204 stays ready for the live stay.
- Explore software restores the populated hotel workspace after Guided demonstration starts from an empty setup.
- Opening another holdings business as a role without membership switches the simulation role to tenant administrator so the workspace can be reviewed. Operational actions still require the matching role.

## Browser comparison

Both the reference HTML and the redesigned prototype were opened in Chrome.

| Criterion | Reference observation | Redesigned workzenX |
| --- | --- | --- |
| Visual maturity | Calm light shell, clear page titles, consistent cards | Comparable shell maturity with an original warm paper and teal identity |
| Operational clarity | Metrics, attention list, and status chips | Metrics and attention rows are counted from the same fictional records |
| Navigation | Grouped sidebar, workspace card, role identity | Grouped sidebar, business switcher, role-specific operations, administration kept separate |
| Information hierarchy | Title, toolbar, metrics, then records | Same order, without unrelated workflow buttons on every page |
| Data realism | Connected hotel and workforce sample | Hotel, kitchen, software, and attendance records with stable IDs and relationships |
| Interaction | Filters, drawers, row actions | Filters, drawers, and role-specific actions update the connected lists |
| Professional appearance | Industry software, not a test console | No longer the dark workflow-testing shell |

The reference remains a denser product in a few places, including a separate staff application and a multi-day shift grid with more visual variation. workzenX keeps its own modules, rules, and configuration journey.

## Checks

| Check | Result |
| --- | --- |
| Regression suite, 33 checks | Pass |
| First visit opens Northline Hotel | Pass |
| Create reservation updates arrivals from 12 to 13 and shows Farida Noor | Pass |
| Guided demonstration completes through reporting | Pass |
| Explore software after Guided demonstration restores the hotel workspace | Pass |
| Room board, reservations, housekeeping, restaurant, software, attendance, shift planner, mobile | Reviewed in Chrome |
| Static export build | Pass |

Screenshots are in `11_TEST_EVIDENCE/visual-maturity/`.

## Still distinguished, not simulated as working

- Folio billing, payroll, channel operations, night audit, and close of day
- Project delivery beyond the limited task cycle
- Open decisions MBD-001–010, HRS-DEC-001–012, WFM-DEC-001–010, PX-DEC-001–008, GAP-0003, GAP-0018, GAP-0020
