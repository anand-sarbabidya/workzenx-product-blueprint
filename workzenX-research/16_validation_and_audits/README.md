# Validation and audits

## Production validation

```bash
python3 workzenX-research/16_validation_and_audits/validate_workspace.py --phase immediate
```

Other phases: `pre_phase2`, `taxonomy`, `specs`.

## Synthetic fixture tests

```bash
python3 workzenX-research/16_validation_and_audits/tests/run_fixture_tests.py
```

Fixtures are temporary and never written into production datasets.

See [PHASE0_VALIDATION.md](PHASE0_VALIDATION.md).
