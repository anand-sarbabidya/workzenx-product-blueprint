# Remaining specification closure register

Date: 2026-12-24
Status: Open. Architecture evaluation does not close these items.

## Carried-forward limitations

These sets overlap. A feature may appear in more than one set. Counts are feature counts except the field-type row.

| Limitation | Count | Disposition |
| --- | --- | --- |
| Permission not named in the reviewed sources | 280 canonical features | Remains open. `FEATURE_DISPOSITION_REGISTER.csv` records each feature. |
| Functional API operation not named | 280 canonical features | Remains open. |
| Field list not named | 73 canonical features | Remains open. |
| Lifecycle state name not recorded | 17 canonical features | Remains open. |
| Field data type not named | 1081 field records | Remains open. Types are not invented. |

Classifications of the 500 original requirements were not upgraded by the citation repair.

## Architecture-blocking gaps resolved first

Logical architecture can be evaluated from confirmed requirements. Implementation of the shared foundation cannot treat unnamed authorization or API detail as complete.

Sixteen platform features are marked architecture-blocking in the disposition register because the module is a shared platform service and the permission or the functional API operation is unnamed:

| Feature | Module | Blocking detail |
| --- | --- | --- |
| FEAT-00014 | MOD-054 | Unnamed permission or API |
| FEAT-00022 | MOD-059 | Unnamed permission or API |
| FEAT-00073 | MOD-055 | Unnamed permission or API |
| FEAT-00075 | MOD-054 | Unnamed permission or API |
| FEAT-00086 | MOD-059 | Unnamed permission or API |
| FEAT-00117 | MOD-054 | Unnamed permission or API |
| FEAT-00178 | MOD-055 | Unnamed permission or API |
| FEAT-00194 | MOD-056 | Unnamed permission or API |
| FEAT-00195 | MOD-058 | Unnamed permission or API |
| FEAT-00347 | MOD-054 | Unnamed permission or API |
| FEAT-00348 | MOD-054 | Unnamed permission or API |
| FEAT-00349 | MOD-054 | Unnamed permission or API |
| FEAT-00375 | MOD-058 | Unnamed permission or API |
| FEAT-00376 | MOD-058 | Unnamed permission or API |
| FEAT-00377 | MOD-058 | Unnamed permission or API |
| FEAT-00378 | MOD-058 | Unnamed permission or API |

These gaps block authorized implementation of those platform operations. They do not convert the recommended logical architecture into an approval.

Refinement note, 2026-12-24: proposed solutions for these 16 features are in `refinement/ARCHITECTURE_BLOCKING_FEATURE_SOLUTION_REGISTER.csv`. The gaps remain open until those proposals are approved. The Stage 14A authoritative records are unchanged.

## Implementation-blocking features

280 canonical features have at least one carried-forward limitation and are marked implementation-blocking. The other 163 features have recorded permission, API, field, and lifecycle detail in the disposition register. Those 163 features still remain unapproved where a stakeholder decision applies.

## Traceability

The citation repair restored a precise file and section for every original requirement. No live citation points at `MASTER_FUNCTIONAL_SPECIFICATION.md`. The validation result is `REQUIREMENT_CITATION_VALIDATION.json`.

## Decisions that remain open

MBD-001 through MBD-010, HRS-DEC-001 through HRS-DEC-009, WFM-DEC-002, WFM-DEC-004, WFM-DEC-005, WFM-DEC-008, AR-DEC-001 through AR-DEC-006, GAP-0003, GAP-0018, GAP-0020, GAP-0022, PX-DEC-003, PX-DEC-006, PX-DEC-007, and PX-LIM-006 remain open.

Temporary prototype refusals are not closed as permanent policy.
