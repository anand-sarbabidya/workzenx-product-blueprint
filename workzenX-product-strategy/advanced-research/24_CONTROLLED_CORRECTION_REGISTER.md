# Controlled correction register

Date: 2026-12-24
Status: Audit corrections for review. Historical classifications are unchanged.
Stage 13 is not started. `workzenX-research/` is unchanged.

The Stage 8 register remains the historical extraction record. Corrected mappings are in [25_CORRECTED_CANONICAL_TRACEABILITY.csv](25_CORRECTED_CANONICAL_TRACEABILITY.csv).

## Confirmed mapping defects

| Correction | Requirement | Historical mapping | Corrected mapping | Reason |
| --- | --- | --- | --- | --- |
| SUB-parent | ORG-0115 | MOD-056 / SUB-0012 | MOD-056 / SUB-0080 | SUB-0012 belongs to housekeeping, not reporting |
| SUB-parent | ORG-0125 | MOD-031 / SUB-0043 | MOD-031 / SUB-0046 / FEAT-00197 | SUB-0043 belongs to employee records |
| SUB-parent | ORG-0128 | MOD-031 / SUB-0043 | MOD-031 / SUB-0047 / FEAT-00202 | Attendance reports belong to time-card approval |
| FEAT-parent | ORG-0225 | FEAT-00322 on SUB-0012 | SUB-0013 | Lost-and-found feature parent is inspection and exceptions |
| FEAT-parent | ORG-0228 | FEAT-00018 on SUB-0012 | SUB-0013 | Checklist and inspection feature parent is SUB-0013 |
| FEAT-parent | ORG-0232 | FEAT-00321 on SUB-0012 | SUB-0013 | Linen feature parent is SUB-0013. Deferral unchanged |
| FEAT-parent | ORG-0235 to ORG-0237 | FEAT-00320 on SUB-0012 | SUB-0013 | Escalation feature parent is SUB-0013 |
| FEAT-parent | ORG-0250 to ORG-0259 | FEAT-00180 on SUB-0013 | SUB-0012 | Housekeeping board feature parent is cleaning assignment |
| FEAT-parent | ORG-0278 | FEAT-00317 on SUB-0013 | FEAT-00018 on SUB-0013 | FEAT-00317 is room release, not inspection. HRS-DEC-003 stays open |
| FEAT-parent | ORG-0205 | FEAT-00330 on MOD-027 | MOD-027, feature cleared | FEAT-00330 is a hotel request feature under MOD-026 |
| FEAT-parent | ORG-0331 | FEAT-00323 on MOD-027 | MOD-027, feature cleared | FEAT-00323 is a hotel request feature under MOD-026 |

That is 3 submodule-parent corrections and 19 feature-parent corrections.

## Workflow references

175 populated workflow references were reconciled. None was already a canonical `WF-00000` or `XWF-0000` identifier.

| Class | Count | Meaning |
| --- | --- | --- |
| Proposed workflow | 150 | Local alias such as `WF-TASK` or `WF-WEBHOOK` |
| Local scenario alias | 23 | `WFM-SCN-003`, `WFM-SCN-004`, or `HRS cleaning cycle` |
| Decision reference misfiled | 2 | `HRS-DEC-003` stored as a workflow reference |

Where a related canonical workflow exists, the corrected traceability register names it. A related workflow is not treated as the same identifier.

## Field specification restorations

Semantic comparison found shortened validation text. The field tables now restate the original rules for location parent, attendance required, approved correction value, clock event type, geofence coordinates, device identity, service category, assignment notes, triage classification, time log, meter reading, SLA policy, meeting participants, integration authentication type, and webhook signing secret.

Field-name presence is no longer the coverage test. The semantic register matches activity, field type, required rule, and validation.
