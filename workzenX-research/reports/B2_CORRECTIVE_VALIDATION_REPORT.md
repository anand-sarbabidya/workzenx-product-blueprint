# Corrective validation report

Date: 2026-12-21

## Commands

- `python3 16_validation_and_audits/validate_workspace.py --phase immediate`
- `python3 16_validation_and_audits/validate_workspace.py --phase pre_phase2`
- `python3 16_validation_and_audits/tests/run_fixture_tests.py`

All three exited 0 after the pilot deepening, after B-2.B1.1 population, and again after the continued documentation review.

## Reproduced defects now rejected by fixtures

1. A VERIFIED capability supported only by a PARTIALLY VERIFIED claim.
2. A VERIFIED mapping that cites an unrelated competitor source.
3. A VERIFIED claim with evidence-location information removed.
4. A VERIFIED capability that relies on a blocked or inadequately retrieved source.

Historical fixture cases were retained. The valid pre_phase2 fixture was extended so it still passes with the new detail and evidence tables.

## Additional checks

The validator now checks claim and capability company and product consistency, mapping source consistency, verification-level consistency, retrieval suitability, missing detail records, superseded relationships, premature feature mappings, product-assignment uniqueness, and dashboard count consistency.

Research scripts that previously could overwrite pilot or preflight records now refuse to rerun once those records exist.

## Limit of validation

A passing result does not prove that a cited passage entails the claim. Manual evidence review remains required.
