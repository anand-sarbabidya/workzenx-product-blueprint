# Role and permission matrix

Status: Phase 4 draft assignments. Scope, visibility, and approval authority are recorded on each assignment.

| Assignment | Role | Permission | Module | Visibility | Approval authority |
| --- | --- | --- | --- | --- | --- |
| RPA-0001 | ROLE-001 | PERM-0001 | MOD-050 | All businesses in the tenant | May approve tenant suspension |
| RPA-0002 | ROLE-001 | PERM-0002 | MOD-048 | Tenant user accounts | No approval authority |
| RPA-0003 | ROLE-001 | PERM-0009 | MOD-057 | Consolidated reports only with this grant | No approval authority |
| RPA-0004 | ROLE-002 | PERM-0003 | MOD-049 | One business | No approval authority |
| RPA-0005 | ROLE-002 | PERM-0004 | MOD-057 | One business module activation | Confirms deactivation |
| RPA-0006 | ROLE-003 | PERM-0006 | MOD-031 | Attendance records for permitted businesses | May approve corrections |
| RPA-0007 | ROLE-004 | PERM-0005 | MOD-031 | Own attendance only | No approval authority |
| RPA-0008 | ROLE-005 | PERM-0007 | MOD-023 | Tasks in permitted businesses | No approval authority |
| RPA-0009 | ROLE-006 | PERM-0008 | MOD-025 | Workflow definitions in permitted businesses | No approval authority |
| RPA-0010 | ROLE-008 | PERM-0009 | MOD-057 | Consolidated reports across granted businesses | No approval authority |
| RPA-0011 | ROLE-001 | PERM-0010 | MOD-023 | Cross-business task assignment only with grant | No approval authority |
| RPA-0012 | ROLE-007 | PERM-0014 | MOD-031 | Timesheets awaiting this approver | May approve or reject timesheets |
| RPA-0013 | ROLE-007 | PERM-0017 | MOD-025 | Workflow steps assigned to this approver | May approve or reject workflow steps |
| RPA-0014 | ROLE-007 | PERM-0013 | MOD-031 | Attendance corrections awaiting this approver | May approve or reject corrections |
| RPA-0015 | ROLE-002 | PERM-0011 | MOD-029 | Employees in the permitted business | May approve onboarding when configured |
| RPA-0016 | ROLE-002 | PERM-0012 | MOD-031 | Attendance policy for one business | No approval authority |
| RPA-0017 | ROLE-004 | PERM-0013 | MOD-031 | Own attendance corrections | No approval authority |
| RPA-0018 | ROLE-006 | PERM-0015 | MOD-025 | Workflow definitions in the permitted business | No approval authority |
| RPA-0019 | ROLE-004 | PERM-0016 | MOD-025 | Workflow steps assigned to the employee | No approval authority |
| RPA-0020 | ROLE-004 | PERM-0018 | MOD-023 | Tasks assigned to the employee | No approval authority |
| RPA-0021 | ROLE-003 | PERM-0019 | MOD-031 | Attendance reports for permitted businesses | No approval authority |
| RPA-0022 | ROLE-005 | PERM-0019 | MOD-023 | Task reports for permitted businesses | No approval authority |
| RPA-0023 | ROLE-001 | PERM-0020 | MOD-057 | Tenant entitlement records | No approval authority |
| RPA-0024 | ROLE-008 | PERM-0019 | MOD-056 | Business reports only where separately granted | No approval authority |
| RPA-0025 | ROLE-009 | PERM-0021 | MOD-024 | Projects in the permitted business | No approval authority |
| RPA-0026 | ROLE-010 | PERM-0022 | MOD-030 | Jobs and applications in the permitted business | May record hiring decision |
| RPA-0027 | ROLE-004 | PERM-0023 | MOD-032 | Own leave requests | No approval authority |
| RPA-0028 | ROLE-011 | PERM-0024 | MOD-032 | Leave requests awaiting this approver | May approve or decline leave |
| RPA-0029 | ROLE-012 | PERM-0025 | MOD-033 | Shifts in the permitted business | No approval authority |
| RPA-0030 | ROLE-013 | PERM-0026 | MOD-034 | Payroll runs for authorized locations | May complete a reviewed payroll run |
| RPA-0031 | ROLE-002 | PERM-0027 | MOD-032 | Leave policy and balances for the permitted business | No approval authority |
| RPA-0032 | ROLE-014 | PERM-0028 | MOD-030 | Applications awaiting a hiring decision in the permitted business | May record hire or no-hire |
| RPA-0033 | ROLE-002 | PERM-0025 | MOD-033 | Shift policy for the permitted business | No approval authority |
| RPA-0034 | ROLE-015 | PERM-0029 | MOD-001 | Property configuration for authorized properties | May authorize a configuration exception |
| RPA-0035 | ROLE-016 | PERM-0030 | MOD-003 | Reservations for authorized properties | No approval authority |
| RPA-0036 | ROLE-024 | PERM-0031 | MOD-002 | Room inventory and availability for authorized properties | May release an out-of-order room |
| RPA-0037 | ROLE-017 | PERM-0032 | MOD-004 | Arrivals, in-house stays, and departures for authorized properties | No approval authority |
| RPA-0038 | ROLE-018 | PERM-0033 | MOD-004 | Night-audit checks for the assigned property | May record a night-audit exception |
| RPA-0039 | ROLE-019 | PERM-0034 | MOD-004 | Own cashier shift and related payments | No approval authority |
| RPA-0040 | ROLE-019 | PERM-0035 | MOD-005 | Folios for authorized properties | No approval authority |
| RPA-0041 | ROLE-015 | PERM-0036 | MOD-005 | Refund requests awaiting approval | May approve or refuse a refund |
| RPA-0042 | ROLE-020 | PERM-0037 | MOD-006 | Housekeeping tasks for authorized properties | May release a room after required inspection |
| RPA-0043 | ROLE-021 | PERM-0037 | MOD-006 | Cleaning tasks assigned to this attendant | No approval authority |
| RPA-0044 | ROLE-022 | PERM-0038 | MOD-006 | Rooms awaiting inspection | May fail or pass an inspection |
| RPA-0045 | ROLE-023 | PERM-0039 | MOD-026 | Hotel requests for authorized properties | No approval authority |
| RPA-0046 | ROLE-015 | PERM-0040 | MOD-001 | Property reports for authorized properties | No approval authority |
| RPA-0047 | ROLE-008 | PERM-0040 | MOD-001 | Consolidated hotel reports only with this grant | No approval authority |
| RPA-0048 | ROLE-025 | PERM-0041 | MOD-027 | Work orders in authorized businesses | May defer preventive work and release a room restriction |
| RPA-0049 | ROLE-026 | PERM-0042 | MOD-027 | Work orders assigned to this technician | No approval authority |
| RPA-0050 | ROLE-027 | PERM-0043 | MOD-028 | Assets in authorized businesses | May retire an asset |
| RPA-0051 | ROLE-028 | PERM-0044 | MOD-041 | Procurement documents created for authorized businesses | No approval authority |
| RPA-0052 | ROLE-029 | PERM-0045 | MOD-041 | Procurement documents awaiting this approver | May approve or reject procurement documents |
| RPA-0053 | ROLE-030 | PERM-0046 | MOD-042 | Storerooms and stock in authorized businesses | May adjust a counted variance |
| RPA-0054 | ROLE-031 | PERM-0047 | MOD-054 | Integration requests for authorized businesses, excluding secrets | May change endpoint configuration |
| RPA-0055 | ROLE-032 | PERM-0048 | MOD-036 | Invoices and receivables in authorized businesses | No period-close authority |
| RPA-0056 | ROLE-033 | PERM-0049 | MOD-036 | Journals, actuals, and accounts in authorized businesses | No period-close authority |
| RPA-0057 | ROLE-034 | PERM-0050 | MOD-036 | Periods and close status in authorized businesses | May close or reopen an accounting period |
| RPA-0058 | ROLE-035 | PERM-0051 | MOD-037 | Own expense reports | No approval authority |
| RPA-0059 | ROLE-036 | PERM-0052 | MOD-037 | Expense reports awaiting this approver | May approve or reject expense reports |
| RPA-0060 | ROLE-037 | PERM-0053 | MOD-038 | Budgets and forecasts in authorized businesses | No approval authority over own submitted version |
| RPA-0061 | ROLE-038 | PERM-0054 | MOD-039 | Payments in authorized businesses | May void an uncaptured payment |
| RPA-0062 | ROLE-039 | PERM-0055 | MOD-039 | Held payments and risk results in authorized businesses | May release or reject a held payment and approve a refund |
| RPA-0063 | ROLE-040 | PERM-0056 | MOD-040 | Report results for authorized businesses only | May publish a business report definition |
| RPA-0064 | ROLE-041 | PERM-0057 | MOD-058 | Provider exchange status excluding secrets | May change a provider connection |
| RPA-0065 | ROLE-042 | PERM-0058 | MOD-007 | Channel publications in authorized businesses | May authorize a bulk channel update |
| RPA-0066 | ROLE-042 | PERM-0059 | MOD-008 | Widgets, websites, and booking requests in authorized businesses | May publish a booking widget |
| RPA-0067 | ROLE-043 | PERM-0060 | MOD-009 | Central reservations for authorized offices | May cancel after handoff when acting as supervisor |
| RPA-0068 | ROLE-044 | PERM-0061 | MOD-010 | Prices in authorized businesses | May approve a price set when not the uploader |
| RPA-0069 | ROLE-045 | PERM-0062 | MOD-011 | Content in authorized businesses | May publish a content version |
| RPA-0070 | ROLE-044 | PERM-0063 | MOD-012 | Market observations in authorized businesses | May close a parity review |
| RPA-0071 | ROLE-046 | PERM-0064 | MOD-013 | Profiles and pipelines in authorized businesses | May unify profiles when acting as steward |
| RPA-0072 | ROLE-047 | PERM-0065 | MOD-014 | Loyalty members in authorized businesses | May accept or reject a loyalty claim |
| RPA-0073 | ROLE-048 | PERM-0066 | MOD-015 | Guest communications in authorized businesses | May authorize a bulk guest message |
| RPA-0074 | ROLE-049 | PERM-0067 | MOD-016 | Feedback in authorized businesses | May close escalated feedback |
| RPA-0075 | ROLE-050 | PERM-0068 | MOD-017 | Restaurant service and tickets for authorized outlets | May void a sent kitchen ticket |
| RPA-0076 | ROLE-052 | PERM-0069 | MOD-018 | Checks and menu items for authorized outlets | May void an unpaid check |
| RPA-0077 | ROLE-053 | PERM-0070 | MOD-019 | Dining reservations for authorized outlets | No fee-waiver authority |
| RPA-0078 | ROLE-054 | PERM-0071 | MOD-020 | Spa appointments for authorized businesses | No approval authority |
| RPA-0079 | ROLE-055 | PERM-0072 | MOD-021 | Tee sheets for authorized courses | May move a booked tee time |
| RPA-0080 | ROLE-056 | PERM-0073 | MOD-022 | Events and opportunities for authorized businesses | May confirm an event |
| RPA-0081 | ROLE-057 | PERM-0074 | MOD-035 | Courses and assignments for authorized businesses | May waive a required course |
| RPA-0082 | ROLE-058 | PERM-0075 | MOD-043 | Memberships for authorized businesses | May suspend or reinstate a membership when acting as manager |
| RPA-0083 | ROLE-059 | PERM-0076 | MOD-044 | Parking tickets for authorized locations | May waive a parking fee when acting as supervisor |
| RPA-0084 | ROLE-060 | PERM-0077 | MOD-045 | Credentials and Wi-Fi grants for authorized businesses, excluding secrets | May revoke staff access when acting as supervisor |
| RPA-0085 | ROLE-061 | PERM-0078 | MOD-046 | Energy states and readings for authorized businesses | May record an energy override |
| RPA-0086 | ROLE-062 | PERM-0079 | MOD-047 | Guest match and exchange records for authorized businesses | May confirm a disputed match when acting as supervisor |

## Roles

- ROLE-001 Tenant administrator (tenant): Creates businesses, invitations, and tenant-level grants.
- ROLE-002 Business administrator (business): Administers one business, including module activation where entitled.
- ROLE-003 Attendance manager (business): Reviews attendance and approves corrections and timesheets for permitted businesses.
- ROLE-004 Employee (business): Clocks attendance and completes assigned tasks in permitted businesses.
- ROLE-005 Task manager (business): Assigns, reassigns, and reviews tasks in permitted businesses.
- ROLE-006 Workflow designer (business): Creates, versions, publishes, and deactivates workflows.
- ROLE-007 Approver (business): Approves or rejects assigned workflow, attendance, or task decisions.
- ROLE-008 Parent-level manager (tenant): Views authorized consolidated reports across businesses.
- ROLE-009 Project manager (business): Creates projects and assigns project members.
- ROLE-010 Recruiter (business): Posts jobs and records applications and interview outcomes.
- ROLE-011 Leave approver (business): Approves or declines leave for a permitted business.
- ROLE-012 Scheduler (business): Creates, publishes, and assigns shifts for a permitted business.
- ROLE-013 Payroll administrator (business): Runs payroll for authorized locations.
- ROLE-014 Hiring manager (business): Records the hiring decision for a permitted business.
- ROLE-015 Property manager (business): Configures a hotel property and reviews property operations.
- ROLE-016 Reservation agent (business): Searches availability and creates, changes, and cancels reservations.
- ROLE-017 Front-desk agent (business): Registers arrivals, checks guests in and out, and assigns rooms.
- ROLE-018 Night auditor (business): Runs night audit and closes the property business date.
- ROLE-019 Cashier (business): Opens and closes a cashier shift and posts folio payments.
- ROLE-020 Housekeeping supervisor (business): Assigns cleaning and releases rooms.
- ROLE-021 Room attendant (business): Completes assigned cleaning tasks.
- ROLE-022 Housekeeping inspector (business): Inspects rooms and records pass or fail.
- ROLE-023 Service coordinator (business): Records, assigns, and completes hotel service requests.
- ROLE-024 Room manager (business): Maintains room inventory, status, and restrictions.
- ROLE-025 Maintenance supervisor (business): Assigns, prioritizes, and reviews maintenance work.
- ROLE-026 Technician (business): Starts and completes assigned work orders.
- ROLE-027 Asset clerk (business): Registers and retires assets.
- ROLE-028 Buyer (business): Creates and posts procurement documents.
- ROLE-029 Procurement approver (business): Approves or rejects procurement documents.
- ROLE-030 Storekeeper (business): Maintains storerooms and stock.
- ROLE-031 Integration administrator (business): Configures endpoints and monitors exchanges.
- ROLE-032 Billing clerk (business): Creates invoices and maintains receivables.
- ROLE-033 Accountant (business): Posts journals and imports actuals.
- ROLE-034 Accounting controller (business): Closes periods and reviews accounting controls.
- ROLE-035 Expense claimant (business): Creates and submits own expense reports.
- ROLE-036 Expense approver (business): Approves or rejects expense reports.
- ROLE-037 Budget owner (business): Creates budgets and revises forecasts.
- ROLE-038 Payment cashier (business): Records payment requests and voids.
- ROLE-039 Payment reviewer (business): Reviews held payments and refunds.
- ROLE-040 Report analyst (business): Runs and defines business reports.
- ROLE-041 Payment integration administrator (business): Connects providers and reviews payment exchanges.
- ROLE-042 Distribution manager (business): Publishes channel inventory and direct-booking surfaces.
- ROLE-043 Central reservation agent (business): Creates and maintains central reservations.
- ROLE-044 Revenue manager (business): Sets and releases prices and reviews parity.
- ROLE-045 Content editor (business): Maintains and publishes hotel content.
- ROLE-046 CRM clerk (business): Maintains profiles, pipelines, and sales activity.
- ROLE-047 Loyalty clerk (business): Enrolls members and processes loyalty claims.
- ROLE-048 Guest service agent (business): Sends guest messages and maintains itineraries.
- ROLE-049 Feedback manager (business): Responds to and escalates guest feedback.
- ROLE-050 Restaurant manager (business): Opens service and reviews outlet exceptions.
- ROLE-051 Restaurant server (business): Seats tables and sends kitchen tickets.
- ROLE-052 Outlet cashier (business): Opens checks and takes outlet payment.
- ROLE-053 Dining host (business): Books and seats dining reservations.
- ROLE-054 Spa receptionist (business): Schedules spa appointments.
- ROLE-055 Golf starter (business): Books and checks in tee times.
- ROLE-056 Event manager (business): Creates events and holds function space.
- ROLE-057 Training coordinator (business): Maintains courses and assigns training.
- ROLE-058 Membership clerk (business): Enrolls and renews memberships.
- ROLE-059 Valet attendant (business): Records parking entry and exit.
- ROLE-060 Access clerk (business): Issues and revokes access credentials.
- ROLE-061 Sustainability clerk (business): Records energy overrides and sustainability readings.
- ROLE-062 Casino integration clerk (business): Matches and exchanges casino and hospitality guest references.

## Permissions

- PERM-0001 Manage tenant businesses (tenant): Create a business inside a tenant.
- PERM-0002 Invite users (tenant): Invite a user and start provisioning.
- PERM-0003 Assign business roles (business): Assign a role scoped to one business.
- PERM-0004 Activate business modules (business): Activate or deactivate an entitled module for one business.
- PERM-0005 Record own attendance (business): Clock in and clock out for the employee.
- PERM-0006 Review business attendance (business): Review and approve attendance for one business.
- PERM-0007 Manage business tasks (business): Create, assign, and report tasks in one business.
- PERM-0008 Design business workflows (business): Create and publish workflows for one business.
- PERM-0009 View consolidated reports (tenant): View authorized reports across businesses.
- PERM-0010 Assign cross-business task (tenant): Assign a task across businesses only with an explicit grant.
- PERM-0011 Administer employees (business): Create, update, onboard, and offboard employee records.
- PERM-0012 Configure attendance policy (business): Configure attendance policy for one business.
- PERM-0013 Correct attendance (business): Submit or review an attendance correction.
- PERM-0014 Approve timesheets (business): Approve or reject a timesheet.
- PERM-0015 Publish workflows (business): Publish or deactivate a workflow definition.
- PERM-0016 Execute workflow steps (business): Complete an assigned workflow step.
- PERM-0017 Approve workflow steps (business): Approve or reject a workflow approval step.
- PERM-0018 Execute assigned tasks (business): Update and complete tasks assigned to the employee.
- PERM-0019 View business reports (business): View reports for permitted businesses only.
- PERM-0020 Record module entitlement (tenant): Record customer module entitlement without setting a price.
- PERM-0021 Manage projects (business): Create projects and assign members.
- PERM-0022 Manage recruitment (business): Post jobs and record hiring decisions.
- PERM-0023 Request leave (business): Submit and cancel own leave.
- PERM-0024 Approve leave (business): Approve or decline leave.
- PERM-0025 Manage schedules (business): Publish and assign shifts.
- PERM-0026 Run payroll (business): Run payroll for authorized locations.
- PERM-0027 Configure leave policy (business): Maintain leave balances and leave policy for one business.
- PERM-0028 Record hiring decision (business): Record hire or no-hire for an application in one business.
- PERM-0029 Configure hotel property (business): Configure property settings, policies, and business date.
- PERM-0030 Manage reservations (business): Create, modify, cancel, and confirm reservations.
- PERM-0031 Manage rooms (business): Maintain inventory, availability, assignment, and restrictions.
- PERM-0032 Operate front desk (business): Check guests in and out and operate in-house stays.
- PERM-0033 Close business date (business): Run night audit and advance the business date.
- PERM-0034 Operate cashier (business): Open and close a cashier shift and post payments.
- PERM-0035 Manage folio (business): Post, adjust, and settle folio charges.
- PERM-0036 Approve refund (business): Approve or refuse a folio refund.
- PERM-0037 Manage housekeeping (business): Assign cleaning and release rooms.
- PERM-0038 Inspect rooms (business): Inspect rooms and record rework.
- PERM-0039 Manage hotel requests (business): Create, assign, and complete hotel service requests.
- PERM-0040 View hotel reports (business): View property reports and consolidated hotel reports only with a grant.
- PERM-0041 Manage maintenance (business): Create, assign, and complete maintenance work.
- PERM-0042 Execute assigned work (business): Start and complete assigned work orders.
- PERM-0043 Manage assets (business): Register, update, and retire assets.
- PERM-0044 Manage procurement (business): Create, post, and receive procurement documents.
- PERM-0045 Approve procurement (business): Approve or reject procurement documents.
- PERM-0046 Manage inventory (business): Maintain storerooms and stock.
- PERM-0047 Manage integrations (business): Configure and monitor integration exchanges.
- PERM-0048 Manage receivables (business): Create invoices, allocate receipts, and issue credit notes.
- PERM-0049 Manage journals (business): Maintain accounts, post journals, and import actuals.
- PERM-0050 Close accounting period (business): Close or reopen an accounting period.
- PERM-0051 Submit expenses (business): Create and submit own expense reports.
- PERM-0052 Approve expenses (business): Approve or reject expense reports.
- PERM-0053 Manage budgets (business): Create budget versions and revise forecasts.
- PERM-0054 Manage payments (business): Record, void, and refund business payments.
- PERM-0055 Review payment risk (business): Hold, release, or reject payments under review.
- PERM-0056 Run business reports (business): Define and run reports for authorized businesses.
- PERM-0057 Manage payment providers (business): Connect providers and review payment exchanges.
- PERM-0058 Manage channels (business): Publish and map channel inventory.
- PERM-0059 Manage direct booking (business): Publish widgets and review booking requests.
- PERM-0060 Manage central reservations (business): Create, modify, cancel, and hand off central reservations.
- PERM-0061 Manage prices (business): Set, approve, and release prices.
- PERM-0062 Manage hotel content (business): Version and distribute hotel content.
- PERM-0063 Review market rates (business): Record observations and parity reviews.
- PERM-0064 Manage CRM (business): Maintain profiles, pipelines, and activities.
- PERM-0065 Manage loyalty (business): Enroll members and decide claims.
- PERM-0066 Manage guest communication (business): Send messages, schedule wake-up calls, and maintain itineraries.
- PERM-0067 Manage guest feedback (business): Collect, respond to, and close feedback.
- PERM-0068 Manage restaurant service (business): Open service, seat tables, and send kitchen tickets.
- PERM-0069 Manage outlet checks (business): Open, pay, and void outlet checks.
- PERM-0070 Manage dining reservations (business): Book, modify, cancel, and seat dining reservations.
- PERM-0071 Manage spa appointments (business): Schedule, assign, complete, and cancel spa appointments.
- PERM-0072 Manage tee sheet (business): Book, check in, and cancel tee times.
- PERM-0073 Manage events (business): Create events, hold space, and convert opportunities.
- PERM-0074 Manage training (business): Maintain courses and record completion.
- PERM-0075 Manage membership (business): Enroll, renew, suspend, and check membership access.
- PERM-0076 Manage parking (business): Record parking entry, payment, and exit.
- PERM-0077 Manage guest access (business): Issue, grant, and revoke guest technology access.
- PERM-0078 Manage sustainability records (business): Control energy modes and record sustainability readings.
- PERM-0079 Manage casino hospitality exchange (business): Match and exchange casino and hospitality guest references.
