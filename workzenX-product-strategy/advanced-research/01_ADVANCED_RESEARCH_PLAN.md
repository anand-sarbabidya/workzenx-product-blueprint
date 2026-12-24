# Advanced research plan

Date: 2026-12-24
Status: Stages 8 through 12 completed for consolidated review. Stage 13 is not started.
Workspace: `workzenX-product-strategy/advanced-research/`

## Purpose

This tranche extends the completed workzenX research so that the original actor-wise functionality guide remains the stakeholder requirement baseline, and the later research becomes an evidence-based enrichment of that baseline.

The historical Phase 0–5 research in `workzenX-research/` is unchanged. The canonical baseline remains 59 modules, 86 submodules, and 443 features. No canonical identifier is renumbered. No original requirement is discarded because competitor research did not rediscover it.

## Sequence

| Stage | Work | Checkpoint |
| --- | --- | --- |
| 8 | Read all 44 PDF pages. Register every atomic requirement. Crosswalk each requirement to the research baseline. Classify coverage. Verify the priority investigation list. | Register, crosswalk, and gap analysis exist. No requirement is marked superseded. |
| 9 | Logical data requirements, relationship diagrams, integration requirements, proposed API contracts, and mobile offline behavior. | No physical schema, database product, or deployment choice is made. |
| 10 | Security, tenancy, reliability, performance targets separated from tested results, privacy, and reporting. | No invented capacity figure and no legal-compliance claim. |
| 11 | Interface patterns, actor-wise specifications, screen and field specifications, and the configurable solution builder. | Actor structure of the PDF is preserved. Industry templates remain recommendations. |
| 12 | Master functional specification V2, change register, traceability, completion report, and executive comparison. | Consolidated review. Stop before Stage 13. |

## Sources reused

- Original guide: `source/WorkzenX_Actor_Wise_Structured_Functionality_Guide.pdf`. Pages 8 and 40 contain no extractable text.
- Canonical crosswalk: `../stage-7-reconciliation-prototype-plan/01_HISTORICAL_TO_REVISED_FUNCTIONAL_CROSSWALK.csv`
- Access blueprint: `../stage-7-reconciliation-prototype-plan/08_USER_ACTIVATION_AND_ACCESS_CONTROL_BLUEPRINT.md`
- Workforce correction scenario: `../stage-3-workforce/10_OPERATIONAL_SCENARIO_CATALOG.md` WFM-SCN-004
- Open decisions: `../stage-7-reconciliation-prototype-plan/12_CONSOLIDATED_STAKEHOLDER_DECISION_REGISTER.md`
- Historical stubs confirming data, integration, and enterprise research were not started: `workzenX-research/09_data_and_integrations/README.md` and `workzenX-research/11_enterprise_requirements/README.md`

## Targeted technical sources

These sources support integration and identity patterns. They do not replace original stakeholder requirements.

| ID | Source | Use |
| --- | --- | --- |
| AR-SRC-001 | GitHub Docs, Validating webhook deliveries | HMAC signature, secret storage, constant-time comparison |
| AR-SRC-002 | GitHub Docs, Webhook events and payloads | Delivery identifier and event headers |
| AR-SRC-003 | Stripe Docs, Idempotent requests | Client idempotency key, replay of the same operation, parameter mismatch |
| AR-SRC-004 | OWASP SSRF Prevention Cheat Sheet | Allowlist, block private destinations, restrict redirects for user-supplied URLs |
| AR-SRC-005 | Microsoft Learn, revokeSignInSessions | Session revocation after a lost device or account change |

## Rules applied

- A related module is not coverage.
- A requirement is superseded only by an approved stakeholder decision. None of the original requirements is superseded in this tranche.
- Laravel, React, TypeScript, Ant Design, Flutter, and metadata JSON remain historical technical conventions. They are not approved future architecture.
- Inactive modules must not block a standalone operation that does not need them.
- Industry templates remain optional starting points while MBD-010 is open.
- The prototype is assessed and is not redesigned in this tranche.
