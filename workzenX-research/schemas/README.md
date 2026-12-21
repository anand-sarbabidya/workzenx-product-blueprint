# Schemas

[csv_headers.json](csv_headers.json) is the canonical header list for files in `data/`.

The phased validator checks headers, identifiers, foreign keys, composite uniqueness, allowed statuses, and related integrity rules according to the active validation phase.

Allowed verification statuses:

- VERIFIED
- PARTIALLY VERIFIED
- INFERRED
- PROPOSED
- UNVERIFIED

Allowed comparison classifications:

- Native
- Available through integration
- Available through an additional product
- Limited or partial support
- Explicitly unsupported
- Not publicly documented
- Not applicable

Relationship datasets are preferred for many-to-many links that require validation.

Phase 2 research also uses `capability_details.csv`, `claim_source_evidence.csv`, `capability_relationships.csv`, and `documentation_coverage.csv`. See [EVIDENCE_SCHEMA_MIGRATION.md](EVIDENCE_SCHEMA_MIGRATION.md). Structural validation does not prove semantic evidence entailment.
