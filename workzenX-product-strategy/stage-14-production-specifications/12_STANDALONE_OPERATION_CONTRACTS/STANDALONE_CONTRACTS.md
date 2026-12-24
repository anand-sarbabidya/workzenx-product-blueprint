# Standalone operation contracts

Date: 2026-12-24
A customer is not required to buy an unrelated management system where a fallback exists.

## MOD-025 Configurable workflow management

- Minimum master data: Workflow definition, published version, template.
- Required shared services: MOD-051 runtime, identity, roles, audit.
- Functional dependencies: DEP-0010 depends on MOD-051, DEP-0022 depends on MOD-048, DEP-0023 depends on MOD-049, DEP-0024 depends on MOD-050
- Optional integration behavior: Optional for task management. Required when a business chooses configurable workflow management.
- Local record fallback: A failed publication leaves the previous published version current.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A draft workflow cannot start an instance. A later publication does not change a running instance's version.

## MOD-048 Identity and access

- Minimum master data: User account, invitation, session, registered device. Lifecycle: created, invited, active, invitation expired, recovery, locked, suspended, deactivated.
- Required shared services: Audit, notifications, tenant context.
- Functional dependencies: shared platform context
- Optional integration behavior: Identity is a shared service. It can be provisioned before any business module is activated. It does not by itself activate a business module.
- Local record fallback: A repeated invitation with the same idempotency key and email returns the original invitation. A failed invitation email does not activate the user.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused.

## MOD-049 Roles and permissions

- Minimum master data: Role, permission grant, scope grant. Grant lifecycle: active, revoked.
- Required shared services: Identity, tenant and business context, audit.
- Functional dependencies: DEP-0012 depends on MOD-050
- Optional integration behavior: Required by every activated module. Not a separately operated customer product.
- Local record fallback: An unauthorized grant is refused and audited. The previous grant set stays unchanged.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action.

## MOD-050 Tenant and organization structure

- Minimum master data: Tenant, company, site, location, business, membership. Tenant lifecycle: provisioned, active, suspended, closed.
- Required shared services: Identity, roles, audit, configuration.
- Functional dependencies: shared platform context
- Optional integration behavior: Organization context is required before a business module operates. A customer is not required to activate unused industry modules.
- Local record fallback: Duplicate site code is refused and creates no second site. A failed membership grant leaves the previous membership unchanged.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business.

## MOD-051 Shared workflow execution service

- Minimum master data: Workflow instance, step, approval decision. Instance lifecycle: running, waiting, complete, cancelled.
- Required shared services: Identity, roles, audit, notifications.
- Functional dependencies: shared platform context
- Optional integration behavior: Shared runtime. Required by MOD-025. Optional for MOD-023 under DEP-0009.
- Local record fallback: A failed step leaves the instance in the last committed state. Notification failure does not reverse a committed decision.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A running instance continues on the version it started with after a later publication. An approver cannot use execution permission as approval authority.

## MOD-052 Notifications

- Minimum master data: Notification, delivery attempt. States: queued, delivered, failed, retrying.
- Required shared services: Identity, business context, audit.
- Functional dependencies: shared platform context
- Optional integration behavior: Shared service. Business records remain if delivery fails.
- Local record fallback: Retry the failed delivery. Do not create a second business transaction.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A committed clock event remains committed if the notice fails. The failed notice is retryable.

## MOD-053 Audit and change history

- Minimum master data: Audit event. Append-only.
- Required shared services: Identity, business context.
- Functional dependencies: shared platform context
- Optional integration behavior: Required shared service for approvals and operational changes.
- Local record fallback: Audit write failure blocks an approval that requires audit. Other transactions follow their module rule.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events.

## MOD-054 Integration and API gateway

- Minimum master data: Integration connection, field map, webhook endpoint, delivery attempt.
- Required shared services: Tenant context, audit, notifications of failure.
- Functional dependencies: DEP-0063 depends on MOD-050
- Optional integration behavior: A business module keeps a local pending record when the external system is absent.
- Local record fallback: Transient failure retries. Exhausted retries move to dead-letter. The local business state is not rewritten as success.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret.

## MOD-055 Data import and export

- Minimum master data: Import job, row result, export job.
- Required shared services: Identity, business context, audit.
- Functional dependencies: shared platform context
- Optional integration behavior: Import is a fallback for standalone setup. It does not require purchase of an unrelated module.
- Local record fallback: A failed job leaves previously committed rows as recorded in the result. Retry uses the job identifier.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A row with an invalid reference is reported and not saved. Manual entry still works if import is unavailable.

## MOD-056 Reporting services

- Minimum master data: Report definition, scoped result, export job.
- Required shared services: Business context, audit for export.
- Functional dependencies: shared platform context
- Optional integration behavior: Each operational module can show its own list if the reporting service is unavailable.
- Local record fallback: A failed report leaves source records unchanged and can be retried.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number.

## MOD-057 Master data and configuration

- Minimum master data: Catalog item, entitlement, module activation, workspace configuration.
- Required shared services: Tenant context, roles, audit.
- Functional dependencies: shared platform context
- Optional integration behavior: Attendance can be activated without payroll. A customer is not forced to buy an unrelated module.
- Local record fallback: A failed activation leaves the previous activation set unchanged. Two publishers of the same item conflict.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll.

## MOD-058 Payment integration service

- Minimum master data: Provider request, provider result.
- Required shared services: MOD-039 payment record, audit, integration controls.
- Functional dependencies: DEP-0070 depends on MOD-039
- Optional integration behavior: Requires a business payment record. Folio and outlet payment can record tender locally when this service is inactive.
- Local record fallback: A duplicate provider request with the same idempotency key returns the original result. Failure is recorded and does not invent settlement.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A missing business payment refuses the provider request. A failure does not mark the payment captured.

## MOD-059 Localization and mobile access

- Minimum master data: Locale preference, mobile device registration reference.
- Required shared services: Identity, business context.
- Functional dependencies: shared platform context
- Optional integration behavior: Web operation remains available when mobile access is not used.
- Local record fallback: Conflict shows that the record changed and refreshes server state before retry.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: An unsupported action is refused while offline. A revoked permission fails at sync.

## MOD-023 Task management

- Minimum master data: Task, assignment, checklist item, comment, attachment, dependency. States: open, assigned, in progress, complete, verification pending, verified, reopened.
- Required shared services: Identity, roles, business context, activation, notifications, audit, reporting.
- Functional dependencies: DEP-0006 depends on MOD-048, DEP-0007 depends on MOD-049, DEP-0008 depends on MOD-050, DEP-0009 depends on MOD-025, DEP-0018 depends on MOD-052, DEP-0019 depends on MOD-053, DEP-0020 depends on MOD-055, DEP-0021 depends on MOD-057
- Optional integration behavior: Tasks operate without attendance, hotel, payroll, or workflow modules. A minimum assignee identity is required. HRM purchase is not required.
- Local record fallback: Completion is blocked if audit cannot be recorded. Import failure allows manual creation. Notification failure keeps the task change and retries.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Completion with a failed required checklist item is refused. An out-of-scope assignee is refused. Duplicate create with the same idempotency key creates one task.

## MOD-024 Project management

- Minimum master data: Project, project member, minimum work record. States: active, complete, reopened.
- Required shared services: Identity, business context, audit.
- Functional dependencies: DEP-0025 depends on MOD-048, DEP-0026 depends on MOD-050, DEP-0027 depends on MOD-023
- Optional integration behavior: If task management is absent, the project keeps a minimum work record. DEP-0027. Attendance and hotel modules are not required.
- Local record fallback: A failed completion leaves the project active.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A project with an unverified task cannot be completed. A person outside the business cannot be added.

## MOD-029 Human resource and employee management

- Minimum master data: Employee. Status: pending, active, on leave, suspended, terminated.
- Required shared services: Organization context, audit, import.
- Functional dependencies: DEP-0011 depends on MOD-050
- Optional integration behavior: Attendance and leave may use a minimum employee record when this module is absent. This module itself needs business context.
- Local record fallback: A duplicate employee number is refused. A failed import row is reported and not saved.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Termination before hire is refused. A manager cycle is refused. Creating a user does not by itself create an employee.

## MOD-030 Recruitment

- Minimum master data: Job, application. States: applied, interviewing, offered, hired, rejected.
- Required shared services: Business context, audit, notifications.
- Functional dependencies: DEP-0028 depends on MOD-050, DEP-0029 depends on MOD-029
- Optional integration behavior: After hire, a minimum employee record can be created if HR is absent. DEP-0029.
- Local record fallback: A failed hire leaves the application in its prior status.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A hire does not activate a user account. A rejected application is not hired by an ordinary edit.

## MOD-031 Attendance and time management

- Minimum master data: Minimum employee record when HR is absent, clock event, correction, timesheet. Sequence: clocked out, clocked in, on break, clocked out.
- Required shared services: Identity, roles, business context, activation, notifications, audit, import, reporting.
- Functional dependencies: DEP-0001 depends on MOD-048, DEP-0002 depends on MOD-049, DEP-0003 depends on MOD-050, DEP-0004 depends on MOD-057, DEP-0005 depends on MOD-029, DEP-0013 depends on MOD-052, DEP-0014 depends on MOD-053, DEP-0015 depends on MOD-055, DEP-0016 depends on MOD-056, DEP-0017 depends on MOD-059
- Optional integration behavior: Attendance operates without payroll, scheduling, tasks, or hotel modules. Minimum employee record is required when HR is absent. FEAT-00196. Manual entry remains if import is unavailable.
- Local record fallback: Duplicate clock retry with the same idempotency key creates one event. Rejected correction leaves the original event unchanged. Approval is refused if audit cannot be recorded.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive.

## MOD-032 Leave management

- Minimum master data: Leave request, balance. States: pending, approved, declined, cancelled.
- Required shared services: Minimum employee identity, audit, notifications.
- Functional dependencies: DEP-0030 depends on MOD-029, DEP-0031 depends on MOD-034, DEP-0032 depends on MOD-033
- Optional integration behavior: Leave operates without payroll. Approved leave remains stored when scheduling is absent. DEP-0031 and DEP-0032.
- Local record fallback: A declined request leaves the balance unchanged.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Leave can be requested and approved with payroll inactive. An overlapping replacement of an approved request is refused.

## MOD-033 Workforce scheduling

- Minimum master data: Shift, assignment, draft recommendation. States: draft, published.
- Required shared services: Business context, minimum employee identity, audit.
- Functional dependencies: DEP-0033 depends on MOD-050, DEP-0034 depends on MOD-032
- Optional integration behavior: Scheduling is optional for attendance and leave. DEP-0034.
- Local record fallback: A failed publication leaves the previous published schedule.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A draft recommendation is not visible as the published schedule. An overlapping publish is refused.

## MOD-034 Payroll management

- Minimum master data: Payroll run, time handoff. States: draft, blocked, handed off.
- Required shared services: Import, approved time when attendance is active, localization placeholder.
- Functional dependencies: DEP-0035 depends on MOD-055, DEP-0036 depends on MOD-032, DEP-0037 depends on MOD-031, DEP-0038 depends on MOD-059
- Optional integration behavior: Payroll is decision-blocked. Standalone attendance does not require payroll.
- Local record fallback: A refused run creates no pay result. A duplicate handoff is refused.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A request to calculate tax without a jurisdiction rule is refused. A second handoff is refused.

## MOD-035 Learning management

- Minimum master data: Course, assignment. States: assigned, complete, overdue.
- Required shared services: Business context, audit.
- Functional dependencies: DEP-0089 depends on MOD-023
- Optional integration behavior: Training may use a local learner reference if tasks are absent. DEP-0089.
- Local record fallback: A failed completion leaves the assignment open.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Completion without an assignment is refused. Overdue work remains visible.

## MOD-001 Hotel property management

- Minimum master data: Property, accommodation type, business date, property policy.
- Required shared services: Business context, activation of lodging modules, audit.
- Functional dependencies: DEP-0039 depends on MOD-003, DEP-0040 depends on MOD-002, DEP-0041 depends on MOD-004, DEP-0042 depends on MOD-005, DEP-0043 depends on MOD-006
- Optional integration behavior: Hotel property management coordinates activated lodging modules. It does not require unused distribution modules.
- Local record fallback: A missing activated module is reported. The property record is not used to invent that module's state.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A property can be configured without activating channel management. An action that needs an inactive lodging module is refused.

## MOD-002 Room management

- Minimum master data: Room, room type, assignment, restriction. Status includes ready, occupied, dirty, clean, inspected, restricted, out of service.
- Required shared services: Property context, audit.
- Functional dependencies: DEP-0056 depends on MOD-050
- Optional integration behavior: Room management needs property context. Housekeeping may keep a minimum room list if this module is absent. DEP-0052.
- Local record fallback: A refused assignment leaves the previous room assignment unchanged.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A restricted room is not assigned as ready. Availability reporting does not treat a physical room as sellable when it is restricted.

## MOD-003 Reservation management

- Minimum master data: Reservation. States: confirmed, cancelled, no-show, waitlisted.
- Required shared services: Business context, optional room availability, audit.
- Functional dependencies: DEP-0044 depends on MOD-002
- Optional integration behavior: A local availability view is used when room management is absent. DEP-0044.
- Local record fallback: A refused create stores no reservation.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A reservation without dates is refused. A cancelled reservation cannot be checked in.

## MOD-004 Front desk and night audit

- Minimum master data: Stay. States: expected, queued, in-house, checked-out.
- Required shared services: Reservation context, room context, audit.
- Functional dependencies: DEP-0045 depends on MOD-003, DEP-0046 depends on MOD-002, DEP-0047 depends on MOD-005
- Optional integration behavior: Check-in requires reservation and room context. DEP-0045 and DEP-0046. Folio is optional at checkout.
- Local record fallback: A refused check-in leaves the reservation confirmed and the room unoccupied.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Checkout leaves the room dirty. A check-in without a reservation is refused.

## MOD-005 Guest folio and billing

- Minimum master data: Folio, charge, payment posting. States: open, settled, reopened.
- Required shared services: Stay context, optional payment record, audit.
- Functional dependencies: DEP-0048 depends on MOD-004, DEP-0049 depends on MOD-036, DEP-0050 depends on MOD-039, DEP-0051 depends on MOD-058
- Optional integration behavior: Folio requires a stay. Accounting and payment execution are optional. DEP-0049 through DEP-0051.
- Local record fallback: A refused posting leaves the folio balance unchanged.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Opening a folio without a stay is refused. A tax calculation without a jurisdiction rule is refused.

## MOD-006 Housekeeping management

- Minimum master data: Cleaning assignment, inspection, lost-and-found item. Assignment states: assigned, accepted, in progress, pending inspection, rework, inspection passed.
- Required shared services: Minimum room list, audit, optional facility referral.
- Functional dependencies: DEP-0052 depends on MOD-002, DEP-0053 depends on MOD-027
- Optional integration behavior: Housekeeping may use a minimum room list. Maintenance referral can be stored locally. DEP-0052 and DEP-0053. Hotel PMS synchronization is optional.
- Local record fallback: Cleaning can still submit if the facility request service is unavailable. The issue remains visible. A failed handoff does not mark the room ready.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released.

## MOD-017 Restaurant management

- Minimum master data: Service period, table, kitchen ticket. Ticket states: sent, prepared.
- Required shared services: Business context, optional POS check, audit.
- Functional dependencies: DEP-0083 depends on MOD-018, DEP-0095 depends on MOD-050
- Optional integration behavior: Restaurant service needs business context. DEP-0095. Settlement may remain pending.
- Local record fallback: A refused prepare leaves the ticket sent.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Preparing an unsent ticket is refused.

## MOD-018 Point of sale

- Minimum master data: Menu item, check, check line, local payment. Check states: open, sent, prepared, payment-failed, paid, closed. Day states: open, closed.
- Required shared services: Business context, optional payment management, audit.
- Functional dependencies: DEP-0084 depends on MOD-039
- Optional integration behavior: POS can record local payment. Payment provider is optional.
- Local record fallback: A failed payment leaves the check unpaid. The check is not closed.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Unpaid close is refused. A new check after day close is refused. A failed payment does not close the check.

## MOD-019 Dining reservations

- Minimum master data: Dining reservation. States: booked, seated, cancelled, no-show.
- Required shared services: Business context, audit.
- Functional dependencies: DEP-0085 depends on MOD-017
- Optional integration behavior: Dining reservations can operate without restaurant table management.
- Local record fallback: A refused seat leaves the reservation booked.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Seating a cancelled reservation is refused.

## MOD-026 Hotel service requests

- Minimum master data: Hotel request. States: open, assigned, complete, escalated.
- Required shared services: Property context, optional task record, audit.
- Functional dependencies: DEP-0054 depends on MOD-023, DEP-0055 depends on MOD-050
- Optional integration behavior: Hotel requests need property context. Task management and facility management are optional.
- Local record fallback: Referral failure leaves the hotel request open.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A facility work order identifier is not used as the hotel request. Completion without assignment is refused.

## MOD-027 Maintenance management and CMMS

- Minimum master data: Service request, work order, time log, parts row. Request states: submitted, triaged, rejected, converted. Work order states: assigned, in progress, on hold, complete, verification passed, rework, closed.
- Required shared services: Site and location, audit, optional asset and stock.
- Functional dependencies: DEP-0057 depends on MOD-006, DEP-0058 depends on MOD-028, DEP-0059 depends on MOD-042, DEP-0060 depends on MOD-002
- Optional integration behavior: Maintenance accepts a direct request. Asset and stock links are optional. DEP-0057 through DEP-0060.
- Local record fallback: A failed verification leaves the work order complete and unverified. Stock is unchanged when inventory is absent.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204.

## MOD-028 Asset management

- Minimum master data: Asset, meter reading, document reference. States: active, retired.
- Required shared services: Business context, audit.
- Functional dependencies: DEP-0064 depends on MOD-050
- Optional integration behavior: A work order may record an asset identity when the asset register is absent. DEP-0058.
- Local record fallback: A failed scan creates no work-order change.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A retired asset is refused on a new work order. A scan outside the site is refused.

## MOD-013 Customer relationship management

- Minimum master data: Customer profile, opportunity, activity. Profile states: active, duplicate-review, archived.
- Required shared services: Business context, audit.
- Functional dependencies: DEP-0079 depends on MOD-050
- Optional integration behavior: CRM needs business context. Reservations and dining may store a local guest name.
- Local record fallback: A refused merge leaves both profiles unchanged.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A silent merge is refused. A profile cannot be created without business context.

## MOD-014 Loyalty and rewards

- Minimum master data: Member, points entry, award. States: enrolled, suspended.
- Required shared services: Optional CRM profile, audit.
- Functional dependencies: DEP-0080 depends on MOD-013
- Optional integration behavior: Loyalty can enroll without CRM.
- Local record fallback: A refused redemption leaves the points balance unchanged.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: An unaccepted award cannot be redeemed.

## MOD-036 Accounting management

- Minimum master data: Account, journal, receivable, payable, period. Period states: open, closed.
- Required shared services: Business context, optional folio reference, audit.
- Functional dependencies: DEP-0065 depends on MOD-050, DEP-0066 depends on MOD-005
- Optional integration behavior: Accounting needs business context. An invoice can be created without a folio reference. DEP-0066.
- Local record fallback: A refused journal posts nothing.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: An unbalanced journal is refused. A closed period rejects a new posting.

## MOD-037 Expense management

- Minimum master data: Expense report, line, receipt reference. States: draft, submitted, approved, rejected, ready-for-reimbursement.
- Required shared services: Optional task reference, audit.
- Functional dependencies: DEP-0067 depends on MOD-023
- Optional integration behavior: Expense reports operate without accounting. Accounting posting is optional.
- Local record fallback: A rejected report does not become ready for reimbursement.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A report with no lines cannot be approved.

## MOD-038 Budgeting and forecasting

- Minimum master data: Budget version, forecast. States: draft, approved, superseded.
- Required shared services: Optional accounting actuals, audit.
- Functional dependencies: DEP-0068 depends on MOD-036
- Optional integration behavior: A budget can be stored without accounting actuals. Variance is reported as unavailable.
- Local record fallback: A refused approval leaves the previous approved version active.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A draft budget is not used as the active budget. Variance without actuals is shown as unavailable.

## MOD-039 Payment management

- Minimum master data: Business payment. States: pending, captured, failed, refunded, voided, held.
- Required shared services: Optional provider service, audit.
- Functional dependencies: DEP-0069 depends on MOD-058, DEP-0072 depends on MOD-005
- Optional integration behavior: Business payment can be recorded locally. Provider execution is separate. DEP-0084.
- Local record fallback: A missing provider result leaves the payment pending or failed. It is not marked captured.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A payment is not captured without a provider result when provider execution is required. A refund above the captured amount is refused.

## MOD-040 Business intelligence

- Minimum master data: Report definition, schedule, visibility grant.
- Required shared services: Business context, reporting data, audit.
- Functional dependencies: DEP-0071 depends on MOD-050
- Optional integration behavior: Operational lists remain available if business intelligence is absent.
- Local record fallback: A failed scheduled delivery does not change source records.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A viewer without the visibility grant cannot open the report.

## MOD-041 Procurement management

- Minimum master data: Supplier, requisition, purchase order, receipt. States: requested, confirmed, approved, received, rejected.
- Required shared services: Business context, optional inventory, audit.
- Functional dependencies: DEP-0061 depends on MOD-042
- Optional integration behavior: Procurement can receive goods without inventory. Stock does not change in that path.
- Local record fallback: A refused receipt leaves stock and order status unchanged.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Confirmation does not change stock. A second full receipt is refused.

## MOD-042 Inventory and warehouse management

- Minimum master data: Storeroom, stock balance, movement, count. Count may record a variance.
- Required shared services: Business context, audit.
- Functional dependencies: DEP-0062 depends on MOD-050
- Optional integration behavior: Inventory needs business context and a storeroom. Procurement is optional.
- Local record fallback: A refused movement leaves the prior quantity.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A duplicate consumption of the same source document is refused. A count variance is recorded without deleting the prior quantity.

## MOD-007 Channel management

- Minimum master data: Channel product map, publication. States: pending, published, failed.
- Required shared services: Optional integration gateway, room availability, audit.
- Functional dependencies: DEP-0073 depends on MOD-054
- Optional integration behavior: Channel management is optional for a hotel stay.
- Local record fallback: Failure does not change the local availability record to published.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A failed publication is not shown as published.

## MOD-008 Direct booking

- Minimum master data: Booking request. States: requested, accepted, rejected.
- Required shared services: Optional reservation module, audit.
- Functional dependencies: DEP-0074 depends on MOD-003
- Optional integration behavior: Direct booking can record a request. Confirmation requires reservation intake.
- Local record fallback: A failed handoff leaves the request pending.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Submitting the form does not confirm a reservation.

## MOD-009 Central reservations

- Minimum master data: Central reservation. States: open, handed-off, cancelled.
- Required shared services: Optional property reservation module, audit.
- Functional dependencies: DEP-0075 depends on MOD-003
- Optional integration behavior: Central reservations can be held without property reservation management.
- Local record fallback: A failed handoff leaves the reservation open at the central office.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Handoff without a destination is refused.

## MOD-010 Revenue management

- Minimum master data: Price set. States: draft, approved, released.
- Required shared services: Optional channel management, audit.
- Functional dependencies: DEP-0076 depends on MOD-007
- Optional integration behavior: Prices can be released locally.
- Local record fallback: A refused release leaves prices unreleased.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Release before approval is refused.

## MOD-011 Hotel content management

- Minimum master data: Content version, media reference. States: draft, published.
- Required shared services: Audit.
- Functional dependencies: DEP-0077 depends on MOD-008
- Optional integration behavior: Content management does not require direct booking.
- Local record fallback: A refused publish leaves the draft.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: An empty version cannot be published.

## MOD-012 Market intelligence and rate parity

- Minimum master data: Observation, parity review. States: open, closed.
- Required shared services: Optional revenue prices, audit.
- Functional dependencies: DEP-0078 depends on MOD-010
- Optional integration behavior: An observation can be recorded without own-rate comparison.
- Local record fallback: A refused close leaves the review open.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A review with no observation cannot be closed.

## MOD-015 Guest communication and concierge

- Minimum master data: Message, wake-up call. States: scheduled, delivered, cancelled, failed.
- Required shared services: Optional reservation contact, notifications, audit.
- Functional dependencies: DEP-0081 depends on MOD-003
- Optional integration behavior: Communication can store its own guest contact.
- Local record fallback: A failed delivery stays failed and can be retried.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A cancelled wake-up call is not delivered.

## MOD-016 Reputation and guest feedback

- Minimum master data: Feedback item. States: received, responded, escalated, closed.
- Required shared services: Optional CRM, audit.
- Functional dependencies: DEP-0082 depends on MOD-013
- Optional integration behavior: Feedback does not require CRM.
- Local record fallback: A refused close leaves the item open.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: An unreviewed item cannot be closed.

## MOD-020 Spa and wellness

- Minimum master data: Appointment. States: scheduled, completed, cancelled.
- Required shared services: Optional CRM name, audit.
- Functional dependencies: DEP-0086 depends on MOD-013
- Optional integration behavior: Spa scheduling can store a local guest name.
- Local record fallback: A refused completion leaves the appointment scheduled.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A cancelled appointment cannot be completed.

## MOD-021 Golf and recreation

- Minimum master data: Tee time. States: booked, checked-in, cancelled.
- Required shared services: Optional membership, audit.
- Functional dependencies: DEP-0087 depends on MOD-043
- Optional integration behavior: Golf booking does not require membership.
- Local record fallback: A refused check-in leaves the tee time booked.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A cancelled tee time cannot be checked in.

## MOD-022 Sales and event management

- Minimum master data: Event, opportunity. States: hold, confirmed, cancelled.
- Required shared services: Optional CRM contact, audit.
- Functional dependencies: DEP-0088 depends on MOD-013
- Optional integration behavior: An event can store its own contact.
- Local record fallback: A refused confirmation leaves the hold.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: An event without a date cannot be confirmed.

## MOD-043 Membership and club management

- Minimum master data: Membership. States: active, suspended, expired.
- Required shared services: Optional payment, audit.
- Functional dependencies: DEP-0090 depends on MOD-039
- Optional integration behavior: Membership does not require payment management.
- Local record fallback: A failed access check does not change membership status.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A suspended membership fails access.

## MOD-044 Parking and valet

- Minimum master data: Parking ticket. States: open, paid, exited.
- Required shared services: Optional payment, audit.
- Functional dependencies: DEP-0091 depends on MOD-039
- Optional integration behavior: Parking can record payment on the ticket.
- Local record fallback: A refused exit leaves the ticket open.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: Exit without entry is refused.

## MOD-045 Guest technology and access

- Minimum master data: Credential, Wi-Fi grant. States: issued, revoked, ended.
- Required shared services: Optional room reference, audit.
- Functional dependencies: DEP-0092 depends on MOD-002
- Optional integration behavior: Access can use a local room or door reference.
- Local record fallback: A failed issue creates no active credential.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A revoked credential fails the next check.

## MOD-046 Sustainability and energy

- Minimum master data: Override, reading. Reading states: recorded, corrected.
- Required shared services: Optional room or meter reference, audit.
- Functional dependencies: DEP-0093 depends on MOD-002
- Optional integration behavior: Readings can use a local meter reference.
- Local record fallback: A refused correction leaves the original reading unchanged.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A correction keeps the original reading.

## MOD-047 Casino hospitality integration

- Minimum master data: Match attempt. States: matched, failed.
- Required shared services: Optional CRM, audit.
- Functional dependencies: DEP-0094 depends on MOD-013
- Optional integration behavior: Matching can use a local hospitality guest reference.
- Local record fallback: A failed match is recorded and profiles stay separate.
- Activation prerequisites: entitlement, active administrator, business context, mandatory dependencies.
- Completion criteria: A failed match does not merge profiles.
