# Logical data model and entity relationships

Date: 2026-12-24
Status: Proposed logical design. Not a physical database approval.

## Platform relationships

```mermaid
erDiagram
  TENANT ||--o{ BUSINESS : contains
  TENANT ||--o{ COMPANY : records
  BUSINESS ||--o{ LOCATION : contains
  USER_ACCOUNT ||--o{ TENANT_MEMBERSHIP : holds
  TENANT ||--o{ TENANT_MEMBERSHIP : includes
  USER_ACCOUNT ||--o{ BUSINESS_MEMBERSHIP : enters
  BUSINESS ||--o{ BUSINESS_MEMBERSHIP : includes
  BUSINESS_MEMBERSHIP ||--o{ ROLE_ASSIGNMENT : uses
  ROLE ||--o{ ROLE_ASSIGNMENT : grants
  TENANT ||--o{ MODULE_ENTITLEMENT : may_use
  BUSINESS ||--o{ MODULE_ACTIVATION : activates
  MODULE_CATALOG ||--o{ MODULE_ENTITLEMENT : offered
  MODULE_CATALOG ||--o{ SUBMODULE_CATALOG : contains
  BUSINESS ||--o{ WORKFLOW_DEFINITION : configures
  WORKFLOW_DEFINITION ||--o{ WORKFLOW_INSTANCE : runs
  BUSINESS ||--o{ AUDIT_RECORD : scopes
  BUSINESS ||--o{ OUTBOX_EVENT : emits
```

## Module-owned operational records

`OPERATIONAL_RECORD` is a logical pattern. Each module owns its own records.

```mermaid
erDiagram
  BUSINESS ||--o{ ROOM : owns
  BUSINESS ||--o{ RESERVATION : owns
  BUSINESS ||--o{ STAY : owns
  BUSINESS ||--o{ HOUSEKEEPING_TASK : owns
  BUSINESS ||--o{ DINING_CHECK : owns
  BUSINESS ||--o{ EMPLOYEE : owns
  BUSINESS ||--o{ ATTENDANCE_EVENT : owns
  BUSINESS ||--o{ TASK : owns
  BUSINESS ||--o{ PROJECT : owns
  BUSINESS ||--o{ PURCHASE_ORDER : owns
  BUSINESS ||--o{ GOODS_RECEIPT : owns
  BUSINESS ||--o{ STOCK_MOVEMENT : owns
  BUSINESS ||--o{ FACILITY_REQUEST : owns
  BUSINESS ||--o{ WORK_ORDER : owns
  RESERVATION ||--o| STAY : may_start
  ROOM ||--o{ STAY : assigned_to
  STAY ||--o{ HOUSEKEEPING_TASK : may_release
  PURCHASE_ORDER ||--o{ GOODS_RECEIPT : receives
  GOODS_RECEIPT ||--o| STOCK_MOVEMENT : may_increase
  FACILITY_REQUEST ||--o| WORK_ORDER : may_create
```

A reference from one module to another module's record is allowed only when the retained dependency baseline permits it. The referenced module remains the owner. Housekeeping inspection PASS does not transfer room ownership or set the room Ready while HRS-DEC-003 is open. A goods receipt increases stock only when MOD-042 is active.

## Ownership

| Record family | Owning service | Scope key |
| --- | --- | --- |
| Catalog, entitlement, activation | MOD-057 | Tenant for entitlement. Business for provisional activation. |
| Account, invitation, session | MOD-048 | Tenant after invitation. |
| Role and grant | MOD-049 | Business membership. |
| Tenant, company, business, location, membership | MOD-050 | Tenant. |
| Workflow instance | MOD-051 | One business while MBD-006 is open. |
| Notification delivery | MOD-052 | The business of the causing record. |
| Audit | MOD-053 | Tenant and business of the changed record. |
| Integration endpoint and delivery | MOD-054 | Tenant, and business when the event is business-owned. |
| Import batch and export job | MOD-055 | Caller's business scope. |
| Report definition and result | MOD-056 | Caller's authorized scope. |
| Industry transactions | The canonical business module | Owning business. |

## Primary and foreign key policies

- The primary key is a stable record identifier. A client-supplied identifier is not authority.
- Every tenant-owned record carries the tenant identifier.
- Every business-owned operational record carries the owning business identifier.
- A foreign key does not move ownership.
- A deleted or deactivated owner does not erase historical child records. Retention periods remain open under GAP-0020 and PX-DEC-007.
- Referential integrity is required inside the owning module. A cross-module reference is validated by the receiving module when it accepts the handoff.

## Scoping

Reads and writes apply tenant scope first and business scope second. Site, team, assigned-record, and own-record scopes narrow the business result. COMPANY scope enforcement remains AR-DEC-003. The logical model stores the scope on the grant. It does not choose how COMPANY is enforced.

## Shared master data

While MBD-005 is open, a master record is created and read inside the owning business. A shared master would be a later tenant-scoped entity with an explicit sharing relationship. That alternative is not the approved model.

## Transactions, concurrency, and idempotency

- A state-changing command, its audit record, and its outbox row commit together.
- A stale version returns 409. The prior state remains.
- A retryable command stores an idempotency key. The same key and the same accepted request return the original result.
- Validation failure returns 422. Authorization failure returns 403.
- Two concurrent updates to the same versioned record cannot both succeed.

## Audit consistency

The audit record names the actor, business, target, action, prior state, new state, and time. If the audit record cannot be stored, the business change fails. A later export of audit history does not rewrite the original audit row. Export permission remains AR-DEC-006.

## Data types

Where an original requirement names a field type, that type is the logical type. The accepted limitation of 1081 field records whose type is not named remains open. Architecture evaluation does not invent those types. Proposed types in the feature records remain unapproved. Physical column types are not selected.

## Migration and extensibility

New modules add their own records and dependency rows. They do not add columns to unrelated module records. Configuration and custom fields remain definition records owned by the configuration rules already specified. A later physical design must preserve tenant and business keys and must not collapse MBD alternatives into one schema assumption.

Logical design and physical database implementation remain separate. This document does not approve tables, indexes, or a database product.
