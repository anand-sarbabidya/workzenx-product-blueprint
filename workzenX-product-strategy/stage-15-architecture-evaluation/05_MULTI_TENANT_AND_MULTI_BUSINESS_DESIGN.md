# Multi-tenant and multi-business design

Date: 2026-12-24
Status: Proposed. MBD-001 through MBD-010 remain unapproved.

## Open decisions preserved

| ID | Open question | Architecture treatment |
| --- | --- | --- |
| MBD-001 | Tenant meaning | Tenant is the technical isolation boundary used by current records. Legal meaning is not chosen. |
| MBD-002 | Business meaning | Operating business stays distinct from a legal-entity claim. Company and legal entity setup remain separate records from the operating business. |
| MBD-003 | Nesting | No parent-company hierarchy is approved. A business may hold locations. |
| MBD-004 | Cross-business membership | Alternative A and Alternative B remain available. Neither is approved. |
| MBD-005 | Shared master data | Operational records stay with the owning business until sharing is decided. |
| MBD-006 | Cross-business workflows | A workflow instance stays inside one business. |
| MBD-007 | Template authority | Templates may be offered. Authority is not decided. |
| MBD-008 | Consolidated reporting | Reports stay inside the caller's authorized business scope unless a later grant is approved. |
| MBD-009 | Activation scope | Business-level activation is the provisional assumption, not a commercial decision. |
| MBD-010 | Industry defaults | Templates remain optional. An empty workspace remains valid. |

These treatments keep the current functional boundary. They do not approve a permanent multi-business policy.

## Identity, membership, and assignment

```mermaid
erDiagram
  USER_ACCOUNT ||--o{ TENANT_MEMBERSHIP : holds
  TENANT ||--o{ TENANT_MEMBERSHIP : includes
  TENANT ||--o{ COMPANY : records
  TENANT ||--o{ BUSINESS : contains
  COMPANY ||--o{ BUSINESS : may_be_linked
  BUSINESS ||--o{ LOCATION : contains
  BUSINESS ||--o{ BUSINESS_MEMBERSHIP : includes
  USER_ACCOUNT ||--o{ BUSINESS_MEMBERSHIP : holds
  BUSINESS_MEMBERSHIP ||--o{ ROLE_ASSIGNMENT : receives
  ROLE ||--o{ ROLE_ASSIGNMENT : grants
  BUSINESS ||--o{ EMPLOYEE_ASSIGNMENT : assigns
  EMPLOYEE ||--o{ EMPLOYEE_ASSIGNMENT : works
  USER_ACCOUNT ||--o| EMPLOYEE : may_link
```

| Record | Owner | Meaning while decisions remain open |
| --- | --- | --- |
| User account | MOD-048 | Sign-in identity. It is not a business membership. |
| Tenant membership | MOD-050 | Places the account inside one tenant. |
| Company or legal entity | MOD-050 | Setup record. It is not treated as the operating business while MBD-002 is open. |
| Business | MOD-050 | Operating unit that owns operational records. |
| Location | MOD-050 | Belongs to one business. |
| Business membership | MOD-050 | Lets the account enter one business. |
| Role assignment | MOD-049 | Belongs to one business membership. |
| Employee | MOD-029, or the minimum record of the standalone module | Employment master. It is not the same record as the user account. |
| Employee assignment | Owning workforce module | Assigns an employee to a business. |

A company-to-business link may be stored only as an unresolved association. It does not approve a legal hierarchy.

## MBD-004 alternatives

Alternative A stores membership in each business and assigns roles separately. A role in one business does not apply in another. Cross-business administration requires an explicit grant.

Alternative B refuses a second membership until the stakeholder decides.

The architecture stores membership as a separate record so either alternative can be enforced by policy. A temporary demonstration refusal is not the production rule. Same-business work continues under either alternative.

Employment in one business does not grant sign-in or role access in another business.

## Isolation and authorized multi-business operation

```mermaid
sequenceDiagram
  participant User
  participant Boundary as Application boundary
  participant Policy as Membership policy
  participant Module as Owning module
  User->>Boundary: Sign in
  Boundary->>Policy: Load tenant membership
  User->>Boundary: Select a business
  Boundary->>Policy: Check business membership
  alt no membership
    Policy-->>User: 403 and audit the refusal
  else membership present
    Boundary->>Module: Bind current business
    Module-->>User: Business-scoped result
  end
  User->>Boundary: Switch business
  Boundary->>Policy: Recheck membership
  Policy-->>Module: New context, no record copy
```

The server binds one current business after sign-in. Lists and commands filter to that business. Switching context changes the authorization context. It does not copy records between businesses.

A person may operate more than one business only through an authorized membership or an explicit cross-business grant. While MBD-004 is open, the product must be able to apply Alternative A or Alternative B. It must not treat the prototype refusal as the permanent rule.

## Master data

While MBD-005 is open, customer, employee, and similar masters remain owned by the creating business. A later shared-master decision would add a tenant-scoped master and an explicit sharing rule. That later model is an alternative, not the current design.

## Administrative grants and consolidated reporting

Cross-business administration is a separate grant. It is not implied by a role name, a parent company, or employment.

Consolidated reporting remains refused without that grant while MBD-008 is open. A business-scoped report continues. A report query cannot widen scope by changing a filter.

## Workspace configuration

A tenant can create a business with no active module. A template may preselect modules only when the template is published and each module is entitled. Missing mandatory dependencies refuse activation and name the missing module. Template authority remains MBD-007. Industry defaults remain MBD-010.

Different businesses in the same tenant may use different industries. Activation and configuration stay on the business while MBD-009 remains the provisional assumption.
