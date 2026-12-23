# Consolidated operational scenario catalog

Date: 2026-12-23
Status: Concise operational presentation for review. Not a prototype script and not approved product behavior.
Detailed steps and traceability are in [10_SCENARIO_DETAIL_AND_TRACEABILITY.md](10_SCENARIO_DETAIL_AND_TRACEABILITY.md).
Earlier journey identifiers remain the source records. This catalog does not replace them.

Provisional demonstration default, pending PX-DEC-008: the first business operation is attendance-only. That default is a planning assumption.

## Ecosystem order

The scenarios form one path. Setup scenarios create the workspace. Operating scenarios run only the modules that workspace activated. A later scenario does not require an earlier operating scenario unless its dependency says so.

| Priority | ID | Scenario | Depends on |
| --- | --- | --- | --- |
| 1 | RX-SCN-001 | SaaS configuration | Published catalog capability |
| 2 | RX-SCN-002 | Company and tenant creation | RX-SCN-001 and customer entitlement |
| 3 | RX-SCN-003 | User activation | Active administrator |
| 4 | RX-SCN-004 | Workspace template selection | Business unit ready |
| 5 | RX-SCN-005 | Management solution configuration | Template or empty start |
| 6 | RX-SCN-006 | Standalone attendance | Attendance workspace Active |
| 7 | RX-SCN-007 | Leave approval and shift replacement | Leave active. Scheduling optional |
| 8 | RX-SCN-008 | Employee task assignment and completion | Tasks active |
| 9 | RX-SCN-009 | Hotel reservation and guest arrival | Hotel workspace Active |
| 10 | RX-SCN-010 | Checkout to housekeeping and room release | In-house stay |
| 11 | RX-SCN-011 | Restaurant order to kitchen, billing, and payment | Restaurant workspace Active |
| 12 | RX-SCN-012 | Inventory consumption and replenishment | Inventory active |
| 13 | RX-SCN-013 | Maintenance request to verified restoration | Maintenance active |
| 14 | RX-SCN-014 | Project and workflow management | Work-management modules as selected |
| 15 | RX-SCN-015 | One tenant, separately configured businesses | Entitlement for each business |

## RX-SCN-001. SaaS configuration

Start: Platform Superadmin opens an unpublished catalog.
Actors: Platform Superadmin. Reviewer only if publication review is later required.
Steps: Publish management systems, module availability, feature eligibility, dependency rules, and at least one template version.
Decision: Publish or return the draft.
States: Draft to published.
Handoff: Published catalog to customer entitlement.
Exception: Draft template offered to a customer.
Recovery: Withdraw the draft. Do not create a customer workspace from it.
Outcome: A customer can be entitled from a published catalog.
Open: PX-DEC-004, MBD-007, MBD-010.

## RX-SCN-002. Company and tenant creation

Start: Customer accepted for onboarding.
Actors: Platform Superadmin, customer contact, invited administrator.
Steps: Register the customer, create the tenant, provision shared services, invite the administrator, complete the company profile, create the first business unit.
Decision: Continue setup only after the administrator is Active.
States: Customer Pending. Tenant Provisioning to Onboarding. Administrator Invited to Active.
Handoff: Platform to tenant administrator.
Exception: Invitation not accepted. Customer Disabled.
Recovery: Resend or replace the invitation. Do not activate a workspace.
Outcome: Active administrator and a business unit ready for configuration. No operational module yet.
Open: MBD-001, MBD-002, MBD-003. First-administrator bootstrap is a proposed invariant.

## RX-SCN-003. User activation

Start: Workspace needs an operator, or setup needs a second user.
Actors: Administrator, invited person.
Steps: Create the person record, invite, accept, assign tenant, business, and workspace membership, assign a role.
Decision: Role must match an activated module.
States: Invited to Active.
Handoff: Identity to the business workspace.
Exception: Invitation expired. Role points at an inactive module. User belongs to another business.
Recovery: Reinvite. Remove the invalid role. Do not grant the other business’s records.
Outcome: An Active member can perform only permitted actions.
Open: PX-DEC-001, PX-DEC-002, MBD-004.

## RX-SCN-004. Workspace template selection

Start: Business unit has a business type.
Actors: Tenant administrator or business administrator.
Steps: Preview an industry or workspace template, or choose an empty start. Record the template version on the instance.
Decision: Accept the starting selection or start empty.
States: Empty or Previewed. Not Active.
Handoff: Template preview to the solution builder.
Exception: Draft template. Template treated as already activated.
Recovery: Return to preview. Do not create operational records from preview.
Outcome: The business has a starting configuration to edit.
Open: MBD-007, MBD-010, PX-DEC-006.

## RX-SCN-005. Management solution configuration

Start: Template preview or empty start.
Actors: Tenant administrator or business administrator.
Steps: Select entitled systems, modules, and eligible submodules. Resolve dependencies. Enter master data. Set roles and policies. Pass readiness checks. Activate.
Decision: Activate only when every readiness check passes.
States: Configuring, Blocked, Ready, Active.
Handoff: Active workspace to the first operation.
Exception: Unentitled module. Missing dependency. Missing master data.
Recovery: Add the missing item or leave the workspace unactivated.
Outcome: The workspace contains only the selected, activated functionality.
Open: MBD-009, HRS-DEC-009.

## RX-SCN-006. Standalone attendance

Start: Attendance-only workspace is Active.
Actors: Employee, approving manager if approval is configured.
Steps: Authenticate, clock in, clock out, correct a blocking exception, approve the timesheet.
Decision: Approve or return time.
States: In progress, needs review, approved.
Handoff: None required.
Exception: User suspended. Attendance inactive. Unresolved exception.
Recovery: Restore access, activate the dependency, or complete the correction.
Outcome: A valid attendance cycle finishes without hospitality, restaurant, payroll, or project systems.
Open: WFM-DEC-002. Minimum employee fields are provisional.

## RX-SCN-007. Leave approval and shift replacement

Start: Employee requests leave.
Actors: Employee, leave approver, scheduling manager and replacement if scheduling is active.
Steps: Submit leave. Approve or decline. If scheduling is inactive, stop at the leave decision. If scheduling is active, record a shift decision before the plan is treated as covered. Opened shifts move to replacement.
Decision: Approve or decline. Keep, open, or cancel an overlap only when the scheduling handoff applies.
States: Pending, declined, approved, schedule decided, shift covered or still uncovered.
Handoff: MOD-032 to MOD-033 only when scheduling is active.
Exception: Overlap left undecided. Replacement ineligible.
Recovery: Decline the leave, or return the shift to uncovered and choose another person.
Outcome: Leave is decided. If a schedule exists, the published plan no longer silently depends on the absent person.
Open: WFM-DEC-004. The shift-decision rule is not approved. The prototype may show it as a configurable policy.

## RX-SCN-008. Employee task assignment and completion

Start: Authorized member creates a task.
Actors: Creator, assignee, supervisor if reassignment is needed.
Steps: Create the task, assign an eligible active member of the same business, complete the task.
Decision: Assign now or leave unassigned.
States: Open, assigned, complete.
Handoff: None required. A hotel request keeps its own ownership if tasks are used only for assignment.
Exception: Assignee outside the business. Task module inactive.
Recovery: Reassign to an eligible member.
Outcome: The work has an owner and a recorded result.
Open: MBD-004, HRS-DEC-010.

## RX-SCN-009. Hotel reservation and guest arrival

Start: Guest requests a stay, or an arrival is opened.
Actors: Reservation agent or front desk, housekeeping if readiness is required.
Steps: Find availability, create the reservation, assign a room, review readiness, check in.
Decision: Check in, wait, or record a continuation only if the property policy allows it.
States: Confirmed, assigned, ready or not ready, in house.
Handoff: Reservation to front desk. Not-ready room to housekeeping.
Exception: No availability. Required readiness unmet.
Recovery: Reassign, wait, or use the authorized continuation if that policy is selected.
Outcome: Guest is in house, or the arrival remains blocked with a named reason.
Open: HRS-DEC-001, HRS-DEC-002.

## RX-SCN-010. Checkout to housekeeping and room release

Start: In-house guest checks out.
Actors: Front desk, housekeeper, inspector if inspection is enabled.
Steps: Check out, mark the room not ready, clean, inspect if required, release only at the configured ready state.
Decision: Clean is enough, or inspection must pass.
States: Checked out, dirty, clean, inspected, ready.
Handoff: Front desk to housekeeping to room availability.
Exception: Checkout treated as release. Failed inspection.
Recovery: Return the room to cleaning. Do not offer it for arrival.
Outcome: The next arrival can use the room only after the ready-state rule is met.
Open: HRS-DEC-003.

## RX-SCN-011. Restaurant order to kitchen, billing, and payment

Start: Items are added to a check.
Actors: Server or cashier, kitchen if restaurant operations are active, guest.
Steps: Add items, hold or send, prepare fired items, review the check, take payment, close the check.
Decision: Hold or send. Pay now or keep the check open. Room charge only if the hotel rules and business boundary allow it.
States: Open, held, sent, completed, paid, closed.
Handoff: Check to kitchen. Check to payment.
Exception: Failed payment. Void after send. Room charge for an ineligible stay.
Recovery: Retry payment. Keep the check open. Use void or refund according to whether payment was captured.
Outcome: The sale is settled, or it remains visibly open.
Open: HRS-DEC-005, HRS-DEC-006, HRS-DEC-008. Tender detail remains limited.

## RX-SCN-012. Inventory consumption and replenishment

Start: Stock is used, wasted, counted, or short.
Actors: Kitchen or stock user, manager, buyer and receiver if procurement is active.
Steps: Record the movement or waste once. Count. If replenishment is needed and procurement is active, confirm a purchase order, then receive. Increase stock only on receipt.
Decision: Waste already recorded or not. Variance acceptable or not.
States: On hand, wasted, counted, ordered, received.
Handoff: Operating use to inventory. Inventory need to procurement. Receipt back to inventory.
Exception: Duplicate waste. Purchase confirmation treated as stock.
Recovery: Remove the duplicate. Receive later. Do not increase stock from the order alone.
Outcome: On-hand quantity can be explained.
Open: HRS-DEC-006, HRS-DEC-007.

## RX-SCN-013. Maintenance request to verified restoration

Start: A person reports equipment, a room, or an outlet item that cannot be used.
Actors: Requester, maintenance assignee, verifier, front desk if a room is restricted.
Steps: Open the work order, restrict the affected item if needed, complete the work, verify restoration, clear the restriction only after other commitments are checked.
Decision: Restore now, or keep the restriction.
States: Open, restricted, in repair, completed, verified, restored.
Handoff: Finding to work order. Work order to room or outlet availability.
Exception: Work marked complete while the restriction remains. Asset register inactive.
Recovery: Keep the restriction. Record asset identity on the work order if the register is absent.
Outcome: The item is usable again, or it remains visibly restricted.
Open: Restaurant equipment procedure was not examined. Hotel restoration does not equal automatic room release.

## RX-SCN-014. Project and workflow management

Start: A business creates a project, a task, or a configurable workflow.
Actors: Project owner, assignee, workflow designer, approver.
Steps: Create the project if projects are active. Assign work. If workflows are active, publish a definition and start an instance. Complete the task. Advance the instance.
Decision: Use the default task path, or a published workflow.
States: Project open. Task assigned. Workflow draft, published, instance running, instance complete.
Handoff: Definition to shared runtime. Task completion may unblock a dependent task.
Exception: Workflow module inactive. Definition changed while the instance runs. Assignee outside the project business.
Recovery: Continue with basic tasks if workflows are inactive. Keep the running instance on its started version.
Outcome: Work is completed under the configuration the business selected.
Open: MBD-006, MBD-007, PX-DEC-005.

## RX-SCN-015. One tenant, separately configured businesses

Start: One customer operates more than one business type.
Actors: Tenant administrator, each business administrator, members of each business.
Steps: Create each business unit, configure each workspace, activate only that business’s modules, complete each first operation, switch business.
Decision: Keep operations inside the current business.
States: Each workspace Active independently.
Handoff: None across businesses unless a later decision allows it.
Exception: A hotel screen shows restaurant modules from another business. A room charge crosses businesses.
Recovery: Return to the current workspace. Keep the businesses separate.
Outcome: Each business completes its own operation inside one tenant.
Open: MBD-004, MBD-005, MBD-008, MBD-009, HRS-DEC-008.

## Scenarios retained but not in the first fifteen

Attendance exception detail, payroll handoff, multi-location readiness, hotel night audit, restaurant close of day, failed inspection, and adding a module to an existing customer remain available for later demonstration. They are listed in the scope backlog.
