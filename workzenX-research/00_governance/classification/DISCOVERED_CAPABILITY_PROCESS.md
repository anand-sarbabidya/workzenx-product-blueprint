# Discovered capability process

Status: Approved under DEC-007, DEC-020, DEC-028
Date: 2026-12-21

## Purpose

Separate competitor discovery from the canonical workzenX taxonomy.

## Required progression

1. Retrieve primary competitor evidence.
2. Extract vendor-specific capabilities.
3. Assign stable discovered-capability identifiers (`DCAP-...`).
4. Preserve original vendor terminology and source evidence.
5. Classify and normalize discovered capabilities.
6. Consolidate equivalent capabilities without losing material differences.
7. Establish the canonical workzenX functional taxonomy.
8. Map discovered competitor capabilities to canonical workzenX features.
9. Generate the final normalized competitor feature comparison matrix.

## Registry fields

The `discovered_capabilities` dataset stores:

- Discovered capability ID
- Company and product IDs
- Original vendor terminology
- Capability description
- Software category
- Relevant business process
- Industry applicability
- Source and evidence references
- Product version, edition, deployment scope, and documented limitations
- Verification status
- Discovery batch
- Normalization status
- Mapped canonical workzenX capability IDs, once available

## Relationship rules

- Many discovered capabilities may map to one workzenX feature.
- One discovered capability may map to many workzenX features when a vendor capability spans multiple canonical features.
- The final competitor feature matrix may reference discovered capability IDs and, after taxonomy mapping, feature IDs.
- Do not create the final workzenX taxonomy during Phase 2 competitor research.
- Do not invent competitor evidence to complete traceability for proposed workzenX requirements. Use rationale types instead.
