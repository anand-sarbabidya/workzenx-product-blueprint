# Prototype correction test report

Date: 2026-12-23
Target: packaged static export served at `http://127.0.0.1:43217/`, plus engine regression tests.
This is not a production verification.

## Engine regression

Command: `cd prototype && npm test`

Result: 20 passed, 0 failed.

| ID | Assertion | Result |
| --- | --- | --- |
| A1 | Records stay on the business that created them | Passed |
| A2 | Two attendance businesses receive distinct IDs | Passed |
| A3 | Employee cannot disable or restore the customer | Passed |
| A4 | Role assignment does not create membership | Passed |
| A5 | Activation requires Ready | Passed |
| A6 | Active workspace refuses module and policy reconfiguration | Passed |
| A7 | Historical attendance remains after deactivation; new clocking stops | Passed |
| A8 | Leave approval requires a pending request | Passed |
| A9 | Task assignment requires a created task and an eligible assignee | Passed |
| A10 | Inspection pass requires a cleaned room; release requires readiness and no open maintenance restriction | Passed |
| A11 | Payment and close require an existing restaurant check | Passed |
| Happy | Attendance, hotel, restaurant, and software cycles | Passed |
| Access | Outsider cannot read or switch into the business | Passed |
| Catalog | 59 modules, 86 submodules, 443 features | Passed |
| Add module | Leave added to attendance without losing the clock-in | Passed |
| Dependency | Front desk without reservation and room context is blocked | Passed |

## Static export browser checks

Served folder: `prototype/out`
Desktop viewport: 1280. Mobile viewport: 390.

| Check | Result |
| --- | --- |
| Page and `/_next/` assets return 200 | Passed |
| No page errors or console errors on the exercised paths | Passed |
| Guided Continue reaches reporting with an approved timesheet on biz-0001 | Passed |
| Attendance, hotel, restaurant, and software happy paths | Passed |
| Failed restaurant payment, then payment and close | Passed |
| Two attendance businesses: clock-in on biz-0001 does not appear on biz-0002 | Passed |
| Employee disable customer refused; customer stays active | Passed |
| Role assignment without membership refused | Passed |
| Activation before Ready refused; activation after Ready succeeds | Passed |
| Active workspace refuses inspection policy change | Passed |
| Inspection pass on a dirty room refused; release before inspection refused; release after inspection succeeds | Passed |
| Leave approval with no pending request refused | Passed |
| Task assignment before a created task refused | Passed |
| Payment without a check refused | Passed |
| Historical attendance visible to the approver after deactivation | Passed |
| Outsider cannot open the business records | Passed |
| Catalog search returns MOD-031 | Passed |
| Leave request and approval after Leave is added | Passed |
| Stock count, purchase confirmation, and receipt | Passed |
| Evidence drawer shows competitor, source title, and URL | Passed |
| Mobile attendance clock-in is visible and usable | Passed |

## Presentation correction

A browser pass found the inactive Guided demonstration control using light text on a white button. The header controls were changed to keep light text on the dark header. After the rebuild, the inactive Guided demonstration label computes as `rgb(244, 247, 245)` on a transparent header background.

## Limits

The demonstration still uses fictional local records. It does not implement authentication, payment, payroll, or a production backend. Night audit, restaurant close of day, and unsupported catalog items are not simulated.
