# Completion and saturation criteria

Status: Approved under DEC-016 and DEC-024
Date: 2026-12-21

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

## Phase 0 remediation completion

Phase 0 remediation is complete when:

- Approved decisions are recorded with history
- Classification, inclusion, methodology, plan, templates, schemas, and validator updates are applied
- Original and approved mandates exist
- Mandate coverage matrix exists
- Validation framework and synthetic tests pass
- Review ZIP and manifest are regenerated
- Phase 1 remains unauthorized

## Phase completion rules

A phase may close as Complete only if mandatory conditions are met.
A phase may close as Complete with sponsor-accepted limitations only if each exception is documented and accepted.
Otherwise the phase remains Incomplete, Blocked, or Deferred with sponsor approval.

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
