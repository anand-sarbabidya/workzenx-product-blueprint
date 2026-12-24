# Stage 13 QA report

Date: 2026-12-24
Build: Stage 13 interactive prototype in `prototype/`
Historical copy: `prototype-historical/`
Automated result: 40 regression checks passed.
Production build and static export completed.

This report covers the non-production demonstration. It does not validate production performance, statutory payroll, or jurisdiction compliance.

## Automated checks

`npm test` passed 40 checks, including:

- Canonical counts: 59 modules, 86 submodules, 443 features.
- Earlier regression scenarios A1–A11 and BUG-001 through BUG-017.
- Restaurant close refused while checks remain open, offline close refused, demonstration override recorded, and a clean close after historical checks are settled.
- Project completion only after review and verification.
- Payroll handoff stores approved time only and refuses a second handoff.
- Cross-business access refused until explicit membership is granted.
- Holdings includes hotel, kitchen, software, and standalone attendance.
- Front desk cannot switch to another business, and the role is not elevated.
- Maintenance verification keeps room 204 restricted until a separate release.

## Browser checks

The default workspace opened on Northline Hotel. The following journeys were exercised in the browser:

1. Guest stay, inspection, and separate room release.
2. Facility request, triage, assignment, completion, verification, closure, and later room release.
3. Restaurant order, kitchen preparation, failed payment, payment, check close, day-close refusal, historical settlement, and demonstration override.
4. Purchase request, confirmation without stock change, and receipt with stock increase.
5. Project and task review and verification.
6. Attendance, approval, and payroll handoff.
7. Business creation with a custom name, and draft workspace empty state.
8. Catalog coverage classes, reports, guided demonstration, and mobile navigation.

## Defects found and retested

| ID | Defect | Correction | Retest |
| --- | --- | --- | --- |
| D1 | Room verification returned the room to ready without release | Room stays restricted until a separate release. Maintenance shows Release room 204 after verification | Passed |
| D2 | Business switch silently changed the role to tenant administrator | Switch is refused and the role stays unchanged | Passed |
| D3 | Missing membership message was unclear | Message now says the role does not belong to the business | Passed with D2 |
| D4 | Duplicate payroll handoff could not be attempted | Button remains and the second handoff is refused | Passed |
| D5 | Settle controls were detached from their checks | Each open historical check has its own settle row | Passed |
| D6 | Hotel report listed other businesses' audit events | Report audit is limited to the current business | Passed |
| D7 | Duplicate audit keys caused console errors | Audit identifiers are unique | Passed, no console errors on retest |
| D8 | Draft business showed another restaurant's sample records | Inactive workspace shows an empty operational state | Passed |
| D9 | Orders and Settlement showed the same list | Settlement is limited to payable and settled checks | Corrected in the application |
| D10 | Failed payment remained available after payment, and a closed day still accepted a new check | Failed payment is hidden after payment. A closed day refuses a new check | Engine and control corrected |
| D11 | Some statuses and live check identifiers were raw | Live checks use business-scoped identifiers. Status pills already separate words | Partially improved |
| D12 | Notices and unrelated actions stayed on later screens | Navigation clears the previous notice. Software actions remain grouped | Notice clearing corrected |
| D13 | Header title and search were cramped | Breadcrumb truncates | Partially improved |
| D14 | Mobile orders table clipped columns | Table scrolls sideways and shows a hint | Passed |
| D15 | Project and task creation used fixed names only | Create forms accept a project name and task title | Corrected in the application |

## Remaining limitations

See `04_LIMITATIONS.md`. Documentation-only modules remain labeled and are not presented as implemented. Open decisions, including HRS-DEC-005 and MBD-004, remain open.
