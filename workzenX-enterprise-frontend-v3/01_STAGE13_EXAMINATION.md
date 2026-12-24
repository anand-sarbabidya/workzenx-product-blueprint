# Stage 13 examination

Date: 2026-12-24
Status: Examination for the V3 plan. The Stage 13 prototype was not modified.

The current demonstration is `prototype/`. The earlier copy in `prototype-historical/` is preserved. Stage 13 documents are in `workzenX-product-strategy/stage-13/`.

## Functionality worth preserving

- Simulation engine and business-rule refusals in `prototype/lib/sim/engine.ts`.
- Canonical catalog of 59 modules, 86 submodules, and 443 features, with coverage classes.
- Connected fictional records for rooms, reservations, housekeeping, restaurant checks, inventory, tasks, attendance, leave, and audit.
- Guided demonstration and free exploration.
- Reset of the sample workspace.
- Isolation refusals, including cross-business access until an explicit membership grant.
- Operational journeys already interactive: SaaS setup, company setup, invitation, templates, module activation, attendance, hotel stay, restaurant close, projects and tasks, purchasing and receipt, facility work, workflow version pinning, reporting, and audit.
- Evidence kept behind a control so operational screens stay usable.
- Labeled open decisions: MBD-004, MBD-009, HRS-DEC-003, HRS-DEC-005, and payroll handoff without statutory formulas.

## UI and UX deficiencies

- The shell is a prototype layout. It is not yet a dense enterprise application shell.
- Search is limited to the current workspace. It is not a global search across permitted records.
- Notifications are a short audit excerpt, not a notification center.
- Approvals exist as a workforce queue. They are not a cross-module approval inbox.
- Record detail is a short drawer of text lines. It is not a full record view with related records and history.
- Tables filter locally. Pagination is not a consistent table pattern.
- The guided path stops at attendance. It does not walk the full customer journey through dependency resolution, role assignment, readiness, and the first operation of the chosen business.
- Customer registration in the guided path registers the fictional Northline Holdings example.
- Business creation already accepts a custom name. The prominent shortcuts still offer Northline examples.
- Several operational screens still present related actions as a toolbar of buttons rather than contextual record actions.
- Mobile navigation exists, but dense tables and the solution builder are not yet an enterprise mobile pattern.

## Missing professional interaction patterns

The OZ Workforce HTML was reviewed only for interaction patterns: grouped sidebar, workspace context, metric-to-record hierarchy, filterable tables, right-side record drawers, and a separate mobile navigation. V3 will use those patterns in an original workzenX design. It will not copy the reference interface, branding, source, palette, or workforce content.

V3 still needs:

- Collapsible sidebar with role-based groups
- Company and workspace switcher that does not change the active role
- Global search limited by membership and permission
- Notification center and approval inbox
- Activity history on the record
- Tables with search, filters, and pagination
- Modal forms for create and edit, and drawers for review
- Workflow template preview and an interactive timeline
- Status indicators and contextual actions
- Dashboards calculated from the current business records

## Missing operational data

Stage 13 has connected sample data for the interactive journeys. A reviewer can still be blocked when a prerequisite record is absent for a valid next step. V3 needs ready scenarios with records already at each lifecycle stage, plus exception and recovery examples, without bypassing a refusal that the business rule requires.

Departments, teams, locations, and permissions exist only in part. V3 needs those records connected to the people and businesses used by the journeys.

## Misalignment with current specifications

- Stage 14A remains the functional baseline. Stage 13 coverage labels must be checked against `RETAINED_FEATURE_INVENTORY.csv`. The prototype catalog currently matches the canonical counts.
- Stage 15 recommendations are unapproved. The prototype may demonstrate the recommended isolation, activation, and workflow behavior only as labeled demonstration assumptions.
- Stage 16 detailed design has not started. V3 must not present itself as the production architecture or the approved stack.
- The first showcase journey in this request is longer than the Stage 13 guided path. V3 must add the missing steps without dropping the later operational journeys.
- Documentation-only, research-backlog, future, and decision-blocked features must stay labeled. They must not be presented as implemented.

Canonical feature coverage in the Stage 14A inventory:

| Coverage | Features |
| --- | --- |
| Interactive | 35 |
| Documentation-only | 260 |
| Research backlog | 99 |
| Future | 43 |
| Decision-blocked | 6 |

## Priority improvements

1. Build an original enterprise shell and design system.
2. Extend the guided journey through operational readiness and the first business operation.
3. Make the solution builder usable for a new customer, a blank workspace, and a later expansion, not only the Northline examples.
4. Add global search, notifications, approval inbox, paginated tables, and full record views.
5. Seed interconnected data so each valid journey can start.
6. Keep every existing refusal and open decision.
