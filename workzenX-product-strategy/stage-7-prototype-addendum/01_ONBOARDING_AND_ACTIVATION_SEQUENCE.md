# Onboarding and user activation sequence

Date: 2026-12-23
Status: Controlled correction. Not a production procedure.
Affects: RX-SCN-002, RX-SCN-003, RX-SCN-004, RX-SCN-005, AC-013, the access blueprint activation sequence, and demonstration steps 3 through 7.
Does not rewrite those records.

## Inconsistency

RX-SCN-003 in the scenario detail records the precondition “Active administrator. Workspace Active or Ready.”

The demonstration plan requires administrator activation before company setup, and user activation before the configured workspace becomes operational. The first attendance cycle then runs only after the workspace is Active.

Those statements conflict. A workspace cannot be Active before it is configured. An administrator cannot configure it if configuration waits for an already Active workspace. An invited employee also cannot be required to wait for workspace activation before the account itself can be activated.

## Distinct states

These states stay separate. One does not stand in for another.

| State | Meaning in the demonstration | What it does not mean |
| --- | --- | --- |
| Account creation | A person record exists | The person can sign in or operate |
| Account activation | The invitation is accepted and the account is Active | The person belongs to a business or workspace |
| Tenant membership | The person belongs to the customer tenant | The person can open a business workspace |
| Business membership | The person belongs to one business unit | The business workspace is Active |
| Draft or pending workspace membership | The person is named on a workspace that is not yet Active | The person can perform an operational action |
| Workspace activation | The workspace instance moves from Ready to Active | A role has been verified for every member |
| Operational role assignment | A role is assigned for activated modules on that workspace | The role can grant an unentitled or inactive module |
| Permission verification | The action passes entitlement, account activation, membership, module activation, and role permission | A later control repairs an earlier failure |

Administrator configuration authority is also separate. An Active tenant administrator may configure a Draft, Configuring, Blocked, or Ready workspace. That authority is not an operational role on an Active workspace.

## Provisional demonstration sequence

This sequence is a demonstration assumption. It is not a settled identity or organization rule. MBD-001, MBD-002, MBD-003, MBD-004, PX-DEC-001, and PX-DEC-002 remain open. The first-administrator bootstrap remains a proposed workzenX invariant.

1. Platform Superadmin publishes the catalog and at least one template version. A draft template cannot be selected.
2. The customer is registered. Customer, tenant, and company remain separate records. A Disabled customer stops setup.
3. The first administrator is invited. While the administrator is Invited, workspace configuration is unavailable. This is AC-013.
4. The administrator account becomes Active. Tenant membership is recorded. No workspace is Active yet.
5. The Active administrator completes company setup: company profile, legal entity shown as a distinct and unfinalized record, business unit, and location. A missing business type blocks workspace setup. The business unit is not operational.
6. A workspace instance is created in Draft or Configuring for that business unit. The Active administrator may select a template, configure modules and submodules, and enter master data. The workspace does not need to be Active for this configuration.
7. Users may be created and invited before or during configuration. Account activation, tenant membership, and business membership may be recorded while the workspace is still Draft.
8. Workspace membership stays Draft or Pending until the workspace is Active. A pending member cannot operate.
9. Readiness checks run. Missing entitlement, a missing mandatory dependency, or missing required master data leaves the workspace Blocked. Preview does not activate the workspace.
10. The administrator activates the workspace. Activation is a separate action.
11. Operational roles are assigned only for modules that workspace has activated. A role that points at an inactive module is refused.
12. Permission is verified when the person attempts an operational action. The first business operation requires an Active account, Active workspace membership, the activated module, and the role.
13. The employee completes the first business operation. Invited, suspended, or pending members are refused, and the failed control is named.

## Circular readiness removed

The demonstration does not require any of the following:

- An Active workspace before the Active administrator can configure it.
- An operational role before modules are activated.
- Workspace activation before a person can accept an invitation.
- An Active workspace membership before the workspace itself is activated.
- Completion of the first business operation before the workspace is Active.

Readiness for workspace activation requires an Active administrator who can manage the workspace. It does not require that administrator to already hold an operational clocking or front-desk role.

Readiness for the first business operation requires the activated workspace, the Active operator, membership, and the verified role. It does not require the administrator’s configuration session to remain open.

## RX-SCN-003 reading used by the prototype

The prototype uses this reading. The historical precondition text is unchanged.

- Preconditions that must already be true: the inviting administrator is Active; the customer can operate; a business unit exists.
- Preconditions that must not be required yet: the workspace is Active; an operational role has been verified.
- Account activation may complete while the workspace is Draft.
- Operational action waits until workspace activation and permission verification.

The catalog sentence “User activation. Depends on: Active administrator” remains the valid dependency. “Workspace Active or Ready” is not used as a precondition for invitation or account activation.

## Demonstration labels

Screens that use this sequence say that the order is a provisional demonstration assumption. They do not present it as an approved production onboarding rule.
