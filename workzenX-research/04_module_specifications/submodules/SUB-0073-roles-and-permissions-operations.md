# SUB-0073 Roles and permissions operations

Status: Phase 4 submodule specification draft. Not implementation-ready.
Parent module: MOD-049 Roles and permissions

## Feature inventory

- FEAT-00013 Configure roles and permissions (VERIFIED). FR-000002: The system shall allow an authorized administrator to configure roles and the permissions attached to those roles.
- FEAT-00062 Restrict who can configure custom fields (VERIFIED). FR-000017: The system shall restrict custom-field configuration to users who hold that permission.
- FEAT-00222 Assign a business-specific role (PROPOSED). FR-000070: The system shall allow a role assignment to be scoped to one business, and one user may hold different roles in different businesses.
- FEAT-00223 Enforce tenant-level and business-level authorization (PROPOSED). FR-000071: The system shall enforce tenant-level and business-level authorization on each protected action.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000002 (VERIFIED): The system shall allow an authorized administrator to configure roles and the permissions attached to those roles.
- FR-000017 (VERIFIED): The system shall restrict custom-field configuration to users who hold that permission.
- FR-000070 (PROPOSED): The system shall allow a role assignment to be scoped to one business, and one user may hold different roles in different businesses.
- FR-000071 (PROPOSED): The system shall enforce tenant-level and business-level authorization on each protected action.

## User roles and actors

Tenant administrator configures tenant roles. Business administrator assigns business roles. The system enforces the resulting permissions.

## Required master data

Role, permission, and business-scoped role assignment.

## Preconditions and triggers

- Preconditions: The user is a member of the business. The administrator is authorized for that business or for the tenant.
- Trigger: A role is configured, a role is assigned, or a user attempts a protected action.

## Inputs and outputs

- Inputs: Role definition, permission set, business, user, and requested action.
- Outputs: Role assignment, allow or deny decision, and audit entry.

## Processing rules

Store the role. Assign it to one business. On each action, check tenant permission and business permission. Deny another business unless a separate grant exists.

## Statuses and transitions

Role active or retired. Assignment active or revoked.

## Validation requirements

A business role cannot be assigned outside the user's membership. Custom-field configuration requires the specific permission.

## Configuration requirements

Role names and permission sets are configurable. The final permission architecture is not approved.

## Permissions

Role administration is itself permission-controlled. A business-level manager cannot grant tenant-wide access.

## Approval and rejection rules

High-risk grants, including consolidated reporting and cross-business task assignment, require an explicit tenant grant.

## Notifications

Notify the user when a business role is assigned or revoked.

## Business rules

- BR-00002 (confirmed_constraint): A permission takes effect only through a role assignment. An unassigned permission grants no access.
- BR-00017 (confirmed_constraint): Custom-field configuration is refused unless the actor holds the custom-field configuration permission in that business.
- BR-00070 (unresolved_decision): A business role applies only in the business where it was assigned. Which role governs a cross-business task remains unresolved under MBD-004.
- BR-00071 (confirmed_constraint): A protected action is allowed only when both the tenant scope and the active business scope permit it.
- BR-00086 (confirmed_constraint): A protected action is refused when the actor's business scope does not include the record's business, unless an explicit grant exists.

## Exceptions and error scenarios

Missing role, revoked assignment, wrong business context, and attempted cross-business access without a grant.

## Audit requirements

Record role changes, assignments, revocations, and denied actions.

## Reporting requirements

Administrators can review who holds which role in a permitted business.

## Acceptance criteria

- AC-000002: FR-000002 / FEAT-00013: Users holding the role can later be evaluated for that permission. This is a draft acceptance criterion, not an executed software test. Initial data and state: Role 'Attendance manager' exists in Hotel-A with no timesheet-approval permission. Configuration: Roles service active. Actor and permission scope: Business administrator of Hotel-A. Action or trigger: Add timesheet approval to that role. Expected result: Users holding the role can later be evaluated for that permission. Expected state transition or data change: Role permission set gains timesheet approval. Alternative outcome: Administrator removes the permission again. Failure and exception behavior: An employee without role-administration permission cannot change the role. Example values are illustrative.
- AC-000017: FR-000017 / FEAT-00062: The change is refused. This is a draft acceptance criterion, not an executed software test. Initial data and state: User U-3 can manage tasks but cannot configure custom fields. Configuration: Task management active. Actor and permission scope: User U-3. Action or trigger: Attempt to create a custom field. Expected result: The change is refused. Expected state transition or data change: Custom-field configuration unchanged. Alternative outcome: A user who holds the permission can create the field. Failure and exception behavior: The refusal is audited. Example values are illustrative.
- AC-000070: FR-000070 / FEAT-00222: Each business uses only its assigned role. This is a draft acceptance criterion, not an executed software test. Initial data and state: U-5 is a member of Hotel-A and Software-B. Configuration: Business roles configured. Actor and permission scope: Business administrators. Action or trigger: Assign attendance manager in Hotel-A and employee in Software-B. Expected result: Each business uses only its assigned role. Expected state transition or data change: Two role assignments stored. Alternative outcome: Administrator revokes the Software-B role. Failure and exception behavior: The Hotel-A role does not apply in Software-B. Example values are illustrative.
- AC-000071: FR-000071 / FEAT-00223: Hotel-A request succeeds. Software-B request is refused. This is a draft acceptance criterion, not an executed software test. Initial data and state: U-5 is signed in to Hotel-A. Configuration: Attendance review permitted in Hotel-A only. Actor and permission scope: User U-5. Action or trigger: Open a Hotel-A time card, then request a Software-B time card. Expected result: Hotel-A request succeeds. Software-B request is refused. Expected state transition or data change: No unauthorized data change. Alternative outcome: U-5 switches to Software-B and receives only Software-B permissions. Failure and exception behavior: A missing business context refuses the action. Example values are illustrative.
- AC-000086: Common authorization scenario: wrong business context is refused. This is a draft acceptance criterion, not an executed software test. Initial data and state: user U-5 is signed in and Hotel-A is not the selected business. Configuration: business-scoped authorization enabled. Actor and permission scope: U-5 has a Hotel-A role only. Action or trigger: request a Software-B record. Expected result: refusal. Expected state transition or data change: no record change. Alternative outcome: after U-5 selects Hotel-A, a permitted Hotel-A action succeeds. Failure and exception behavior: the refusal is audited. Example values are illustrative.
- AC-000088: Common authorization scenario: missing permission is refused. This is a draft acceptance criterion, not an executed software test. Initial data and state: task T-10 is open in Hotel-A. Configuration: task management active. Actor and permission scope: employee without task-assignment permission. Action or trigger: assign T-10. Expected result: refusal. Expected state transition or data change: assignees unchanged. Alternative outcome: a task manager can assign T-10. Failure and exception behavior: the refusal is audited. Example values are illustrative.
- AC-000093: Concrete permission case: different roles in two businesses. This is a draft acceptance criterion, not an executed software test. Initial data and state: U-5 belongs to Hotel-A and Software-B. Configuration: Hotel-A role attendance manager; Software-B role employee. Actor and permission scope: U-5. Action or trigger: review a Hotel-A time card, switch to Software-B, and attempt the same review. Expected result: Hotel-A review succeeds and Software-B review is refused. Expected state transition or data change: active business context changes; no unauthorized data change. Alternative outcome: a Software-B attendance manager can review the Software-B card. Failure and exception behavior: action with no selected business is refused. Example values are illustrative.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
