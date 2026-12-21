# Completion and saturation criteria

Status: Approved under DEC-016 and DEC-024; phase-specific criteria restored 2026-12-21
Phase 0: Approved and closed

## Completion statuses

| Status | Meaning |
| --- | --- |
| Complete | All mandatory conditions are met |
| Complete with sponsor-accepted limitations | Mandatory conditions are unmet only where the sponsor accepted documented limitations |
| Incomplete | Mandatory conditions remain unmet |
| Blocked | Work cannot proceed because of an external or unresolved blocker |
| Deferred with sponsor approval | Work is intentionally postponed with sponsor approval |

Recording a mandatory missing requirement as a gap does **not** automatically make a phase complete.

## Material unresolved gaps

Every material unresolved gap records:

- Severity
- Affected deliverables
- Affected modules or research categories
- Business impact
- Evidence impact
- Responsible batch or owner
- Proposed resolution
- Whether sponsor approval is required

## Coverage dimensions

Track separately:

- Breadth of market coverage
- Depth of product investigation
- Functional capability coverage
- Workflow coverage
- Use-case coverage
- Evidence quality
- Regional coverage

## Saturation rules

Saturation is measured at relevant category and functional-domain levels, and may also be summarized globally.

Saturation is approached only when successive independent discovery passes show:

1. No new in-scope software category class
2. No material functional novelty
3. No material workflow novelty
4. New vendors are mostly duplicates, rebrands, or ownership variants
5. Underrepresented categories have been examined or explicitly gapped
6. Residual material gaps are owned and do not hide unexamined categories

Do not declare global saturation from repeatedly searching the same vendors or source types.
Do not stop because 100 companies, 150 products, or 20 categories were reached. Those remain minimum planning targets.

## Phase 0 — closed

Phase 0 is formally approved and closed. Historical remediation completion conditions remain on record and are not reopened.

## Phase-specific completion criteria

These criteria are restored from the original Phase 0 planning package and remain mandatory. They operate together with the completion statuses and saturation rules above.

### Phase 1 — Industry and market discovery

Mandatory:

- Software categories are listed with source references.
- Customer segments and operating models are described.
- Regional difference patterns are identified, with jurisdictions named or gaps recorded.
- A discovery register of companies and products exists, or explicit deferral to a later authorized Phase 1 batch is recorded when the current authorized batch scope excludes that work.
- Ownership relationships discovered so far are recorded when company discovery has begun.
- Coverage counts are updated.
- No category is declared complete solely because a seed name was copied.
- Standards and association research records versions, URLs, access dates, scope, limitations, and verification status.
- Landing pages, search snippets, and tool-assessment records alone are not sufficient evidence for detailed standards requirements.

Batch-level note: An individual authorized Phase 1 batch may close as Complete for its own scope while the overall Phase 1 status remains Incomplete until all Phase 1 mandatory conditions are met or sponsor-accepted limitations are recorded.

### Phase 2 — Competitor research

Mandatory:

- A company or product is researched only when its profile contains the mandated fields that public evidence can support.
- Every supported-module or capability claim has a source or `Not publicly documented` status.
- Discovered capabilities are registered before canonical feature mapping.
- A feature-matrix or product-capability cell is complete only when it has a classification and, where not `Not publicly documented` or `Not applicable`, a source reference.

### Phase 3 — Product taxonomy

Mandatory:

- Every capability has a level, identifier, canonical owner, and functional placement.
- Commercial packaging participation is recorded separately where relevant.
- Duplicates are merged or cross-referenced.
- Standalone candidates are listed separately from dependent components and platform services.
- The sponsor has reviewed material taxonomy decisions.

### Phase 4 — Detailed functional specifications

Mandatory:

- A module specification is complete only when sections A through I are present.
- Each submodule has its own specification with the mandated fields.
- A listed feature name alone is not completion.
- Shared platform services and dependent functional modules receive appropriate specifications even when not independently marketable.

### Phase 5 — Workflows and use cases

Mandatory:

- Module and submodule workflow sets include normal, alternative, exception, and cancellation or reversal paths that apply.
- Diagrams match the text.
- Use cases include mandated fields and individually identifiable acceptance criteria.

### Phase 6 — Standalone and integration analysis

Mandatory:

- Each module has standalone, partial-ecosystem, full-ecosystem, and third-party scenarios.
- Dependency and data-ownership matrices agree with the specifications.

### Phase 7 — Market gaps and product strategy

Mandatory:

- Gaps, differentiators, packaging, prioritization, and roadmap are labeled as findings or PROPOSED recommendations.
- Prices are not finalized without evidence.

### Phase 8 — Validation and completeness audit

Mandatory:

- Coverage dashboard is current.
- Traceability links resolve.
- Identifier references resolve.
- Module completeness is audited against these criteria.
- Saturation log shows successive discovery passes.
- Limitations, inaccessible sources, and open questions are reported.
- The research is not described as absolutely exhaustive.

## Module status values

Use only these values for module tracking:

- Not started
- In progress
- Drafted
- Evidence attached
- Cross-referenced
- Validated
- Blocked
- Complete

`Complete` is allowed only after validation.
