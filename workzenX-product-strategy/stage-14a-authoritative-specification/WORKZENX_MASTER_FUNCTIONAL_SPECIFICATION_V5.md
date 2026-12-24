# workzenX master functional specification V5

Date: 2026-12-24
Status: Authoritative functional specification for independent audit. Not architecture approval. Not implementation. Not production readiness.
Stage 15 is not started.

## Authority

Developers use this V5 specification and the registers named in `MASTER_INDEX.md`.

The files in `historical/` are superseded. They include the rejected workflow register with placeholder states and the earlier permission matrix. They are retained only for audit history.

V4 remains in the earlier Stage 14A packages. It is not the authoritative baseline for this correction.

## Scope

The canonical baseline remains 10 domains, 59 modules, 86 submodules, and 443 features.

Each feature contract states actor, permission, scope, fields, workflow class, functional API behavior, failure, and acceptance.

Proposed permissions, fields, state names, and API identifiers are labeled as proposed or controlled recommendations. They are not approved stakeholder requirements and they are not verified competitor functions.

## Completeness

Functional completeness, approval status, architecture readiness, and implementation readiness are separate.

A dimension is specified when the contract states the required behavior. A proposed specification is still unapproved.

## Multi-business

MBD-004 remains open. Alternative A stores membership in each business and assigns roles separately. Alternative B refuses a second membership until the stakeholder decides. Neither alternative is approved. A temporary refusal is not a permanent product rule.

## Original requirements

`ORIGINAL_REQUIREMENT_CROSSWALK.csv` is the authoritative crosswalk. Restatement alone is not evidence of operating behavior.

## Reading order

Read this specification, then the feature contract, then the authorization matrix, field catalog, workflow contract, and functional API contract for the same feature.
