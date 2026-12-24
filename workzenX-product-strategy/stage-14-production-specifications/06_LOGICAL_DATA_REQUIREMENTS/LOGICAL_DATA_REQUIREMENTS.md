# Logical data requirements

Date: 2026-12-24
Status: Functional data requirements for review. Not a physical database schema.
Prior draft reused: workzenX-product-strategy/advanced-research/05_LOGICAL_DATA_REQUIREMENTS.md.

## MOD-025 Configurable workflow management

- Entity meaning: Workflow definition, published version, template.
- Ownership: MOD-025. Owns workflow definitions and versions. Runtime execution belongs to MOD-051.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Optional for task management. Required when a business chooses configurable workflow management.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving.
- Reference data: only active, in-scope references are accepted.
- Validation: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: Definition: draft, published, deactivated. Version is immutable after publication.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-048 Identity and access

- Entity meaning: User account, invitation, session, registered device. Lifecycle: created, invited, active, invitation expired, recovery, locked, suspended, deactivated.
- Ownership: MOD-048. Owns user accounts, invitations, sessions, and registered devices. Does not own employee records, roles, or business membership decisions.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Identity is a shared service. It can be provisioned before any business module is activated. It does not by itself activate a business module.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension.
- Reference data: only active, in-scope references are accepted.
- Validation: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: created -> invited -> active. Suspension and deactivation are explicit actions. Session revocation follows suspension, deactivation, credential reset, and lost-device handling.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-049 Roles and permissions

- Entity meaning: Role, permission grant, scope grant. Grant lifecycle: active, revoked.
- Ownership: MOD-049. Owns roles, permission grants, and scope grants. Does not own the operational record being authorized.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Required by every activated module. Not a separately operated customer product.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open.
- Reference data: only active, in-scope references are accepted.
- Validation: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: Grant active or revoked. Stale grant version returns a conflict.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-050 Tenant and organization structure

- Entity meaning: Tenant, company, site, location, business, membership. Tenant lifecycle: provisioned, active, suspended, closed.
- Ownership: MOD-050. Owns organization records and membership. Does not own module catalogs or operational transactions.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Organization context is required before a business module operates. A customer is not required to activate unused industry modules.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit.
- Reference data: only active, in-scope references are accepted.
- Validation: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-051 Shared workflow execution service

- Entity meaning: Workflow instance, step, approval decision. Instance lifecycle: running, waiting, complete, cancelled.
- Ownership: MOD-051. Owns runtime instances and step state. Workflow design and publication belong to MOD-025.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Shared runtime. Required by MOD-025. Optional for MOD-023 under DEP-0009.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Transitions use explicit actions and the current state. An invalid state returns a conflict. Approval and execution are different authorities.
- Reference data: only active, in-scope references are accepted.
- Validation: Transitions use explicit actions and the current state. An invalid state returns a conflict. Approval and execution are different authorities.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: Instance running, waiting for approval, complete. Definition states are owned by MOD-025.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-052 Notifications

- Entity meaning: Notification, delivery attempt. States: queued, delivered, failed, retrying.
- Ownership: MOD-052. Owns notice queue and delivery attempts. Does not own the business record that caused the notice.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Shared service. Business records remain if delivery fails.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A notice is queued only after the business transaction commits. Delivery failure does not reverse that transaction. A notice cannot be addressed outside the recipient's business without a grant.
- Reference data: only active, in-scope references are accepted.
- Validation: A notice is queued only after the business transaction commits. Delivery failure does not reverse that transaction. A notice cannot be addressed outside the recipient's business without a grant.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: queued -> delivered, or queued -> failed -> retrying.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-053 Audit and change history

- Entity meaning: Audit event. Append-only.
- Ownership: MOD-053. Owns audit events, denied-action records, and security events. Does not change the source record.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Required shared service for approvals and operational changes.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail.
- Reference data: only active, in-scope references are accepted.
- Validation: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: Recorded. No edit transition.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-054 Integration and API gateway

- Entity meaning: Integration connection, field map, webhook endpoint, delivery attempt.
- Ownership: MOD-054. Owns connections, mappings, webhook endpoints, delivery attempts, and dead-letter items. Does not own the business record being exchanged.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: A business module keeps a local pending record when the external system is absent.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier.
- Reference data: only active, in-scope references are accepted.
- Validation: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: Connection: draft, tested, enabled, failed. Delivery: pending, delivered, retrying, dead-letter.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-055 Data import and export

- Entity meaning: Import job, row result, export job.
- Ownership: MOD-055. Owns import and export jobs. The destination module owns the created records.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Import is a fallback for standalone setup. It does not require purchase of an unrelated module.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Each row is validated against the destination rules. A failed row is reported and is not saved as a partial unauthorized record. Export cannot widen the caller's scope.
- Reference data: only active, in-scope references are accepted.
- Validation: Each row is validated against the destination rules. A failed row is reported and is not saved as a partial unauthorized record. Export cannot widen the caller's scope.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: queued, completed, completed-with-errors, failed.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-056 Reporting services

- Entity meaning: Report definition, scoped result, export job.
- Ownership: MOD-056. Owns report definitions and export jobs. Does not change source records.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Each operational module can show its own list if the reporting service is unavailable.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006.
- Reference data: only active, in-scope references are accepted.
- Validation: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: requested, ready, failed.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-057 Master data and configuration

- Entity meaning: Catalog item, entitlement, module activation, workspace configuration.
- Ownership: MOD-057. Owns catalog publication, entitlement, activation, and configuration classification. Does not own operational transactions.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Attendance can be activated without payroll. A customer is not forced to buy an unrelated module.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set.
- Reference data: only active, in-scope references are accepted.
- Validation: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: Catalog: draft, published, retired. Activation: inactive, active, suspended.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-058 Payment integration service

- Entity meaning: Provider request, provider result.
- Ownership: MOD-058. Owns provider requests and provider results. Business payment records belong to MOD-039.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Requires a business payment record. Folio and outlet payment can record tender locally when this service is inactive.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A provider request without a business payment is refused. A provider failure leaves the business payment uncaptured. Card-data handling is not specified while GAP-0003 is open.
- Reference data: only active, in-scope references are accepted.
- Validation: A provider request without a business payment is refused. A provider failure leaves the business payment uncaptured. Card-data handling is not specified while GAP-0003 is open.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: requested, authorized, captured, failed, refunded.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-059 Localization and mobile access

- Entity meaning: Locale preference, mobile device registration reference.
- Ownership: MOD-059. Owns locale selection, display formatting, and mobile access rules. Does not own business transactions.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Web operation remains available when mobile access is not used.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity.
- Reference data: only active, in-scope references are accepted.
- Validation: Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: Locale selected. Queued action: Pending Sync, accepted, rejected, conflict.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-023 Task management

- Entity meaning: Task, assignment, checklist item, comment, attachment, dependency. States: open, assigned, in progress, complete, verification pending, verified, reopened.
- Ownership: MOD-023. Owns tasks, assignments, checklists, comments, and task verification. Hotel service requests stay in MOD-026. Facility work orders stay in MOD-027. Meetings have no canonical owner.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Tasks operate without attendance, hotel, payroll, or workflow modules. A minimum assignee identity is required. HRM purchase is not required.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC.
- Reference data: only active, in-scope references are accepted.
- Validation: Title maximum 220. Due time is not before start. Assignee must be active and in scope. Required checklist items block completion. An assignee cannot complete another person's unassigned task. Due time is stored in UTC.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: open -> assigned -> in progress -> complete -> verification pending -> verified. Reopen returns verified or complete work to open.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-024 Project management

- Entity meaning: Project, project member, minimum work record. States: active, complete, reopened.
- Ownership: MOD-024. Owns the project and project membership. Task execution stays in MOD-023 when that module is active.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: If task management is absent, the project keeps a minimum work record. DEP-0027. Attendance and hotel modules are not required.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A member must belong to the business. A project name is required. Completion before verification is refused.
- Reference data: only active, in-scope references are accepted.
- Validation: A member must belong to the business. A project name is required. Completion before verification is refused.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: active -> complete. Reopen returns complete to active.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-029 Human resource and employee management

- Entity meaning: Employee. Status: pending, active, on leave, suspended, terminated.
- Ownership: MOD-029. Owns employee, department, and team records. Login and roles belong to MOD-048 and MOD-049. Attendance events belong to MOD-031.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Attendance and leave may use a minimum employee record when this module is absent. This module itself needs business context.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate.
- Reference data: only active, in-scope references are accepted.
- Validation: Employee number is unique in the tenant. First name maximum 100. Termination date cannot precede hire date. Manager cannot be self or a cycle. Employee and user stay separate.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: pending -> active -> on leave or suspended -> terminated.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-030 Recruitment

- Entity meaning: Job, application. States: applied, interviewing, offered, hired, rejected.
- Ownership: MOD-030. Owns jobs, applications, and hiring decisions. Access provisioning stays in MOD-048. Employee creation stays in MOD-029 or a minimum record.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: After hire, a minimum employee record can be created if HR is absent. DEP-0029.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: An application needs a job and candidate identity. A hiring decision is an explicit action. Rejected applications cannot be hired without a new decision.
- Reference data: only active, in-scope references are accepted.
- Validation: An application needs a job and candidate identity. A hiring decision is an explicit action. Rejected applications cannot be hired without a new decision.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: applied -> interviewing -> offered -> hired or rejected.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-031 Attendance and time management

- Entity meaning: Minimum employee record when HR is absent, clock event, correction, timesheet. Sequence: clocked out, clocked in, on break, clocked out.
- Ownership: MOD-031. Owns clock events, attendance records, correction requests, and timesheet approval. Does not calculate pay. Scheduling is optional.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Attendance operates without payroll, scheduling, tasks, or hotel modules. Minimum employee record is required when HR is absent. FEAT-00196. Manual entry remains if import is unavailable.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock.
- Reference data: only active, in-scope references are accepted.
- Validation: The action determines CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END. Server prefers server time and validates drift. Latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled. A second clock-in is refused. Rejection comment is required. An invited account cannot clock.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: Clock sequence is server-controlled. Correction: pending, approved, rejected. Timesheet: open, needs review, approved.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-032 Leave management

- Entity meaning: Leave request, balance. States: pending, approved, declined, cancelled.
- Ownership: MOD-032. Owns leave requests and balances. Does not calculate payroll. Scheduling consumes approved leave when active.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Leave operates without payroll. Approved leave remains stored when scheduling is absent. DEP-0031 and DEP-0032.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A request needs dates and leave type. End date is not before start. A second request cannot replace an approved request by an ordinary edit. Cancellation is an explicit action.
- Reference data: only active, in-scope references are accepted.
- Validation: A request needs dates and leave type. End date is not before start. A second request cannot replace an approved request by an ordinary edit. Cancellation is an explicit action.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: pending -> approved or declined. Approved -> cancelled when policy allows.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-033 Workforce scheduling

- Entity meaning: Shift, assignment, draft recommendation. States: draft, published.
- Ownership: MOD-033. Owns shift plans and published shifts. Attendance may use a shift rule without requiring this module.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Scheduling is optional for attendance and leave. DEP-0034.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A recommended schedule is not published by generation. Publication is an explicit action. Overlap for the same employee is refused.
- Reference data: only active, in-scope references are accepted.
- Validation: A recommended schedule is not published by generation. Publication is an explicit action. Overlap for the same employee is refused.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: draft -> published. A published shift is changed by a new explicit action.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-034 Payroll management

- Entity meaning: Payroll run, time handoff. States: draft, blocked, handed off.
- Ownership: MOD-034. Owns payroll run preparation and handoff records. Does not own attendance events.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Payroll is decision-blocked. Standalone attendance does not require payroll.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Do not invent statutory pay, tax, or grace rules. WFM-DEC-008. Payroll can use imported time when attendance or leave is absent.
- Reference data: only active, in-scope references are accepted.
- Validation: Do not invent statutory pay, tax, or grace rules. WFM-DEC-008. Payroll can use imported time when attendance or leave is absent.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: draft -> handed off when inputs are present. Blocked when inputs or jurisdiction rules are missing.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-035 Learning management

- Entity meaning: Course, assignment. States: assigned, complete, overdue.
- Ownership: MOD-035. Owns courses and assignments. Learner identity may be a local reference.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Training may use a local learner reference if tasks are absent. DEP-0089.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: An assignment needs a learner and a course. Overdue is assigned work past the due date that is not complete.
- Reference data: only active, in-scope references are accepted.
- Validation: An assignment needs a learner and a course. Overdue is assigned work past the due date that is not complete.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: assigned -> complete. Overdue is a derived condition, not a silent completion.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-001 Hotel property management

- Entity meaning: Property, accommodation type, business date, property policy.
- Ownership: MOD-001. Owns property settings, accommodation types, and the property business date. Does not own reservations, rooms, stays, folios, or cleaning records.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Hotel property management coordinates activated lodging modules. It does not require unused distribution modules.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access.
- Reference data: only active, in-scope references are accepted.
- Validation: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: Property draft, active. Business date advances only through the front-desk close path when that path is active.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-002 Room management

- Entity meaning: Room, room type, assignment, restriction. Status includes ready, occupied, dirty, clean, inspected, restricted, out of service.
- Ownership: MOD-002. Owns room type, physical room, occupancy, and room status. Cleaning records belong to housekeeping. Stay records belong to front desk.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Room management needs property context. Housekeeping may keep a minimum room list if this module is absent. DEP-0052.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory.
- Reference data: only active, in-scope references are accepted.
- Validation: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-003 Reservation management

- Entity meaning: Reservation. States: confirmed, cancelled, no-show, waitlisted.
- Ownership: MOD-003. Owns the reservation. Room assignment may be completed in MOD-002. Folio charges belong to MOD-005.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: A local availability view is used when room management is absent. DEP-0044.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions.
- Reference data: only active, in-scope references are accepted.
- Validation: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-004 Front desk and night audit

- Entity meaning: Stay. States: expected, queued, in-house, checked-out.
- Ownership: MOD-004. Owns the stay. Reservation belongs to MOD-003. Room status belongs to MOD-002. Folio belongs to MOD-005.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Check-in requires reservation and room context. DEP-0045 and DEP-0046. Folio is optional at checkout.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready.
- Reference data: only active, in-scope references are accepted.
- Validation: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-005 Guest folio and billing

- Entity meaning: Folio, charge, payment posting. States: open, settled, reopened.
- Ownership: MOD-005. Owns folio windows, charges, and settlement records. Accounting and payment services are optional.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Folio requires a stay. Accounting and payment execution are optional. DEP-0049 through DEP-0051.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent.
- Reference data: only active, in-scope references are accepted.
- Validation: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-006 Housekeeping management

- Entity meaning: Cleaning assignment, inspection, lost-and-found item. Assignment states: assigned, accepted, in progress, pending inspection, rework, inspection passed.
- Ownership: MOD-006. Owns cleaning assignments, checklist results, inspection, linen and amenity usage, and housekeeping lost-and-found records. Room master status is coordinated with MOD-002. Facility requests belong to MOD-027. Lost-and-found ownership versus hotel requests remains AR-DEC-002.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Housekeeping may use a minimum room list. Maintenance referral can be stored locally. DEP-0052 and DEP-0053. Hotel PMS synchronization is optional.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record.
- Reference data: only active, in-scope references are accepted.
- Validation: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-017 Restaurant management

- Entity meaning: Service period, table, kitchen ticket. Ticket states: sent, prepared.
- Ownership: MOD-017. Owns service period, table seating, and kitchen tickets. Check payment belongs to MOD-018.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Restaurant service needs business context. DEP-0095. Settlement may remain pending.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A ticket cannot be prepared before it is sent. Seating requires an open service period.
- Reference data: only active, in-scope references are accepted.
- Validation: A ticket cannot be prepared before it is sent. Seating requires an open service period.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: period open; ticket sent -> prepared.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-018 Point of sale

- Entity meaning: Menu item, check, check line, local payment. Check states: open, sent, prepared, payment-failed, paid, closed. Day states: open, closed.
- Ownership: MOD-018. Owns menu items, checks, and local tender. Provider execution belongs to MOD-058 when active.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: POS can record local payment. Payment provider is optional.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A check cannot close unpaid. A new check is refused after day close. Offline day close is refused. A failed payment stays visible until a successful payment. Void is an explicit action.
- Reference data: only active, in-scope references are accepted.
- Validation: A check cannot close unpaid. A new check is refused after day close. Offline day close is refused. A failed payment stays visible until a successful payment. Void is an explicit action.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: open -> sent -> prepared -> paid -> closed. Day open -> closed only when checks that must be settled are settled, unless a later approved override exists.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-019 Dining reservations

- Entity meaning: Dining reservation. States: booked, seated, cancelled, no-show.
- Ownership: MOD-019. Owns the dining reservation. Restaurant table records are optional.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Dining reservations can operate without restaurant table management.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A booking needs guest identity, time, and party size. Seating a cancelled reservation is refused.
- Reference data: only active, in-scope references are accepted.
- Validation: A booking needs guest identity, time, and party size. Seating a cancelled reservation is refused.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: booked -> seated, cancelled, or no-show.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-026 Hotel service requests

- Entity meaning: Hotel request. States: open, assigned, complete, escalated.
- Ownership: MOD-026. Owns hotel request tickets, handover, and tracked items. Facility requests and work orders belong to MOD-027. Lost-and-found ownership remains AR-DEC-002.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Hotel requests need property context. Task management and facility management are optional.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails.
- Reference data: only active, in-scope references are accepted.
- Validation: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: open -> assigned -> complete or escalated.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-027 Maintenance management and CMMS

- Entity meaning: Service request, work order, time log, parts row. Request states: submitted, triaged, rejected, converted. Work order states: assigned, in progress, on hold, complete, verification passed, rework, closed.
- Ownership: MOD-027. Owns facility service requests and work orders. This is not MOD-026. Asset register and stock are optional.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Maintenance accepts a direct request. Asset and stock links are optional. DEP-0057 through DEP-0060.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059.
- Reference data: only active, in-scope references are accepted.
- Validation: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: submitted -> triaged or rejected -> converted. assigned -> in progress -> complete -> verified or rework -> closed.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-028 Asset management

- Entity meaning: Asset, meter reading, document reference. States: active, retired.
- Ownership: MOD-028. Owns the asset register, codes, meters, and history. Work orders may store an asset identity when this module is absent.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: A work order may record an asset identity when the asset register is absent. DEP-0058.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters.
- Reference data: only active, in-scope references are accepted.
- Validation: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: active -> retired.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-013 Customer relationship management

- Entity meaning: Customer profile, opportunity, activity. Profile states: active, duplicate-review, archived.
- Ownership: MOD-013. Owns customer profiles, opportunities, and sales activities. Other modules may store a local guest name.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: CRM needs business context. Reservations and dining may store a local guest name.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Business context is required. DEP-0079. A merge without review is refused. A suspected duplicate is recorded.
- Reference data: only active, in-scope references are accepted.
- Validation: Business context is required. DEP-0079. A merge without review is refused. A suspected duplicate is recorded.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: active -> duplicate-review -> active or archived.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-014 Loyalty and rewards

- Entity meaning: Member, points entry, award. States: enrolled, suspended.
- Ownership: MOD-014. Owns membership enrollment, points, tiers, and awards.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Loyalty can enroll without CRM.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Redemption of an unaccepted award is refused. Points entries are append-only.
- Reference data: only active, in-scope references are accepted.
- Validation: Redemption of an unaccepted award is refused. Points entries are append-only.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: enrolled -> suspended.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-036 Accounting management

- Entity meaning: Account, journal, receivable, payable, period. Period states: open, closed.
- Ownership: MOD-036. Owns accounting records. Folio can remain inside guest billing when accounting is absent.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Accounting needs business context. An invoice can be created without a folio reference. DEP-0066.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable.
- Reference data: only active, in-scope references are accepted.
- Validation: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: Period open -> closed. Reopen is an explicit privileged action and is not silently available.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-037 Expense management

- Entity meaning: Expense report, line, receipt reference. States: draft, submitted, approved, rejected, ready-for-reimbursement.
- Ownership: MOD-037. Owns expense reports, lines, and receipt references. Reimbursement payment is a later handoff.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Expense reports operate without accounting. Accounting posting is optional.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A submitted report needs at least one line. Approval of a report with no lines is refused. Amount is greater than zero.
- Reference data: only active, in-scope references are accepted.
- Validation: A submitted report needs at least one line. Approval of a report with no lines is refused. Amount is greater than zero.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: draft -> submitted -> approved or rejected. Approved -> ready-for-reimbursement.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-038 Budgeting and forecasting

- Entity meaning: Budget version, forecast. States: draft, approved, superseded.
- Ownership: MOD-038. Owns budget versions and forecasts. Accounting owns actuals.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: A budget can be stored without accounting actuals. Variance is reported as unavailable.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Approval is an explicit action. A revision creates a new version and supersedes the prior approved version only after approval.
- Reference data: only active, in-scope references are accepted.
- Validation: Approval is an explicit action. A revision creates a new version and supersedes the prior approved version only after approval.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: draft -> approved -> superseded.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-039 Payment management

- Entity meaning: Business payment. States: pending, captured, failed, refunded, voided, held.
- Ownership: MOD-039. Owns the business payment. MOD-058 owns the provider request.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Business payment can be recorded locally. Provider execution is separate. DEP-0084.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Void applies to an uncaptured payment. Refund applies to a captured payment and cannot exceed it. A held payment cannot be captured until released.
- Reference data: only active, in-scope references are accepted.
- Validation: Void applies to an uncaptured payment. Refund applies to a captured payment and cannot exceed it. A held payment cannot be captured until released.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: pending -> captured, failed, voided, or held. captured -> refunded. held -> released or rejected.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-040 Business intelligence

- Entity meaning: Report definition, schedule, visibility grant.
- Ownership: MOD-040. Owns report definitions and visibility. Source records stay in operational modules.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Operational lists remain available if business intelligence is absent.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Business context is required. DEP-0071. A formula that is not defined is not invented.
- Reference data: only active, in-scope references are accepted.
- Validation: Business context is required. DEP-0071. A formula that is not defined is not invented.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: draft -> published.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-041 Procurement management

- Entity meaning: Supplier, requisition, purchase order, receipt. States: requested, confirmed, approved, received, rejected.
- Ownership: MOD-041. Owns suppliers, requisitions, purchase orders, and receipts. Stock increase belongs to inventory when that module is active.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Procurement can receive goods without inventory. Stock does not change in that path.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A repeat receipt of the same quantity against a fully received order is refused. A receipt before confirmation is refused. Rejection reason is required.
- Reference data: only active, in-scope references are accepted.
- Validation: A repeat receipt of the same quantity against a fully received order is refused. A receipt before confirmation is refused. Rejection reason is required.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: requested -> confirmed -> approved -> received. Rejection is explicit.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-042 Inventory and warehouse management

- Entity meaning: Storeroom, stock balance, movement, count. Count may record a variance.
- Ownership: MOD-042. Owns storerooms and stock movements. Procurement receipts may increase stock when both modules are active.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Inventory needs business context and a storeroom. Procurement is optional.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Business context and a storeroom are required. DEP-0062. Issue quantity cannot exceed on-hand unless a later negative-stock policy is approved. No such policy is approved here.
- Reference data: only active, in-scope references are accepted.
- Validation: Business context and a storeroom are required. DEP-0062. Issue quantity cannot exceed on-hand unless a later negative-stock policy is approved. No such policy is approved here.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: On hand changes only by a recorded movement or an approved count variance.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-007 Channel management

- Entity meaning: Channel product map, publication. States: pending, published, failed.
- Ownership: MOD-007. Owns channel product maps and publication attempts. Reservation intake stays in MOD-003.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Channel management is optional for a hotel stay.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A failed publication stays failed until retry succeeds. A product must be mapped before publication.
- Reference data: only active, in-scope references are accepted.
- Validation: A failed publication stays failed until retry succeeds. A product must be mapped before publication.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: pending -> published or failed. Failed -> pending on retry.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-008 Direct booking

- Entity meaning: Booking request. States: requested, accepted, rejected.
- Ownership: MOD-008. Owns the booking request and website publication reference. The reservation belongs to MOD-003.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Direct booking can record a request. Confirmation requires reservation intake.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A booking request is not confirmed solely because the form was submitted.
- Reference data: only active, in-scope references are accepted.
- Validation: A booking request is not confirmed solely because the form was submitted.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: requested -> accepted or rejected.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-009 Central reservations

- Entity meaning: Central reservation. States: open, handed-off, cancelled.
- Ownership: MOD-009. Owns the central reservation until handoff to a property.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Central reservations can be held without property reservation management.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Handoff without a destination property is refused.
- Reference data: only active, in-scope references are accepted.
- Validation: Handoff without a destination property is refused.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: open -> handed-off or cancelled.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-010 Revenue management

- Entity meaning: Price set. States: draft, approved, released.
- Ownership: MOD-010. Owns price sets. Channel publication is optional.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Prices can be released locally.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Release before approval is refused. Approval and release stay separate.
- Reference data: only active, in-scope references are accepted.
- Validation: Release before approval is refused. Approval and release stay separate.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: draft -> approved -> released.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-011 Hotel content management

- Entity meaning: Content version, media reference. States: draft, published.
- Ownership: MOD-011. Owns content versions and media references.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Content management does not require direct booking.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Publishing an empty content version is refused.
- Reference data: only active, in-scope references are accepted.
- Validation: Publishing an empty content version is refused.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: draft -> published.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-012 Market intelligence and rate parity

- Entity meaning: Observation, parity review. States: open, closed.
- Ownership: MOD-012. Owns observations and parity reviews. Own-rate comparison needs released prices.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: An observation can be recorded without own-rate comparison.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Closing a review without a recorded observation is refused. Metasearch bidding is not specified as an approved operating rule.
- Reference data: only active, in-scope references are accepted.
- Validation: Closing a review without a recorded observation is refused. Metasearch bidding is not specified as an approved operating rule.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: open -> closed.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-015 Guest communication and concierge

- Entity meaning: Message, wake-up call. States: scheduled, delivered, cancelled, failed.
- Ownership: MOD-015. Owns guest communications, wake-up calls, and itinerary references.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Communication can store its own guest contact.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A cancelled wake-up call is not delivered. Delivery status is recorded.
- Reference data: only active, in-scope references are accepted.
- Validation: A cancelled wake-up call is not delivered. Delivery status is recorded.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: scheduled -> delivered, cancelled, or failed.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-016 Reputation and guest feedback

- Entity meaning: Feedback item. States: received, responded, escalated, closed.
- Ownership: MOD-016. Owns feedback records. CRM profile link is optional.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Feedback does not require CRM.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Closure before review is refused.
- Reference data: only active, in-scope references are accepted.
- Validation: Closure before review is refused.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: received -> responded or escalated -> closed.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-020 Spa and wellness

- Entity meaning: Appointment. States: scheduled, completed, cancelled.
- Ownership: MOD-020. Owns spa appointments and therapist assignment.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Spa scheduling can store a local guest name.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Completing a cancelled appointment is refused.
- Reference data: only active, in-scope references are accepted.
- Validation: Completing a cancelled appointment is refused.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: scheduled -> completed or cancelled.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-021 Golf and recreation

- Entity meaning: Tee time. States: booked, checked-in, cancelled.
- Ownership: MOD-021. Owns tee times. Membership check is optional.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Golf booking does not require membership.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Check-in of a cancelled tee time is refused.
- Reference data: only active, in-scope references are accepted.
- Validation: Check-in of a cancelled tee time is refused.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: booked -> checked-in or cancelled.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-022 Sales and event management

- Entity meaning: Event, opportunity. States: hold, confirmed, cancelled.
- Ownership: MOD-022. Owns event bookings and group opportunities. Internal meetings have no canonical module. AR-DEC-005.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: An event can store its own contact.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting.
- Reference data: only active, in-scope references are accepted.
- Validation: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: hold -> confirmed or cancelled.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-043 Membership and club management

- Entity meaning: Membership. States: active, suspended, expired.
- Ownership: MOD-043. Owns membership records. Payment reference is optional.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Membership does not require payment management.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A suspended membership fails an access check.
- Reference data: only active, in-scope references are accepted.
- Validation: A suspended membership fails an access check.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: active -> suspended or expired. Renew returns an eligible membership to active.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-044 Parking and valet

- Entity meaning: Parking ticket. States: open, paid, exited.
- Ownership: MOD-044. Owns parking tickets. Payment management is optional.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Parking can record payment on the ticket.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: Exit before entry is refused.
- Reference data: only active, in-scope references are accepted.
- Validation: Exit before entry is refused.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: open -> paid -> exited, or open -> exited when payment is recorded on exit policy later.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-045 Guest technology and access

- Entity meaning: Credential, Wi-Fi grant. States: issued, revoked, ended.
- Ownership: MOD-045. Owns credentials and Wi-Fi grants. Room master data is optional.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Access can use a local room or door reference.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A revoked credential fails the next access check. Ending a Wi-Fi grant stops later access.
- Reference data: only active, in-scope references are accepted.
- Validation: A revoked credential fails the next access check. Ending a Wi-Fi grant stops later access.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: issued -> revoked. Wi-Fi grant active -> ended.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-046 Sustainability and energy

- Entity meaning: Override, reading. Reading states: recorded, corrected.
- Ownership: MOD-046. Owns energy overrides and sustainability readings.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Readings can use a local meter reference.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A correction that deletes the original reading is refused. The original value remains.
- Reference data: only active, in-scope references are accepted.
- Validation: A correction that deletes the original reading is refused. The original value remains.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: recorded -> corrected, with prior value retained.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.

## MOD-047 Casino hospitality integration

- Entity meaning: Match attempt. States: matched, failed.
- Ownership: MOD-047. Owns match attempts. CRM is optional.
- Tenant and business context: required on every operational record. Server-derived.
- Relationships: Matching can use a local hospitality guest reference.
- Required attributes: identifiers, status, business context, and the fields required by the module rules: A failed match does not create a silent combined profile.
- Reference data: only active, in-scope references are accepted.
- Validation: A failed match does not create a silent combined profile.
- Uniqueness: business identifiers named in the module rules are unique inside the tenant or business as stated.
- Lifecycle: attempt -> matched or failed.
- Access scopes: the module permission plus the caller's data scope. COMPANY remains pending AR-DEC-003.
- Archival and retention: deactivation does not delete history. Retention length remains PX-DEC-007 and GAP-0020.
- Shared versus business-specific: operational records stay with the owning business. Shared master data remains MBD-005.
- Physical schema: not selected.
