# SUB-0074 Tenant and organization structure operations

Status: Phase 4 submodule specification draft. Not implementation-ready.
Parent module: MOD-050 Tenant and organization structure

## Feature inventory

- FEAT-00100 Switch or separate organizational accounts (VERIFIED). FR-000026: The system shall allow an authorized user to switch between organizational accounts they are permitted to use, and shall separate data that belongs to another account.
- FEAT-00103 Create a legal entity and organization hierarchy (VERIFIED). FR-000027: The system shall allow an authorized administrator to record a legal entity and an organization hierarchy where the customer uses that structure.
- FEAT-00119 Enable organization structure inside one account (VERIFIED). FR-000031: The system shall allow organization structure to be enabled inside one account without requiring a separate account for each unit.
- FEAT-00152 Operate multiple businesses inside one tenant (PROPOSED). FR-000034: The system shall allow one tenant to operate more than one business, including businesses of different types.
- FEAT-00184 Add another business to an account (VERIFIED). FR-000040: The system shall allow an authorized administrator to add another business to an existing account.
- FEAT-00186 Share or restrict a record by company (VERIFIED). FR-000042: The system shall allow an authorized administrator to share a record with another company or restrict that record to the owning company.
- FEAT-00187 Configure inter-company transactions (VERIFIED). FR-000043: The system shall allow an authorized administrator to configure an inter-company transaction rule. This requirement does not approve accounting architecture.
- FEAT-00216 Onboard a tenant (PROPOSED). FR-000064: The system shall allow an authorized operator to onboard a tenant and record its initial administrator.
- FEAT-00217 Create a business inside an existing tenant (PROPOSED). FR-000065: The system shall allow an authorized tenant administrator to create a business inside an existing tenant.
- FEAT-00218 Invite a user into a tenant and business (PROPOSED). FR-000066: The system shall allow an authorized administrator to invite a user into a tenant and into one or more businesses.
- FEAT-00229 Manage tenant lifecycle states (PROPOSED). FR-000077: The system shall allow an authorized operator to move a tenant through its lifecycle states, including suspension, and a suspended tenant shall not perform ordinary business operations.
- FEAT-00230 Grant a user membership in more than one business (PROPOSED). FR-000078: The system shall allow one user to hold membership in more than one business inside the same tenant.
- FEAT-00231 Manage business units and locations (PROPOSED). FR-000079: The system shall allow an authorized administrator to manage business units and locations under a business.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000026 (VERIFIED): The system shall allow an authorized user to switch between organizational accounts they are permitted to use, and shall separate data that belongs to another account.
- FR-000027 (VERIFIED): The system shall allow an authorized administrator to record a legal entity and an organization hierarchy where the customer uses that structure.
- FR-000031 (VERIFIED): The system shall allow organization structure to be enabled inside one account without requiring a separate account for each unit.
- FR-000034 (PROPOSED): The system shall allow one tenant to operate more than one business, including businesses of different types.
- FR-000040 (VERIFIED): The system shall allow an authorized administrator to add another business to an existing account.
- FR-000042 (VERIFIED): The system shall allow an authorized administrator to share a record with another company or restrict that record to the owning company.
- FR-000043 (VERIFIED): The system shall allow an authorized administrator to configure an inter-company transaction rule. This requirement does not approve accounting architecture.
- FR-000064 (PROPOSED): The system shall allow an authorized operator to onboard a tenant and record its initial administrator.
- FR-000065 (PROPOSED): The system shall allow an authorized tenant administrator to create a business inside an existing tenant.
- FR-000066 (PROPOSED): The system shall allow an authorized administrator to invite a user into a tenant and into one or more businesses.
- FR-000077 (PROPOSED): The system shall allow an authorized operator to move a tenant through its lifecycle states, including suspension, and a suspended tenant shall not perform ordinary business operations.
- FR-000078 (PROPOSED): The system shall allow one user to hold membership in more than one business inside the same tenant.
- FR-000079 (PROPOSED): The system shall allow an authorized administrator to manage business units and locations under a business.

## User roles and actors

Tenant administrator creates businesses and lifecycle changes. Business administrator maintains units and locations. Auditor reviews history.

## Required master data

Tenant, business, legal entity where used, organization unit, location, and user-business membership.

## Preconditions and triggers

- Preconditions: The operator is authorized. For business creation, the tenant is active.
- Trigger: A customer is onboarded, an administrator adds a business, or a lifecycle change is requested.

## Inputs and outputs

- Inputs: Tenant name, administrator identity, business name and type, unit, location, invited user, and lifecycle action.
- Outputs: Active or suspended tenant, business record, hierarchy record, membership, invitation, and audit entry.

## Processing rules

Validate authority and tenant state. Create the tenant or business. Record hierarchy without treating it as a database design. Grant membership only for named businesses. Keep the active business context explicit.

## Statuses and transitions

Tenant: draft, active, suspended, closed. Business: active or inactive. Invitation: pending, accepted, expired.

## Validation requirements

Business name is required. A closed tenant cannot create a business. A user cannot be given a business outside the tenant.

## Configuration requirements

Business type, hierarchy depth, and whether units and locations are used. Whether every business is a legal entity remains unresolved.

## Permissions

Tenant administrator manages tenant lifecycle and businesses. Business administrator manages units and locations for the permitted business.

## Approval and rejection rules

Tenant closure and suspension require a recorded administrator decision. Ordinary business creation does not require a second approver unless the tenant configures that control.

## Notifications

Notify the invited user and the tenant administrator when a business is created or an invitation is issued.

## Business rules

- BR-00026 (confirmed_constraint): Switching organizational account context ends visibility of the previous account's data for that session.
- BR-00027 (unresolved_decision): A legal entity may be recorded where the customer uses one. Whether every business must be a legal entity remains unresolved under MBD-002.
- BR-00031 (confirmed_constraint): Enabling organization structure inside one account does not create a separate customer account for each unit.
- BR-00034 (confirmed_constraint): One tenant may contain businesses of different types. Business type does not by itself grant access to another business.
- BR-00040 (confirmed_constraint): A newly added business starts without another business's operational records.
- BR-00042 (unresolved_decision): A record remains restricted to the owning business unless an authorized administrator records a share. The default sharing model remains subject to MBD-005.
- BR-00043 (unresolved_decision): An inter-company transaction rule may be recorded, but it does not approve accounting architecture or create a financial posting design.
- BR-00064 (unresolved_decision): Tenant onboarding creates the customer account and its initial administrator. The legal meaning of tenant remains unresolved under MBD-001.
- BR-00065 (confirmed_constraint): A business can be created only inside an active tenant. A suspended or closed tenant cannot create a business.
- BR-00066 (confirmed_constraint): An invitation names the tenant and at least one business. Accepting it does not grant a business that was not named.
- BR-00077 (unresolved_decision): A suspended tenant cannot perform ordinary business operations. The full lifecycle model remains a working assumption under MBD-001.
- BR-00078 (confirmed_constraint): Membership in a second business does not copy the role held in the first business.
- BR-00079 (unresolved_decision): Units and locations belong to one business. How they nest under legal entities remains unresolved under MBD-003.

## Exceptions and error scenarios

Suspended tenant, duplicate business name where the tenant requires uniqueness, invitation to an unknown business, and unauthorized lifecycle change.

## Audit requirements

Record actor, time, tenant, business, before state, and after state for lifecycle, hierarchy, membership, and sharing changes.

## Reporting requirements

Tenant administrators can list businesses, units, locations, and memberships. A business administrator sees only the permitted business.

## Acceptance criteria

- AC-000026: FR-000026 / FEAT-00100: Permitted switch shows only the selected account. Account B is refused. This is a draft acceptance criterion, not an executed software test. Initial data and state: User U-1 may use account A and not account B. Configuration: Both accounts exist. Actor and permission scope: User U-1. Action or trigger: Switch from account A to a permitted account, then attempt account B. Expected result: Permitted switch shows only the selected account. Account B is refused. Expected state transition or data change: Active account context changes. Alternative outcome: User switches back to account A. Failure and exception behavior: Data from the previous account is not shown after the switch. Example values are illustrative.
- AC-000027: FR-000027 / FEAT-00103: The hierarchy is stored. This is a draft acceptance criterion, not an executed software test. Initial data and state: Tenant T-1 has no legal entity recorded. Configuration: Organization structure enabled. Actor and permission scope: Tenant administrator. Action or trigger: Record legal entity L-1 and place a business under the hierarchy the customer uses. Expected result: The hierarchy is stored. Expected state transition or data change: Legal entity and hierarchy records created. Alternative outcome: Administrator leaves a business without a legal entity where the customer does not use one. Failure and exception behavior: Whether every business must be a legal entity remains unresolved. Example values are illustrative.
- AC-000031: FR-000031 / FEAT-00119: The unit exists inside T-1. This is a draft acceptance criterion, not an executed software test. Initial data and state: Account T-1 has one business and no units. Configuration: Organization structure not yet enabled. Actor and permission scope: Tenant administrator. Action or trigger: Enable organization structure and add a unit. Expected result: The unit exists inside T-1. Expected state transition or data change: Structure enabled. Unit created. Alternative outcome: Administrator leaves structure disabled for a simple account. Failure and exception behavior: Enabling structure does not create a second customer account. Example values are illustrative.
- AC-000034: FR-000034 / FEAT-00152: Both businesses exist in T-1. This is a draft acceptance criterion, not an executed software test. Initial data and state: Tenant T-1 already operates Hotel-A. Configuration: Tenant active. Actor and permission scope: Tenant administrator. Action or trigger: Add Software-B as a second business of a different type. Expected result: Both businesses exist in T-1. Expected state transition or data change: Business count becomes two. Alternative outcome: Administrator creates the second business as inactive until its administrator is invited. Failure and exception behavior: A user granted only Hotel-A cannot open Software-B. Example values are illustrative.
- AC-000040: FR-000040 / FEAT-00184: Software-B exists and does not contain Hotel-A tasks. This is a draft acceptance criterion, not an executed software test. Initial data and state: Account T-1 contains Hotel-A. Configuration: Tenant active. Actor and permission scope: Tenant administrator. Action or trigger: Add Software-B. Expected result: Software-B exists and does not contain Hotel-A tasks. Expected state transition or data change: Business created. Alternative outcome: Administrator leaves Software-B inactive. Failure and exception behavior: Creation fails if T-1 is suspended. Example values are illustrative.
- AC-000042: FR-000042 / FEAT-00186: Software-B can see R-1 only while the share exists. This is a draft acceptance criterion, not an executed software test. Initial data and state: Record R-1 is owned by Hotel-A. Configuration: Default restriction applies. Actor and permission scope: Tenant administrator. Action or trigger: Share R-1 with Software-B, then restrict it again. Expected result: Software-B can see R-1 only while the share exists. Expected state transition or data change: Share recorded, then removed. Alternative outcome: Administrator leaves R-1 restricted. Failure and exception behavior: Default sharing remains unresolved under MBD-005. Example values are illustrative.
- AC-000043: FR-000043 / FEAT-00187: The rule is stored as configuration only. This is a draft acceptance criterion, not an executed software test. Initial data and state: No inter-company rule exists. Configuration: Accounting architecture not approved. Actor and permission scope: Tenant administrator. Action or trigger: Record a draft inter-company rule. Expected result: The rule is stored as configuration only. Expected state transition or data change: Rule record created. Alternative outcome: Administrator deactivates the rule. Failure and exception behavior: The rule does not create a financial posting. Example values are illustrative.
- AC-000064: FR-000064 / FEAT-00216: T-1 exists with U-1 as initial administrator. This is a draft acceptance criterion, not an executed software test. Initial data and state: No tenant exists for the new customer. Configuration: Operator authorized to onboard. Actor and permission scope: Onboarding operator. Action or trigger: Create tenant T-1 and record administrator U-1. Expected result: T-1 exists with U-1 as initial administrator. Expected state transition or data change: Tenant created in active state. Alternative outcome: Operator saves the tenant before inviting other users. Failure and exception behavior: Onboarding without an initial administrator is refused. Tenant meaning remains unresolved under MBD-001. Example values are illustrative.
- AC-000065: FR-000065 / FEAT-00217: Software-B belongs to T-1. This is a draft acceptance criterion, not an executed software test. Initial data and state: Tenant T-1 is active and contains Hotel-A. Configuration: Tenant administration permitted. Actor and permission scope: Tenant administrator. Action or trigger: Create Software-B. Expected result: Software-B belongs to T-1. Expected state transition or data change: Business created. Alternative outcome: Administrator creates Software-B without activating modules yet. Failure and exception behavior: Creation is refused if T-1 is suspended. Example values are illustrative.
- AC-000066: FR-000066 / FEAT-00218: The invitation names Hotel-A. This is a draft acceptance criterion, not an executed software test. Initial data and state: U-5 has no account. Configuration: Invitation permitted. Actor and permission scope: Tenant administrator. Action or trigger: Invite U-5 to Hotel-A only. Expected result: The invitation names Hotel-A. Expected state transition or data change: Invitation pending. Alternative outcome: Administrator adds Software-B to a new invitation. Failure and exception behavior: Accepting the Hotel-A invitation does not grant Software-B. Example values are illustrative.
- AC-000077: FR-000077 / FEAT-00229: Ordinary business operations in T-1 are refused. This is a draft acceptance criterion, not an executed software test. Initial data and state: Tenant T-1 is active. Configuration: Lifecycle administration permitted. Actor and permission scope: Onboarding operator. Action or trigger: Suspend T-1. Expected result: Ordinary business operations in T-1 are refused. Expected state transition or data change: Active to suspended. Alternative outcome: Operator reactivates T-1. Failure and exception behavior: A suspended tenant cannot create a business. Lifecycle model remains a working assumption. Example values are illustrative.
- AC-000078: FR-000078 / FEAT-00230: U-5 belongs to both businesses. This is a draft acceptance criterion, not an executed software test. Initial data and state: U-5 is a member of Hotel-A only. Configuration: Tenant active. Actor and permission scope: Tenant administrator. Action or trigger: Grant U-5 membership in Software-B. Expected result: U-5 belongs to both businesses. Expected state transition or data change: Second membership created. Alternative outcome: Administrator removes the Software-B membership. Failure and exception behavior: Membership alone does not copy the Hotel-A role into Software-B. Example values are illustrative.
- AC-000079: FR-000079 / FEAT-00231: Both belong to Hotel-A. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A has no locations. Configuration: Business administration permitted. Actor and permission scope: Business administrator of Hotel-A. Action or trigger: Add unit Front Office and location Lobby. Expected result: Both belong to Hotel-A. Expected state transition or data change: Unit and location created. Alternative outcome: Administrator renames the location. Failure and exception behavior: A Hotel-A location cannot be attached to Software-B. Example values are illustrative.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
