# Schemas

[csv_headers.json](csv_headers.json) is the canonical header list for files in `data/`.

The Phase 0 validator checks that each CSV header matches this file exactly.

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
