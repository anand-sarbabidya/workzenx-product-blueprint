# Stakeholder reference analysis

Date: 2026-12-23
Status: Stage 1 complete. Conditionally accepted in principle. Retained after the workspace correction.
Reference examined: [../reference-materials/OZ_Workforce_Integrated.html](../reference-materials/OZ_Workforce_Integrated.html), titled **OZ Workforce · Integration Center**.
Next document: [FOCUSED_RESEARCH_STAGE2_PLAN.md](FOCUSED_RESEARCH_STAGE2_PLAN.md)
Research baseline: [../../workzenX-research/README.md](../../workzenX-research/README.md)

## Purpose and boundary

Management supplied this HTML as a reference for product visualization, operational clarity, workflow demonstration, and communication with a development team.

This analysis records the presentation principles that make the reference understandable. It does not adopt the reference as the workzenX specification, design system, approved architecture, competitor product, or scope limit.

Sample sites, people, workflows, charges, integrations, and business rules in the reference are illustrative. They are not verified workzenX requirements.

No source code, visual asset, module list, or workflow from the reference is copied into workzenX. The Phase 0–5 workspace in `workzenX-research/`, the management visual workflow portal, and the product-direction deck remain the preserved baseline.

## What the reference actually is

The file is a self-contained browser demonstration. It opens in a back-office view on an Integration Center. A second staff view shows the same sample day from a worker or duty-manager perspective. Two sample workspaces are included:

- A hospitality workspace with front desk, housekeeping, laundry, restaurant, and engineering teams.
- A facilities workspace with site services and maintenance.

Shared screens cover shifts, attendance, assignment, checklists, notes, and activity history. Each workspace supplies its own teams, places, service steps, roles, and blocking conditions.

The demonstration states that data is fictional, changes stay in the browser, and no live system is contacted. Checkboxes stand in for external confirmations.

## 1. Information architecture and navigation

The reference uses two navigation shells over one dataset.

The back-office shell groups screens into Operations, Workforce, and Administration. Operations covers overview, work orders, room board, and communications. Workforce covers the shift planner, attendance, requests, and employees. Administration covers teams and roles, workflows, reports, activity log, integrations, and settings.

The staff shell is shorter: Today, Tasks, Schedule, Team, Inbox, Room board, Time clock, Workflows, and Workspace. Design notes sit at the bottom of that shell.

A site switcher changes the workspace. A view switch moves between back office and staff app. Mobile layouts collapse the sidebar and keep a short bottom navigation.

What makes this clear is the separation between daily work, workforce administration, and configuration. The current place is named in the header. Counts on Tasks, Inbox, Requests, and failed integration events show unfinished work without opening every record.

workzenX adoption: use an original information architecture organized around the configurable platform, the customer workspace, and role-specific operations. Keep management navigation short. Put specification records behind drill-down. Do not reuse the OZ labels, grouping, or two-shell layout as the workzenX structure.

## 2. Management systems, modules, and operational functions

The reference does not present a configurable product catalog. It presents operational functions inside a workforce workspace: work orders, room readiness, shifts, attendance, requests, messages, reports, and integrations.

Departments appear as teams. Workflow roles are separate from job titles. A person can be eligible for more than one team. Administrative access in the demonstration stays with the demo manager.

Functions are reached from the work they affect. A room card offers the services allowed by the current room state. A work order opens the current stage, checklist, owner, and next handoff.

workzenX adoption: present management systems, modules, submodules, and features as a selectable hierarchy, which the reference does not do. Within an activated workspace, show operational functions in the context of the work, not as a flat inventory on the first screen. Keep team eligibility, workflow role, and administrative authority distinct.

## 3. Workflow entry points and final outcomes

A workflow starts from a visible trigger: a new task, a room action, a linked repair, an approved request, or a simulated external event.

Each template shows its stages, the role that owns each stage, the checklist, and a completion note that states the business result. Examples of completion notes include a released room becoming available for arrival, a restaurant bill appearing on a room folio, and a repair allowing linked work to resume.

The task detail repeats the current stage, the step count, the next role, and the completion note. The primary action is disabled until the checklist, required note, assignment, and blocking conditions are satisfied.

workzenX adoption: every prioritized scenario should name its trigger, owning module, current state, and successful end condition. The completion statement should describe the business outcome, not only that a task was closed. Entry points should come from the approved workzenX workflows, not from the reference templates.

## 4. Responsibilities, actors, and roles

Each stage names one responsible role. Assignment lists only on-duty people who hold that role. The duty manager can reassign work. A worker can advance a task only when on duty and assigned, unless acting as the demo manager.

Role switching lets a reviewer see the same shift as the manager, the room attendant, the inspector, or reception. The reference design notes ask the reviewer to clean a room as one person, inspect it as another, and check the guest in as a third.

Leave and open-shift requests move from the employee to the manager. Approval changes the roster: approved leave reopens that day's shifts, and an approved open-shift request fills the slot if it is still available.

Limits of the reference: the duty manager can cover any task, and role switching is not authentication. The reference also does not separate commercial entitlement, module activation, and permission.

workzenX adoption: show the same operational process from Platform Superadmin, Tenant Superadmin, Business Administrator, manager, supervisor, employee, and approver perspectives, using roles identified by research. Keep entitlement, activation, and role permission as three separate controls. Do not copy the reference role list or the manager-can-do-everything rule.

## 5. Cross-module dependencies and handoffs

The reference shows handoffs in the work itself.

- Checkout creates a cleaning task.
- A failed room inspection sends the room back to cleaning and marks it urgent.
- A repair linked to another task holds the original task until the repair is verified.
- A room cannot be released while a repair remains open.
- Stayover service and guest requests require an occupied room.
- Turnover requires a vacant room.
- Clock-out reassigns unfinished work and requires a handover note when work remains.
- An inbound integration event can create a work order, and completion can send a return event to the source.

Linked work is visible on the blocked task. If the reviewer cannot see the linked task, the reference still shows its name and status.

workzenX adoption: show module ownership and the handoff on the operational scenario. A blocked operation should name the unfinished dependency. Use the approved dependency register and cross-module workflows in the research baseline. Do not import the reference handoff rules as workzenX rules.

## 6. Statuses, decisions, and transitions

Each workflow has named stages, such as Assigned, Cleaning, Inspection pending, Inspection passed, and Room released. The displayed status can also be Blocked, Unassigned, Paused, or Do not disturb.

Color separates completed, in progress, and held work. The stage trail marks completed stages, the current stage, and later stages. The next action names the verb and the next responsible role.

Decisions are explicit: pass or fail inspection, approve or decline a request, pause or resume, and retry or correct a failed event. A failed inspection is a return transition, not a silent edit.

workzenX adoption: use one consistent status model per workflow, drawn from the approved workflow records. Show the decision, the resulting state, and the next actor. Keep the default view to the current state and the next action. Put the full trail in the scenario detail.

## 7. Failures, exceptions, blocked operations, and recovery

The reference makes exceptions visible and recoverable.

| Situation | What the reviewer sees | Recovery shown |
| --- | --- | --- |
| Assignee off duty or unassigned | On-hold status | Reassign to an eligible on-duty person |
| Linked repair or room gate | Named block reason | Open the blocking work or the room board |
| Failed inspection or rewash | Return to an earlier stage, marked urgent | Repeat the stage |
| Pause or do not disturb | Hold reason | Resume after a note |
| Missing clock-in after shift start | Needs-attention list | Open the timecard |
| Shift conflict, leave, or wrong team | Named reason; publish is refused | Correct the shift |
| Integration payload missing a field | Failed event with the reason | Correct the sample and retry |
| Repeated event reference | Duplicate; no second record | Review the original event |
| Retry limit reached | Further retry refused | Review the sync rules |
| Paused or revoked connection | Event fails until the connection is enabled | Enable, then retry |

The back-office overview collects overdue, unassigned, owner-away, on-hold, missing clock-in, pending request, and open-shift items into one attention list, each with a direct action.

workzenX adoption: every prioritized scenario needs a failure path, a blocked reason, and a recovery action. Management should see exceptions as an operational queue. Recovery in the later prototype must be labeled as simulation.

## 8. Different business contexts

Switching from the hotel workspace to the facilities workspace keeps the shared workforce screens and replaces teams, places, workflows, roles, and seed work. The room board appears only in the hotel workspace. Hotel-only integration templates are unavailable in the facilities workspace and send the reviewer back to the hotel workspace.

The integration catalog also lists templates for laundry, food service, maintenance, HR, payroll, inventory, warehouse, manufacturing, retail, healthcare support, construction, security, and a custom service. Those catalog entries are sample connectors. Only the two workspaces are fully operated in the demonstration.

workzenX adoption: show that one tenant can run different business units, each with its own modules, workflows, and permissions, while shared services remain shared. Restaurant, hotel, software company, standalone workforce, standalone attendance, and a multi-business tenant are illustrative starting examples. Their contents must be refined by approved research. Do not treat the reference catalog industries as the workzenX industry list.

## 9. External systems and internal operations

The Integration Center explains a connection as a short journey: source event, internal work, and return to the source. The hotel example is checkout, checkout clean, and room release. The facilities example is a maintenance request and repair.

The demonstration then lets a reviewer inspect connections, field mappings, sync rules, event status, access, and a sample event format. Operating mode is Standalone, Hybrid, or Integrated. A data-ownership plan records whether Employees, Shifts, Attendance, Work orders, Inventory, Payments, and Payroll are owned by the workforce workspace, an external system, a named connection, or unused.

Event handling in the sample includes workspace match, connection state, direction scope, required fields, duplicate reference, retry limit, and a completion callback. A cleaned room can remain on hold until the simulated property system acknowledges release.

The file itself says this is a local simulation. Inventory and payments are recorded as outside the demonstration. Developer notes describe adapter, credential, retry, and reconciliation concerns as future production work.

workzenX adoption: describe integrations as functional exchanges: source, trigger, information, receiving module, validation, acknowledgement, failure, duplicate prevention, reconciliation, and system of record. Keep them separate from APIs, schemas, and deployment design. Use workzenX module names and approved integration records, not the reference connector catalog.

## 10. How the scenarios help management and developers

Management can follow one operating day: coverage, open work, room readiness, requests, and exceptions. The guided integration example shows where work starts, who performs it, and what returns to the source system. Switching user shows why the same task looks different to a manager and an employee.

Developers can open a work order and see stage, role, checklist, block, handoff, and activity. The integration event shows reference, direction, status, attempts, and the created work order. Design notes and developer notes stay behind buttons and expandable sections.

The demonstration also labels its limits: fictional data, local storage, no live integration, and role switching without authentication.

workzenX adoption: the later blueprint should let a reviewer complete a simulated scenario and see state change. Management view stays operational. Developer and QA records open on demand. Simulation limits stay visible.

## 11. How research references are connected to the design

Design notes list six public help pages and say they informed the design. The cited topics are open shifts, clock-in and breaks, assignment suitability, mobile checklists, hotel task sheets, and repair coordination. The notes also say the workflows are examples adapted to the hotel.

The references are not attached to individual stages, rules, or claims. They do not distinguish verified behavior, adapted example, and unsupported assumption. They are a reading list beside the demonstration.

workzenX adoption: attach evidence to the capability it supports, using company, product, source document, evidence claim, and canonical feature or workflow identifier from the research baseline. Show the reference on demand. Mark verified competitor behavior, proposed workzenX behavior, and unverified hypotheses separately. The reference reading list is not workzenX evidence.

## 12. Principles that apply, and principles that do not

### Applicable, with an original workzenX treatment

The stakeholder review asked that these principles remain priorities for the later prototype:

| Principle | How workzenX can use it without copying the reference |
| --- | --- |
| Clear workflow starting points and business outcomes | Define each core scenario from its trigger through the owning modules to the completed result. |
| Named actors and responsibilities | Show who acts next on every stage. |
| Operational state transitions | Show the decision, the resulting state, and the next actor. |
| Cross-module handoffs | Name the sending module, the receiving module, and the condition that releases the next step. |
| Blocking conditions and recovery paths | Display why work cannot proceed, and the action that resumes, returns, reassigns, or reconciles it. |
| Role-based perspectives | Let the reviewer see the same process as each approved role. |
| Interactive operational demonstrations | Let the reviewer advance a simulated scenario and observe the state change. |
| On-demand research references | Open source, claim, and identifier from the capability, and keep the default view operational. |
| Separate daily operations from administration | Give management a short operational path, and keep configuration and specification in their own areas. |
| Change the workspace when the business context changes | Drive the workspace from the customer's selected configuration and business unit. |
| Label demonstration limits | State that the later HTML is a functional simulation, with fictional data and no live transactions. |

### Not applicable as workzenX requirements

- The OZ Workforce name, visual identity, illustration, colors, and screen layout.
- The hotel and facilities sample workflows, room rules, charges, and staff roster.
- The integration marketplace, connector names, transports, and sample event format.
- Treating the duty manager as able to perform every task.
- Using two fixed demo workspaces in place of a solution builder.
- Presenting the reference help links as verified research.
- Treating developer notes in the file as an approved technical architecture.
- Using the reference to narrow workzenX to workforce operations or hospitality only.

## Limits of this analysis

The examination covered the reference structure, navigation, sample workflows, role behavior, blocking rules, and integration simulation, including the opening back-office screen and the staff view. It did not treat any sample behavior as market evidence.

Stage 3 competitor research and Stage 7 prototype work have not started.
