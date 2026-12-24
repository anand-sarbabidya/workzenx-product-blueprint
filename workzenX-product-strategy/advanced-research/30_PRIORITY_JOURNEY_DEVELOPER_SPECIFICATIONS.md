# Priority journey developer specifications

Date: 2026-12-24
Status: Developer-level draft for review. API operations and payloads are proposed contracts. They are not approved production API designs.
Machine-readable examples: [contracts/](contracts/).

Common rules for every journey:

- Tenant context comes from the authenticated session or API client.
- Entitlement, account activation, workspace membership, module activation, permission code, and data scope are checked on the server.
- Validation failures return 422. Permission or scope failures return 403. State, concurrency, or idempotency conflicts return 409.
- Retryable actions send an idempotency key.
- Audit is written after the successful transaction. Domain events publish after commit.
- Workflow references in the historical register are proposed aliases. Related canonical workflows are in the corrected traceability register.

## 1. SaaS configuration

Entities: platform catalog item, publication state, dependency declaration.
Owner: platform administration, MOD-057.
Actor matrix: System Super Admin, permission to be confirmed as platform authority, scope SYSTEM.
Screen: catalog publication. Fields: catalog identifier, name, parent, publication state, dependency declarations.
Proposed operation: `POST /platform/catalog/{id}/publish`.
Validation: a submodule cannot be published without its published module.
States: draft to published to retired.
Handoff: published items become eligible for entitlement. They do not activate a customer module.
Concurrency: two publishers of the same item return 409.
Recovery: a failed publish leaves the previous publication state.
Audit: actor, item, prior state, new state.
Acceptance: publishing a submodule whose module is draft is refused. Retiring an item does not delete customer history.

## 2. Tenant and company setup

Entities: tenant, company, site, location.
Owner: platform provisions the tenant. Company Admin owns site setup, MOD-050.
Actor matrix: System Super Admin provisions; Company Admin configures sites with `core.tenant.configure`, scope COMPANY pending AR-DEC-003.
Screen: site form and location tree. Fields are in the site field specification.
Proposed operation: `POST /sites`.
Validation: site code unique in the tenant; location parent has no cycles; inactive site rejects new transactions.
States: site active or inactive.
Handoff: workforce and attendance may reference an active site.
Recovery: duplicate site code returns 409 and creates no second site.
Acceptance: a company administrator cannot provision another tenant.

## 3. User invitation and activation

Entities: user account, invitation, role grant, scope grant, optional employee link.
Owner: identity, MOD-048, with role assignment in MOD-049.
Actor matrix: Company Admin, `core.user.create` and `core.role.manage`.
Screen: create user and access. Contract: [contracts/user-invite.form.json](contracts/user-invite.form.json).
Proposed operation: `POST /users/invitations`. Example payload is in [contracts/user-invite.operation.json](contracts/user-invite.operation.json).
Validation: normalized email; grantable roles only; SYSTEM scope refused for a company administrator; `scope_ids` required when scope is not company-wide.
States: created to invited to active. An invited user cannot operate.
Handoff: activation does not create attendance records.
Idempotency: the same key and email return the original invitation.
Acceptance: an invited account is refused on a clock request. A repeated invitation does not create a second user.

## 4. Workspace template configuration

Entities: workspace template, template version, live workspace.
Owner: MOD-057 and MOD-050.
Actor matrix: Company Admin applies a published template. Platform publishes templates.
Screen: template review, then apply.
Proposed operation: `POST /workspaces/{id}/apply-template`.
Validation: template is published; modules in the template are entitled.
States: draft template, published template, applied workspace configuration.
Handoff: applying a template does not bypass module activation checks.
Recovery: a failed apply leaves the live workspace unchanged.
Acceptance: a draft template cannot be applied.

## 5. Module and submodule activation

Entities: entitlement, module activation, submodule activation.
Owner: MOD-057.
Actor matrix: Company Admin activates entitled modules for the business, subject to MBD-009.
Proposed operation: `POST /businesses/{id}/module-activations`. Example: [contracts/module-activation.operation.json](contracts/module-activation.operation.json).
Validation: catalog item published; entitlement present; dependencies active.
States: inactive, active, suspended.
Handoff: operational modules read activation before accepting actions.
Recovery: failed activation leaves the previous set unchanged.
Acceptance: attendance can be activated without payroll. A submodule cannot be activated without its module.

## 6. Cross-business data isolation

Entities: business membership, operational record, optional share grant.
Owner: the business that created the record.
Actor matrix: any actor. Scope is evaluated inside the current business.
Proposed read: `GET /records/{id}` uses server business context, not a client business identifier.
Validation: membership in the record's business is required. MBD-004 remains open for multi-business membership.
Failure: cross-business access returns 403 and is audited.
Acceptance: changing a business identifier in the request does not reveal another business's record.

## 7. Role and permission assignment

Entities: role, permission code, scope grant.
Owner: MOD-049.
Actor matrix: Company Admin, `core.role.manage`.
Screen: roles and permissions.
Proposed operation: `PUT /users/{id}/grants`.
Validation: the administrator can grant only permissions they are allowed to grant. Approval permission does not grant execution permission.
States: grant active or revoked.
Concurrency: stale grant version returns 409.
Acceptance: a user without `attendance.clock.execute` cannot clock, even if the button is forced in the client.

## 8. Standalone attendance and correction

Entities: employee minimum record, clock event, correction request, attendance record.
Owner: MOD-031. Employee identity may come from MOD-029 when workforce is active. Standalone attendance uses the minimum employee data in FEAT-00196.
Actor matrix: Employee `attendance.clock.execute` scope OWN. HR or approver `attendance.correction.approve`.
Screens: clock and correction review. Field contracts are in the attendance field specification. Clock operation: [contracts/clock.operation.json](contracts/clock.operation.json).
Proposed operations: `POST /attendance/clock-events`; `POST /attendance/corrections/{id}/decision`.
Validation: event sequence is server-controlled; geofence fields only when policy requires them; rejection comment required.
States: clocked in, on break, clocked out. Correction pending, approved, rejected.
Related workflows: WFM-SCN-003 and WFM-SCN-004 are scenario aliases. Related canonical workflows are WF-00013 and WF-00012.
Handoff: approved correction updates the attendance record and writes before-and-after audit. Payroll handoff is optional.
Offline: supported clock actions queue with the same idempotency key.
Acceptance: a duplicate clock retry creates one event. A rejected correction leaves the original event unchanged. Attendance operates when scheduling is inactive.

## 9. Task assignment and execution

Entities: task, assignment, checklist, verification.
Owner: MOD-023.
Actor matrix: creator `tasks.task.create`; assignee `tasks.task.execute` scope OWN/ASSIGNED; verifier uses configured verification authority.
Proposed operations: `POST /tasks`; `POST /tasks/{id}/actions/complete`.
Validation: due time not before start; required checklist items block completion; assignee must be active and in scope.
States: open, in progress, completed, verification pending, reopened.
Related workflow: local alias WF-TASK. Related canonical workflow WF-00018.
Acceptance: completion with a failed required checklist item returns 422. An assignee cannot complete another person's unassigned task.

## 10. Hotel checkout, cleaning, and room release

Entities: room, cleaning assignment, checklist response, inspection, room readiness.
Owner: housekeeping MOD-006. Front desk checkout is MOD-004. Room release remains distinct while HRS-DEC-003 is open.
Actor matrix: supervisor `housekeeping.assignment.assign`; staff `housekeeping.cleaning.execute` scope OWN/ASSIGNED; inspector `housekeeping.inspection.verify`.
Screen contract: [contracts/cleaning.form.json](contracts/cleaning.form.json).
Proposed operations: `POST /housekeeping/assignments`; `POST /housekeeping/assignments/{id}/actions/submit-inspection`; `POST /housekeeping/inspections/{id}/result`.
Validation: required checklist items; issue category and description when an issue is found; inspection notes required for fail or rework.
States: assigned, accepted, in progress, pending inspection, rework, inspection passed. Room Ready is not silently set by PASS while HRS-DEC-003 is open.
Related workflows: `HRS cleaning cycle` is a local scenario alias related to WF-00067. Inspection relates to WF-00068. Checkout to release relates to XWF-0007.
Handoff: an issue may create a facility request. Cleaning can still submit if facility is unavailable, and the issue remains visible.
Linen and amenity rows remain required. FEAT-00321 deferral does not remove them.
Acceptance: PASS records the inspection. It does not, by itself, close the open room-release decision. FAIL returns the assignment to rework.

## 11. Facility request, work order, and verification

Entities: facility service request, work order, time log, parts, verification.
Owner: MOD-027. This is not hotel request module MOD-026.
Actor matrix: requester `facility.request.create`; supervisor `facility.request.manage`, `facility.work_order.assign`, `facility.work_order.verify`; technician `facility.work_order.execute`.
Proposed operations: `POST /facility/requests`; `POST /facility/requests/{id}/triage`; `POST /facility/work-orders/{id}/actions/complete`; `POST /facility/work-orders/{id}/verification`.
Validation: location belongs to site; rejection reason required; hold reason required; resolution required on completion; verification notes required for rework.
States: request submitted, triaged, rejected, converted; work order assigned, in progress, on hold, completed, verification passed, rework.
Related workflows: WF-REQUEST and WF-TRIAGE are proposed aliases. Work-order execution relates to WF-00159.
SLA: policy may be derived. The calculation remains undefined. PX-LIM-006.
Acceptance: completion without verification does not close a work order that requires verification. Hotel feature identifiers are not used for this journey.

## 12. Integration event delivery and recovery

Entities: integration connection, webhook endpoint, delivery attempt, dead-letter item.
Owner: MOD-054.
Actor matrix: Integration Admin, `connect.integration.configure` and `connect.webhook.manage`.
Proposed operations: `POST /integrations/{id}/test`; `POST /webhooks`; `POST /webhook-deliveries/{id}/replay`.
Example: [contracts/webhook.operation.json](contracts/webhook.operation.json).
Validation: HTTPS URL; destination controls; integration enabled only after a successful test; secret shown once.
States: delivery pending, delivered, retrying, dead-letter.
Related workflows: WF-CONNECT and WF-WEBHOOK are proposed aliases. Related canonical workflows are WF-00111 and WF-00147.
Recovery: transient failure retries with backoff. 429 honors Retry-After. Replay keeps the original event identifier.
Acceptance: an unsigned or redirected delivery is not accepted as success. A secret is not returned on later reads.

## 13. Reporting and audit

Entities: report definition, scoped result, export, audit event.
Owner: MOD-056 for reports, MOD-053 for audit.
Actor matrix: report access follows the operational permission. Audit review uses `audit.view`. Export permission remains AR-DEC-006.
Proposed operations: `GET /reports/{id}`; `POST /reports/{id}/export`; `GET /audit-events`.
Validation: filters cannot widen scope. Export is authorized and audited.
States: export requested, completed, failed.
Handoff: reports read committed operational records. They do not change them.
Acceptance: a site-scoped report excludes other sites. A denied action appears in audit review for an authorized security administrator.

## Metadata conventions preserved

Form contracts carry key, title, endpoint, permission, sections, field name, label, type, required rule, description, and conditions. List contracts carry key, endpoint, permission, quick search, columns, and filters. Workflow actions remain outside ordinary edit forms. The JSON examples use these conventions. They do not approve a particular form framework.
