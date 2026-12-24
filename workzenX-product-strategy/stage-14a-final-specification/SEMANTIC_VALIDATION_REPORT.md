# Semantic validation report

Date: 2026-12-24

Structural validation passed for 443 features, 500 original requirements, and 2556 workflow rows. That result does not establish semantic completeness.

## What the validator checks

- Canonical feature identifiers match the catalog.
- Original requirement text and PDF page are unchanged.
- No requirement remains classified as Not re-closed.
- ORG-0001 and ORG-0002 have no operating module and do not cite the shared access rule.
- Workflow rows name a current state, permission, and data scope.
- Each feature contract contains the 24 specification fields.
- Stage 14 and the earlier Stage 14A correction package hashes are unchanged.
- Deliberately invalid fixtures are detected: a restored Not re-closed classification, an unknown requirement, and generic workflow state and permission text.

## Manual review

`manual-review/SEMANTIC_REVIEW.md` records the mappings and behaviors read by hand.

The review confirmed:

- Facility request fields are not cited to the task screen.
- Attendance rejection comment is not cited to the facility screen.
- Multi-business contracts state alternatives and do not approve either alternative.
- Housekeeping maintenance creates a request. Work-order creation is a later conversion.
- Original permission codes are preserved and are not reused for every action in a module.

## What remains outside this validation

Generated contracts share access, audit, and API conventions. Feature-specific behavior is in the functional requirement, business rule, inputs, acceptance criterion, and unresolved decision. An independent audit should still read contracts across modules.

A fully specified classification means the cited section restates the original obligation. It does not mean implementation or production acceptance.
