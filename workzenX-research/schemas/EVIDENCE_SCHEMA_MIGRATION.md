# Evidence and capability schema migration

Date: 2026-12-21
Status: Applied for Phase 2 research

## What changed

Existing capability, claim, source, and mapping identifiers were preserved. No previously collected evidence row was deleted.

New linked datasets:

| Dataset | Identifier | Purpose |
| --- | --- | --- |
| `capability_details.csv` | `CDT-000001` | Operational detail for each discovered capability |
| `claim_source_evidence.csv` | `CSE-000001` | Claim-to-source evidence location and reviewer disposition |
| `capability_relationships.csv` | `CREL-000001` | Split, grouping, supporting, and supersession links |
| `documentation_coverage.csv` | `DCV-000001` | Documentation research-unit coverage |

## Migration of the original 42 pilot capabilities

- DCAP-000001 through DCAP-000042 remain in `discovered_capabilities.csv`.
- Each original capability received a detail record.
- Each original capability claim received a claim-to-source evidence row using the previously recorded evidence location.
- Overly broad original records were classified as broad functional groupings. Child capabilities were added with new identifiers and relationship rows.
- Original claims were not deleted. Where a child capability needed its own assertion, a new claim was added.

## What validation now requires

A VERIFIED capability needs a VERIFIED supporting claim, a suitable retrieved source, a claim-to-source evidence row with a locator, a capability detail row, and mapping sources that belong to the same product evidence.

Structural validation still does not prove semantic entailment. See [MANUAL_EVIDENCE_REVIEW.md](../00_governance/classification/MANUAL_EVIDENCE_REVIEW.md).

## Detail and coverage correction

Existing detail, relationship, claim, source, and capability identifiers were preserved.

`capability_details.csv` now also records alternative paths, validation rules, state transitions, notifications, reporting implications, workflow completeness, native versus integrated status, internal dependencies, shared platform dependencies, external application dependencies, commercial standalone availability, independence evidence, and vendor use-case evidence.

`documentation_coverage.csv` keeps the original coverage units and adds review scope, extraction scope, and pending subsections. Extracting capabilities from selected sections is not treated as complete review of the declared unit.

`capability_coverage_links.csv` connects extracted capabilities and claims to documentation coverage units where the examined unit is known.
