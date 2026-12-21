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
