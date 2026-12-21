# Proposed Phase 0 amendments

Date: 2026-12-21
Status: Proposed for sponsor review. Not applied to pending decisions.

These amendments respond to the clarifications. DEC-001 through DEC-014 remain Proposed and unchanged in the decision log until the sponsor approves specific amendments.

## Proposed decision amendments

### Amend DEC-004

Current:

> Classify Hotel PMS as a candidate commercial bundle until Phase 3 evidence decides whether it is also a module.

Proposed replacement:

> Classify Hotel PMS as a candidate commercial product suite until market research and taxonomy evidence decide whether it is a suite, a standalone product, a combination of both in packaging, or another placement. Illustrative examples do not freeze the taxonomy. Functional hierarchy and commercial packaging remain separate.

Reason: matches the clarification that Hotel PMS may be a suite containing multiple functional modules, without deciding final boundaries early.

### Amend DEC-006

Current:

> Keep the listed lodging types in primary scope. Map adjacent verticals, and write full specifications only where they change inventory, billing, guest, or workforce models that workzenX must support.

Proposed replacement:

> Keep hospitality and the lodging types named in the mandate as the primary ecosystem focus. For every candidate standalone commercial module, research general-purpose industry-standard functionality, hospitality-specific functionality, advanced enterprise functionality, configurable industry-specific functionality, relevant cross-industry use cases, and standalone commercial viability. Use the inclusion criteria in PROPOSED_INCLUSION_CRITERIA.md. Do not expand into unrelated industries or unrelated enterprise products. Adjacent lodging verticals remain in research scope where they affect hospitality or the standalone modules being specified. Final product boundaries wait for evidence.

Reason: removes the hospitality-exclusive reading without opening unlimited industry sprawl.

### Amend DEC-013

Current:

> Require a placement class for every capability: standalone module, dependent component, shared platform service, optional extension, bundle, or external integration.

Proposed replacement:

> Require every capability to receive a functional placement from the approved hierarchy, and separately record commercial packaging participation where relevant. The hierarchy distinguishes ecosystem, business domain, commercial product suite, standalone commercial product or module, dependent functional module, submodule, feature, functional requirement, business rule, shared platform service, optional extension or add-on, and external integration. A capability may appear in multiple commercial packages without duplicating its canonical specification.

Reason: matches the clarification and separates taxonomy from packaging.

### Proposed new decisions

These would be added only after approval. They are not written into the decision log yet.

| Proposed ID | Proposed decision |
| --- | --- |
| DEC-015 | Adopt the hospitality-first, not hospitality-exclusive inclusion criteria. |
| DEC-016 | Adopt the multi-dimension coverage and saturation methodology. |
| DEC-017 | Adopt the alternate-source procedure for inaccessible review platforms, without bypassing access restrictions. |
| DEC-018 | Keep final commercial product boundaries provisional until relevant market research and taxonomy review are complete. |
| DEC-019 | Expand module and related templates to require general-purpose, hospitality-specific, advanced enterprise, configurable industry-specific, and cross-industry sections for standalone candidates. |

## Proposed document amendments

| Document | Proposed change | Apply now? |
| --- | --- | --- |
| DECISION_LOG.md | Amend DEC-004, DEC-006, DEC-013 after approval. Add DEC-015 to DEC-019 if approved. | No |
| APPROVAL_REQUEST.md | Rewrite the pending approval list to match amended decisions. | No |
| decisions.csv | Sync after decision-log amendments are approved. | No |
| CLASSIFICATION_RISKS.md | Replace with, or point to, the proposed hierarchy. | No |
| GLOSSARY.md | Expand hierarchy terms and redefine Module, Suite, Bundle. | No |
| RESEARCH_PLAN.md | Replace DEC-006 wording and add inclusion and saturation references. | No |
| RESEARCH_METHODOLOGY.md | Add inclusion criteria, saturation dimensions, and alternate-source procedure. | No |
| COMPLETION_CRITERIA.md | Require multi-dimension coverage, not company-count completeness. | No |
| MISSING_DIMENSIONS.md | Add cross-industry research for standalone modules. | No |
| MANDATE_ANALYSIS.md | Record that DEC-006 created a scope risk and was proposed for amendment. | No |
| TOOL_CAPABILITY_ASSESSMENT.md | Link alternate-source procedure and residual quality impact. | No |
| BATCH_REGISTER.md | Add later batches for cross-industry standalone-module research where needed. | No |
| Module and related templates | Add industry-layer sections. | No |
| saturation_log.csv schema | Expand dimensions if DEC-016 is approved. | No |
| validate_workspace.py | Add later checks listed in the consistency audit. | No |

## What stays unchanged if only the amendments above are approved

- No application code.
- No Phase 1 start without explicit approval.
- No fabricated sources.
- No counting related brands as independent competitors.
- No treating missing public documentation as confirmed absence.
- No final pricing without evidence.
- No absolute exhaustiveness claims.

## Application rule

No amendment is applied until the sponsor names the decision IDs or documents to change. Suggested wording is in [REMAINING_QUESTIONS.md](REMAINING_QUESTIONS.md).
