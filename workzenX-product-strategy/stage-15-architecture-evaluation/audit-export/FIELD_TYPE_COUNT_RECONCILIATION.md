# Field type count reconciliation

Date: 2026-12-24
Status: Measurement reconciliation. Historical counts are preserved. No specification record was changed.

## Preserved measurements

| Measurement | Count | Scope | Status |
| --- | --- | --- | --- |
| Historical unspecified field types | 1081 | Every field record in the Stage 14A field catalog whose data type is exactly `type not named in the reviewed source` | Historical measurement. Not rewritten. |
| Current canonical unspecified field types | 1056 | Canonical feature records FEAT-00001 through FEAT-00443 only | Current measurement used by the refinement type proposals. |
| Difference | 25 | Capability contract field records S14A-CAP-001 through S14A-CAP-009 | Accounted for below. |

1056 + 25 = 1081.

## Why the counts differ

The Stage 14A field catalog contains 1346 field records:

- 1321 field records belong to the 443 canonical features.
- 25 field records belong to the 9 capability contracts.

Of the 1321 canonical field records:

- 1056 have data type `type not named in the reviewed source`.
- 73 have data type `not named`, which is the separate field-list limitation.
- The remaining canonical field records have a named or proposed type.

All 25 capability-contract field records have data type `type not named in the reviewed source`.

The historical limitation of 1081 counted every catalog row with the exact unnamed-type text, including the 25 capability-contract rows. The later count of 1056 counted only canonical feature rows. Both counts are correct for their stated scope. The difference of 25 is the capability-contract field set. It is not a silent reduction of the historical measurement.

## Source check

The same 1081 count is present in `stage-14a-full-rollout/STRUCTURED_SCREEN_AND_FIELD_CATALOG.csv` and in `stage-14a-full-rollout/AUTHORITATIVE_FEATURE_RECORDS.json`. The 25 capability rows are listed in `CAPABILITY_FIELD_TYPE_PROPOSALS.csv`.

## Proposed types

- The refinement register `PROPOSED_FIELD_TYPE_REGISTER.csv` proposes a logical type for each of the 1056 canonical fields.
- `CAPABILITY_FIELD_TYPE_PROPOSALS.csv` proposes a logical type for each of the 25 capability-contract fields.
- Together those proposals cover the historical 1081 rows.
- None of these proposed types is approved. The authoritative records still carry the unnamed types.
- The separate limitation of 73 field lists whose data type is recorded as `not named` is not part of the 1081 or the 1056.

## What this reconciliation does not do

It does not change the Stage 14A authoritative feature records. It does not approve a physical database type. It does not close the historical limitation.
