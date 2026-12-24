# workzenX master functional specification V3

Date: 2026-12-24
Status: Production-oriented functional specification for consolidated review. Not implementation approval. Not architecture approval.
Previous master specification, reused and not replaced: `workzenX-product-strategy/advanced-research/17_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V2.md`.

## Purpose

This revision specifies how canonical functionality operates. It does not treat a feature name, screen, document, or Stage 13 demonstration as proof that a requirement is production-ready.

Canonical baseline remains 10 domains, 59 modules, 86 submodules, and 443 features. Original requirement records remain 500, of which 498 are functional. ORG-0106 and ORG-0405 remain document observations.

## How to read this specification

Developers read Actor, Workspace, Activity, Screen, Fields, Validation, List, Dashboard, Workflow, Journey, and API. The actor specifications are in `04_ACTOR_WISE_SPECIFICATIONS/`. Field and screen rules are in `05_SCREEN_AND_FIELD_SPECIFICATIONS/`. Proposed API contracts are in `08_API_FUNCTIONAL_CONTRACTS/`.

The server is authoritative for tenant isolation, authorization, workflow state, and validation. The historical Laravel, React, and Flutter conventions are preserved as unapproved architecture assumptions. AR-DEC-004 remains open.

## Access controls

Five controls remain separate: commercial entitlement, account activation, workspace membership, business module activation, and permission plus data scope. Original permission codes are preserved in `10_PERMISSION_AND_DATA_SCOPE_MATRIX.csv`. Additional codes are recommendations only. Hidden interface actions are not security enforcement.

## Module specifications

Each module has the 23 required sections in the tranche files:

- Tranche A: `03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/TRANCHE_A.md`
- Tranche B: `03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/TRANCHE_B.md`
- Tranche C: `03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/TRANCHE_C.md`
- Tranche D: `03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/TRANCHE_D.md`
- Tranche E: `03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/TRANCHE_E.md`

Feature operating rules are in `03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv`.

Modules functionally specified for review: MOD-003, MOD-017, MOD-019, MOD-023, MOD-033, MOD-038, MOD-041, MOD-052, MOD-055.

Modules specified with an open limitation include identity, roles, organization, workflow, attendance, housekeeping, front desk, point of sale, maintenance, and payment management.

MOD-034 payroll remains decision-dependent. MOD-005 folio remains jurisdiction-dependent. Research-backlog and future modules remain deferred, with a minimum operating contract recorded.

## Standalone operation

Standalone contracts are in `12_STANDALONE_OPERATION_CONTRACTS/`. Attendance can operate without payroll, scheduling, tasks, or hotel modules when the minimum employee record exists. Tasks can operate without configurable workflow management. Housekeeping can use a minimum room list. Procurement can record receipt without increasing stock when inventory is inactive. A customer is not required to buy an unrelated management system where that fallback exists.

## Workflows

Workflow definition, published version, and running instance are distinct. Transition tables are in `07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/`. Inspection PASS does not release a room while HRS-DEC-003 is open. Facility verification does not release a room. Facility requests belong to MOD-027. Hotel requests belong to MOD-026.

## Data and integrations

Logical data requirements are in `06_LOGICAL_DATA_REQUIREMENTS/`. They are not a physical schema. Integration contracts are in `09_INTEGRATION_CONTRACTS/`. An optional integration that is absent leaves the local record in its last valid state.

## Reporting, non-functional requirements, and acceptance

Reporting formulas are in `13_REPORTING_AND_KPI_SPECIFICATIONS/`. Metrics without a formula stay unavailable. Proposed non-functional targets are in `11_NON_FUNCTIONAL_REQUIREMENTS.md`. They have not been measured. Acceptance rules are in `14_ACCEPTANCE_TEST_SPECIFICATIONS/`. Stage 13 QA is an input. Prototype results are not production verification.

## Open decisions

All previously open decisions remain open. See `16_STAKEHOLDER_DECISION_REGISTER.md`.

## Stop

Stage 14 stops for consolidated architecture and specification review. Stage 15 is not started. Production application development is not authorized.
