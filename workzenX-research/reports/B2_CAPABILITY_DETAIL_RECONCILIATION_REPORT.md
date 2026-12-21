# Capability detail reconciliation report

Date: 2026-12-21
Scope: DCAP-000001 through DCAP-000160
Status: Corrective reconciliation before B-2.B1.2

Existing capability, claim, source, detail, and relationship identifiers were preserved. No source, claim, or capability record was deleted.

## What was wrong

The structured detail records discarded information that the historical capability records, capability descriptions, and examined documentation already contained.

Before this correction:

| Field | Records marked not documented |
| --- | --- |
| Inputs | 160 |
| Outputs | 160 |
| Required master data | 160 |
| Triggers | 160 |
| Approval and override | 160 |
| User roles | 155 |
| Preconditions | 154 |
| Workflow steps | 143 |

Eleven of the remaining workflow fields were documentation locators rather than operational sequences. Four Versa records correctly stated that procedure steps were not retrieved. Only two workflow fields contained an operational sequence.

`works_independently` was `yes` on 145 records. That value was an unsupported default for capabilities that were not classified as integration-dependent.

## What was reconciled

Each of the 160 detail records was compared with its capability description, historical Markdown record where one exists, evidence claim, and the previously cited source text. Official source text was re-read for the OPERA Cloud user guide, Optii, Homebase, ClickUp, Mews, Cloudbeds, and the Versa brochure.

Example: DCAP-000024 now records project dates, optional frequency, job action, linked assets, optional checklist, the Settings prerequisite for asset types and assets, and the add-project sequence. The re-read help article does not name a user role. The historical Markdown named engineering managers; that role statement was not retained as article evidence.

Documentation headings remain in evidence-location fields. Workflow fields now summarize the documented business operations where the source provides them.

## After reconciliation

These counts describe what the examined material supported. They are not completion targets. A field remains "Not documented in the examined passage" only where the reconciled record found the examined material silent.

| Field | Records still marked not documented |
| --- | --- |
| Inputs | 8 |
| Outputs | 5 |
| Required master data | 10 |
| Triggers | 10 |
| Approval and override | 144 |
| User roles | 66 |
| Preconditions | 6 |
| Workflow steps | 10 |

Workflow completeness:

| Workflow completeness | Records |
| --- | --- |
| Operational sequence documented | 91 |
| Partial sequence documented | 42 |
| Overview only | 26 |
| Procedure not retrieved | 1 |

Capability verification was not changed merely because workflow detail was added. A verified capability can still have an incomplete workflow. The four Agilysys Versa records remain marketing-description evidence. Their workflow completeness is overview only, and procedure steps were not retrieved.

Approval and override remains undocumented on 144 records because the examined passages generally did not state an approval step. That silence was retained.

## Dependency reassessment

`works_independently` is now `no` on 143 records, `partial` on 4, and `insufficient evidence` on 13. No record retains the unsupported `yes` default.

Commercial standalone availability is `insufficient evidence` on all 160 records. Native functionality was not treated as a sellable standalone product.

Five Optii housekeeping records were reclassified from `independent_capability` to `integration_dependent_function` because the examined Optii text says housekeeping jobs are generated from or pulled from the property management system: DCAP-000017, DCAP-000018, DCAP-000019, DCAP-000020, and DCAP-000139. DCAP-000022 remains the explicit two-way PMS integration record.

DCAP-000016 remains one historical record. Membership claims and loyalty-award redemption were not split. Award redemption requires the loyalty tracking integration, so independence is recorded as partial.

## Limits of this correction

- Re-reading the cited sources does not complete the pending documentation units.
- Some examined articles document existence or a short path and still do not document exceptions, notifications, or approval.
- Structural validation checks vocabulary, locators, and relationship rules. It does not prove that every summary fully entails the source.
- No canonical workzenX feature IDs were assigned.
