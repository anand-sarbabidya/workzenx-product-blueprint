# Prioritized scope and research backlog

Date: 2026-12-23
Status: Scope for prototype planning. The HTML prototype is not built in this tranche.
Focused research is complete with recorded coverage limitations. This backlog does not restart a broad competitor study.

## Priority order

1. SaaS configuration and customer onboarding.
2. Company and tenant creation.
3. User activation.
4. Workspace template selection and solution building.
5. First operation of the selected configuration, with attendance-only as the provisional demonstration default.
6. Workforce handoffs: leave and shift replacement.
7. Task assignment and completion.
8. Hotel reservation, arrival, checkout, and room release.
9. Restaurant order, kitchen, billing, and payment.
10. Inventory, maintenance, project, and workflow handoffs.
11. One tenant with separately configured businesses.

## Coverage classes

| Class | Meaning |
| --- | --- |
| Functionally interactive priority scenarios | The later prototype lets the reviewer advance the scenario and see state change |
| Navigable but non-simulated module specifications | The module can be opened and read. No operating cycle is simulated |
| Future demonstrations | Specified enough to plan later. Not in the first interactive set |
| Research backlog | Retained capability. Detailed specification waits |
| Unresolved business decisions | Visible as open. Not simulated as a settled rule |

## Functionally interactive priority scenarios

- Platform catalog and template publication.
- Customer, tenant, and administrator activation.
- Company profile and business-unit creation.
- User invitation, activation, membership, and role.
- Template preview, module selection, dependency block, and workspace activation.
- Attendance-only first cycle.
- Access refusals for inactive account, unentitled module, inactive module, wrong business, missing dependency, and missing role.
- Leave approval, with shift decision shown as a provisional alternative when scheduling is active.
- Task assignment and completion.
- Hotel reservation and arrival, with readiness shown as a policy.
- Checkout, cleaning, and room release as distinct states.
- Restaurant order to kitchen, settlement, and payment exception.
- Purchase confirmation distinguished from stock receipt.
- Maintenance completion distinguished from room release.
- Workflow instance remaining on its started version.
- Business switching inside one tenant.

## Navigable but non-simulated specifications

These remain visible in the catalog with identifiers, purpose, dependencies, and open decisions. They do not pretend to run:

- MOD-007 channel operations beyond a pending external result.
- MOD-019 dining reservations, because seating evidence is partial.
- MOD-029 full HR beyond the minimum employee record.
- MOD-034 payroll, except the readiness boundary already specified.
- MOD-036 accounting documents.
- MOD-013 CRM profiles.
- MOD-039 and MOD-058 payment records and provider connection.
- Shared services MOD-052, MOD-054, MOD-055, MOD-056, and MOD-059, shown as supporting services.
- Submodules and features whose crosswalk disposition is Retain with clarification and whose scenario is not in the interactive set.

## Future demonstrations

- Scheduling-only publication and replacement, if not included in the leave demonstration.
- Payroll handoff block.
- Multi-location attendance readiness.
- Hotel night audit and folio close. HRS-DEC-004 remains open.
- Restaurant close of day. HRS-DEC-005 remains open.
- Failed room inspection.
- Existing customer adding a business or module.
- Suspension versus deactivation with unresolved ownership.

## Research backlog

Modules deferred in the crosswalk: MOD-008 through MOD-012, MOD-014 through MOD-016, MOD-020 through MOD-022, MOD-028, MOD-030, MOD-035, MOD-036, MOD-040, MOD-043 through MOD-047.

Also deferred: recipe depletion from sales, restaurant equipment maintenance procedure, delivery dispatch, detailed POS tender profile, Asana assignment procedure depth, and accounting invoice posting.

## Unresolved business decisions

The decision register lists every open item. None is closed by this scope.

## Targeted supplementary research

No supplementary competitor research was required to complete this reconciliation. Missing details that would block a priority scenario are represented as open decisions or provisional demonstration assumptions.

Supplementary research is justified later only if a priority scenario cannot show a required block or recovery. It is not justified to enlarge competitor coverage.

## Out of scope until the next authorization

- Interactive HTML construction.
- Production application, database, and API design.
- Pricing and commercial packaging.
- Live external integrations.
- Changes to the deployed portal or the historical research baseline.
