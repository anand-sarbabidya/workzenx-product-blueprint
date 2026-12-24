# Tranche A production functional specifications

Date: 2026-12-24
Status: Functional specification for review. Not implementation approval. Not production-ready.
Existing drafts are reused by reference. This tranche adds operating rules, refusals, permissions, and acceptance.

## MOD-025 Configurable workflow management

Domain: R3D-05. Tranche: A. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-025-*.md.

### 1. Business purpose
Design, publish, deactivate, and version a workflow. Distinguish definition, published version, and running instance.

### 2. Target customers and industries
Businesses that need configurable approvals or multi-step processes.

### 3. Module boundaries
Owns workflow definitions and versions. Runtime execution belongs to MOD-051.

### 4. Owned data and operational records
Workflow definition, published version, template.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Workflow designer publishes. Approver decides. Role restriction controls who can start or act.

### 6. Submodules and features
- SUB-0036 Workflow design and execution (interactive)
  - FEAT-00033 [documentation-only; Specified with open limitation]: Automate a workflow from a trigger
    Operating rule: FEAT-00033 Automate a workflow from a trigger. Actor authority: workflow.design plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Definition: draft, published, deactivated. Version is immutable after publication. Success: The Configurable workflow management record reaches the next allowed state for this action and the change is audited. Refusal: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00097 [interactive; Specified with open limitation]: Run a workflow instance
    Operating rule: FEAT-00097 Run a workflow instance. Actor authority: workflow.design plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Definition: draft, published, deactivated. Version is immutable after publication. Success: The Configurable workflow management record reaches the next allowed state for this action and the change is audited. Refusal: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00099 [documentation-only; Specified with open limitation]: Configure conditional workflow logic
    Operating rule: FEAT-00099 Configure conditional workflow logic. Actor authority: workflow.design plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Definition: draft, published, deactivated. Version is immutable after publication. Success: The Configurable workflow management record reaches the next allowed state for this action and the change is audited. Refusal: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00210 [documentation-only; Specified with open limitation]: Define workflow stages, statuses, and transitions
    Operating rule: FEAT-00210 Define workflow stages, statuses, and transitions. Actor authority: workflow.design plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Definition: draft, published, deactivated. Version is immutable after publication. Success: The Configurable workflow management record reaches the next allowed state for this action and the change is audited. Refusal: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00211 [interactive; Specified with open limitation]: Publish a workflow definition
    Operating rule: FEAT-00211 Publish a workflow definition. Actor authority: workflow.design plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Definition: draft, published, deactivated. Version is immutable after publication. Success: The Configurable workflow management record reaches the next allowed state for this action and the change is audited. Refusal: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00212 [documentation-only; Specified with open limitation]: Deactivate a workflow definition
    Operating rule: FEAT-00212 Deactivate a workflow definition. Actor authority: workflow.design plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Definition: draft, published, deactivated. Version is immutable after publication. Success: The Configurable workflow management record reaches the next allowed state for this action and the change is audited. Refusal: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00213 [documentation-only; Specified with open limitation]: Run different workflows in the same business
    Operating rule: FEAT-00213 Run different workflows in the same business. Actor authority: workflow.design plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Definition: draft, published, deactivated. Version is immutable after publication. Success: The Configurable workflow management record reaches the next allowed state for this action and the change is audited. Refusal: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00233 [documentation-only; Specified with open limitation]: Create and customize a workflow template
    Operating rule: FEAT-00233 Create and customize a workflow template. Actor authority: workflow.design plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Definition: draft, published, deactivated. Version is immutable after publication. Success: A new owning record is created in its initial state for: Create and customize a workflow template. Refusal: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0037 Workflow versioning and approvals (interactive)
  - FEAT-00098 [documentation-only; Specified with open limitation]: Add an approval step to a workflow
    Operating rule: FEAT-00098 Add an approval step to a workflow. Actor authority: workflow.design plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Definition: draft, published, deactivated. Version is immutable after publication. Success: The Configurable workflow management record reaches the next allowed state for this action and the change is audited. Refusal: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00123 [interactive; Specified with open limitation]: Enable workflow version control
    Operating rule: FEAT-00123 Enable workflow version control. Actor authority: workflow.design plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Definition: draft, published, deactivated. Version is immutable after publication. Success: The Configurable workflow management record reaches the next allowed state for this action and the change is audited. Refusal: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00214 [documentation-only; Specified with open limitation]: Escalate a workflow step when a deadline passes
    Operating rule: FEAT-00214 Escalate a workflow step when a deadline passes. Actor authority: workflow.design plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Definition: draft, published, deactivated. Version is immutable after publication. Success: The Configurable workflow management record reaches the next allowed state for this action and the change is audited. Refusal: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00215 [documentation-only; Specified with open limitation]: Restrict workflow access by role
    Operating rule: FEAT-00215 Restrict workflow access by role. Actor authority: workflow.design plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Definition: draft, published, deactivated. Version is immutable after publication. Success: The Configurable workflow management record reaches the next allowed state for this action and the change is audited. Refusal: A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
MOD-051 runtime, identity, roles, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0010: depends on MOD-051 (required). If absent: Block the operation and record the missing dependency.
- DEP-0022: depends on MOD-048 (required). If absent: Block the operation and record the missing dependency.
- DEP-0023: depends on MOD-049 (required). If absent: Block the operation and record the missing dependency.
- DEP-0024: depends on MOD-050 (required). If absent: Block the operation and record the missing dependency.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Optional for task management. Required when a business chooses configurable workflow management.
Minimum master data: the records named in section 4. Required shared services: MOD-051 runtime, identity, roles, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: Definition: draft, published, deactivated. Version is immutable after publication.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Stages, statuses, transitions, conditions, approval steps, deadlines, role access.

### 12. Business-specific policies
A business may hold more than one workflow. Template authority remains MBD-007.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-025.md.

### 14. Rules and validation
A draft cannot be executed. Publication creates a version. Deactivation stops new instances and does not rewrite running instances. An overdue step escalates without silently approving.
The client may validate. The server revalidates.

### 15. Statuses and transitions
Definition: draft, published, deactivated. Version is immutable after publication.

### 16. Permissions
Primary permission used by this specification: `workflow.design`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Published workflows and running instances.

### 19. Failure and recovery
A failed publication leaves the previous published version current.

### 20. Audit requirements
Design change, publication, deactivation, version identifier.

### 21. Acceptance criteria
A draft workflow cannot start an instance. A later publication does not change a running instance's version.

### 22. Implementation limitations
MBD-006 and MBD-007 remain open.
Open decisions: MBD-006, MBD-007
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-048 Identity and access

Domain: R3D-10. Tranche: A. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-048-*.md.

### 1. Business purpose
Authenticate a person and keep the user account separate from the employee record. An account that is not active cannot perform a business action.

### 2. Target customers and industries
Every tenant. Used by platform administration and every business that activates any module.

### 3. Module boundaries
Owns user accounts, invitations, sessions, and registered devices. Does not own employee records, roles, or business membership decisions.

### 4. Owned data and operational records
User account, invitation, session, registered device. Lifecycle: created, invited, active, invitation expired, recovery, locked, suspended, deactivated.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Company Admin creates and invites with core.user.create. Security / Audit Admin reviews sessions and devices. The invited person activates the account.

### 6. Submodules and features
- SUB-0072 Identity and access operations (documentation-only)
  - FEAT-00096 [documentation-only; Specified with open limitation]: Sign in through the shared access service
    Operating rule: FEAT-00096 Sign in through the shared access service. Actor authority: core.user.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by created -> invited -> active. Suspension and deactivation are explicit actions. Session revocation follows suspension, deactivation, credential reset, and lost-device handling. Success: The Identity and access record reaches the next allowed state for this action and the change is audited. Refusal: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00115 [documentation-only; Specified with open limitation]: Assign an application and create an access realm
    Operating rule: FEAT-00115 Assign an application and create an access realm. Actor authority: core.user.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by created -> invited -> active. Suspension and deactivation are explicit actions. Session revocation follows suspension, deactivation, credential reset, and lost-device handling. Success: The Identity and access record reaches the next allowed state for this action and the change is audited. Refusal: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00221 [documentation-only; Specified with open limitation]: Provision a user account for an invited person
    Operating rule: FEAT-00221 Provision a user account for an invited person. Actor authority: core.user.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by created -> invited -> active. Suspension and deactivation are explicit actions. Session revocation follows suspension, deactivation, credential reset, and lost-device handling. Success: The Identity and access record reaches the next allowed state for this action and the change is audited. Refusal: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00235 [documentation-only; Specified with open limitation]: Select an authorized business context after sign-in
    Operating rule: FEAT-00235 Select an authorized business context after sign-in. Actor authority: core.user.create plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by created -> invited -> active. Suspension and deactivation are explicit actions. Session revocation follows suspension, deactivation, credential reset, and lost-device handling. Success: The Identity and access record reaches the next allowed state for this action and the change is audited. Refusal: Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Audit, notifications, tenant context.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Identity is a shared service. It can be provisioned before any business module is activated. It does not by itself activate a business module.
Minimum master data: the records named in section 4. Required shared services: Audit, notifications, tenant context.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: created -> invited -> active. Suspension and deactivation are explicit actions. Session revocation follows suspension, deactivation, credential reset, and lost-device handling.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Invitation acceptance window is configurable. PX-DEC-001 is open. Domain join without invitation remains PX-DEC-002.

### 12. Business-specific policies
Suspension stops new operations and retains memberships and roles. Whether in-progress work also stops is PX-DEC-003.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-048.md.

### 14. Rules and validation
Normalized email is unique in the identity model. Direct Active without activation is refused. SYSTEM scope cannot be granted by a company administrator. A suspended or invited account is refused on the next server check. Client cache cannot authorize a new action after suspension.
The client may validate. The server revalidates.

### 15. Statuses and transitions
created -> invited -> active. Suspension and deactivation are explicit actions. Session revocation follows suspension, deactivation, credential reset, and lost-device handling.

### 16. Permissions
Primary permission used by this specification: `core.user.create`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Active users. Denied sign-in attempts are visible to the security reviewer.

### 19. Failure and recovery
A repeated invitation with the same idempotency key and email returns the original invitation. A failed invitation email does not activate the user.

### 20. Audit requirements
Creator, email, roles requested, invitation, activation, suspension, session revocation.

### 21. Acceptance criteria
An invited account cannot clock in. A repeated invitation does not create a second user. A suspended account is refused.

### 22. Implementation limitations
Identity product, multi-factor method, and email-disclosure rule are architecture decisions. No factor method is approved.
Open decisions: PX-DEC-001, PX-DEC-002, PX-DEC-003, AR-DEC-004
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-049 Roles and permissions

Domain: R3D-10. Tranche: A. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-049-*.md.

### 1. Business purpose
Authorize an action by permission code and data scope inside a business. A role name alone is not authorization.

### 2. Target customers and industries
Every tenant administrator and every business operation.

### 3. Module boundaries
Owns roles, permission grants, and scope grants. Does not own the operational record being authorized.

### 4. Owned data and operational records
Role, permission grant, scope grant. Grant lifecycle: active, revoked.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Company Admin with core.role.manage. Approval authority *.approve does not grant execution permission.

### 6. Submodules and features
- SUB-0073 Roles and permissions operations (documentation-only)
  - FEAT-00013 [documentation-only; Specified with open limitation]: Configure roles and permissions
    Operating rule: FEAT-00013 Configure roles and permissions. Actor authority: core.role.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Grant active or revoked. Stale grant version returns a conflict. Success: The Roles and permissions record reaches the next allowed state for this action and the change is audited. Refusal: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00062 [documentation-only; Specified with open limitation]: Restrict who can configure custom fields
    Operating rule: FEAT-00062 Restrict who can configure custom fields. Actor authority: core.role.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Grant active or revoked. Stale grant version returns a conflict. Success: The Roles and permissions record reaches the next allowed state for this action and the change is audited. Refusal: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00222 [documentation-only; Specified with open limitation]: Assign a business-specific role
    Operating rule: FEAT-00222 Assign a business-specific role. Actor authority: core.role.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Grant active or revoked. Stale grant version returns a conflict. Success: The Roles and permissions record reaches the next allowed state for this action and the change is audited. Refusal: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00223 [documentation-only; Specified with open limitation]: Enforce tenant-level and business-level authorization
    Operating rule: FEAT-00223 Enforce tenant-level and business-level authorization. Actor authority: core.role.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Grant active or revoked. Stale grant version returns a conflict. Success: The Roles and permissions record reaches the next allowed state for this action and the change is audited. Refusal: Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Identity, tenant and business context, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0012: depends on MOD-050 (required). If absent: Block the operation and record the missing dependency.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Required by every activated module. Not a separately operated customer product.
Minimum master data: the records named in section 4. Required shared services: Identity, tenant and business context, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: Grant active or revoked. Stale grant version returns a conflict.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Administrators may grant only permissions they are allowed to grant. Custom-field configuration can be restricted.

### 12. Business-specific policies
Five controls stay separate: entitlement, account activation, workspace membership, module activation, and permission plus scope.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-049.md.

### 14. Rules and validation
Server checks the permission and the target scope before processing. A hidden button is not enforcement. A revoked grant fails on the next request. COMPANY scope remains pending AR-DEC-003. Cross-business access requires an explicit grant while MBD-004 is open.
The client may validate. The server revalidates.

### 15. Statuses and transitions
Grant active or revoked. Stale grant version returns a conflict.

### 16. Permissions
Primary permission used by this specification: `core.role.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Recent privileged grant changes.

### 19. Failure and recovery
An unauthorized grant is refused and audited. The previous grant set stays unchanged.

### 20. Audit requirements
Actor, target user, permission, scope, prior grant, resulting grant.

### 21. Acceptance criteria
A user without attendance.clock.execute cannot clock, even if the client shows the button. Approval permission does not allow the approver to execute the approved action.

### 22. Implementation limitations
COMPANY scope meaning is unresolved. Cross-business role rules are unresolved.
Open decisions: AR-DEC-003, MBD-004, MBD-009
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-050 Tenant and organization structure

Domain: R3D-10. Tranche: A. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-050-*.md.

### 1. Business purpose
Keep tenant, company, legal entity, business, site, location, and workspace as separate records until their meanings are decided.

### 2. Target customers and industries
Platform provisioning and customer administration for multi-business tenants.

### 3. Module boundaries
Owns organization records and membership. Does not own module catalogs or operational transactions.

### 4. Owned data and operational records
Tenant, company, site, location, business, membership. Tenant lifecycle: provisioned, active, suspended, closed.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
System Super Admin provisions tenants at SYSTEM scope. Company Admin configures sites with core.tenant.configure.

### 6. Submodules and features
- SUB-0074 Tenant and organization structure operations (documentation-only)
  - FEAT-00100 [documentation-only; Specified with open limitation]: Switch or separate organizational accounts
    Operating rule: FEAT-00100 Switch or separate organizational accounts. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records. Success: The Tenant and organization structure record reaches the next allowed state for this action and the change is audited. Refusal: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00103 [documentation-only; Specified with open limitation]: Create a legal entity and organization hierarchy
    Operating rule: FEAT-00103 Create a legal entity and organization hierarchy. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records. Success: A new owning record is created in its initial state for: Create a legal entity and organization hierarchy. Refusal: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00119 [documentation-only; Specified with open limitation]: Enable organization structure inside one account
    Operating rule: FEAT-00119 Enable organization structure inside one account. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records. Success: The Tenant and organization structure record reaches the next allowed state for this action and the change is audited. Refusal: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00152 [documentation-only; Specified with open limitation]: Operate multiple businesses inside one tenant
    Operating rule: FEAT-00152 Operate multiple businesses inside one tenant. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records. Success: The Tenant and organization structure record reaches the next allowed state for this action and the change is audited. Refusal: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00184 [documentation-only; Specified with open limitation]: Add another business to an account
    Operating rule: FEAT-00184 Add another business to an account. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records. Success: The Tenant and organization structure record reaches the next allowed state for this action and the change is audited. Refusal: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00186 [documentation-only; Specified with open limitation]: Share or restrict a record by company
    Operating rule: FEAT-00186 Share or restrict a record by company. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records. Success: The Tenant and organization structure record reaches the next allowed state for this action and the change is audited. Refusal: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00187 [documentation-only; Specified with open limitation]: Configure inter-company transactions
    Operating rule: FEAT-00187 Configure inter-company transactions. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records. Success: The Tenant and organization structure record reaches the next allowed state for this action and the change is audited. Refusal: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00216 [documentation-only; Specified with open limitation]: Onboard a tenant
    Operating rule: FEAT-00216 Onboard a tenant. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records. Success: The Tenant and organization structure record reaches the next allowed state for this action and the change is audited. Refusal: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00217 [documentation-only; Specified with open limitation]: Create a business inside an existing tenant
    Operating rule: FEAT-00217 Create a business inside an existing tenant. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records. Success: A new owning record is created in its initial state for: Create a business inside an existing tenant. Refusal: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00218 [documentation-only; Specified with open limitation]: Invite a user into a tenant and business
    Operating rule: FEAT-00218 Invite a user into a tenant and business. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records. Success: The Tenant and organization structure record reaches the next allowed state for this action and the change is audited. Refusal: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00229 [documentation-only; Specified with open limitation]: Manage tenant lifecycle states
    Operating rule: FEAT-00229 Manage tenant lifecycle states. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records. Success: The Tenant and organization structure record reaches the next allowed state for this action and the change is audited. Refusal: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00230 [documentation-only; Specified with open limitation]: Grant a user membership in more than one business
    Operating rule: FEAT-00230 Grant a user membership in more than one business. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records. Success: The Tenant and organization structure record reaches the next allowed state for this action and the change is audited. Refusal: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00231 [documentation-only; Specified with open limitation]: Manage business units and locations
    Operating rule: FEAT-00231 Manage business units and locations. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records. Success: The Tenant and organization structure record reaches the next allowed state for this action and the change is audited. Refusal: Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Identity, roles, audit, configuration.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Organization context is required before a business module operates. A customer is not required to activate unused industry modules.
Minimum master data: the records named in section 4. Required shared services: Identity, roles, audit, configuration.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Site code, timezone, currency, location tree. Inactive sites reject new transactions.

### 12. Business-specific policies
One tenant may hold several businesses. Cross-business membership requires an explicit grant while MBD-004 is open.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-050.md.

### 14. Rules and validation
Site code is unique in the tenant. Location parents cannot cycle. A company administrator cannot provision another tenant. A client-submitted company identifier is not authorization. Records cannot be moved to another tenant by an ordinary edit.
The client may validate. The server revalidates.

### 15. Statuses and transitions
Tenant provisioned, active, suspended, closed. Site active or inactive. Closure does not silently delete records.

### 16. Permissions
Primary permission used by this specification: `core.tenant.configure`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Sites, businesses, and memberships in the caller's scope.

### 19. Failure and recovery
Duplicate site code is refused and creates no second site. A failed membership grant leaves the previous membership unchanged.

### 20. Audit requirements
Provisioning, site changes, membership grants, lifecycle changes.

### 21. Acceptance criteria
A company administrator cannot create a tenant. An inactive site rejects a new transaction. Changing a business identifier in a request does not reveal another business.

### 22. Implementation limitations
Legal meaning of tenant and business, nesting, and shared master data remain MBD-001 through MBD-005.
Open decisions: MBD-001, MBD-002, MBD-003, MBD-004, MBD-005, AR-DEC-003
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-051 Shared workflow execution service

Domain: R3D-10. Tranche: A. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-051-*.md.

### 1. Business purpose
Execute a published workflow version. A running instance keeps the version it started with.

### 2. Target customers and industries
Business modules that use approval or multi-step execution. Task management can proceed without this service.

### 3. Module boundaries
Owns runtime instances and step state. Workflow design and publication belong to MOD-025.

### 4. Owned data and operational records
Workflow instance, step, approval decision. Instance lifecycle: running, waiting, complete, cancelled.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Configured assignee executes a step. Approver with *.approve and CONFIGURED scope decides. Execution and approval stay separate.

### 6. Submodules and features
- SUB-0075 Shared workflow execution service operations (documentation-only)
  - FEAT-00153 [documentation-only; Specified with open limitation]: Use a shared workflow runtime inside business modules
    Operating rule: FEAT-00153 Use a shared workflow runtime inside business modules. Actor authority: workflow.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Instance running, waiting for approval, complete. Definition states are owned by MOD-025. Success: The Shared workflow execution service record reaches the next allowed state for this action and the change is audited. Refusal: Transitions use explicit actions and the current state. An invalid state returns a conflict. Approval and execution are different authorities. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Identity, roles, audit, notifications.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Shared runtime. Required by MOD-025. Optional for MOD-023 under DEP-0009.
Minimum master data: the records named in section 4. Required shared services: Identity, roles, audit, notifications.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: Instance running, waiting for approval, complete. Definition states are owned by MOD-025.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
A business may run more than one workflow. Cross-business execution remains MBD-006.

### 12. Business-specific policies
Restarting a running instance is refused. A deactivated definition cannot start a new instance.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-051.md.

### 14. Rules and validation
Transitions use explicit actions and the current state. An invalid state returns a conflict. Approval and execution are different authorities.
The client may validate. The server revalidates.

### 15. Statuses and transitions
Instance running, waiting for approval, complete. Definition states are owned by MOD-025.

### 16. Permissions
Primary permission used by this specification: `workflow.execute`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open instances and overdue steps, inside the business.

### 19. Failure and recovery
A failed step leaves the instance in the last committed state. Notification failure does not reverse a committed decision.

### 20. Audit requirements
Instance, version, step, actor, decision, prior state, resulting state.

### 21. Acceptance criteria
A running instance continues on the version it started with after a later publication. An approver cannot use execution permission as approval authority.

### 22. Implementation limitations
Template authority and cross-business workflows remain MBD-006 and MBD-007.
Open decisions: MBD-006, MBD-007
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-052 Notifications

Domain: R3D-10. Tranche: A. Catalog coverage: documentation-only.
Specification status: Functionally specified for review. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-052-*.md.

### 1. Business purpose
Queue an operational notice after a successful business change. Delivery failure does not undo the committed transaction.

### 2. Target customers and industries
Every operational module.

### 3. Module boundaries
Owns notice queue and delivery attempts. Does not own the business record that caused the notice.

### 4. Owned data and operational records
Notification, delivery attempt. States: queued, delivered, failed, retrying.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
The recipient reads own notices. An administrator can see failed deliveries for the business.

### 6. Submodules and features
- SUB-0076 Notifications operations (documentation-only)
  - FEAT-00193 [documentation-only; Functionally specified for review]: Deliver operational notifications
    Operating rule: FEAT-00193 Deliver operational notifications. Actor authority: notification.view plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by queued -> delivered, or queued -> failed -> retrying. Success: The Notifications record reaches the next allowed state for this action and the change is audited. Refusal: A notice is queued only after the business transaction commits. Delivery failure does not reverse that transaction. A notice cannot be addressed outside the recipient's business without a grant. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Identity, business context, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Shared service. Business records remain if delivery fails.
Minimum master data: the records named in section 4. Required shared services: Identity, business context, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: queued -> delivered, or queued -> failed -> retrying.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Notice channels are configuration. No channel product is selected.

### 12. Business-specific policies
Unread notices appear on the recipient inbox. A failed notice remains visible.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-052.md.

### 14. Rules and validation
A notice is queued only after the business transaction commits. Delivery failure does not reverse that transaction. A notice cannot be addressed outside the recipient's business without a grant.
The client may validate. The server revalidates.

### 15. Statuses and transitions
queued -> delivered, or queued -> failed -> retrying.

### 16. Permissions
Primary permission used by this specification: `notification.view`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Failed and retrying deliveries.

### 19. Failure and recovery
Retry the failed delivery. Do not create a second business transaction.

### 20. Audit requirements
Notice identifier, source record, recipient, delivery result.

### 21. Acceptance criteria
A committed clock event remains committed if the notice fails. The failed notice is retryable.

### 22. Implementation limitations
Channel providers and retention are not selected.
Open decisions: PX-DEC-007
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-053 Audit and change history

Domain: R3D-10. Tranche: A. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-053-*.md.

### 1. Business purpose
Append an audit event for a state change. Audit records are not edited.

### 2. Target customers and industries
Security reviewers and administrators inside their scope.

### 3. Module boundaries
Owns audit events, denied-action records, and security events. Does not change the source record.

### 4. Owned data and operational records
Audit event. Append-only.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Security / Audit Admin with audit.view. Export permission is unresolved under AR-DEC-006.

### 6. Submodules and features
- SUB-0077 Audit and change history operations (documentation-only)
  - FEAT-00070 [documentation-only; Specified with open limitation]: Review an operational change log
    Operating rule: FEAT-00070 Review an operational change log. Actor authority: audit.view plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Recorded. No edit transition. Success: The Audit and change history record reaches the next allowed state for this action and the change is audited. Refusal: If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Identity, business context.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Required shared service for approvals and operational changes.
Minimum master data: the records named in section 4. Required shared services: Identity, business context.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: Recorded. No edit transition.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Filters: date range, actor, action, module, target, site, request identifier.

### 12. Business-specific policies
Retention length is not decided. PX-DEC-007 and GAP-0020 remain open.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-053.md.

### 14. Rules and validation
If a required approval cannot be audited, the approval is refused. Audit is readable only inside the caller's scope. Secrets are not written to audit detail.
The client may validate. The server revalidates.

### 15. Statuses and transitions
Recorded. No edit transition.

### 16. Permissions
Primary permission used by this specification: `audit.view`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Denied actions, privileged changes, sync conflicts, security events.

### 19. Failure and recovery
Audit write failure blocks an approval that requires audit. Other transactions follow their module rule.

### 20. Audit requirements
The audit record itself is the evidence. Actor, business, action, prior state, resulting state, refusal reason.

### 21. Acceptance criteria
A denied cross-business read appears for an authorized reviewer. A site-scoped reviewer does not see another site's events.

### 22. Implementation limitations
Audit export permission code is not in the original guide. Retention is undecided.
Open decisions: AR-DEC-006, PX-DEC-007, GAP-0020
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-054 Integration and API gateway

Domain: R3D-10. Tranche: A. Catalog coverage: documentation-only.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-054-*.md.

### 1. Business purpose
Exchange data only through a tested, enabled integration. Credentials are never returned after storage.

### 2. Target customers and industries
Integration administrators.

### 3. Module boundaries
Owns connections, mappings, webhook endpoints, delivery attempts, and dead-letter items. Does not own the business record being exchanged.

### 4. Owned data and operational records
Integration connection, field map, webhook endpoint, delivery attempt.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Integration Admin with connect.integration.configure and connect.webhook.manage.

### 6. Submodules and features
- SUB-0078 Integration and API gateway operations (documentation-only)
  - FEAT-00014 [documentation-only; Specified with open limitation]: Exchange data with external systems
    Operating rule: FEAT-00014 Exchange data with external systems. Actor authority: connect.integration.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Connection: draft, tested, enabled, failed. Delivery: pending, delivered, retrying, dead-letter. Success: The Integration and API gateway record reaches the next allowed state for this action and the change is audited. Refusal: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00075 [documentation-only; Specified with open limitation]: Monitor asynchronous integration requests
    Operating rule: FEAT-00075 Monitor asynchronous integration requests. Actor authority: connect.integration.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Connection: draft, tested, enabled, failed. Delivery: pending, delivered, retrying, dead-letter. Success: The Integration and API gateway record reaches the next allowed state for this action and the change is audited. Refusal: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00117 [documentation-only; Specified with open limitation]: Create an integration process and call hospitality APIs
    Operating rule: FEAT-00117 Create an integration process and call hospitality APIs. Actor authority: connect.integration.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Connection: draft, tested, enabled, failed. Delivery: pending, delivered, retrying, dead-letter. Success: A new owning record is created in its initial state for: Create an integration process and call hospitality APIs. Refusal: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00347 [documentation-only; Specified with open limitation]: Configure an integration endpoint
    Operating rule: FEAT-00347 Configure an integration endpoint. Actor authority: connect.integration.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Connection: draft, tested, enabled, failed. Delivery: pending, delivered, retrying, dead-letter. Success: The Integration and API gateway record reaches the next allowed state for this action and the change is audited. Refusal: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00348 [documentation-only; Specified with open limitation]: Retry a failed integration request
    Operating rule: FEAT-00348 Retry a failed integration request. Actor authority: connect.integration.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Connection: draft, tested, enabled, failed. Delivery: pending, delivered, retrying, dead-letter. Success: The Integration and API gateway record reaches the next allowed state for this action and the change is audited. Refusal: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00349 [documentation-only; Specified with open limitation]: Map integration fields
    Operating rule: FEAT-00349 Map integration fields. Actor authority: connect.integration.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Connection: draft, tested, enabled, failed. Delivery: pending, delivered, retrying, dead-letter. Success: The Integration and API gateway record reaches the next allowed state for this action and the change is audited. Refusal: URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Tenant context, audit, notifications of failure.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0063: depends on MOD-050 (required). If absent: Block the exchange and record the missing business context.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
A business module keeps a local pending record when the external system is absent.
Minimum master data: the records named in section 4. Required shared services: Tenant context, audit, notifications of failure.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: Connection: draft, tested, enabled, failed. Delivery: pending, delivered, retrying, dead-letter.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Integration type, connection method, HTTPS URL, scopes, retry policy.

### 12. Business-specific policies
Enablement is allowed only after a successful test. Webhook deliveries are signed. A secret is shown once.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-054.md.

### 14. Rules and validation
URL destinations are validated. Credentials stay server-side. A failed publication or delivery stays failed until retry succeeds. Replay keeps the original event identifier.
The client may validate. The server revalidates.

### 15. Statuses and transitions
Connection: draft, tested, enabled, failed. Delivery: pending, delivered, retrying, dead-letter.

### 16. Permissions
Primary permission used by this specification: `connect.integration.configure`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Connected systems, health, failures, retrying, last sync.

### 19. Failure and recovery
Transient failure retries. Exhausted retries move to dead-letter. The local business state is not rewritten as success.

### 20. Audit requirements
Configuration change, test result, enablement, delivery result. Secrets excluded.

### 21. Acceptance criteria
Enablement before a successful test is refused. An unsigned delivery is not accepted as success. A later read does not return the secret.

### 22. Implementation limitations
No live integration is authorized. Card-data handling remains GAP-0003.
Open decisions: GAP-0003
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-055 Data import and export

Domain: R3D-10. Tranche: A. Catalog coverage: documentation-only.
Specification status: Functionally specified for review. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-055-*.md.

### 1. Business purpose
Import or export a defined record set and return a result report. A failed row does not silently create an unauthorized record.

### 2. Target customers and industries
Administrators who load employees, tasks, or other master records.

### 3. Module boundaries
Owns import and export jobs. The destination module owns the created records.

### 4. Owned data and operational records
Import job, row result, export job.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
The administrator who holds the destination module's create or export authority.

### 6. Submodules and features
- SUB-0079 Data import and export operations (documentation-only)
  - FEAT-00073 [documentation-only; Functionally specified for review]: Create and schedule a data export
    Operating rule: FEAT-00073 Create and schedule a data export. Actor authority: data.export plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by queued, completed, completed-with-errors, failed. Success: A new owning record is created in its initial state for: Create and schedule a data export. Refusal: Each row is validated against the destination rules. A failed row is reported and is not saved as a partial unauthorized record. Export cannot widen the caller's scope. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00178 [documentation-only; Functionally specified for review]: Schedule a data export
    Operating rule: FEAT-00178 Schedule a data export. Actor authority: data.export plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by queued, completed, completed-with-errors, failed. Success: The Data import and export record reaches the next allowed state for this action and the change is audited. Refusal: Each row is validated against the destination rules. A failed row is reported and is not saved as a partial unauthorized record. Export cannot widen the caller's scope. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Identity, business context, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Import is a fallback for standalone setup. It does not require purchase of an unrelated module.
Minimum master data: the records named in section 4. Required shared services: Identity, business context, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: queued, completed, completed-with-errors, failed.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Record type, column map, schedule for exports.

### 12. Business-specific policies
Manual entry remains available when import is unavailable.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-055.md.

### 14. Rules and validation
Each row is validated against the destination rules. A failed row is reported and is not saved as a partial unauthorized record. Export cannot widen the caller's scope.
The client may validate. The server revalidates.

### 15. Statuses and transitions
queued, completed, completed-with-errors, failed.

### 16. Permissions
Primary permission used by this specification: `data.export`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Job result and failed-row reasons.

### 19. Failure and recovery
A failed job leaves previously committed rows as recorded in the result. Retry uses the job identifier.

### 20. Audit requirements
Actor, record type, row counts, export scope.

### 21. Acceptance criteria
A row with an invalid reference is reported and not saved. Manual entry still works if import is unavailable.

### 22. Implementation limitations
File-size and background-job technology are architecture decisions.
Open decisions: AR-DEC-004
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-056 Reporting services

Domain: R3D-10. Tranche: A. Catalog coverage: documentation-only.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-056-*.md.

### 1. Business purpose
Produce a business-scoped report from authoritative records. A metric without a formula stays unidentified.

### 2. Target customers and industries
Actors who can see the source operational records.

### 3. Module boundaries
Owns report definitions and export jobs. Does not change source records.

### 4. Owned data and operational records
Report definition, scoped result, export job.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Access follows the operational permission and data scope. Consolidated reporting requires an explicit grant. MBD-008 is open.

### 6. Submodules and features
- SUB-0080 Reporting services operations (documentation-only)
  - FEAT-00194 [documentation-only; Specified with open limitation]: Produce operational and consolidated reports
    Operating rule: FEAT-00194 Produce operational and consolidated reports. Actor authority: report.view plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested, ready, failed. Success: The Reporting services record reaches the next allowed state for this action and the change is audited. Refusal: A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, audit for export.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Each operational module can show its own list if the reporting service is unavailable.
Minimum master data: the records named in section 4. Required shared services: Business context, audit for export.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: requested, ready, failed.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Filters cannot widen scope. Large exports run as background jobs.

### 12. Business-specific policies
Dashboard widgets refresh after a committed mutation. An undefined formula is not invented.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-056.md.

### 14. Rules and validation
A report cannot read another business without scope. Drill-down opens only records the actor may see. SLA metrics stay unavailable until an SLA policy and calculation are decided. PX-LIM-006.
The client may validate. The server revalidates.

### 15. Statuses and transitions
requested, ready, failed.

### 16. Permissions
Primary permission used by this specification: `report.view`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
This module is the reporting service. Metric catalog is in the reporting specification.

### 19. Failure and recovery
A failed report leaves source records unchanged and can be retried.

### 20. Audit requirements
Export actor, report, filters, scope.

### 21. Acceptance criteria
A site-scoped report excludes other sites. A metric with no formula is shown as unavailable, not as a guessed number.

### 22. Implementation limitations
Several PDF metrics have no formula. Consolidated access is undecided.
Open decisions: MBD-008, PX-LIM-006, WFM-DEC-008
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-057 Master data and configuration

Domain: R3D-10. Tranche: A. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-057-*.md.

### 1. Business purpose
Publish catalog items, record entitlement, and activate modules for one business after readiness checks.

### 2. Target customers and industries
Platform administration and company administration.

### 3. Module boundaries
Owns catalog publication, entitlement, activation, and configuration classification. Does not own operational transactions.

### 4. Owned data and operational records
Catalog item, entitlement, module activation, workspace configuration.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
System Super Admin publishes the catalog. Company Admin records activation for a business, subject to MBD-009.

### 6. Submodules and features
- SUB-0081 Master data and configuration operations (documentation-only)
  - FEAT-00012 [documentation-only; Specified with open limitation]: Configure screens and property controls
    Operating rule: FEAT-00012 Configure screens and property controls. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Catalog: draft, published, retired. Activation: inactive, active, suspended. Success: The Master data and configuration record reaches the next allowed state for this action and the change is audited. Refusal: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00077 [documentation-only; Specified with open limitation]: Recalculate synchronized operational data
    Operating rule: FEAT-00077 Recalculate synchronized operational data. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Catalog: draft, published, retired. Activation: inactive, active, suspended. Success: The Master data and configuration record reaches the next allowed state for this action and the change is audited. Refusal: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00219 [documentation-only; Specified with open limitation]: Record customer module entitlement
    Operating rule: FEAT-00219 Record customer module entitlement. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Catalog: draft, published, retired. Activation: inactive, active, suspended. Success: A new owning record is created in its initial state for: Record customer module entitlement. Refusal: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00220 [documentation-only; Specified with open limitation]: Activate or deactivate a module for a business
    Operating rule: FEAT-00220 Activate or deactivate a module for a business. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Catalog: draft, published, retired. Activation: inactive, active, suspended. Success: The Master data and configuration record reaches the next allowed state for this action and the change is audited. Refusal: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00232 [documentation-only; Specified with open limitation]: Classify master data as tenant-shared or business-specific
    Operating rule: FEAT-00232 Classify master data as tenant-shared or business-specific. Actor authority: core.tenant.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Catalog: draft, published, retired. Activation: inactive, active, suspended. Success: The Master data and configuration record reaches the next allowed state for this action and the change is audited. Refusal: A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Tenant context, roles, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Attendance can be activated without payroll. A customer is not forced to buy an unrelated module.
Minimum master data: the records named in section 4. Required shared services: Tenant context, roles, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: Catalog: draft, published, retired. Activation: inactive, active, suspended.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Templates recommend modules. They do not force an unrelated system. An active workspace is not silently reconfigured. PX-DEC-005.

### 12. Business-specific policies
Entitlement, activation, and authorization are separate checks. Shared versus business-specific master data remains MBD-005.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-057.md.

### 14. Rules and validation
A submodule cannot be published or activated without its module. Activation is refused while entitlement, a mandatory dependency, or required master data is missing. Deactivation stops new operations and does not delete history. PX-DEC-007 remains open for the visible historical set.
The client may validate. The server revalidates.

### 15. Statuses and transitions
Catalog: draft, published, retired. Activation: inactive, active, suspended.

### 16. Permissions
Primary permission used by this specification: `core.tenant.configure`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Module adoption and enabled modules.

### 19. Failure and recovery
A failed activation leaves the previous activation set unchanged. Two publishers of the same item conflict.

### 20. Audit requirements
Catalog publication, entitlement, activation, deactivation.

### 21. Acceptance criteria
Publishing a submodule whose module is draft is refused. Attendance can be activated without payroll.

### 22. Implementation limitations
Activation scope and packaging remain MBD-009. Plans and subscriptions have no field table in the original guide.
Open decisions: MBD-005, MBD-009, MBD-010, PX-DEC-004, PX-DEC-005, PX-DEC-006, PX-DEC-007
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-058 Payment integration service

Domain: R3D-10. Tranche: A. Catalog coverage: documentation-only.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-058-*.md.

### 1. Business purpose
Submit a provider authorization, capture, refund, or failure result for an existing business payment.

### 2. Target customers and industries
Businesses that activate payment integration.

### 3. Module boundaries
Owns provider requests and provider results. Business payment records belong to MOD-039.

### 4. Owned data and operational records
Provider request, provider result.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
The payment operation that already holds a business payment record.

### 6. Submodules and features
- SUB-0082 Payment integration service operations (documentation-only)
  - FEAT-00195 [documentation-only; Specified with open limitation]: Connect a payment provider
    Operating rule: FEAT-00195 Connect a payment provider. Actor authority: payment.provider.submit plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested, authorized, captured, failed, refunded. Success: The Payment integration service record reaches the next allowed state for this action and the change is audited. Refusal: A provider request without a business payment is refused. A provider failure leaves the business payment uncaptured. Card-data handling is not specified while GAP-0003 is open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00375 [documentation-only; Specified with open limitation]: Submit a payment authorization request
    Operating rule: FEAT-00375 Submit a payment authorization request. Actor authority: payment.provider.submit plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested, authorized, captured, failed, refunded. Success: The Payment integration service record reaches the next allowed state for this action and the change is audited. Refusal: A provider request without a business payment is refused. A provider failure leaves the business payment uncaptured. Card-data handling is not specified while GAP-0003 is open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00376 [documentation-only; Specified with open limitation]: Record a provider result
    Operating rule: FEAT-00376 Record a provider result. Actor authority: payment.provider.submit plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested, authorized, captured, failed, refunded. Success: A new owning record is created in its initial state for: Record a provider result. Refusal: A provider request without a business payment is refused. A provider failure leaves the business payment uncaptured. Card-data handling is not specified while GAP-0003 is open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00377 [documentation-only; Specified with open limitation]: Submit a provider refund request
    Operating rule: FEAT-00377 Submit a provider refund request. Actor authority: payment.provider.submit plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested, authorized, captured, failed, refunded. Success: The Payment integration service record reaches the next allowed state for this action and the change is audited. Refusal: A provider request without a business payment is refused. A provider failure leaves the business payment uncaptured. Card-data handling is not specified while GAP-0003 is open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00378 [documentation-only; Specified with open limitation]: Record a provider failure
    Operating rule: FEAT-00378 Record a provider failure. Actor authority: payment.provider.submit plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested, authorized, captured, failed, refunded. Success: A new owning record is created in its initial state for: Record a provider failure. Refusal: A provider request without a business payment is refused. A provider failure leaves the business payment uncaptured. Card-data handling is not specified while GAP-0003 is open. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
MOD-039 payment record, audit, integration controls.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0070: depends on MOD-039 (required). If absent: Refuse the provider request and record the missing business payment.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Requires a business payment record. Folio and outlet payment can record tender locally when this service is inactive.
Minimum master data: the records named in section 4. Required shared services: MOD-039 payment record, audit, integration controls.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: requested, authorized, captured, failed, refunded.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Provider connection is configured through integration controls. No provider is selected.

### 12. Business-specific policies
A payment is not marked captured while the provider result is missing.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-058.md.

### 14. Rules and validation
A provider request without a business payment is refused. A provider failure leaves the business payment uncaptured. Card-data handling is not specified while GAP-0003 is open.
The client may validate. The server revalidates.

### 15. Statuses and transitions
requested, authorized, captured, failed, refunded.

### 16. Permissions
Primary permission used by this specification: `payment.provider.submit`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Provider failures and uncaptured payments.

### 19. Failure and recovery
A duplicate provider request with the same idempotency key returns the original result. Failure is recorded and does not invent settlement.

### 20. Audit requirements
Payment reference, request, provider result, failure.

### 21. Acceptance criteria
A missing business payment refuses the provider request. A failure does not mark the payment captured.

### 22. Implementation limitations
No live provider. Card-data rules are open.
Open decisions: GAP-0003
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-059 Localization and mobile access

Domain: R3D-10. Tranche: A. Catalog coverage: documentation-only.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-059-*.md.

### 1. Business purpose
Present labels, dates, and mobile layouts without changing the stored business rule.

### 2. Target customers and industries
Web and mobile users of every activated module.

### 3. Module boundaries
Owns locale selection, display formatting, and mobile access rules. Does not own business transactions.

### 4. Owned data and operational records
Locale preference, mobile device registration reference.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Any signed-in user. Device registration is reviewed by the security administrator.

### 6. Submodules and features
- SUB-0083 Localization and mobile access operations (documentation-only)
  - FEAT-00022 [documentation-only; Specified with open limitation]: Use the product in more than one language
    Operating rule: FEAT-00022 Use the product in more than one language. Actor authority: locale.use plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Locale selected. Queued action: Pending Sync, accepted, rejected, conflict. Success: The Localization and mobile access record reaches the next allowed state for this action and the change is audited. Refusal: Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00086 [documentation-only; Specified with open limitation]: Use task management on a mobile device
    Operating rule: FEAT-00086 Use task management on a mobile device. Actor authority: locale.use plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Locale selected. Queued action: Pending Sync, accepted, rejected, conflict. Success: The Localization and mobile access record reaches the next allowed state for this action and the change is audited. Refusal: Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Identity, business context.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Web operation remains available when mobile access is not used.
Minimum master data: the records named in section 4. Required shared services: Identity, business context.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: Locale selected. Queued action: Pending Sync, accepted, rejected, conflict.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Locale, timezone display, supported mobile actions.

### 12. Business-specific policies
Store datetimes in UTC. Display the user or site timezone. A missing translation falls back to the source label and is logged.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-059.md.

### 14. Rules and validation
Offline queues only supported actions, marks them Pending Sync, and keeps the idempotency key. The server revalidates at sync. A device identifier is not sole identity.
The client may validate. The server revalidates.

### 15. Statuses and transitions
Locale selected. Queued action: Pending Sync, accepted, rejected, conflict.

### 16. Permissions
Primary permission used by this specification: `locale.use`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Sync conflicts visible to the security reviewer.

### 19. Failure and recovery
Conflict shows that the record changed and refreshes server state before retry.

### 20. Audit requirements
Offline accept or reject, conflict, device revocation.

### 21. Acceptance criteria
An unsupported action is refused while offline. A revoked permission fails at sync.

### 22. Implementation limitations
Flutter is a historical client assumption, not an approved architecture. AR-DEC-004.
Open decisions: AR-DEC-004, WFM-DEC-008
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.
