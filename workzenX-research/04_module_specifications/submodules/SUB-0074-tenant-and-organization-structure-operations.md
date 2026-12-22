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

One tenant may contain businesses of different types. A one-workflow-per-tenant rule is not permitted. Records stay in the owning business unless sharing is explicitly configured.

- BR-00026 (VERIFIED): The system shall allow an authorized user to switch between organizational accounts they are permitted to use, and shall separate data that belongs to another account.
- BR-00027 (VERIFIED): The system shall allow an authorized administrator to record a legal entity and an organization hierarchy where the customer uses that structure.
- BR-00031 (VERIFIED): The system shall allow organization structure to be enabled inside one account without requiring a separate account for each unit.
- BR-00034 (PROPOSED): The system shall allow one tenant to operate more than one business, including businesses of different types.
- BR-00040 (VERIFIED): The system shall allow an authorized administrator to add another business to an existing account.
- BR-00042 (VERIFIED): The system shall allow an authorized administrator to share a record with another company or restrict that record to the owning company.
- BR-00043 (VERIFIED): The system shall allow an authorized administrator to configure an inter-company transaction rule. This requirement does not approve accounting architecture.
- BR-00064 (PROPOSED): The system shall allow an authorized operator to onboard a tenant and record its initial administrator.
- BR-00065 (PROPOSED): The system shall allow an authorized tenant administrator to create a business inside an existing tenant.
- BR-00066 (PROPOSED): The system shall allow an authorized administrator to invite a user into a tenant and into one or more businesses.
- BR-00077 (PROPOSED): The system shall allow an authorized operator to move a tenant through its lifecycle states, including suspension, and a suspended tenant shall not perform ordinary business operations.
- BR-00078 (PROPOSED): The system shall allow one user to hold membership in more than one business inside the same tenant.
- BR-00079 (PROPOSED): The system shall allow an authorized administrator to manage business units and locations under a business.

## Exceptions and error scenarios

Suspended tenant, duplicate business name where the tenant requires uniqueness, invitation to an unknown business, and unauthorized lifecycle change.

## Audit requirements

Record actor, time, tenant, business, before state, and after state for lifecycle, hierarchy, membership, and sharing changes.

## Reporting requirements

Tenant administrators can list businesses, units, locations, and memberships. A business administrator sees only the permitted business.

## Acceptance criteria

- AC-000026: An authorized actor can complete the behavior in FR-000026, and an unauthorized actor or wrong business context is refused. Given Switch or separate organizational accounts is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000027: An authorized actor can complete the behavior in FR-000027, and an unauthorized actor or wrong business context is refused. Given Create a legal entity and organization hierarchy is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000031: An authorized actor can complete the behavior in FR-000031, and an unauthorized actor or wrong business context is refused. Given Enable organization structure inside one account is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000034: An authorized actor can complete the behavior in FR-000034, and an unauthorized actor or wrong business context is refused. Given Operate multiple businesses inside one tenant is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000040: An authorized actor can complete the behavior in FR-000040, and an unauthorized actor or wrong business context is refused. Given Add another business to an account is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000042: An authorized actor can complete the behavior in FR-000042, and an unauthorized actor or wrong business context is refused. Given Share or restrict a record by company is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000043: An authorized actor can complete the behavior in FR-000043, and an unauthorized actor or wrong business context is refused. Given Configure inter-company transactions is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000064: An authorized actor can complete the behavior in FR-000064, and an unauthorized actor or wrong business context is refused. Given Onboard a tenant is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000065: An authorized actor can complete the behavior in FR-000065, and an unauthorized actor or wrong business context is refused. Given Create a business inside an existing tenant is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000066: An authorized actor can complete the behavior in FR-000066, and an unauthorized actor or wrong business context is refused. Given Invite a user into a tenant and business is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000077: An authorized actor can complete the behavior in FR-000077, and an unauthorized actor or wrong business context is refused. Given Manage tenant lifecycle states is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000078: An authorized actor can complete the behavior in FR-000078, and an unauthorized actor or wrong business context is refused. Given Grant a user membership in more than one business is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000079: An authorized actor can complete the behavior in FR-000079, and an unauthorized actor or wrong business context is refused. Given Manage business units and locations is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
