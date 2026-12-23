# Historical-to-revised functional crosswalk

Date: 2026-12-23
Status: Proposed reconciliation. The historical baseline is not changed.
Register: [01_HISTORICAL_TO_REVISED_FUNCTIONAL_CROSSWALK.csv](01_HISTORICAL_TO_REVISED_FUNCTIONAL_CROSSWALK.csv)

## Verified historical counts

The counts were taken from the current files in `workzenX-research/data/` on 2026-12-23. They match the previously reported baseline.

| Record | Verified count | Identifier range |
| --- | --- | --- |
| Modules | 59 | MOD-001 through MOD-059 |
| Business modules | 47 | MOD-001 through MOD-047 |
| Shared platform services | 12 | MOD-048 through MOD-059 |
| Submodules | 86 | SUB-0001 through SUB-0086 |
| Features | 443 | FEAT-00001 through FEAT-00443, no missing identifier |
| Workflows | 197 | Historical workflow register |
| Module dependencies | 95 | DEP-0001 through DEP-0095 |

Feature verification status in the historical file: 132 verified, 54 partially verified, 257 proposed.

No module, submodule, or feature is removed. Incomplete focused research does not cause removal.

## Disposition rules

| Disposition | Meaning in this crosswalk |
| --- | --- |
| Retain unchanged | The historical record stays as written. Focused research did not change its meaning. |
| Retain with clarification | The identifier stays. The reconciled meaning is stated in the clarification column. |
| Extend | The identifier stays. Focused research adds required behavior that the historical record does not yet fully state. |
| Reclassify | None proposed. No module is moved to a different canonical placement in this tranche. |
| Consolidate an overlap | None applied. Overlaps are clarified so both identifiers remain traceable. |
| Introduce a controlled addition | Used only for proposed additions in the change recommendations. No new canonical identifier is assigned yet. |
| Defer to a research backlog | The record is retained. Detailed specification waits for later research. |
| Requires stakeholder decision | The record is retained. An open decision blocks a final rule. |

A feature inherits its module disposition unless a feature-level override is recorded. Inheritance keeps every feature traceable. It is not a claim that each feature was re-specified line by line.

## Module disposition summary

| Disposition | Count |
| --- | --- |
| Retain with clarification | 30 |
| Defer to a research backlog | 21 |
| Extend | 5 |
| Retain unchanged | 3 |
| Reclassify | 0 |
| Removed | 0 |

Extended modules: MOD-025, MOD-048, MOD-049, MOD-050, MOD-057.

Unchanged modules: MOD-037, MOD-038, MOD-059.

Backlog modules are MOD-008 through MOD-012, MOD-014 through MOD-016, MOD-020 through MOD-022, MOD-028, MOD-030, MOD-035, MOD-036, MOD-040, and MOD-043 through MOD-047. Channel management MOD-007 is retained with clarification because publication and pending external result were examined. Those backlog modules remain in the catalog.

## Submodule disposition summary

| Disposition | Count |
| --- | --- |
| Retain with clarification | 51 |
| Defer to a research backlog | 26 |
| Extend | 6 |
| Retain unchanged | 3 |

Extended submodules: SUB-0036, SUB-0037, SUB-0072, SUB-0073, SUB-0074, SUB-0081.

Unchanged submodules: SUB-0057, SUB-0058, SUB-0083.

## Feature disposition summary

| Disposition | Count |
| --- | --- |
| Retain with clarification | 320 |
| Defer to a research backlog | 102 |
| Retain unchanged | 12 |
| Requires stakeholder decision | 9 |

The nine decision-blocked features are FEAT-00152, FEAT-00196, FEAT-00209, FEAT-00219, FEAT-00225, FEAT-00230, FEAT-00232, FEAT-00253, and FEAT-00259.

## Overlaps clarified, not consolidated

| Records | Clarification |
| --- | --- |
| FEAT-00102 and the customer workspace | A project workspace is not the configured customer workspace. |
| FEAT-00100 and FEAT-00152 | Switching organizational accounts is not operating several businesses inside one tenant. |
| FEAT-00317 and MOD-002 | Housekeeping completion is not room release until the property ready-state rule is met. |
| FEAT-00341 and MOD-042 | Procurement records the receipt handoff. Inventory owns the stock balance. |
| MOD-023 and MOD-026 | A generic task may support assignment. The hotel request remains the owning record. |
| MOD-025 and MOD-051 | Workflow design and shared execution stay separate. |

## Traceability

Every row in the register keeps the original canonical identifier. Proposed additions use recommendation identifiers in the controlled change record. They are not inserted into the historical CSV files.
