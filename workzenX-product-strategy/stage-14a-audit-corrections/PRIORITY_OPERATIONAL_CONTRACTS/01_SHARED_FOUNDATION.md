# Shared foundation contracts

Date: 2026-12-24
Status: Developer-level specification for review. Not implementation. Not architecture approval.
Shared rules: `00_SHARED_RULES.md`.

These contracts cover SaaS configuration, tenant provisioning, organization setup, invitation, templates, solution building, entitlement, activation, RBAC, multi-business operation, employee master data, workflow, notification, and audit.

Capabilities that have no canonical feature identifier are recorded as `S14A-CAP` contracts. They do not add catalog features.

Proposed permission codes that are not original stakeholder codes are labeled controlled recommendations. They are not approved permission decisions.

---

## FEAT-00096 Sign in through the shared access service

- Classification: Specified with open limitation
- Operation class: State-changing command for session creation. The business records of other modules are not changed.
- Module: MOD-048

1. Business objective: An active invited user can authenticate and receive a session. An invited, suspended, locked, deactivated, or recovery account cannot operate.
2. Actor: Any provisioned user.
3. Permission and scope: No business permission is required to attempt sign-in. After sign-in, business data still requires S14A-SHR-ACCESS.
4. Entry point: Sign-in screen. Proposed operation `POST /sessions`.
5. Inputs: sign-in identifier, secret. The secret is never returned.
6. Preconditions: Account state is Active. Recovery, Locked, Suspended, Invited, and Deactivated are not Active.
7. Business rules: Sign-in does not activate a module, grant a role, or create an employee record. Identity-provider and multi-factor design remain unselected. AR-DEC-004 and the identity mechanism are open.
8. Validation: Unknown identifier and wrong secret return the same refusal. The response does not reveal whether the account exists.
9. Success: A session is created for the active account.
10. State change: No account lifecycle change on success. Repeated failed authentication may move Active to Locked when the lock policy is configured. The lock threshold is not selected here.
11. Records: Session record owned by MOD-048. Account state remains the identity record.
12. Cross-module effects: None until the user selects a business and opens an activated module.
13. Notification and audit: Failed and successful sign-in are audited. The secret is not written to audit.
14. API: `POST /sessions`. Success returns a session reference. Failure returns 403.
15. Failure: Invited, suspended, locked, or deactivated account returns 403.
16. Recovery: An expired session requires sign-in again. Recovery uses the account recovery path and does not restore a deactivated account by itself.
17. Acceptance: An invited user who has not accepted cannot open attendance. A suspended user cannot sign in. Historical records remain.
18. Sources: Stage 6 user activation blueprint; MOD-048 draft; S14A-SHR-ACCESS.
19. Unresolved: Identity architecture, multi-factor method, lock threshold, PX-DEC-003 in-progress work after suspension.
20. Dependencies: Tenant exists. Notifications are required for later invitation, not for this sign-in.

## FEAT-00115 Assign an application and create an access realm

- Classification: Specified with open limitation
- Operation class: Configuration change
- Module: MOD-048

1. Business objective: Bind a tenant to the identity realm that its users authenticate against, without creating operational business records.
2. Actor: Platform Superadmin.
3. Permission and scope: Platform authority, SYSTEM. A company administrator cannot create another tenant's realm.
4. Entry point: Platform tenant provisioning. Proposed operation `POST /platform/tenants/{id}/access-realm`.
5. Inputs: tenant identifier, realm name, allowed sign-in identifier type.
6. Preconditions: Tenant exists and is not retired.
7. Business rules: One tenant has one access realm for sign-in. The realm does not decide business membership. External identity integration remains optional and unspecified as architecture.
8. Validation: Realm name unique among tenants. A retired tenant cannot receive a new realm.
9. Success: The realm is recorded and users of that tenant authenticate through it.
10. State change: Tenant gains an assigned realm. No user becomes Active by this action.
11. Records: Access realm owned by MOD-048, linked to the tenant owned by MOD-050.
12. Cross-module effects: Invitation and sign-in use the assigned realm.
13. Notification and audit: Realm assignment audited.
14. API: `POST /platform/tenants/{id}/access-realm`.
15. Failure: Missing tenant 422. Duplicate realm 409. Company administrator 403.
16. Recovery: A failed assignment leaves the tenant without a usable sign-in realm. Users cannot authenticate until assignment succeeds.
17. Acceptance: Creating a realm does not invite a user. A second realm for the same tenant is refused.
18. Sources: MOD-048 draft; Stage 6 onboarding blueprint.
19. Unresolved: External identity architecture. MBD-001 tenant meaning.
20. Dependencies: FEAT-00216 tenant onboarding.

## FEAT-00221 Provision a user account for an invited person

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-048

1. Business objective: Create the login identity for a person who has been invited, distinct from the employee record.
2. Actor: Company Admin, or the tenant administrator during first-administrator bootstrap.
3. Permission and scope: `core.user.create`. Scope COMPANY pending AR-DEC-003, and only inside the current tenant.
4. Entry point: Create user and access. Proposed operation `POST /users`.
5. Inputs: normalized email, display name, optional employee link.
6. Preconditions: Actor is active and authorized. Tenant is in a state that allows administration. The first tenant administrator must already be able to administer before other users are invited. This bootstrap rule is a workzenX invariant proposed for review.
7. Business rules: User account and employee record are different. An employee may exist before invitation. Provisioning creates the account in Created or Invited. It does not set Active. Email uniqueness follows the identity model and does not merge two tenants.
8. Validation: Email required and normalized. Duplicate email in the same identity realm returns 409 and creates no second account. Employee link, when present, must belong to the same business and must not already be linked to another user in that business.
9. Success: Account exists and cannot yet operate.
10. State change: None to Created. Invitation sending is FEAT-00218 or the identity invitation action, and moves Created to Invited.
11. Records: User account owned by MOD-048. Optional link to employee owned by MOD-029 or the attendance minimum employee record.
12. Cross-module effects: No attendance, task, or role grant is created.
13. Notification and audit: Account creation audited. No operational notice to the invitee until invitation is sent.
14. API: `POST /users`. Idempotency S14A-SHR-IDEMPOTENCY.
15. Failure: Duplicate email 409. Invalid employee link 422. Missing permission 403.
16. Recovery: Retry with the same idempotency key returns the original account.
17. Acceptance: A created account cannot clock time. Creating the account does not create a second employee.
18. Sources: Stage 6 activation blueprint; original user fields ORG-0068 and ORG-0069; `core.user.create`.
19. Unresolved: PX-DEC-001 invitation window. PX-DEC-002 domain join.
20. Dependencies: Tenant and access realm. MOD-049 if a role is assigned in the same administrative flow; role assignment is a separate command.

## FEAT-00235 Select an authorized business context after sign-in

- Classification: Specified with open limitation
- Operation class: Configuration of the current session. Not a business-record state change.
- Module: MOD-048

1. Business objective: After sign-in, the user works inside one authorized business. Switching business changes the authorization context and does not copy records.
2. Actor: Signed-in user with at least one business membership.
3. Permission and scope: Membership in the selected business. No extra permission code is approved for context selection.
4. Entry point: Business context selector. Proposed operation `POST /sessions/current/business-context`.
5. Inputs: business identifier that the server already knows the user may enter.
6. Preconditions: Account Active. Membership active for that business.
7. Business rules: The server checks membership. A business the user does not belong to is refused even if the identifier is known. Records of the previous business are not visible in the new context. MBD-004 remains open for one person holding membership in more than one business; until that decision, a second membership is refused.
8. Validation: Business belongs to the current tenant. Membership is active.
9. Success: Subsequent commands use the selected business.
10. State change: Session context only.
11. Records: Session context owned by MOD-048. Membership owned by MOD-050.
12. Cross-module effects: Lists and commands filter to the selected business.
13. Notification and audit: Context switch audited.
14. API: `POST /sessions/current/business-context`.
15. Failure: Unknown business 403. Inactive membership 403.
16. Recovery: The previous context remains if the switch fails.
17. Acceptance: Changing a business identifier in a later request does not reveal another business's record.
18. Sources: Priority journey cross-business isolation; MBD-004.
19. Unresolved: MBD-004, MBD-001.
20. Dependencies: FEAT-00218 membership, FEAT-00096 sign-in.

## FEAT-00013 Configure roles and permissions

- Classification: Specified with open limitation
- Operation class: Configuration change
- Module: MOD-049

1. Business objective: A company administrator defines roles as sets of permission codes and does not grant execution by granting approval.
2. Actor: Company Admin.
3. Permission and scope: `core.role.manage`. COMPANY pending AR-DEC-003.
4. Entry point: Roles and permissions. Proposed operation `PUT /roles/{id}`.
5. Inputs: role name, permission codes, business applicability.
6. Preconditions: Administrator authorized. Codes are known permission codes.
7. Business rules: A role cannot include a permission the administrator is not allowed to grant. `*.approve` does not imply the matching execute permission. Original codes remain: `core.user.create`, `core.role.manage`, `core.tenant.configure`, `workforce.employee.create`, `workforce.employee.update`, `attendance.clock.execute`, `attendance.correction.approve`, `tasks.task.create`, `tasks.task.execute`, `facility.request.create`, `facility.request.manage`, `facility.work_order.assign`, `facility.work_order.verify`, `facility.work_order.execute`, `facility.work_order.view`, `housekeeping.cleaning.execute`, `housekeeping.lost_found.create`, `housekeeping.assignment.assign`, `housekeeping.inspection.verify`, `assets.asset.view`, `meetings.meeting.create`, `connect.integration.configure`, `connect.webhook.manage`, `audit.view`.
8. Validation: Unknown code 422. SYSTEM-only authority cannot be placed on a company role.
9. Success: Role version is stored. Existing grants use the role according to the grant, and the change is audited.
10. State change: Role definition updated. User operational records are not rewritten.
11. Records: Role and permission set owned by MOD-049.
12. Cross-module effects: Later authorization checks read the updated role.
13. Notification and audit: Role change audited.
14. API: `PUT /roles/{id}`. Stale version returns 409.
15. Failure: 403, 422, or 409. Prior role unchanged.
16. Recovery: Reload the current role version and resubmit.
17. Acceptance: A user whose role lacks `attendance.clock.execute` cannot clock, including when the client shows the control.
18. Sources: Permission matrix; original permission-code requirements.
19. Unresolved: AR-DEC-003 COMPANY scope. Additional permission codes for modules without original codes remain recommendations.
20. Dependencies: MOD-048 identity, MOD-050 business context.

## FEAT-00062 Restrict who can configure custom fields

- Classification: Developer contract for review
- Operation class: Configuration authorization rule
- Module: MOD-049

1. Business objective: Only an authorized administrator can add or change custom field definitions. Ordinary operators use fields and cannot redefine them.
2. Actor: Business administrator for definition. Operator for data entry.
3. Permission and scope: Custom-field definition requires a configuration permission. Controlled recommendation: `config.custom_field.manage`, scope business. This code is not an original stakeholder code.
4. Entry point: Custom field configuration. Proposed operation `POST /businesses/{id}/custom-fields`.
5. Inputs: field key, label, type, required rule, owning record type.
6. Preconditions: Module that owns the record type is active. Actor has the configuration permission.
7. Business rules: FEAT-00013 owns role definition. This feature owns the restriction that custom-field configuration is a separate authority from record create or execute. Changing a definition does not rewrite historical values already stored.
8. Validation: Field key unique for the record type in the business. Type is one of the global field conventions.
9. Success: Definition is available for later record entry.
10. State change: Definition record created or updated. No task or employee state changes.
11. Records: Custom field definition. Owning business. Record values remain with the operational module.
12. Cross-module effects: Task custom fields, FEAT-00034, consume the definition and do not redefine the authorization rule.
13. Notification and audit: Definition change audited.
14. API: `POST /businesses/{id}/custom-fields`.
15. Failure: Operator without configuration permission 403. Duplicate key 409.
16. Recovery: A refused change leaves the previous definition.
17. Acceptance: A task assignee can complete a required custom field and cannot add a new field definition.
18. Sources: Task draft FR-000008; global field conventions.
19. Unresolved: Whether custom fields may be tenant-shared. MBD-005.
20. Dependencies: FEAT-00013, FEAT-00220.

## FEAT-00222 Assign a business-specific role

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-049

1. Business objective: Grant a user a role that applies in one business, with a data scope.
2. Actor: Company Admin.
3. Permission and scope: `core.role.manage`.
4. Entry point: Create user and access. Proposed operation `PUT /users/{id}/grants`.
5. Inputs: user, role, scope, scope identifiers when the scope is not business-wide, grant version.
6. Preconditions: User belongs to the business. Role is grantable by the administrator.
7. Business rules: A grant in one business does not authorize another business. SYSTEM scope is refused for a company administrator. Scope identifiers are required when scope is OWN, TEAM, DEPARTMENT, SITE, or ASSIGNED and the grant is limited to named records. COMPANY meaning remains AR-DEC-003.
8. Validation: User, role, and scope identifiers belong to the same business. Stale grant version returns 409.
9. Success: Grant is active.
10. State change: Grant none or revoked to active. Revocation is the reverse command and does not delete audit history.
11. Records: Role grant and scope grant owned by MOD-049.
12. Cross-module effects: Module commands begin to accept or refuse the user according to the new grant.
13. Notification and audit: Grant change audited, including prior and new role.
14. API: `PUT /users/{id}/grants`.
15. Failure: Ungrantable role 403. Cross-business user 403. Missing scope identifiers 422.
16. Recovery: Reload grant version and resubmit.
17. Acceptance: A role granted in the hotel business does not let the user clock in the restaurant business.
18. Sources: Original user and role requirements; permission matrix.
19. Unresolved: AR-DEC-003, MBD-004.
20. Dependencies: FEAT-00221, FEAT-00013, FEAT-00218.

## FEAT-00223 Enforce tenant-level and business-level authorization

- Classification: Specified with open limitation
- Operation class: Authorization check used by commands and queries. Not itself a business state change.
- Module: MOD-049

1. Business objective: Every command and query is refused unless tenant membership, business membership, permission, and scope all allow it.
2. Actor: Server authorization on behalf of the calling user or API client.
3. Permission and scope: The permission and scope required by the called feature.
4. Entry point: Not a user screen. Applied inside each operation.
5. Inputs: Authenticated caller, server-derived tenant and business, target record, required permission.
6. Preconditions: Session exists.
7. Business rules: Tenant isolation and business isolation are both required. A tenant administrator is not automatically authorized for every business action unless a business grant exists. Hidden client controls are not enforcement. See S14A-SHR-ACCESS.
8. Validation: Target record business must equal the authorized business. Scope OWN sees only the caller's records. SITE sees records of granted sites. SYSTEM is platform authority only.
9. Success: The operation proceeds to its own validation.
10. State change: None.
11. Records: No new operational record. Denial audit when refused.
12. Cross-module effects: Applies to every module.
13. Notification and audit: Denied action audited for authorized security review.
14. API: Enforced on each proposed operation. No separate public bypass.
15. Failure: 403. Record unchanged.
16. Recovery: Caller obtains a proper grant. Retry does not succeed by changing the business identifier in the payload.
17. Acceptance: A site-scoped report excludes other sites. A forced client call without permission returns 403.
18. Sources: Original access rules; Stage 14 permission matrix; S14A-SHR-ACCESS.
19. Unresolved: AR-DEC-003, MBD-004, MBD-008.
20. Dependencies: FEAT-00222, FEAT-00235.

## FEAT-00216 Onboard a tenant

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-050

1. Business objective: Register a customer relationship, create the tenant isolation record, provision shared services, and invite the first tenant administrator. Do not activate operational modules.
2. Actor: Platform Superadmin.
3. Permission and scope: Platform authority, SYSTEM.
4. Entry point: Platform onboarding. Proposed operation `POST /platform/tenants`.
5. Inputs: customer name, primary contact, recorded commercial entitlement reference, first administrator email.
6. Preconditions: Entitlement record exists or is recorded in the same authorized platform flow. FEAT-00219.
7. Business rules: Tenant, company profile, legal entity, and business unit remain separate concepts while MBD-001, MBD-002, and MBD-003 are open. Onboarding creates the tenant in Provisioning. Shared services MOD-048, MOD-049, MOD-050, MOD-052, MOD-053, and MOD-057 are provisioned. Business modules stay inactive.
8. Validation: Customer name and contact required. Duplicate onboarding with the same idempotency key returns the original tenant.
9. Success: Tenant exists in Provisioning. First administrator invitation is sent. No business module is active.
10. State change: None to Provisioning. Later lifecycle is FEAT-00229.
11. Records: Tenant and onboarding record owned by MOD-050. Entitlement owned by MOD-057.
12. Cross-module effects: Access realm assignment FEAT-00115. Invitation of the first administrator.
13. Notification and audit: Invitation notice queued. Onboarding audited.
14. API: `POST /platform/tenants`. S14A-SHR-IDEMPOTENCY.
15. Failure: Missing entitlement 422. Company administrator caller 403.
16. Recovery: Failed onboarding leaves no operational workspace. Retry with the same key returns the original tenant.
17. Acceptance: A company administrator cannot provision another tenant. Onboarding does not activate attendance.
18. Sources: Stage 6 company and tenant onboarding blueprint; FEAT-00216.
19. Unresolved: MBD-001, MBD-002, MBD-009.
20. Dependencies: FEAT-00219, notification service, audit service.

## FEAT-00229 Manage tenant lifecycle states

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-050

1. Business objective: Move a tenant through provisioning, active, suspended, and retired without deleting history.
2. Actor: Platform Superadmin.
3. Permission and scope: Platform authority, SYSTEM.
4. Entry point: Tenant lifecycle. Proposed operation `POST /platform/tenants/{id}/actions/{action}`.
5. Inputs: tenant, action ACTIVATE, SUSPEND, RESTORE, or RETIRE, reason for suspend or retire.
6. Preconditions: Current state allows the action.
7. Business rules: Allowed path: Provisioning to Active after the first administrator has activated and required setup exists. Active to Suspended. Suspended to Active. Active or Suspended to Retired. Retired cannot return to Active by this command. Suspension stops new operational commands and keeps historical records. PX-DEC-003 remains open for in-progress work at suspension; Stage 14A refuses new commands and leaves in-progress records unchanged until that decision.
8. Validation: Reason required for SUSPEND and RETIRE.
9. Success: Tenant state changes.
10. State change: As the allowed path.
11. Records: Tenant lifecycle owned by MOD-050.
12. Cross-module effects: Suspended tenant users cannot start new module commands.
13. Notification and audit: Lifecycle change audited. Tenant administrator notified.
14. API: `POST /platform/tenants/{id}/actions/{action}`.
15. Failure: Illegal transition 409. Missing reason 422.
16. Recovery: Failed action leaves the prior tenant state.
17. Acceptance: Retiring a tenant does not delete attendance history. A suspended tenant cannot invite a new user.
18. Sources: Stage 6 onboarding blueprint; S14A-SHR-HISTORY.
19. Unresolved: PX-DEC-003, MBD-001.
20. Dependencies: FEAT-00216.

## FEAT-00217 Create a business inside an existing tenant

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-050

1. Business objective: Create an operating business unit with a name and business type, without activating its modules.
2. Actor: Tenant administrator.
3. Permission and scope: `core.tenant.configure`. COMPANY pending AR-DEC-003.
4. Entry point: Organization setup. Proposed operation `POST /businesses`.
5. Inputs: business name, business type, optional site.
6. Preconditions: Tenant Active. Administrator authorized.
7. Business rules: Business type may offer an industry template. It does not activate modules. MBD-010 remains open on whether a template is required or optional. The business is not operational until workspace readiness passes. See S14A-CAP-003.
8. Validation: Business name required and unique in the tenant.
9. Success: Business exists in Setup.
10. State change: None to Setup. Activation of the workspace is a later readiness command.
11. Records: Business unit owned by MOD-050.
12. Cross-module effects: Entitlement and activation later refer to this business. FEAT-00220.
13. Notification and audit: Business creation audited.
14. API: `POST /businesses`.
15. Failure: Duplicate name 409. Suspended tenant 403.
16. Recovery: Failed create leaves no partial business.
17. Acceptance: Creating a restaurant business does not activate point of sale.
18. Sources: Stage 6 onboarding blueprint; MBD-002 working separation.
19. Unresolved: MBD-002, MBD-009, MBD-010.
20. Dependencies: FEAT-00216, FEAT-00229 Active tenant.

## FEAT-00184 Add another business to an account

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-050

1. Business objective: Add a further business to a tenant that already has one, without changing the existing business configuration.
2. Actor: Tenant administrator.
3. Permission and scope: `core.tenant.configure`.
4. Entry point: Organization setup. Same create command as FEAT-00217, with the existing tenant as context.
5. Inputs: new business name, business type.
6. Preconditions: Tenant already has at least one business. Entitlement permits another business if the commercial record limits business count. The count rule is not invented here; if no limit is recorded, creation is allowed.
7. Business rules: The existing business keeps its modules, users, and records. The new business starts in Setup. Modules of one business do not appear in the other.
8. Validation: Name unique in the tenant.
9. Success: New business exists. Existing business unchanged.
10. State change: New business Setup. Existing businesses unchanged.
11. Records: New business unit owned by MOD-050.
12. Cross-module effects: None on existing operational records.
13. Notification and audit: Creation audited.
14. API: `POST /businesses`.
15. Failure: Duplicate name 409.
16. Recovery: Existing business remains usable if the new create fails.
17. Acceptance: Adding a software-company business does not deactivate the hotel business.
18. Sources: Solution builder representative results; FEAT-00184.
19. Unresolved: MBD-002, MBD-009.
20. Dependencies: FEAT-00217.

## FEAT-00152 Operate multiple businesses inside one tenant

- Classification: Specified with open limitation
- Operation class: Read and isolation rule. Operational commands still belong to each module.
- Module: MOD-050

1. Business objective: One tenant can hold more than one business, and each business operates its own activated modules and records.
2. Actor: Tenant administrator for structure. Business user for operations.
3. Permission and scope: Membership and grants inside the current business. S14A-SHR-ACCESS.
4. Entry point: Business context and organization view.
5. Inputs: Current business context.
6. Preconditions: More than one business exists. User has membership in the business being operated.
7. Business rules: Operational records carry the owning business. A user sees another business only through an authorized membership or an explicit cross-business grant. MBD-004 and MBD-005 remain open, so Stage 14A does not allow shared operational records or multi-business membership as a default.
8. Validation: Every operational read is filtered by the current business.
9. Success: Each business completes its own operations.
10. State change: None from this feature itself.
11. Records: Business membership and business ownership marker.
12. Cross-module effects: All modules inherit the isolation rule.
13. Notification and audit: Cross-business denial audited.
14. API: Reads use server business context.
15. Failure: Cross-business read returns 403.
16. Recovery: User switches to an authorized business. FEAT-00235.
17. Acceptance: A hotel reservation is not listed in the restaurant business.
18. Sources: Multi-business addendum; priority journey isolation.
19. Unresolved: MBD-001 through MBD-005, MBD-008.
20. Dependencies: FEAT-00217, FEAT-00223.

## FEAT-00100 Switch or separate organizational accounts

- Classification: Specified with open limitation
- Operation class: Session context command
- Module: MOD-050

1. Business objective: A person who is authorized for more than one tenant or business leaves the current organizational context and enters another authorized context.
2. Actor: Signed-in user.
3. Permission and scope: Existing membership in the target context.
4. Entry point: Account or business switcher. Proposed operation `POST /sessions/current/organization-context`.
5. Inputs: target tenant or business the server has already authorized.
6. Preconditions: Account Active.
7. Business rules: Switching does not merge accounts, copy records, or carry the previous permission set into the new context. Until MBD-004 is decided, membership in a second business of the same tenant remains refused, so this switch is limited to contexts the user is already authorized to enter.
8. Validation: Target context is one the session may enter.
9. Success: Later commands use the new context.
10. State change: Session context only.
11. Records: Session context.
12. Cross-module effects: Open unsaved client work is not submitted by the switch. The server does not move records.
13. Notification and audit: Switch audited.
14. API: `POST /sessions/current/organization-context`.
15. Failure: Unauthorized target 403. Prior context remains.
16. Recovery: User remains in the previous authorized context.
17. Acceptance: Switching away from a business hides that business's task list.
18. Sources: MOD-050 feature inventory; isolation journey.
19. Unresolved: MBD-004.
20. Dependencies: FEAT-00235.

## FEAT-00119 Enable organization structure inside one account

- Classification: Specified with open limitation
- Operation class: Configuration change
- Module: MOD-050

1. Business objective: Turn on organization structure for a tenant so businesses, sites, and locations can be maintained.
2. Actor: Tenant administrator.
3. Permission and scope: `core.tenant.configure`.
4. Entry point: Organization settings. Proposed operation `POST /tenant/organization-structure/enable`.
5. Inputs: confirmation that structure maintenance is enabled.
6. Preconditions: Tenant Active.
7. Business rules: Enabling structure does not create a legal-entity hierarchy. Nesting remains MBD-003. Sites and locations can be maintained after enablement. FEAT-00231.
8. Validation: Repeated enable is idempotent and does not create a second structure record.
9. Success: Structure maintenance is available.
10. State change: Structure disabled to enabled.
11. Records: Tenant organization setting owned by MOD-050.
12. Cross-module effects: Workforce and attendance may reference sites after they exist.
13. Notification and audit: Enablement audited.
14. API: `POST /tenant/organization-structure/enable`.
15. Failure: Unauthorized 403.
16. Recovery: Prior setting remains if enablement fails.
17. Acceptance: Enabling structure does not create a subsidiary or approve a parent-child legal hierarchy.
18. Sources: MOD-050 feature inventory; MBD-003.
19. Unresolved: MBD-003.
20. Dependencies: FEAT-00216.

## FEAT-00103 Create a legal entity and organization hierarchy

- Classification: Decision-dependent
- Operation class: State-changing command, blocked for hierarchy semantics
- Module: MOD-050

1. Business objective: Record a legal entity when the customer needs a legal name and tax identity, without treating that record as the workspace.
2. Actor: Tenant administrator.
3. Permission and scope: `core.tenant.configure`.
4. Entry point: Organization setup. Proposed operation `POST /legal-entities`.
5. Inputs: legal name. Tax identity and address only when a later localization policy requires them.
6. Preconditions: Tenant Active.
7. Business rules: A legal entity record may be stored as a named record. Parent, subsidiary, branch, and property nesting is not approved. MBD-002 and MBD-003 remain open. A branch cannot be used as a substitute for an independent legal entity once those decisions are made; Stage 14A does not implement nesting.
8. Validation: Legal name required. Hierarchy parent, if submitted, is refused while MBD-003 is open.
9. Success: Legal entity record exists without a hierarchy.
10. State change: Legal entity created. No business is activated.
11. Records: Legal entity owned by MOD-050.
12. Cross-module effects: None until a later decision binds a business to a legal entity.
13. Notification and audit: Creation audited.
14. API: `POST /legal-entities`.
15. Failure: Hierarchy submission 409 with the open decision named. Missing name 422.
16. Recovery: No partial hierarchy is stored.
17. Acceptance: Creating a legal entity does not create a hotel property or a workspace.
18. Sources: Stage 6 onboarding concepts; MBD-002; MBD-003.
19. Unresolved: MBD-002, MBD-003, jurisdiction tax identity. GAP related localization remains open.
20. Dependencies: FEAT-00119.

## FEAT-00231 Manage business units and locations

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-050

1. Business objective: Maintain sites and locations that operational modules can reference.
2. Actor: Company Admin.
3. Permission and scope: `core.tenant.configure`. COMPANY pending AR-DEC-003.
4. Entry point: Configure site and location. Proposed operation `POST /sites` and `POST /locations`.
5. Inputs: site code, site name, location name, parent location, active flag.
6. Preconditions: Business exists. Organization structure enabled.
7. Business rules: Site code unique in the tenant. Location parent cannot form a cycle. An inactive site rejects new transactions and keeps history. A location belongs to one site.
8. Validation: Parent location belongs to the same site. Inactive site cannot receive a new location used by a new transaction.
9. Success: Site or location is stored.
10. State change: Site active or inactive. Location active or inactive.
11. Records: Site and location owned by MOD-050.
12. Cross-module effects: Attendance, facility, and hotel operations may reference an active site.
13. Notification and audit: Site and location changes audited.
14. API: `POST /sites`. Duplicate site code 409.
15. Failure: Cycle 422. Duplicate code 409. Unauthorized 403.
16. Recovery: Failed create leaves no second site.
17. Acceptance: A facility request cannot use a location from another site.
18. Sources: Original site fields; priority journey tenant and company setup.
19. Unresolved: AR-DEC-003. Whether a property is a site or a business remains related to MBD-002.
20. Dependencies: FEAT-00119, FEAT-00217.

## FEAT-00218 Invite a user into a tenant and business

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-050

1. Business objective: Invite a person into a tenant and one business, and leave the account unable to operate until acceptance and activation.
2. Actor: Company Admin.
3. Permission and scope: `core.user.create` and `core.role.manage`.
4. Entry point: Create user and access. Proposed operation `POST /users/invitations`.
5. Inputs: email, display name, business, role, scope, optional employee link.
6. Preconditions: Inviter authorized. Role grantable. Business active or in setup that allows membership.
7. Business rules: Invitation creates membership in the named business only. An invited user cannot operate. Expiry, cancellation, resend, and reinvitation are distinct. The acceptance window is configurable. PX-DEC-001 does not require a specific window. Domain join is not the specified path. PX-DEC-002.
8. Validation: Normalized email. Grantable role. SYSTEM scope refused. Scope identifiers required when scope is not business-wide.
9. Success: Invitation exists. Account is Invited.
10. State change: Created or absent account to Invited. Acceptance moves Invited to Active. Expiry moves Invited to Invitation expired. Cancel returns Invited to Created.
11. Records: Invitation and membership owned with MOD-048 and MOD-050. Role grant owned by MOD-049.
12. Cross-module effects: Activation does not create attendance records.
13. Notification and audit: Invitation notice queued. Invitation audited.
14. API: `POST /users/invitations`. Same key and email return the original invitation.
15. Failure: Duplicate active invitation 409. Ungrantable role 403.
16. Recovery: Resend keeps the same invitation identity. A cancelled invitation cannot be accepted.
17. Acceptance: An invited account is refused on a clock request. A repeated invitation does not create a second user.
18. Sources: Stage 6 activation blueprint; priority journey user invitation; original invitation fields.
19. Unresolved: PX-DEC-001, PX-DEC-002, MBD-004.
20. Dependencies: FEAT-00221, FEAT-00222, FEAT-00193.

## FEAT-00230 Grant a user membership in more than one business

- Classification: Decision-dependent
- Operation class: State-changing command, refused until decided
- Module: MOD-050

1. Business objective: Record the requested ability to place one user in more than one business.
2. Actor: Tenant administrator.
3. Permission and scope: `core.user.create` and `core.tenant.configure`.
4. Entry point: Membership administration.
5. Inputs: user, second business, role for that business.
6. Preconditions: User already belongs to one business in the tenant.
7. Business rules: MBD-004 is open. Stage 14A refuses a second business membership. The refusal is the current operating rule, not an approval of single-business membership as the final product rule.
8. Validation: Second membership request returns 409 and names MBD-004.
9. Success: Not available while MBD-004 is open.
10. State change: None.
11. Records: No second membership is stored.
12. Cross-module effects: Cross-business task assignment remains refused. FEAT-00209.
13. Notification and audit: Refusal audited.
14. API: Proposed membership command returns 409 while the decision is open.
15. Failure: 409 decision open.
16. Recovery: No recovery action creates the membership before the decision.
17. Acceptance: Granting a second business membership is refused and the first membership remains.
18. Sources: MBD-004; Stage 6 activation blueprint.
19. Unresolved: MBD-004.
20. Dependencies: FEAT-00218.

## FEAT-00186 Share or restrict a record by company

- Classification: Decision-dependent
- Operation class: Configuration and authorization rule
- Module: MOD-050

1. Business objective: Keep operational records inside the owning business unless a later sharing decision allows otherwise.
2. Actor: Tenant administrator for any future share grant. Operational user for ordinary access.
3. Permission and scope: Current business membership. Share grant is not approved.
4. Entry point: Record access. No share screen is approved.
5. Inputs: record identifier.
6. Preconditions: Record belongs to a business.
7. Business rules: MBD-005 is open. Stage 14A restricts the record to the owning business. A share request is refused and audited. This restriction does not decide the final sharing model.
8. Validation: Reader business must own the record.
9. Success: Authorized owner-business read returns the record.
10. State change: None.
11. Records: Owning business stored on the operational record.
12. Cross-module effects: Reports follow the same restriction. MBD-008.
13. Notification and audit: Cross-business read refusal audited.
14. API: `GET` of a record outside the current business returns 403.
15. Failure: 403.
16. Recovery: No share workaround is provided.
17. Acceptance: A restaurant user cannot open a hotel reservation by identifier.
18. Sources: MBD-005; isolation journey.
19. Unresolved: MBD-005, MBD-008.
20. Dependencies: FEAT-00152, FEAT-00223.

## FEAT-00187 Configure inter-company transactions

- Classification: Decision-dependent
- Operation class: Configuration change, not enabled
- Module: MOD-050

1. Business objective: Record that inter-company transactions are a requested capability and are not specified as an operating path.
2. Actor: Tenant administrator.
3. Permission and scope: `core.tenant.configure`.
4. Entry point: None approved.
5. Inputs: None accepted.
6. Preconditions: Not applicable while blocked.
7. Business rules: Cross-business charges, including a restaurant charge to another business, remain blocked. HRS-DEC-008 and MBD-004. No inter-company posting rule is invented.
8. Validation: Any enable command returns 409.
9. Success: Not available.
10. State change: None.
11. Records: None.
12. Cross-module effects: Folio, POS, and accounting do not post across businesses.
13. Notification and audit: Refusal audited.
14. API: No proposed success operation.
15. Failure: 409.
16. Recovery: None.
17. Acceptance: Enabling inter-company transactions is refused.
18. Sources: HRS-DEC-008; MBD-004.
19. Unresolved: HRS-DEC-008, MBD-004, MBD-005.
20. Dependencies: Stakeholder decision before any contract can close.

## FEAT-00219 Record customer module entitlement

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-057

1. Business objective: Record whether a customer may select a module. Entitlement does not activate the module or grant a role.
2. Actor: Platform Superadmin.
3. Permission and scope: Platform authority, SYSTEM.
4. Entry point: Customer entitlement. Proposed operation `POST /platform/tenants/{id}/entitlements`.
5. Inputs: tenant, catalog module identifier, entitled or withdrawn, effective time.
6. Preconditions: Tenant exists. Catalog module is published. S14A-CAP-001.
7. Business rules: Entitlement is separate from activation, account state, membership, and permission. Withdrawal stops new selection and new activation. It does not delete history. Pricing is out of scope.
8. Validation: Module identifier is canonical and published. A draft catalog item cannot be entitled.
9. Success: Entitlement is recorded.
10. State change: Not entitled to entitled, or entitled to withdrawn.
11. Records: Entitlement owned by MOD-057.
12. Cross-module effects: Activation FEAT-00220 reads entitlement and refuses an unentitled module.
13. Notification and audit: Entitlement change audited.
14. API: `POST /platform/tenants/{id}/entitlements`.
15. Failure: Unpublished module 422. Company administrator 403.
16. Recovery: Failed write leaves the previous entitlement.
17. Acceptance: Recording attendance entitlement does not activate attendance and does not let an employee clock.
18. Sources: Stage 6 SaaS configuration blueprint; MOD-057 draft.
19. Unresolved: MBD-009 whether entitlement is tenant-wide or business-specific. Stage 14A records entitlement on the tenant and activation on the business as a provisional split, labeled open.
20. Dependencies: S14A-CAP-001, FEAT-00216.

## FEAT-00220 Activate or deactivate a module for a business

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-057

1. Business objective: Activate an entitled module for one business, or deactivate it without deleting history.
2. Actor: Company Admin.
3. Permission and scope: `core.tenant.configure`. Activation scope remains MBD-009. Stage 14A uses business-level activation as a provisional rule.
4. Entry point: Module activation. Proposed operation `POST /businesses/{id}/module-activations`.
5. Inputs: business, module identifier, action ACTIVATE or DEACTIVATE.
6. Preconditions: Module published and entitled. Mandatory dependencies active. Required master data present for that module.
7. Business rules: Attendance can be activated without payroll. A submodule cannot be activated unless its module is active. S14A-CAP-004. Deactivation stops new operations and does not delete history. Optional modules stay inactive and do not block unrelated modules. Task management can be active without configurable workflow management.
8. Validation: Missing entitlement, inactive dependency, or missing master data returns 422. Failed activation leaves the previous activation set.
9. Success: Module is active or inactive for that business.
10. State change: Inactive to active, or active to inactive.
11. Records: Business module activation owned by MOD-057.
12. Cross-module effects: Operational commands of that module begin to be accepted or refused.
13. Notification and audit: Activation change audited.
14. API: `POST /businesses/{id}/module-activations`.
15. Failure: 422 or 403. Prior set unchanged.
16. Recovery: Correct the missing dependency and retry. Do not partially activate.
17. Acceptance: Activating attendance without payroll succeeds. Activating a submodule whose module is inactive is refused.
18. Sources: MOD-057 draft; dependency register; solution builder blueprint.
19. Unresolved: MBD-009, PX-DEC-007.
20. Dependencies: FEAT-00219, module dependency register.

## FEAT-00012 Configure screens and property controls

- Classification: Specified with open limitation
- Operation class: Configuration change
- Module: MOD-057

1. Business objective: Store business configuration controls that screens read, without treating configuration as module activation.
2. Actor: Business administrator.
3. Permission and scope: `core.tenant.configure` for business controls. Hotel property controls also require the property module to be active when the control belongs to MOD-001.
4. Entry point: Business configuration. Proposed operation `PUT /businesses/{id}/configuration`.
5. Inputs: control key, value, business.
6. Preconditions: Business exists. Actor authorized.
7. Business rules: Configuration does not entitle or activate a module. A control for an inactive module is stored only if the module owner allows pre-activation setup; otherwise the write is refused. Property controls do not invent a missing reservation or room module.
8. Validation: Control key is known to the owning module. Value matches the control type.
9. Success: Configuration value stored.
10. State change: Configuration record updated. Operational records are not rewritten unless a named recalculation is requested. FEAT-00077.
11. Records: Configuration owned by MOD-057, with the owning module named on the control.
12. Cross-module effects: Screens read the new value after commit.
13. Notification and audit: Configuration change audited.
14. API: `PUT /businesses/{id}/configuration`.
15. Failure: Unknown key 422. Inactive owning module 409.
16. Recovery: Prior value remains.
17. Acceptance: Changing a screen control does not activate a module.
18. Sources: MOD-057 draft operating distinctions.
19. Unresolved: MBD-005 for shared versus business controls.
20. Dependencies: FEAT-00217.

## FEAT-00077 Recalculate synchronized operational data

- Classification: Specified with open limitation
- Operation class: Background job
- Module: MOD-057

1. Business objective: Recalculate derived operational figures after a committed source change, without letting the recalculation invent source records.
2. Actor: System job, started after a committed source change or by an authorized administrator.
3. Permission and scope: Administrator command uses `core.tenant.configure`. The job runs inside the business of the source record.
4. Entry point: Not an ordinary edit. Proposed operation `POST /businesses/{id}/recalculations`.
5. Inputs: business, recalculation type, source record reference.
6. Preconditions: Source record exists and is committed.
7. Business rules: Recalculation reads committed records. It does not change the source lifecycle. A failed recalculation leaves the previous derived value and records the failure. The job mechanism is an architecture choice and is not selected.
8. Validation: Unknown recalculation type 422. Source outside the business 403.
9. Success: Derived value updated and marked with the source version used.
10. State change: Derived record only.
11. Records: Derived operational value. Source remains with its owning module.
12. Cross-module effects: Reports read the committed derived value.
13. Notification and audit: Recalculation failure audited. Success audited for administrator-started jobs.
14. API: `POST /businesses/{id}/recalculations`.
15. Failure: 422, 403, or job failure with prior derived value kept.
16. Recovery: Retry the job. Do not edit the source to force a number.
17. Acceptance: A failed recalculation does not delete the source attendance or reservation record.
18. Sources: MOD-057 feature inventory.
19. Unresolved: Background job architecture.
20. Dependencies: Owning operational module active.

## FEAT-00232 Classify master data as tenant-shared or business-specific

- Classification: Decision-dependent
- Operation class: Configuration change
- Module: MOD-057

1. Business objective: Keep each master-data type classified, while the sharing decision remains open.
2. Actor: Tenant administrator.
3. Permission and scope: `core.tenant.configure`.
4. Entry point: Master-data classification. Proposed operation `PUT /master-data/{type}/classification`.
5. Inputs: master-data type, requested classification.
6. Preconditions: Master-data type exists.
7. Business rules: MBD-005 is open. Stage 14A stores operational records as business-specific. A request to classify operational records as tenant-shared is refused. Reference lists required for platform operation, such as the canonical module catalog, remain platform-owned and are not customer master data.
8. Validation: Unknown type 422. Tenant-shared operational classification 409 naming MBD-005.
9. Success: Business-specific classification recorded for the type.
10. State change: Classification record updated only when the requested class is business-specific.
11. Records: Classification owned by MOD-057.
12. Cross-module effects: Modules continue to isolate operational records by business.
13. Notification and audit: Classification attempt audited.
14. API: `PUT /master-data/{type}/classification`.
15. Failure: 409 while sharing is undecided.
16. Recovery: Existing business isolation remains.
17. Acceptance: Classifying employee records as tenant-shared is refused.
18. Sources: MBD-005; MOD-057 draft.
19. Unresolved: MBD-005.
20. Dependencies: FEAT-00152.

## S14A-CAP-001 Publish the platform catalog

- Classification: Developer contract for review
- Operation class: State-changing command
- Catalog note: No canonical feature is named platform catalog publication. MOD-057 owns entitlement and activation. This contract does not add a feature identifier.

1. Business objective: Platform administration publishes catalog items that customers may later be entitled to select.
2. Actor: Platform Superadmin.
3. Permission and scope: Platform authority, SYSTEM. Controlled recommendation: `platform.catalog.publish`.
4. Entry point: Catalog publication. Proposed operation `POST /platform/catalog/{id}/publish`.
5. Inputs: catalog item identifier.
6. Preconditions: Item is draft. Parent module of a submodule is already published.
7. Business rules: A submodule cannot be published without its published module. Publication makes the item eligible for entitlement. It does not entitle a customer or activate a business module. Retirement stops new entitlement and does not delete customer history.
8. Validation: Unknown item 422. Submodule with draft parent 422.
9. Success: Item published.
10. State change: Draft to published. Published to retired.
11. Records: Catalog item and publication state. Platform-owned.
12. Cross-module effects: FEAT-00219 may entitle a published item.
13. Notification and audit: Publication audited with prior and new state.
14. API: `POST /platform/catalog/{id}/publish`. Concurrent publish returns 409.
15. Failure: Prior publication state remains.
16. Recovery: Retry after the parent is published.
17. Acceptance: Publishing a submodule whose module is draft is refused.
18. Sources: Priority journey SaaS configuration; Stage 6 catalog blueprint.
19. Unresolved: PX-DEC-004 second reviewer is not required by this specification.
20. Dependencies: Canonical catalog identifiers remain unchanged.

## S14A-CAP-002 Configure and apply a workspace template

- Classification: Specified with open limitation
- Operation class: Configuration change for template publication. State-changing command for apply.
- Catalog note: No canonical feature identifier. Related modules MOD-057 and MOD-050. MBD-007 remains open.

1. Business objective: Keep a reusable template separate from the live workspace. Applying a published template fills a customer workspace and does not rewrite an existing workspace later.
2. Actor: Platform Superadmin publishes. Company Admin applies.
3. Permission and scope: Publish uses platform authority. Apply uses `core.tenant.configure`.
4. Entry point: Template review, then apply. Proposed operations `POST /platform/workspace-templates/{id}/publish` and `POST /workspaces/{id}/apply-template`.
5. Inputs: template identifier, template version, target workspace.
6. Preconditions: Template published. Modules in the template are entitled. Draft template cannot be applied.
7. Business rules: Editing a template does not change a workspace already created from it. Automatic upgrade is not the specified path. PX-DEC-005. Empty workspace remains allowed and provisional while MBD-010 is open. PX-DEC-006. Template authority, platform or business, remains MBD-007; Stage 14A allows platform publication and refuses customer publication until that decision.
8. Validation: Unpublished template 422. Unentitled module in template 422.
9. Success: Workspace configuration records the applied template version.
10. State change: Template draft to published. Workspace receives the applied configuration. Operational records are not created by preview.
11. Records: Template and template version platform-owned. Workspace instance customer-owned.
12. Cross-module effects: Apply does not bypass FEAT-00220 activation checks.
13. Notification and audit: Publish and apply audited.
14. API: As named above. Failed apply leaves the live workspace unchanged.
15. Failure: 422 or 409.
16. Recovery: Workspace remains on its previous configuration.
17. Acceptance: A draft template cannot be applied. A later template edit does not change the applied workspace.
18. Sources: Stage 6 workspace template blueprint.
19. Unresolved: MBD-007, MBD-010, PX-DEC-005, PX-DEC-006.
20. Dependencies: S14A-CAP-001, FEAT-00219.

## S14A-CAP-003 Build and activate a workspace solution

- Classification: Specified with open limitation
- Operation class: Configuration commands followed by an activation command
- Catalog note: No canonical feature identifier. The builder uses MOD-057, MOD-050, and MOD-049.

1. Business objective: Turn entitlement and an optional template into a workspace that can be activated only after readiness checks pass.
2. Actor: Tenant administrator or Company Admin.
3. Permission and scope: `core.tenant.configure`.
4. Entry point: Solution builder. Proposed operations for selection, readiness, and `POST /workspaces/{id}/activate`.
5. Inputs: business, optional template, selected modules, required master data, role templates, workflow template references.
6. Preconditions: Tenant Active. Business exists. Entitlement recorded.
7. Business rules: Builder steps remain: show entitlement; show business and type; offer template or empty start; preview; change only entitled selections; resolve mandatory dependencies; confirm shared services; collect required master data; select role and workflow templates; record required policies; run readiness; activate. An unentitled module cannot be selected. Attendance can activate without hotel, payroll, tasks, or full HRM. Activation waits until mandatory dependencies are selected or active.
8. Validation: Readiness failure returns 422 and lists missing dependency or master data.
9. Success: Workspace becomes operational for the activated modules.
10. State change: Workspace Setup to Active. Module activation records are written through FEAT-00220.
11. Records: Workspace configuration owned by MOD-050 and MOD-057.
12. Cross-module effects: First operational command is allowed only after activation.
13. Notification and audit: Activation audited.
14. API: `POST /workspaces/{id}/activate`.
15. Failure: Readiness failure leaves the workspace inactive.
16. Recovery: Complete the missing setup and rerun readiness.
17. Acceptance: An attendance-only workspace can activate without hotel modules. A draft template cannot be the source of activation.
18. Sources: Stage 6 solution builder blueprint.
19. Unresolved: MBD-009, MBD-010, PX-DEC-006.
20. Dependencies: S14A-CAP-002, FEAT-00220, FEAT-00231 where the selected module requires a site.

## S14A-CAP-004 Activate or deactivate a submodule

- Classification: Developer contract for review
- Operation class: State-changing command
- Catalog note: FEAT-00220 covers module activation. Submodule activation is required by the catalog rule and has no separate feature identifier.

1. Business objective: Activate a submodule only when its parent module is active for the same business.
2. Actor: Company Admin.
3. Permission and scope: `core.tenant.configure`.
4. Entry point: Module activation. Proposed operation `POST /businesses/{id}/submodule-activations`.
5. Inputs: business, submodule identifier, action.
6. Preconditions: Parent module active. Submodule published. Entitlement covers the parent module.
7. Business rules: A submodule cannot be published or activated without its module. Deactivation stops new submodule operations and keeps history.
8. Validation: Inactive parent 422.
9. Success: Submodule active or inactive.
10. State change: Inactive to active, or active to inactive.
11. Records: Submodule activation owned by MOD-057.
12. Cross-module effects: Features of that submodule become operable.
13. Notification and audit: Activation audited.
14. API: `POST /businesses/{id}/submodule-activations`.
15. Failure: Prior activation unchanged.
16. Recovery: Activate the parent module first.
17. Acceptance: Activating SUB-0046 while MOD-031 is inactive is refused.
18. Sources: Stage 14 module activation rule; canonical parent relationship.
19. Unresolved: MBD-009.
20. Dependencies: FEAT-00220, S14A-CAP-001.

## FEAT-00224 Create and maintain an employee record

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-029

1. Business objective: Create and maintain the workforce employee record used by HR and, when HR is active, by attendance.
2. Actor: HR / Workforce Admin.
3. Permission and scope: `workforce.employee.create` and `workforce.employee.update`. Scope COMPANY or SITE pending AR-DEC-003.
4. Entry point: Create or update employee. Proposed operation `POST /employees`.
5. Inputs: employee identifier, display name, business membership, active state, and other fields the business marks required. Minimum fields remain provisional under WFM-DEC-002.
6. Preconditions: MOD-029 active, or the caller is using attendance minimum data under FEAT-00196 when MOD-029 is inactive. This feature requires MOD-029.
7. Business rules: Employee and user are different records. An employee can exist before invitation. Employee identifier unique in the business. Deactivation keeps history and stops new assignment.
8. Validation: Required minimum fields. Duplicate identifier 409.
9. Success: Employee record stored.
10. State change: Employee active or inactive. This is not user account activation.
11. Records: Employee owned by MOD-029.
12. Cross-module effects: Attendance may reference the employee when both modules are active. DEP-0005.
13. Notification and audit: Employee create and update audited.
14. API: `POST /employees`.
15. Failure: 422 or 409.
16. Recovery: Failed create stores no employee.
17. Acceptance: Creating an employee does not create a login account.
18. Sources: MOD-029 draft; WFM-DEC-002; original employee fields.
19. Unresolved: WFM-DEC-002, MBD-004.
20. Dependencies: FEAT-00217, MOD-029 activation.

## FEAT-00148 Configure location and workforce settings

- Classification: Developer contract for review
- Operation class: Configuration change
- Module: MOD-029

1. Business objective: Store workforce settings that employee and attendance operations read, including the locations those operations may use.
2. Actor: HR / Workforce Admin.
3. Permission and scope: `workforce.employee.update` for workforce settings. Site records remain `core.tenant.configure`.
4. Entry point: Workforce settings. Proposed operation `PUT /businesses/{id}/workforce-settings`.
5. Inputs: allowed site identifiers, employee numbering rule, whether attendance may use the minimum employee record.
6. Preconditions: Business exists. Sites referenced are active.
7. Business rules: Workforce settings do not create sites. A setting cannot point at another business's site. Jurisdiction leave, break, and overtime rules are not stored as invented statutory defaults. WFM-DEC-008.
8. Validation: Site belongs to the business.
9. Success: Settings stored.
10. State change: Configuration only.
11. Records: Workforce settings owned by MOD-029.
12. Cross-module effects: Attendance reads the minimum-employee setting when HRM is inactive only through FEAT-00196, which does not require MOD-029.
13. Notification and audit: Settings change audited.
14. API: `PUT /businesses/{id}/workforce-settings`.
15. Failure: Foreign site 422.
16. Recovery: Prior settings remain.
17. Acceptance: A workforce setting cannot reference another business's site.
18. Sources: MOD-029 feature inventory; site ownership.
19. Unresolved: WFM-DEC-008, AR-DEC-003.
20. Dependencies: FEAT-00231.

## FEAT-00225 Assign an employee to one or more businesses

- Classification: Decision-dependent
- Operation class: State-changing command, multi-business assignment refused
- Module: MOD-029

1. Business objective: Assign an employee to the business that owns the employee record.
2. Actor: HR / Workforce Admin.
3. Permission and scope: `workforce.employee.update`.
4. Entry point: Employee record. Proposed operation `POST /employees/{id}/business-assignment`.
5. Inputs: employee, business.
6. Preconditions: Employee exists in the current business.
7. Business rules: Assignment to the owning business is allowed. Assignment to a second business is refused while MBD-004 is open.
8. Validation: Second business returns 409 naming MBD-004.
9. Success: Employee remains assigned to the owning business.
10. State change: None for a repeated owning-business assignment. Second business is not stored.
11. Records: Employee business ownership.
12. Cross-module effects: Attendance and tasks see the employee only in that business.
13. Notification and audit: Refusal audited.
14. API: `POST /employees/{id}/business-assignment`.
15. Failure: 409.
16. Recovery: None that creates the second assignment.
17. Acceptance: Assigning one employee to two businesses is refused.
18. Sources: MBD-004; Stage 6 identity relationships.
19. Unresolved: MBD-004.
20. Dependencies: FEAT-00224.

## FEAT-00226 Onboard and offboard an employee

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-029

1. Business objective: Mark an employee as onboarded for work assignment, and offboard the employee without deleting history or silently deactivating the user account.
2. Actor: HR / Workforce Admin.
3. Permission and scope: `workforce.employee.update`.
4. Entry point: Employee lifecycle. Proposed operation `POST /employees/{id}/actions/{onboard|offboard}`.
5. Inputs: employee, effective date, offboard reason.
6. Preconditions: Employee record exists.
7. Business rules: Onboarding an employee does not activate a user account. Offboarding stops new work assignment. It does not by itself deactivate the login. Account deactivation is a separate identity command. In-progress work at offboarding remains visible and is not silently completed. PX-DEC-003 is the related open suspension decision and is not closed here.
8. Validation: Offboard reason required. Effective date required.
9. Success: Employee onboarding state changes.
10. State change: Not onboarded to onboarded. Onboarded to offboarded.
11. Records: Employee lifecycle owned by MOD-029.
12. Cross-module effects: Offboarded employee cannot receive a new task assignment or a new shift assignment.
13. Notification and audit: Lifecycle change audited.
14. API: `POST /employees/{id}/actions/offboard`.
15. Failure: Missing reason 422. Already offboarded 409.
16. Recovery: History remains. Rehire is a new authorized action and is not specified as automatic reactivation.
17. Acceptance: Offboarding an employee does not delete attendance history and does not by itself deactivate the user.
18. Sources: Stage 6 employee and user separation; MOD-029 draft.
19. Unresolved: PX-DEC-003, WFM-DEC-002.
20. Dependencies: FEAT-00224.

## Attendance minimum employee fallback used by the foundation

FEAT-00196 is specified in the workforce journey contract because attendance owns the fallback record. The foundation rule is: when MOD-029 is inactive, attendance may register the minimum employee record. That fallback does not create an HR employee record and does not require purchase of MOD-029. DEP-0005.
