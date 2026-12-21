# B-2.P1 validation and fixture test results

Date: 2026-12-21

## Commands

```bash
python3 16_validation_and_audits/validate_workspace.py --phase immediate
python3 16_validation_and_audits/validate_workspace.py --phase pre_phase2
python3 16_validation_and_audits/tests/run_fixture_tests.py
```

## Results

```text
VALIDATION PASSED (immediate)
VALIDATION PASSED (pre_phase2)
FIXTURE TESTS PASSED
```

All three commands exited 0 on 2026-12-21 after the B-2.P1 pilot records and reports were written.

## Production counts checked with the pilot

| Measure | Count |
| --- | --- |
| Discovered capabilities | 42 |
| Product-capability mappings | 42 |
| Evidence claims | 256 |
| Research sources | 365 |
| Total sources | 373 |
| Open research gaps | 23 |
| Mandate coverage rows | 59 |
| Phase 2 product assignments | 249 |

## Fixture coverage

Synthetic fixtures remain temporary and were not inserted into production datasets. They reject:

- a VERIFIED discovered capability without a supporting evidence claim
- a capability whose company and product IDs do not match
- a VERIFIED capability supported only by tool-assessment sources
- a pre-taxonomy mapping that references a nonexistent feature ID

## Limitations

A passing validation result confirms structure and required relationships. It does not prove that every capability extraction is complete, and it does not re-fetch source URLs.
