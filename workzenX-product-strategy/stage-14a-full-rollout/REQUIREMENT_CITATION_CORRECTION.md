# Original requirement citation correction

Date: 2026-12-24
Status: Bounded Stage 14A preflight correction. Not functional completion.

The full-rollout crosswalk pointed 317 original requirements at `MASTER_FUNCTIONAL_SPECIFICATION.md`. An independent audit found that 302 of those citations named sections absent from that master specification, and that 264 of the 302 were classified as fully specified.

This correction restores a precise citation for every original requirement. Each live citation now names an existing file and a section that occurs in that file.

- 255 requirements had a prior precise section that still exists. Those citations were restored to that file and section.
- 62 requirements had a prior section label that is absent from the earlier file. Each of those citations now uses the requirement's own section in `ORIGINAL_ACTOR_REQUIREMENTS.md`.
- Other requirements already cited a feature record, permission register, actor specification, or field specification. Those citations were kept and stored as repository-relative paths.
- Feature-mapped requirements continue to cite `AUTHORITATIVE_FEATURE_RECORDS.json`.
- No requirement is pointed at a generic master-specification section.

`tools/validate_requirement_citations.py` confirms 500 citations, zero master-specification citations, and zero missing files or sections.

Classifications were not upgraded. The following specification limitations remain open and overlap:

- 280 permission definitions not named in the reviewed sources.
- 280 functional API operations not named.
- 73 field lists not named.
- 17 lifecycle definitions without a recorded state name.
- 1081 field records whose data type is not named in the reviewed source.

`FEATURE_DISPOSITION_REGISTER.csv` records those limitations per feature. Architecture evaluation does not close them.
