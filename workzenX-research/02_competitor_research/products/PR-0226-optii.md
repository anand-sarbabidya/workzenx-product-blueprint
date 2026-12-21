# PR-0226 — Optii

- Company ID: CO-0126
- Research status: partial investigation after pilot deepening
- Verification status: VERIFIED for examined help articles
- Last updated: 2026-12-21
- Researcher batch: B-2.P1 deepening
- Product market type: hospitality-only
- Investigation scope: housekeeping, service, chat, projects, and above-property release notes. Several help categories remain pending. This is not a completed product investigation.

## Product identity

- Current name: Optii
- Former names: none established
- Product status: active

## Positioning

Official help describes Optii as a hotel operations platform. This pilot examined housekeeping, service handoff, preventive maintenance, and PMS integration articles.

## Target customers

Hotels and other hospitality businesses, as stated in the housekeeping help article.

## Geographical and industry coverage

Not publicly documented as a complete region list.

## Deployment model

Cloud and mobile, as described in the examined help articles.

## Discovered capabilities

Original pilot records DCAP-000017 through DCAP-000026 remain. Deepening added DCAP-000055 through DCAP-000064, including cleaning-duration prediction and the above-property job-status view that were present in SRC-000364 and omitted from the original extraction. Continued review added DCAP-000139 through DCAP-000141 for room assignment, room exception actions, and the housekeeping history report.

## Capability inventory by claim type

| Capability | Claim type | Classification | Source/Claim IDs | Verification |
| --- | --- | --- | --- | --- |
| Intelligent Job Assignment | documented product capability | Native | SRC-000364 / CLM-000231 | VERIFIED |
| Timeline View | documented product capability | Native | SRC-000364 / CLM-000232 | VERIFIED |
| Room attendant mobile jobs | documented product capability | Native | SRC-000364 / CLM-000233 | VERIFIED |
| Customizable checklists | documented product capability | Native | SRC-000364 / CLM-000234 | VERIFIED |
| Service request integration | documented product capability | Native | SRC-000364 / CLM-000235 | VERIFIED |
| Two-way PMS integration | documented product capability | Available through integration | SRC-000364 SRC-000365 / CLM-000236 | VERIFIED |
| Guest reservation details | documented product capability | Available through integration | SRC-000367 / CLM-000237 | VERIFIED |
| Preventive maintenance projects | documented product capability | Native | SRC-000366 / CLM-000238 | VERIFIED |
| Housekeeping reporting | documented product capability | Native | SRC-000364 / CLM-000239 | VERIFIED |
| Multi-language support | documented product capability | Native | SRC-000364 / CLM-000240 | VERIFIED |

## Integration ecosystem

Help articles name PMS, guest-messaging, and API integrations. Named PMS integrations were not independently tested.

## Platforms and mobile capabilities

Room attendants and inspectors use a mobile interface.

## Automation and AI capabilities

The housekeeping article states machine-learning predictions of cleaning duration. That statement was not extracted as a separate verified capability because the article did not document the prediction workflow.

## Reporting capabilities

Filterable reports, scheduled delivery, downloads, and BI integration are stated in the housekeeping article.

## Public pricing and licensing

Not publicly documented. Help articles name subscriptions including Service, Housekeeping, Projects, and PMS Integration.

## Strengths, limitations, and differentiating capabilities

Documented operational detail is strongest for housekeeping assignment and PMS-linked reservation display. Several functions are subscription-specific.

## Lessons for workzenX

PROPOSED: housekeeping research should separate native job management from PMS-dependent reservation context.

## Open questions

- Which subscriptions include each examined function?
- What guest-messaging workflows are documented beyond the integration list?

## Source references

SRC-000364, SRC-000365, SRC-000366, SRC-000367
