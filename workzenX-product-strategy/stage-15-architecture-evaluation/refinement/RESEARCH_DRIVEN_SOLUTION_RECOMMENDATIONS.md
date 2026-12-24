# Research-driven solution recommendations

Date: 2026-12-24
Status: Proposed. Not approved. Not implemented.

This refinement uses the completed industrial research, the Stage 14A authoritative records, and the Stage 15 architecture evaluation. It does not reopen competitor research. Absence of a competitor permission code or endpoint is not treated as a reason to leave a workzenX operation unspecified. New codes, fields, types, and operations are labeled proposed.

The Stage 14A authoritative feature records are unchanged. The corrected requirement citations are unchanged.

## What the research supports

- Entitlement, account activation, membership, module activation, and permission remain separate controls. PX-SOL-004, SEB-OPP-003, SEB-OPP-004.
- A business module owns its operational record. An external failure does not complete that record. Advanced integration requirements and BR-00274.
- Invitation, activation, and history retention are separate from deletion. PX-SOL-003, PX-SOL-005.
- Company, tenant, legal entity, business, location, and workspace stay distinct while MBD-001 through MBD-003 are open. PX-SOL-002, SEB-OPP-006.
- Room sellability, occupancy, cleanliness, and restriction stay separate. HM-SOL-001.
- Purchase, receipt, and stock stay separate. PX-SOL-009.

## Architecture-blocking features

The 16 platform features previously marked architecture-blocking now have a proposed complete solution in `ARCHITECTURE_BLOCKING_FEATURE_SOLUTION_REGISTER.csv` and in `PROPOSED_FEATURE_SPECIFICATION_ENHANCEMENTS/blocking/`.

| Area | Features | Proposed direction |
| --- | --- | --- |
| Integration | FEAT-00347, FEAT-00349, FEAT-00117, FEAT-00014, FEAT-00075, FEAT-00348 | Business-scoped endpoint, map, process, exchange, monitor, and retry. Original `connect.integration.configure` is proposed for endpoint and map configuration. View, process, exchange, and retry use separate proposed codes. |
| Import and export | FEAT-00073, FEAT-00178 | Business-scoped export and schedule. Audit export remains AR-DEC-006. |
| Reporting | FEAT-00194 | Business report uses proposed `reports.business.view`. Consolidated reporting stays refused until MBD-008 is approved. |
| Payments | FEAT-00195, FEAT-00375, FEAT-00376, FEAT-00377, FEAT-00378 | Business-scoped provider connection, authorization, result, refund, and failure. Raw card data is not stored. GAP-0003 remains open. |
| Language and mobile | FEAT-00022, FEAT-00086 | User language preference with default fallback. Mobile task access also requires original `tasks.task.execute` and does not expand task scope. |

These proposals make the features specifiable. They do not close the architecture-blocking classification until stakeholders approve the proposed permissions and contracts.

## Remaining specification backlog

`PROPOSED_SPECIFICATION_BACKLOG.csv` proposes a solution for every feature that still carries an unnamed permission, unnamed API operation, unnamed field list, or missing lifecycle name.

| Limitation | Carried-forward count | Proposed treatment |
| --- | --- | --- |
| Unnamed permission | 280 features | Propose a module-prefixed code. Original codes stay unchanged. The 16 blocking features use the hand-reviewed codes in the solution register. |
| Unnamed functional API operation | 280 features | Propose a functional operation identifier. The physical path is not selected. |
| Unnamed field list | 73 features | Propose the fields and logical types in the backlog register. These features are concentrated in hotel property, rooms, reservations, front desk, folio, housekeeping, and hotel requests. |
| Missing lifecycle name | 17 features | Propose the state names in the backlog register. |
| Unspecified field type | 1081 carried forward | Current authoritative records contain 1056 fields with the exact limitation text `type not named in the reviewed source`. `PROPOSED_FIELD_TYPE_REGISTER.csv` proposes a logical type for each of those 1056 fields. The carried-forward count of 1081 is not rewritten. 188 of the 1056 are structuring artifacts such as `and_payload_reference`; the proposal is to replace those artifacts with the named business field. |

Shared platform and core operational modules are the first review set: MOD-002, MOD-003, MOD-004, MOD-005, MOD-006, MOD-017, MOD-023, MOD-026, MOD-027, MOD-031, MOD-041, MOD-042, and MOD-054 through MOD-059.

A generated backlog code is a review aid. It is not an approved authorization rule. Where a feature already has a recorded permission, that recorded value is kept.

## What remains unapproved

Proposed permissions, field types, API operations, lifecycle names, stakeholder recommendations, and the architecture evaluation all remain unapproved. Jurisdiction formulas are not invented. Production implementation is not started.
