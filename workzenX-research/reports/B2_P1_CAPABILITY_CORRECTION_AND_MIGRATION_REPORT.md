# Pilot capability correction and migration report

Date: 2026-12-21
Batch: B-2.P1 deepening

## Retention

DCAP-000001 through DCAP-000042 were retained. No original source, claim, or capability row was deleted.

## Corrected groupings

| Original record | Treatment | Child records |
| --- | --- | --- |
| DCAP-000002 Look to Book | Retained as a broad functional grouping | DCAP-000043 availability and pricing search; DCAP-000044 guaranteed member rate booking; DCAP-000045 multi-leg Trip Composer booking |
| DCAP-000010 Billing and folios | Retained as a broad functional grouping | DCAP-000046 through DCAP-000051 |
| DCAP-000035 Tasks | Retained as a broad functional grouping | Existing subtask, recurrence, and sharing records plus DCAP-000070 through DCAP-000078 |
| DCAP-000039 Custom Fields | Retained as a broad functional grouping | DCAP-000079 through DCAP-000083 |

Relationships are recorded in `data/capability_relationships.csv` as `grouping_member` and `split_from`.

## Omissions confirmed in already recorded sources

- SRC-000364 documents machine-learning prediction of cleaning durations and a permission-based job-status view that includes an above-property view. These were not separate pilot capabilities. They are now DCAP-000055 and DCAP-000056.
- SRC-000373 documents custom task types, multiple assignees, checklists, assigned comments, attachments, followers, templates, and imports. Those operations are now separate capability records where the re-examined article or a linked official article documents them.

## Evidence migration

Each original and new capability has a `capability_details.csv` row. Each VERIFIED capability claim has a `claim_source_evidence.csv` row with a locator. Original claim text was not rewritten.

## Continued documentation review

After the first deepening pass, retrieved documentation was reviewed further. DCAP-000099 through DCAP-000151 were added for OPERA, Optii, Homebase, and ClickUp. DCAP-000093 was retained and reclassified as a broad functional grouping after Cloudbeds folio actions were recorded separately as DCAP-000156 through DCAP-000160. Original identifiers and claims were preserved.

## What this report does not claim

Structural migration does not prove semantic entailment. Manual evidence review remains required. See [MANUAL_EVIDENCE_REVIEW.md](../00_governance/classification/MANUAL_EVIDENCE_REVIEW.md).
