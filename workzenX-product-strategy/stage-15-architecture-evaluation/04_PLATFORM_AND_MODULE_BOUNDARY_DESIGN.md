# Platform and module boundary design

Date: 2026-12-24
Status: Proposed logical boundaries. Not approved.

## Shared platform services

| Service | Canonical home | Owns | Does not own |
| --- | --- | --- | --- |
| Identity and access | MOD-048 | Accounts, sessions, invitations | Business operational records |
| Roles and permissions | MOD-049 | Roles, permission grants, scope grants | Module business rules |
| Tenant and organization | MOD-050 | Tenants, businesses, locations, memberships | Industry transactions |
| Workflow execution | MOD-051 | Running instances and transition enforcement | Module record ownership |
| Notifications | MOD-052 | Delivery queue and delivery result | The business decision that caused the notice |
| Audit | MOD-053 | Audit records | Business record content beyond the audited change |
| Integration gateway | MOD-054 | Endpoints, delivery attempts, dead letters | Local success invented from an external failure |
| Import and export | MOD-055 | Import batches and export jobs | Silent overwrite of operational history |
| Reporting services | MOD-056 | Report definitions and scoped results | Records outside the caller's grant |
| Master data and configuration | MOD-057 | Catalog publication, entitlement, activation, configuration | Industry transaction state |
| Payment integration | MOD-058 | Provider requests and provider results | Folio or accounting ownership |
| Localization and mobile access | MOD-059 | Language and mobile access controls | Module business rules |

## Industry modules

DOM-01 through DOM-09 remain the business domains. Each module in `stage-14a-full-rollout/RETAINED_MODULE_INVENTORY.csv` keeps its canonical identifier. Module activation does not move record ownership to the platform.

## Interaction rules

1. A command enters through the application boundary.
2. The owning module validates its business rule.
3. The module writes its record and the audit record in one transaction.
4. The same transaction writes an outbox row when another module or an external system must be told.
5. The related module applies its own rule when it accepts the handoff. If that module is inactive, the owning record remains and the dependency fallback applies.

Meetings remain without a canonical owner while AR-DEC-005 is open. The capability contract stays outside a newly invented module.

## Standalone rule

Attendance can keep a minimum employee record when HRM is not purchased. Tasks can operate without configurable workflow. Front-desk checkout does not require folio. These fallbacks come from the retained dependency baseline. They are not a reduction of canonical scope.
