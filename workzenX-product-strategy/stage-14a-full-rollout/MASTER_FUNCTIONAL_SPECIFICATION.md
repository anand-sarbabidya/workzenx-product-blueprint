# workzenX master functional specification

Date: 2026-12-24
Status: Stage 14A full rollout for review. Not stakeholder approval. Stage 15 is not authorized.

## Authority

`AUTHORITATIVE_FEATURE_RECORDS.json` is the single structured source for each canonical feature and each additional capability contract.

Module specifications, submodule specifications, the authorization matrix, the field catalog, the workflow register, API contracts, acceptance criteria, dependency contracts, and the quality-dimension register are rendered from those records. They are not separately authored.

A populated record does not establish semantic completeness. Approved requirements, proposed product designs, and unresolved decisions remain distinguished on each record.

## Retained baseline

- Domains: 10
- Modules: 59
- Submodules: 86
- Canonical features: 443
- Additional capability contracts: 9
- Original requirements: 500

Historical research, earlier Stage 14A packages, and open stakeholder decisions remain evidence. They are not rewritten by this rollout.

## How a feature is specified

Each record stores module and submodule identifiers, actor, permission code, a separate data scope, structured fields, business rules, validation, lifecycle statement, functional API behavior, failure and recovery, audit, acceptance, evidence, and limitations.

Permission text is not copied into data scope. Allowed scopes are platform, tenant, business, site, team, assigned record, and own record. Where an earlier reviewed source used a combined or caller-specific scope, the record uses an explicitly named alternative: own record or assigned record, caller scope, configured scope, or tenant or site.

## Source classes

- Reviewed foundation records: 24
- Reviewed prior operational contracts: 139
- Submodule research and acceptance criteria: 280

Prior contract detail is preserved. Research-only records copy the functional requirement, acceptance criterion, and submodule statements. They do not invent a permission code, API operation, or state transition from the feature name.

## Recorded limitations

- Permission not named in the reviewed sources: 280 canonical features
- Functional API operation identifier not named: 280 canonical features
- Field list not named: 73 canonical features
- Lifecycle state name not recorded: 17 canonical features

These limitations remain open. Filling a catalog cell with a proposed design was not used to close them.

## Open decisions

MBD-004 remains open. Alternative A stores membership in each business and assigns roles separately. Alternative B refuses a second membership until the stakeholder decides. Temporary demonstration refusal is not proposed production behavior. FEAT-00230 records both alternatives in the business rule, validation, stored-record statement, and API response.

Other decisions that remain open include MBD-001 through MBD-010, HRS-DEC-001 through HRS-DEC-005, PX-LIM-006, WFM-DEC-008, AR-DEC-003, AR-DEC-004, AR-DEC-005, AR-DEC-006, GAP-0018, GAP-0020, and GAP-0022. Unaffected specifications continue.

## Reading order

1. This master specification
2. `AUTHORITATIVE_FEATURE_RECORDS.json`
3. `MODULE_AND_SUBMODULE_SPECIFICATIONS/` and `SUBMODULE_SPECIFICATIONS/`
4. Authorization, field, workflow, API, and acceptance catalogs
5. `ORIGINAL_REQUIREMENT_CROSSWALK.csv`
6. `REMAINING_DECISION_AND_LIMITATION_REGISTER.md`
7. `STAGE_14A_COMPLETION_ASSESSMENT.md`
8. `STAGE_15_ARCHITECTURE_READINESS_ASSESSMENT.md`
