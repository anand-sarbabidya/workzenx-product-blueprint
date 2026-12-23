# Regression test report

Date: 2026-12-23

## Previously identified assertions

The 11 earlier assertions were re-executed before the first correction and again after later corrections.

| Assertion | Result after final correction |
| --- | --- |
| Records isolated by business | Passed |
| Distinct IDs for same business type | Passed |
| Employee cannot disable customer | Passed |
| Role assignment does not create membership | Passed |
| Activation requires Ready | Passed |
| Active workspace refuses reconfiguration | Passed |
| Historical records after deactivation | Passed |
| Leave approval requires pending request | Passed |
| Task assignment requires task and eligible assignee | Passed |
| Inspection and release preconditions | Passed |
| Payment and close require a check | Passed |

A11 was updated after BUG-013 so payment waits for kitchen preparation when the kitchen module is active. Payment without a check is still refused.

## Defects

BUG-001 through BUG-019 failed at their recorded baseline and passed on retest. Original failures remain in `11_TEST_EVIDENCE/baseline/` and `11_TEST_EVIDENCE/audit-2/`.

## Automated checks

`cd prototype && npm test` passed 31 engine checks after the second correction, including the earlier business-boundary checks and the new bug regressions.

Hotel happy path now inspects the room before release, because the Hotel stay demonstration requires inspection.
