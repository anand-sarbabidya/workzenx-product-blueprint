# QA test plan

Date: 2026-12-23
Object under test: workzenX interactive functional prototype at commit `30e84fe`.
Method: independent engine execution and Chrome tests against the packaged static export. Previous developer tests were re-executed and were not treated as sufficient.

## In scope

SaaS configuration, customer and company setup, invitation, membership, roles, templates, solution builder, activation, attendance, leave, scheduling refusal, tasks, hotel stay, housekeeping, inspection, restaurant settlement, purchasing, inventory, maintenance, workflow versioning, reporting, audit, reset, and refresh.

## Out of scope

Production authentication, payment processors, payroll calculation, live channel integrations, and deferred catalog items. Those are not scored as software defects.

## Status rules

Passed, Failed, Blocked, Not Run, and Not Applicable. A test is Passed only after execution.

## Browsers

Chrome 157.0.8103.50 was available. Firefox, Chromium, and WebKit were not present. Those browsers are Not Tested.

A second independent pass retested the corrected prototype and did not treat the first correction report as sufficient.
