# Prototype requirement alignment report

Date: 2026-12-24
Status: Assessment only. The prototype was not redesigned.
Prototype assessed: the current interactive simulation on `main`, including the visual maturity revision.
Baseline for a future Stage 13: original PDF as stakeholder requirements; industrial research as evidence; refined management vision as the configurable multi-business model; the stakeholder HTML only as an enterprise visual quality reference.

## Alignment summary

The prototype demonstrates configurable setup, business switching, standalone attendance, leave, tasks, hotel stay, housekeeping state changes, inspection pass or fail, maintenance state changes, restaurant service, and access refusals. It does not implement the original actor-wise field specifications, permission codes, or most operational workflows from the PDF.

| Area | Alignment |
| --- | --- |
| Platform catalog, entitlement, activation, invitation | Partially represented |
| Five access controls and refusal paths | Partially represented |
| Multiple businesses with different modules | Represented as a demonstration |
| Attendance clock and exception review | Partially represented. PDF clock fields, sources, and correction form are missing |
| Employee field set | Missing. Directory is a demonstration list |
| Task checklist, verification, and PDF fields | Partially represented. Task cycle exists. Field rules do not |
| Housekeeping board and inspection pass or fail | Partially represented. Checklist, linen, amenities, assignment fields, and score are missing |
| Lost and found custody | Missing |
| Facility triage, SLA, verification, scan, meter | Missing. Maintenance state change is a limited demonstration |
| Meetings, agendas, minutes, action items | Missing |
| Webhooks, signing, retry, dead-letter | Missing |
| Session, device, and security event administration | Missing. Audit is not the PDF audit search |
| Offline sync and idempotency | Missing. The prototype is an online simulation |
| Dashboard definitions from the PDF | Missing or generic |
| Permission codes | Missing |
| Field-level validation | Missing |

## Represented

- Configurable business creation and module selection for the demonstration businesses.
- Attendance as a first operation.
- Leave approval.
- Task assignment and completion at demonstration depth.
- Hotel reservation, arrival, cleaning state, inspection pass or fail, and room release as separate demonstration states.
- Inspection required as an open policy, HRS-DEC-003.
- Access refusal for the wrong business or missing role, at demonstration depth.

## Partially represented

- Company administration, because setup screens exist without PDF site and user fields.
- Housekeeping, because the board and inspection actions exist without the staff cleaning form.
- Maintenance, because a work state can change without triage, SLA, parts, hold, or verification fields.
- Approvals, because leave and similar decisions exist without the PDF approval field set and `*.approve` scope.
- Reporting, because overview metrics exist without the actor dashboard definitions.

## Missing

Lost and found, linen and amenity usage, asset scan, meter reading, internal meetings, webhook administration, session and device administration, offline queue, idempotency, permission codes, and the PDF field validations.

## Deferred

Prototype redesign is deferred until this specification is reviewed. MOD-028 and linen research remain deferred in the historical baseline. Deferral does not remove the PDF requirements from a future prototype scope decision.

## Stage 13 constraints retained

Do not redesign the prototype until review accepts this specification. A future prototype must keep the PDF as the requirement baseline, use research as enhancement evidence, keep the multi-business configuration model, and use the stakeholder HTML only as a visual quality reference.
