# Security and access control specification

Date: 2026-12-24
Status: Functional security specification for review. Not an identity architecture.
Canonical placement: MOD-048, MOD-049, MOD-050, MOD-053.

## Five controls

Later research added five controls that the original guide did not separate. All five remain required, and the original permission codes and scopes also remain required.

1. Commercial entitlement.
2. Account activation.
3. Workspace membership.
4. Business-level module activation, provisional while MBD-009 is open.
5. Role permission, including the PDF permission code and data scope.

A later control does not repair an earlier failure.

## Authentication

- A user authenticates before operational actions.
- Created, Invited, Invitation expired, Recovery, Locked, Suspended, and Deactivated accounts cannot operate.
- Invitation window is configurable. PX-DEC-001 is open.
- Single sign-on may be added later. It authenticates. It does not grant workspace membership or role.
- Multi-factor authentication is a required capability for privileged administration. The factor method is an architecture decision. No specific factor is approved here.
- Failed authentication does not reveal whether an email exists beyond what the approved identity design later allows. That disclosure rule needs architecture review.

## Authorization and scopes

PDF scopes are preserved: SYSTEM, COMPANY, SITE, OWN, TEAM, DEPARTMENT, OWN/ASSIGNED, CONFIGURED, and the combined actor scopes COMPANY/SITE, COMPANY/SYSTEM, and OWN/TEAM.

| Scope | Meaning preserved from the guide |
| --- | --- |
| SYSTEM | Platform functions and all tenants, for System Super Admin only |
| COMPANY | The customer's own tenant or company, pending MBD-001 |
| SITE | Assigned property or site |
| OWN | The actor's own records |
| TEAM or DEPARTMENT | Assigned team or department |
| OWN/ASSIGNED | Own records and assigned rooms, tasks, or work orders |
| CONFIGURED | The approval scope configured for the approver |

Department, team, site, and assigned-record checks are server checks. Hiding a button is not authorization.

## Permission codes

The following original codes are preserved. Later research did not replace them.

`core.user.create`, `core.role.manage`, `core.tenant.configure`, `workforce.employee.create`, `workforce.employee.update`, `attendance.correction.approve`, `attendance.clock.execute`, `tasks.task.create`, `tasks.task.execute`, `facility.request.create`, `housekeeping.cleaning.execute`, `housekeeping.lost_found.create`, `housekeeping.assignment.assign`, `housekeeping.inspection.verify`, `facility.work_order.execute`, `assets.asset.view`, `facility.request.manage`, `facility.work_order.assign`, `facility.work_order.verify`, `facility.work_order.view`, `meetings.meeting.create`, `*.approve`, `connect.integration.configure`, `connect.webhook.manage`, `audit.view`.

`*.approve` is the PDF wildcard for configured approval authority. It does not grant execution permission.

## Invitation, session, suspension, and revocation

- Invitation is separate from activation.
- Session administration is an original Security / Audit Admin responsibility. The PDF names sessions and devices and does not give their field table. The functional requirement is to list active sessions and registered devices, and to revoke access.
- Session revocation is required after suspension, deactivation, password or credential reset, and lost-device handling. AR-SRC-005 is the external pattern for invalidating sessions. The workzenX mechanism is not chosen.
- Suspension stops new operations and retains memberships and roles, matching the later activation blueprint.
- Access revocation removes the grant. Historical actions remain.
- Privileged administration includes tenant provisioning, role grants, integration credentials, webhook secrets, and audit export.
- Cross-business access requires an explicit grant. It is not implied by employment in one business. MBD-004 remains open.

## Security events

The security reviewer must be able to see denied actions, recent privileged changes, sync conflicts, and security events. These records are original requirements. Their retention follows the undecided audit retention policy.

## Secrets

Integration credentials and webhook signing secrets are stored server-side. Plaintext credentials are never returned. A webhook secret is shown once. Secrets are not written to client bundles or logs. PDF definition of done.
