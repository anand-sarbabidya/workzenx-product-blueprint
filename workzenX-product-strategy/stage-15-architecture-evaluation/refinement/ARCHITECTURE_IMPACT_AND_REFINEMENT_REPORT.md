# Architecture impact and refinement report

Date: 2026-12-24
Status: Impact assessment. The Stage 15 architecture evaluation remains in force and unapproved.

## Impact summary

| Architecture area | Impact | Refinement |
| --- | --- | --- |
| Modular monolith | No change | Proposed platform operations remain in-process services with background workers. |
| Module boundaries | No ownership change | MOD-054 owns integration records. MOD-055 owns export jobs. MOD-056 owns report runs. MOD-058 owns provider requests. MOD-039 owns business payments. MOD-023 owns tasks. MOD-059 owns language and mobile enablement. |
| Tenant and business isolation | Clarification | Integration monitoring is proposed at business scope even where the feature record said tenant, because another business must not see the request. |
| Identity and authorization | Catalog addition | Proposed permission codes are added for review. The five controls are unchanged. Original codes are preserved. |
| Database strategy | No change | Shared storage with tenant and business keys remains the recommendation. Physical schema is still unapproved. |
| Workflow runtime | No change | Integration and payment states are module lifecycles, not a replacement for MOD-051. |
| Transaction handling | Confirmation | A failed external call does not complete the business record. Export and provider calls are asynchronous after the local request is stored. |
| Audit consistency | Confirmation | Configuration, exchange, export, report access, payment, and mobile enablement changes are audited. Secrets are omitted. |
| Event and integration architecture | Confirmation | Outbox, retry, and visible failure remain the recommended pattern. |
| Technology stack | No silent approval | AR-DEC-004 remains open. The historical convention is a candidate. |

## Documents updated

The original evaluation documents are preserved. Short refinement notes are added only where the proposed solutions affect authorization, API backlog, or the open-gap register:

- `07_IDENTITY_AND_AUTHORIZATION_ARCHITECTURE.md`
- `10_API_AND_INTEGRATION_ARCHITECTURE.md`
- `16_REMAINING_SPECIFICATION_CLOSURE_REGISTER.md`
- `MASTER_INDEX.md`

No other architecture option is reopened.

## Controlled decision records

The recommendations in this refinement do not replace ADR-15-001 through ADR-15-012. They add proposed functional detail that those records can later approve or reject. MBD-001 through MBD-010 remain unapproved even where a preferred direction is now recommended.
