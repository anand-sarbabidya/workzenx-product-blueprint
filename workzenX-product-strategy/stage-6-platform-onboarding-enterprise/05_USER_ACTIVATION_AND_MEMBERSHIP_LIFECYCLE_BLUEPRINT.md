# User activation and membership lifecycle blueprint

Date: 2026-12-23
Status: Functional lifecycle. Not an identity architecture.
Track: A3.
Canonical placement: MOD-048, MOD-049, MOD-050, MOD-029, MOD-053. Features: FEAT-00115, FEAT-00218, FEAT-00223, FEAT-00226. Workflows: WF-00003, WF-00004, WF-00005, WF-00006, XWF-0001.

## Purpose

A person becomes able to work only after several separate controls are true. Account activation is one of those controls. It is not commercial entitlement, module activation, workspace membership, or role permission.

## Five separate controls

| Control | Question it answers | Example of a true control with another control false |
| --- | --- | --- |
| Commercial entitlement | May this customer use this system or module? | Customer is entitled to Attendance. The employee has not yet accepted an invitation |
| Module activation | Is the module turned on for this workspace? | Attendance is entitled but not yet activated. Users cannot clock time |
| Account activation | Can this person authenticate? | User is Active. Attendance module is inactive, so clocking is unavailable |
| Workspace membership | Is this person a member of this workspace? | User is Active in the tenant. They are not a member of the hotel workspace |
| Role permission | May this member perform this action? | Member can view attendance. They cannot approve a timesheet |

The stakeholder reference analysis already requires entitlement, activation, and permission to stay separate. This blueprint adds account activation and workspace membership as further separate controls.

## Identity relationships

| Record | Meaning |
| --- | --- |
| Person or user account | The login identity managed by MOD-048 |
| Employee record | The workforce record managed by MOD-029, or the minimum local employee record when HRM is absent |
| Tenant membership | The person's membership in the customer tenant |
| Business unit membership | The person's membership in one business unit |
| Workspace membership | The person's access to one configured workspace |
| Role assignment | The actions the person may perform in that scope |

Odoo treats an employee record and a database user as different records. An employee can exist before invitation. Invitation status can be Not Invited, Invited, Confirmed, or Archived. PX-SRC-005. A person working for two companies has two employee records, and a user has at most one employee per company. PX-SRC-006.

workzenX keeps employee and user separate. Whether one employee record may belong to several business units remains MBD-004. The minimum employee record, pending confirmation, remains employee identifier, display name, business membership, and active or inactive state.

## User lifecycle states

| State | Meaning | May authenticate | May be assigned work |
| --- | --- | --- | --- |
| Created | User record exists. Invitation has not been sent | No | No |
| Invited | Invitation sent. Acceptance has not occurred | No | No |
| Invitation expired | Invitation was not accepted in time | No | No |
| Active | Invitation accepted and initial authentication completed | Yes | Only if membership, module, and role also allow it |
| Recovery | Password reset or account recovery is in progress | No, until recovery completes | No |
| Locked | Repeated failed authentication | No | No |
| Suspended | Access paused. Memberships and role assignments are retained | No | No |
| Deactivated | Access removed. Historical records remain | No | No |

Okta documents Staged, Pending user action, Active, Password reset, Password expired, Locked out, Suspended, and Deactivated. Suspension keeps app assignments. Deactivation removes app assignments and the password. PX-SRC-010. Suspended memberships are restored on unsuspend. PX-SRC-011.

workzenX uses the state names above. It does not copy Okta product behavior as a requirement beyond the verified separation of suspension and deactivation.

## Valid transitions

| From | To | Trigger |
| --- | --- | --- |
| Created | Invited | Administrator sends invitation |
| Invited | Active | Person accepts invitation and completes initial authentication |
| Invited | Invitation expired | Acceptance window ends |
| Invited | Created | Administrator cancels the invitation |
| Invitation expired | Invited | Administrator reinvites |
| Active | Suspended | Administrator suspends the user |
| Suspended | Active | Administrator restores the user |
| Active or Suspended | Deactivated | Administrator deactivates the user |
| Active | Recovery | User or administrator starts recovery |
| Recovery | Active | Recovery completes |
| Active | Locked | Authentication policy locks the account |
| Locked | Active | Lock is cleared by the permitted recovery path |
| Deactivated | Invited | Administrator reinvites, if reinvitation is allowed |

Invalid transitions include Created to Active without invitation or an equivalent authorized activation, Suspended to assigned work, and Deactivated to operational use without a new activation.

monday.com deletes a pending invitation unused for 90 days and does not recover related pending data. PX-SRC-012. Xero invitation expires after 14 days and can be resent. PX-SRC-022. Odoo resends an unconfirmed invitation, and password reset is offered only after the invitation is confirmed. PX-SRC-002. The workzenX acceptance window is a configurable policy. Cancellation, expiry, resend, and reinvitation must remain distinct.

## A3 functional areas

### User creation and invitation

An authorized administrator creates the user and sends an invitation. monday.com does not create placeholder accounts: a person joins by invitation or by an authorized domain. PX-SRC-012. workzenX requires an invitation or a later approved join method. Self-join by domain is a configurable policy, not a default.

### Invitation acceptance and account activation

The invitee accepts and completes initial authentication. Until that happens, the person is not Active.

Salesforce can email a generated password to a newly created user. PX-SRC-008. Odoo requires the invitee to accept and create a login. PX-SRC-002. workzenX requires the invitee to complete the activation step. The credential method is not designed here.

### Initial authentication

The first successful authentication moves the user to Active. A failed first authentication leaves the user Invited or moves the account to Locked if the policy says so.

### Employee and user identity relationships

An employee may be onboarded without a login. Assigning work that requires login needs a linked Active user. XWF-0001 already records inviting an employee and recording attendance.

### Tenant, business unit, and workspace membership

Tenant membership is required before business unit membership. Business unit membership is required before workspace membership, unless a later decision allows a tenant-level administrator to enter a workspace without operational membership.

monday.com distinguishes workspace owner, member, and non-member. A board subscriber who is not a workspace member sees only the subscribed board. Account-level restrictions take precedence over workspace permissions. PX-SRC-014.

### Role assignment, module eligibility, and permissions

A role is assigned in a tenant or business scope. MOD-049 and DEP-0012. The role can act only if the module is activated and the user is eligible for that module.

Odoo access rights depend on installed applications. PX-SRC-002. Salesforce profile depends on the selected license. PX-SRC-008.

### Suspension and deactivation

Suspension stops access and keeps memberships and role assignments. Deactivation stops access and removes operational assignments. Neither deletes historical records.

Salesforce deactivates rather than deletes, preserves history, and frees the license. Some default ownership roles block deactivation; freeze can stop login without freeing the license. PX-SRC-009. Odoo archives a user. PX-SRC-002.

If a user owns unresolved approvals or default operational responsibility, deactivation is blocked until that responsibility is reassigned. Suspension may be used while reassignment is completed.

### Reinvitation and account recovery

An expired or cancelled invitation can be sent again. An Active user who loses credentials uses recovery. Recovery does not create a second user record.

### Employees across multiple business units

The requirement allows shared organizational services and business-specific permissions. Whether one employee may belong to several businesses, and which role applies to a cross-business task, remains MBD-004.

Until that decision, the blueprint requires each business membership to name its own role. A task belonging to one business cannot be assigned to a person who has no membership in that business.

### Audit trail of access changes

Invitation, acceptance, activation, role change, membership change, suspension, deactivation, and recovery are recorded with actor, time, and before and after state. MOD-053.

## Blocked conditions

- Invitation sent to an address that cannot be used, or invitation cancelled.
- User Active, but customer Disabled.
- User Active, but module not activated.
- User Active and module activated, but workspace membership missing.
- User is a workspace member, but the role lacks the action permission.
- Deactivation requested while the user still holds unresolved ownership.

## Outcome

An Active user with the required memberships and role can enter the activated workspace. An invited user who has not accepted cannot. A suspended or deactivated user cannot start new work, and prior records remain visible to authorized reviewers.
