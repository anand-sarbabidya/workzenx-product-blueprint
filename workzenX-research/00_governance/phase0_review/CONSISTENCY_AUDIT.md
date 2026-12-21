# Phase 0 consistency audit

Date: 2026-12-21
Status: Audit against the sponsor clarifications. Pending decisions were not modified.

## Summary

| Category | Count |
| --- | --- |
| Decisions that remain valid as written | 11 |
| Decisions that require amendment | 3 |
| Decisions that require clarification without full rewrite | 2 |
| Documents affected if amendments are approved | Listed in [AFFECTED_DOCUMENTS.md](AFFECTED_DOCUMENTS.md) |
| Scope reductions found | 1 material risk, in DEC-006 and related wording |
| Template gaps found | Several |
| Validation-script weaknesses found | Several |
| Dataset and Markdown duplication risks found | Present and manageable |

## Decisions that remain valid as written

| ID | Reason |
| --- | --- |
| DEC-001 | Expanded workspace structure remains useful. |
| DEC-002 | Commercial modularity must stay separate from technical architecture. |
| DEC-003 | Seed lists must remain discovery checklists. |
| DEC-005 | Regional pattern packs remain a practical measurement method. |
| DEC-007 | Sequencing after taxonomy still prevents shallow completion claims. |
| DEC-008 | English deliverables with original-language source titles remain appropriate. |
| DEC-009 | Sourced prices only remains correct. |
| DEC-010 | Non-overlapping research workers remain appropriate. |
| DEC-011 | Identifier scheme remains usable. |
| DEC-012 | Review rankings as secondary opinion remains correct. |
| DEC-014 | Packaging may be proposed before prices are finalized. |

## Decisions that require amendment

| ID | Issue | Proposed direction |
| --- | --- | --- |
| DEC-004 | Uses “candidate commercial bundle” and may freeze PMS as packaging language too early. | Amend to “candidate commercial product suite or bundle,” and state that final boundaries wait for market evidence. |
| DEC-006 | Restricts adjacent and non-hospitality research through hotel inventory, billing, guest, and workforce filters. | Replace with hospitality-first inclusion criteria that allow cross-industry research for standalone commercial candidates. |
| DEC-013 | Placement classes are incomplete relative to the clarified hierarchy. | Expand placement and hierarchy classes, and separate functional taxonomy from commercial packaging. |

## Decisions that need clarification, not necessarily rewrite

| ID | Clarification needed |
| --- | --- |
| DEC-001 | Confirm that proposed review folders and later inclusion-criteria documents may be added under governance without restarting Phase 0. |
| DEC-003 | Confirm that seed company and product lists are also discovery seeds, not only the domain list. The methodology already implies this, but the decision text names only the domain list. |

## Conflicts between mandate and Phase 0 planning

| Conflict | Severity | Notes |
| --- | --- | --- |
| Mandate requires independently marketable modules with non-hospitality potential. DEC-006 wording can cut that research. | High | Main amendment target. |
| Mandate distinguishes modules, submodules, features, requirements, rules, shared services, and packaging. Phase 0 placement classes partially collapse those. | High | Classification amendment target. |
| Mandate forbids stopping at numerical targets. Phase 0 saturation log is too thin for that rule. | Medium | Saturation amendment target. |
| Mandate requires evidence from official docs first. Phase 0 correctly records review-site blocks, but alternate-source procedure is incomplete. | Medium | Source-alternatives amendment target. |
| Mandate examples treat Hotel PMS as a named module. Phase 0 treats it as a candidate suite. | Low if kept provisional | Acceptable only while labeled provisional and evidence-driven. |

## Scope reductions introduced during planning

Material risk:

- DEC-006 and the matching approval-request wording can be read as reducing cross-industry research for standalone modules.

Not a scope reduction:

- Separating commercial modularity from technical architecture.
- Treating seed lists as checklists.
- Using regional pattern packs with explicit gaps.
- Deferring final prices.

## Template gaps

| Template | Gap |
| --- | --- |
| Module specification | Has target industries and outside-hospitality segments, but lacks explicit sections for general-purpose, hospitality-specific, advanced enterprise, and configurable industry-specific capability layers. |
| Submodule specification | No industry-applicability layer fields. |
| Product profile | No field for whether a competitor product is hospitality-only, horizontal, or hospitality-configured. |
| Standalone assessment | No explicit cross-industry standalone scenario. |
| Company profile | No explicit note for multi-industry product lines sold into hospitality. |
| Workflow and use case | No standard field for industry context when a process is hospitality-specific or general. |
| Glossary | “Module” and “Bundle” are too coarse for the clarified hierarchy. |

## Validation-script weaknesses

Current script checks headers, ID format, duplicates, required control files, and relative Markdown links. It does not check:

- Allowed verification-status values in data rows.
- Source IDs cited in Markdown against `sources.csv`.
- Traceability completeness.
- Placement-class vocabulary.
- Saturation-dimension fields, if those fields are added.
- Whether a decision status in Markdown matches `decisions.csv`.
- Presence of required template sections in later specification files.
- Mermaid diagram presence or consistency.
- That `record_purpose=tool_assessment` sources are excluded from product-evidence counts.

These are Phase 0 planning weaknesses, not current research defects. The script remains useful for structure checks.

## Dataset and Markdown duplication risks

| Risk | Current control | Remaining weakness |
| --- | --- | --- |
| IDs diverge from narrative | CSV owns IDs. Markdown explains. | No automated cross-check yet. |
| Decision text diverges from `decisions.csv` | Manual | Approval wording and decision log can drift. |
| Coverage counts diverge from progress dashboard | Manual | Progress file can become stale. |
| Feature matrix cells diverge from product profiles | Not yet populated | Needs later reconciliation rules. |

## Documents already aligned

- Evidence priority order favors official documentation.
- Seed lists are treated as discovery seeds in methodology and plan.
- Numerical targets are described as minima, not stopping conditions.
- No competitor catalog or final module catalog was created.
- Phase 1 gate remains closed.
- Tool-access limitations were recorded instead of invented.

## Documents with wording that needs amendment if clarifications are accepted

See [AFFECTED_DOCUMENTS.md](AFFECTED_DOCUMENTS.md).
