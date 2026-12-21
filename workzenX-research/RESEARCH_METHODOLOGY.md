# Research methodology

Status: Approved for Phase 0 remediation under DEC-003, DEC-006, DEC-007, DEC-012, DEC-015 to DEC-021, DEC-026, DEC-028
Date: 2026-12-21
Phase 1: Not authorized

## 1. Purpose

This methodology governs discovery, evidence, classification, specification, and audit for the workzenX research initiative.

## 2. Product posture

workzenX is hospitality-first, not hospitality-exclusive. Independently marketable modules are researched for general-purpose, hospitality-specific, advanced enterprise, configurable industry-specific, and relevant cross-industry use under the approved inclusion criteria.

## 3. Source priority

1. Official product documentation and help centers
2. Official product websites and feature descriptions
3. Official API and integration documentation
4. Official manuals and implementation guides
5. Official demonstrations, webinars, and training materials
6. Release notes and changelogs
7. Hospitality standards and professional organizations
8. Credible industry research
9. Independent review platforms
10. Customer reviews, case studies, and practitioner discussion

When a source is blocked, use [00_governance/SOURCE_ALTERNATIVES.md](00_governance/SOURCE_ALTERNATIVES.md). Do not bypass access restrictions.

## 4. Evidence model

Source documents and evidence claims are separate.

- `sources.csv` stores retrievable documents and pages.
- `evidence_claims.csv` stores individual findings supported by one or more sources.
- A source may support many claims.
- A claim may require multiple sources.
- Proposed workzenX requirements without competitor equivalents may trace to design rationale, business requirement, or stakeholder decision. Do not invent competitor evidence to fill the matrix.

## 5. Verification statuses

VERIFIED, PARTIALLY VERIFIED, INFERRED, PROPOSED, UNVERIFIED

Competitor availability classifications:

Native; Available through integration; Available through an additional product; Limited or partial support; Explicitly unsupported; Not publicly documented; Not applicable

Do not convert silence into explicit absence.

## 6. Claim types

Vendor claim; Independently documented capability; Customer or practitioner opinion; Research inference; workzenX proposal; Design rationale; Stakeholder decision

## 7. Competitor discovery before taxonomy

Follow [00_governance/classification/DISCOVERED_CAPABILITY_PROCESS.md](00_governance/classification/DISCOVERED_CAPABILITY_PROCESS.md).

Phase 2 extracts discovered capabilities. Phase 3 establishes the canonical taxonomy and mappings. The final competitor feature matrix is generated after mapping.

## 8. Classification

Use two independent structures:

- Functional: [00_governance/classification/FUNCTIONAL_TAXONOMY_RULES.md](00_governance/classification/FUNCTIONAL_TAXONOMY_RULES.md)
- Commercial: [00_governance/classification/COMMERCIAL_PACKAGING_RULES.md](00_governance/classification/COMMERCIAL_PACKAGING_RULES.md)

## 9. Inclusion criteria

Use [00_governance/classification/INCLUSION_CRITERIA.md](00_governance/classification/INCLUSION_CRITERIA.md).

Include representative non-hospitality market leaders when they define category standards for candidate standalone modules.

## 10. Seed lists

All original domain, module, company, product, and category lists are discovery seeds. They are not final classifications or stopping conditions.

## 11. Workflow and use-case method

Workflows require actors, objectives, steps, decisions, exceptions, approvals, audit requirements, and outcomes. Submodules require applicable workflow and use-case coverage. Cross-module workflows identify participating modules, ownership, data exchanged, synchronization, failure handling, reconciliation, duplicate prevention, and standalone alternatives.

## 12. Standalone assessment

Standalone assessments include onboarding, administration, configuration, reporting, master data, subscription entitlement, unavailable-module fallbacks, and cross-industry operation where applicable.

## 13. Coverage and saturation

Use [00_governance/COMPLETION_CRITERIA.md](00_governance/COMPLETION_CRITERIA.md).

## 14. Batch governance

Each authorized batch saves findings, updates datasets, runs applicable validation, updates progress, records gaps, and reports next recommended tasks. Unauthorized later phases do not start.

## 15. Out of scope until separately authorized

- Phase 1 and later research execution
- Final module catalog creation as a completed taxonomy
- Application implementation
- Final technology-stack selection
