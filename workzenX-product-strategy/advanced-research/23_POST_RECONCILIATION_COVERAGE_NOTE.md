# Post-reconciliation coverage note

Date: 2026-12-24
Status: Audit register for independent review. Stage 13 is not started.

The historical classifications in [02_ORIGINAL_REQUIREMENT_REGISTER.csv](02_ORIGINAL_REQUIREMENT_REGISTER.csv) are unchanged:

| Historical classification | Count |
| --- | --- |
| Missing | 254 |
| Partially covered | 177 |
| Previously deferred | 51 |
| Enhanced through research | 7 |
| Requires stakeholder clarification | 6 |
| Retained | 3 |
| Conflicting | 2 |

Those classifications describe coverage before Stages 8 through 12. They are not rewritten.

[23_POST_RECONCILIATION_COVERAGE_REGISTER.csv](23_POST_RECONCILIATION_COVERAGE_REGISTER.csv) records the current status of each of the 500 requirements after the Stage 8–12 specifications.

## Current status meanings

| Status | Meaning |
| --- | --- |
| Fully specified | The requirement is restated with enough functional detail for review. This does not mean it is implemented or approved for production. |
| Specified with open limitation | Functional detail exists, and a named decision, deferred module, or incomplete matrix still limits closure. |
| Partially specified | Part of the requirement is specified. Screen, field, formula, or workflow detail is incomplete. |
| Referenced | The requirement is preserved by name or by citation. It is not independently specified. |
| Proposed | A calculation or API contract is proposed. It is not an approved design or a tested formula. |
| Deferred | The requirement is preserved, and the historical module or linen research remains deferred. |
| Awaiting stakeholder clarification | A stakeholder decision is required before the requirement can be closed. |
| Conflicting and unresolved | Two preserved texts disagree. Neither is superseded. |
| Registered only | The requirement is in the register and has no specification section. The completed register contains no rows in this status. |

A registered requirement is not treated as fully specified merely because it has an identifier.

## Current counts

| Current status | Count |
| --- | --- |
| Fully specified | 188 |
| Referenced | 105 |
| Partially specified | 94 |
| Specified with open limitation | 69 |
| Proposed | 25 |
| Awaiting stakeholder clarification | 14 |
| Deferred | 3 |
| Conflicting and unresolved | 2 |
| Registered only | 0 |

Fully specified is not the majority outcome for navigation, dashboards, acceptance items, or historical classifications of Missing. Field rows are fully specified only when the field table restates the original rule and no named limitation remains.
