# User activation and access control blueprint

Date: 2026-12-23
Status: Functional access model for review. Not an identity architecture.
Canonical placement: MOD-048, MOD-049, MOD-050, MOD-057, MOD-029, MOD-053.

## Five controls

These controls stay distinct. A later control does not repair an earlier failure.

| Order | Control | Question | Owner |
| --- | --- | --- | --- |
| 1 | Commercial entitlement | May this customer use this system, module, or feature? | MOD-057 |
| 2 | Account activation | May this person authenticate? | MOD-048 |
| 3 | Workspace membership | Is this person a member of this business workspace? | MOD-050 |
| 4 | Module activation | Is the module turned on for this workspace? | MOD-057 |
| 5 | Role-based permission | May this member perform this action? | MOD-049 |

Tenant membership is required before business membership. Business membership is required before workspace membership. A person can belong to the tenant and still lack membership in one business. Whether one person may hold memberships in several businesses remains MBD-004.

Employee record and user account stay separate. An employee can exist before invitation. The minimum employee record remains pending WFM-DEC-002.

## User lifecycle

| State | May authenticate | May be assigned work |
| --- | --- | --- |
| Created | No | No |
| Invited | No | No |
| Invitation expired | No | No |
| Active | Yes | Only if the other controls also allow it |
| Recovery | No | No |
| Locked | No | No |
| Suspended | No | No. Memberships and roles are retained |
| Deactivated | No | No. Historical records remain |

Valid movement includes Created to Invited, Invited to Active, Invited to Invitation expired, Active to Suspended, Suspended to Active, and Active or Suspended to Deactivated. Created to Active without an authorized activation is invalid.

The invitation window is a configurable policy. PX-DEC-001 remains open. A provisional demonstration window may be shown only if it is labeled as a demonstration assumption. Cancellation, expiry, resend, and reinvitation stay distinct.

## Activation sequence

1. Administrator creates the user or links an existing person.
2. Invitation is sent.
3. Person accepts and completes initial authentication.
4. Tenant membership is confirmed.
5. Business membership is assigned.
6. Workspace membership is assigned.
7. Role is assigned within activated modules.
8. The person performs only actions that pass all five controls.

A role cannot grant a module the workspace has not activated. A membership cannot grant a module the customer is not entitled to use.

## How the controls interact

Evaluation order for an operational action:

1. Customer account must allow operation.
2. Customer must be entitled to the module.
3. User account must be Active.
4. User must belong to the workspace of the current business.
5. Module must be activated on that workspace.
6. Required dependencies must be active.
7. Role must permit the action.

The first failed control is named. Later controls are not used to override it.

## Alternative outcomes

| Situation | Expected functional outcome |
| --- | --- |
| User account is inactive, invited, suspended, locked, in recovery, or deactivated | The person cannot start or continue an operational action. History remains. An invited person sees that activation is required |
| Module is not entitled | The module cannot be selected or activated. No operational action is offered. The missing entitlement is named to an administrator |
| Module is entitled but not activated | Setup may show the module as available to activate. Operational screens do not offer its actions |
| User belongs to another business unit | The current workspace does not open that business’s records. Switching business is allowed only if the person is a member of the other business. Cross-business membership remains MBD-004 |
| Required dependency is inactive | The dependent action is blocked. The missing dependency is named. Example: check-in without reservation context |
| Employee lacks the required role | The record may be visible if the role allows viewing, or hidden if it does not. The action is refused. Another eligible role must perform it |
| Module is deactivated while related records exist | New work in that module stops. Existing records remain visible to authorized reviewers. Silent deletion is not allowed. Which historical records stay visible remains PX-DEC-007 |
| Template or workflow definition changes while an instance is running | The running instance stays on the version it started with. A later authorized upgrade may move future instances. The running instance changes only through an authorized update procedure. PX-DEC-005 remains open for automatic upgrade |
| Customer is Disabled and the user is Active | The user can authenticate and is told the customer cannot operate |
| User is Active, module is Active, and role is missing | The action is refused for lack of permission |

## Suspension, deactivation, and recovery

Suspension pauses access and keeps memberships. Deactivation removes access and keeps history. Deactivation is blocked while the person still owns unresolved work, until that work is reassigned. Recovery and unlock return the account to Active only after the recovery path completes. They do not restore a role the workspace no longer offers.

Customer suspension and user suspension are different. PX-DEC-003 remains open for whether a restricted customer stops in-progress work or only new work. Until decided, the prototype may show both alternatives as policies. It must not present either as approved.

## Access eligibility

Eligibility for assignment uses business membership, active state, and the role required by the work. The duty-manager rule from the stakeholder reference is not adopted. A manager cannot perform every task unless that manager’s role includes the action.

## Audit

Invitation, acceptance, suspension, deactivation, role change, membership change, module activation, and refused operational actions are auditable events.
