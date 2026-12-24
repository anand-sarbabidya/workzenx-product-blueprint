# workzenX master functional specification V4

Date: 2026-12-24
Status: Functional specification baseline for review. Not architecture approval. Not implementation. Not production readiness.
Stage 15 is not started.

## Reading order and audience

This specification is written for backend, web, mobile, QA, UI/UX, and solution architects.

Developers read actor, workspace, activity, screen, fields, validation, list, dashboard, workflow, journey, and API.

ORG-0001 and ORG-0002 are documentation requirements. They are not module-activation rules and they are not assigned to an operating module.

## Definition of done

Each specified activity states the actor, permission, data scope, entry point, fields, validation, refusal, and audit expectation. Server validation repeats the client rule. A workflow action is a command. It is not a free status edit.

## Canonical scope

The canonical baseline remains 10 domains, 59 modules, 86 submodules, and 443 features. Demonstration workspaces do not define product scope.

Feature contracts are in `MODULE_AND_SUBMODULE_SPECIFICATIONS/`. The register is `FINAL_CANONICAL_FEATURE_CONTRACT_REGISTER.csv`.

Every feature has an individual disposition. A fully specified disposition means the functional requirement, acceptance criterion, permission, refusal, and ownership are stated. It does not mean the feature is implemented or approved for production.

## Original requirements

All 500 original requirement records are in `FINAL_ORIGINAL_REQUIREMENT_CROSSWALK.csv`. Original text and PDF page references are preserved.

## Shared platform

A tenant may operate more than one business. Each business may have its own activated modules, memberships, roles, locations, rules, workflows, approvals, and records.

Five access controls stay separate: commercial entitlement, account activation, business membership, module activation, and role permission with data scope.

Multi-business alternatives and open decisions are in `API_AND_INTEGRATION_CONTRACTS/CAPABILITY_AND_MULTI_BUSINESS_CONTRACTS.md` and `CONSOLIDATED_STAKEHOLDER_DECISION_REGISTER.md`.

## Standalone and integrated operation

Each management system can operate without the full suite when its mandatory dependencies are active. See `STANDALONE_OPERATION_CONTRACTS.md` and `CROSS_MODULE_DEPENDENCY_CONTRACTS.md`.

## Workflow, screens, and API

- `FINAL_WORKFLOW_STATE_TRANSITION_REGISTER.csv`
- `ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS/`
- `SCREEN_AND_FIELD_SPECIFICATIONS/`
- `API_AND_INTEGRATION_CONTRACTS/`
- `PERMISSION_AND_DATA_SCOPE_MATRIX.csv`

Proposed API operations are functional contracts. They do not select a database, broker, cloud service, or deployment design.

## Remaining limits

Open limitations are in `FINAL_GAP_AND_DEFERRAL_REGISTER.csv`. Jurisdiction formulas, card-data handling, SLA calculation, meeting ownership, and the named stakeholder decisions remain open.

## Readiness boundary

This baseline can support architecture evaluation of functional obligations. It does not approve architecture, implementation, or production release.
