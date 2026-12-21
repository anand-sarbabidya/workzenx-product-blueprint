# Validation and audits

Run the workspace validator from the repository root:

```bash
python3 workzenX-research/16_validation_and_audits/validate_workspace.py
```

The Phase 0 check covers required control files, CSV headers, identifier format, duplicate identifiers, and relative Markdown links.

Later audits will also check traceability, module completeness, and diagram consistency. Those audits are not applicable until the corresponding artifacts exist.

See [PHASE0_VALIDATION.md](PHASE0_VALIDATION.md).
