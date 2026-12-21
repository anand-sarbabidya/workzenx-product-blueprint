# Corrected dependency and independence assessment

Date: 2026-12-21
Scope: DCAP-000001 through DCAP-000160

## Rule removed

The research-generation default that set `works_independently = yes` for capabilities other than integration-dependent functions was removed. Native operation is not evidence of functional independence or commercial standalone availability.

## Distinctions now recorded

Each detail record now separates:

- native, mixed, or externally integrated operation
- internal functional dependencies
- shared platform dependencies
- external application dependencies
- commercial standalone availability
- cross-industry applicability, which was already a separate field
- insufficient evidence where the examined material does not establish the dependency

## Results

| Assessment | Count |
| --- | --- |
| works_independently = no | 143 |
| works_independently = partial | 4 |
| works_independently = insufficient evidence | 13 |
| works_independently = yes | 0 |
| commercial standalone availability = insufficient evidence | 160 |
| native | 118 |
| mixed | 35 |
| externally integrated | 7 |
| integration-dependent classification | 17 |

Reservation check-in is the model case. DCAP-000006 is native OPERA functionality, and it depends on an arrival reservation, payment method, room assignment, and room status. It is not recorded as functionally independent.

## Classification corrections

DCAP-000017, DCAP-000018, DCAP-000019, DCAP-000020, and DCAP-000139 were reclassified as integration-dependent because the examined Optii housekeeping documentation says jobs are generated from or pulled from the property management system.

DCAP-000122 remains integration-dependent. The channel sell-limit procedure selects a distribution channel.

DCAP-000132 remains integration-dependent. The Async Queue monitors asynchronous API requests and integration-job results.

DCAP-000016 was not split. Its independence is partial because membership claims and loyalty-award redemption do not have the same dependency.

## What this does not decide

These assessments do not decide workzenX product boundaries, commercial packaging, technical architecture, or deployment architecture.
