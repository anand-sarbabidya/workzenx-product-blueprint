# Test coverage report

Date: 2026-12-23
Numbers come from the saved result files. The two audit waves are reported separately because they are not the same case list.

## First audit

Baseline:

- Total cases: 91
- Executed: 89
- Not Applicable: 2
- Passed: 75
- Failed: 14
- Execution rate: 97.8%
- Pass rate among executed cases: 84.3%

After the first correction:

- Total cases: 96
- Executed: 94
- Not Applicable: 2
- Passed: 94
- Failed: 0
- Execution rate: 97.9%
- Pass rate among executed cases: 100%

## Second independent audit

Engine baseline, `11_TEST_EVIDENCE/audit-2/engine-results.json`:

- Total: 77
- Passed: 69
- Failed: 7
- Not Applicable: 1
- Executed: 76
- Pass rate among executed cases: 90.8%

One engine row, restore of an invited administrator, passed for the wrong reason because the invited tenant administrator could not restore. The defect was confirmed by a later superadmin run and is counted with BUG-011.

Browser baseline, `11_TEST_EVIDENCE/audit-2/browser-results.json`:

- Total: 22
- Passed: 14
- Failed: 7
- Not Run: 1
- Executed: 21
- Pass rate among executed cases: 66.7%

The Not Run case is suspension of the Platform Superadmin from the Users screen, which hides that person. The engine path failed and is BUG-017.

## Final verification after the second correction

- Engine regression: 31 passed, 0 failed
- Second-audit engine retest: 9 passed, 0 failed
- Second-audit browser retest: 13 passed, 0 failed
- Guided onboarding: 1 passed
- Cold Chrome reload: 2004 ms, no console errors, no failed requests

## Capability classes

- Implemented and retested: onboarding, isolation, attendance, leave, hotel release, inspection recovery, restaurant settlement, stock receipt, maintenance, workflow version, reporting.
- Deferred: project delivery cycle.
- Decision-blocked: night audit.
- Documentation-only: payroll and channel operations.

## Not covered by execution

Firefox, Chromium, and WebKit. Live external integrations.
