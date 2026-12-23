# Interactive prototype demonstration plan

Date: 2026-12-23
Status: Plan for the next authorized stage. The prototype is not built now.
Priority: SaaS onboarding and workspace configuration before any operating demonstration.

## Demonstration sequence

| Order | Demonstration | Reviewer action | Visible result | Required block |
| --- | --- | --- | --- | --- |
| 1 | Catalog configuration | Publish a system and a template | Draft cannot be selected | Unpublished template |
| 2 | Customer onboarding | Register a fictional customer and entitlement | Customer, tenant, and company appear as separate records | Disabled customer stops setup |
| 3 | Administrator activation | Invite and activate the tenant administrator | Invited state cannot configure | Invitation pending |
| 4 | Company setup | Create a business unit and a location | Business unit is not yet operational | Missing business type |
| 5 | User activation | Invite an employee and assign membership and role | Invited employee cannot clock time | Role without activated module |
| 6 | Template and builder | Select attendance-only, resolve dependencies, activate | Workspace lists only attendance and shared services | Missing employee master data |
| 7 | First attendance cycle | Clock in and out as the employee | Attendance completes with hotel, restaurant, payroll, and projects absent | Suspended user |
| 8 | Access alternatives | Repeat an action under each refused control | The failed control is named | Each refusal in the access blueprint |
| 9 | Leave and replacement | Approve leave with scheduling off, then with scheduling on | Leave finishes alone. Shift decision appears only as a labeled policy | Ineligible replacement |
| 10 | Task completion | Assign and complete a task | Work completes without attendance | Assignee from another business |
| 11 | Hotel arrival | Reserve, assign, and check in | Not-ready room blocks or continues only by the selected policy | No room |
| 12 | Checkout and release | Check out, clean, and release | Checkout does not release the room | Failed inspection returns to cleaning |
| 13 | Restaurant settlement | Send an order and settle the check | Kitchen sees fired items. Failed payment keeps the check open | Unpaid close refused |
| 14 | Inventory and purchasing | Count, confirm an order, then receive | Stock changes on receipt only | Confirmation does not increase stock |
| 15 | Maintenance | Complete and verify a work order | Restoration is separate from room release | Restriction remains if verification fails |
| 16 | Project and workflow | Complete a task, then run a published workflow | Running instance keeps its version after a definition change | Inactive dependency on runtime |
| 17 | Multi-business tenant | Switch among attendance, hotel, restaurant, and software businesses | Each workspace shows only its own modules | Cross-business room charge refused |

## Provisional defaults used only in the demonstration

- First operation: attendance-only. PX-DEC-008.
- Activation shown on the business workspace. MBD-009.
- Draft minimum employee fields. WFM-DEC-002.
- Leave-to-shift decision shown as an optional policy. WFM-DEC-004.
- Arrival continuation shown as an optional policy. HRS-DEC-001.
- Invitation expiry shown without a required window. PX-DEC-001.

Each default is labeled provisional on the screen that uses it.

## Simulation behavior

- Starting state is a configured but incomplete platform, not a finished hotel day.
- Reviewer switches role and business.
- Advancing a step changes the fictional record state.
- A blocked action names the control, dependency, or policy.
- Recovery returns the record to a valid next step.
- Reset restores the fictional starting data.
- Audit shows the simulated event.
- Source and problem explanation open on demand and then close, returning to the operation.

## Configuration variants after the attendance path

The same builder is reused for restaurant, hotel, software company, and a tenant with several businesses. Each variant must hide modules that were not activated.

## What remains non-simulated

Backlog modules, accounting procedure, channel publication beyond a pending result, dining seating, full payroll, and future demonstrations stay in the catalog browser with their status. They are not given fake operating cycles.

## Reviewer outcomes

Management can follow configuration to a completed attendance cycle.
Analysts can trace a step to a scenario identifier and an open decision.
QA can test each refusal and recovery.
Developers can see owning module, dependency, and the fact that no architecture is implied.

## Stop condition for the later build

The later prototype is ready for review only when the configuration sequence and the attendance-only cycle work end to end, inactive modules are absent from operations, and open decisions are labeled rather than settled.
