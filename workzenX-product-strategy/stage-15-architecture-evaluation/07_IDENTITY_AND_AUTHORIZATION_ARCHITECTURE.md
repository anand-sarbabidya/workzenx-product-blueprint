# Identity and authorization architecture

Date: 2026-12-24
Status: Proposed. Not approved.

## Sign-in and context

```mermaid
flowchart TD
  SignIn[Sign-in establishes user account] --> Tenant[Load tenant membership]
  Tenant --> Invite{Account activated?}
  Invite -->|no| DenyActivate[Refuse operational access]
  Invite -->|yes| Choose[User selects a business]
  Choose --> Member{Business membership authorized?}
  Member -->|no| DenyMember[403 and audit]
  Member -->|yes| Bind[Server binds current business]
  Bind --> Request[Later request]
  Request --> Five[Five access controls]
```

Sign-in does not by itself grant business data. The server stores the current business. A later request cannot widen that context by submitting another business identifier.

Invitation and activation are separate from membership. An invited account that is not activated cannot perform operational commands. Suspension behavior for in-progress work remains PX-DEC-003.

## Five controls

Every operational request checks, in order:

1. Commercial entitlement.
2. Account activation.
3. Business membership.
4. Module activation.
5. Permission code and data scope.

Failure of any control returns 403. The stored record is unchanged. The denial is audited.

## Permission and scope

Permission codes stay separate from data scopes. Original codes remain in force for the operations that name them, including `core.user.create`, `core.role.manage`, `core.tenant.configure`, `workforce.employee.create`, `workforce.employee.update`, `attendance.clock.execute`, `attendance.correction.approve`, `tasks.task.create`, `tasks.task.execute`, facility codes, housekeeping codes, `audit.view`, and connect codes.

Approval does not grant execution. Task reporting uses `tasks.report.view` as a controlled recommendation, not `tasks.task.execute`.

Data scopes used by the functional records are platform, tenant, business, site, team, assigned record, and own record, plus the explicitly recorded alternatives own-or-assigned, caller scope, configured scope, and tenant-or-site.

280 canonical features still have no named permission in the reviewed sources. Those operations cannot be implemented as authorized commands until a permission is specified. Architecture evaluation does not invent the missing codes.

Refinement note, 2026-12-24: proposed permission codes for those features are recorded in `refinement/`. They are recommendations. They are not approved and they do not change this authorization model.

## Business-specific roles

A role assignment belongs to one business membership under MBD-004 Alternative A. Alternative B remains available as a refusal policy. The same person may later hold different roles in two businesses only if Alternative A is approved. Until then, the authorization model can store the separate assignments without treating that storage as approval.

Cross-business administration requires an explicit grant. Consolidated reporting requires a parent-level grant while MBD-008 is open.

## External identity

An external identity provider may later authenticate the person. It must not become the authority for tenant membership, business membership, role, or data scope. Those remain product records in MOD-048, MOD-049, and MOD-050.
