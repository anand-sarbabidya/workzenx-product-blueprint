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

One user may hold different roles in different businesses. Authorization is evaluated for the active business.

- BR-00002 (VERIFIED): The system shall allow an authorized administrator to configure roles and the permissions attached to those roles.
- BR-00017 (VERIFIED): The system shall restrict custom-field configuration to users who hold that permission.
- BR-00070 (PROPOSED): The system shall allow a role assignment to be scoped to one business, and one user may hold different roles in different businesses.
- BR-00071 (PROPOSED): The system shall enforce tenant-level and business-level authorization on each protected action.

## Exceptions and error scenarios

Missing role, revoked assignment, wrong business context, and attempted cross-business access without a grant.

## Audit requirements

Record role changes, assignments, revocations, and denied actions.

## Reporting requirements

Administrators can review who holds which role in a permitted business.

## Acceptance criteria

- AC-000002: An authorized actor can complete the behavior in FR-000002, and an unauthorized actor or wrong business context is refused. Given Configure roles and permissions is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000017: An authorized actor can complete the behavior in FR-000017, and an unauthorized actor or wrong business context is refused. Given Restrict who can configure custom fields is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000070: An authorized actor can complete the behavior in FR-000070, and an unauthorized actor or wrong business context is refused. Given Assign a business-specific role is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000071: An authorized actor can complete the behavior in FR-000071, and an unauthorized actor or wrong business context is refused. Given Enforce tenant-level and business-level authorization is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
