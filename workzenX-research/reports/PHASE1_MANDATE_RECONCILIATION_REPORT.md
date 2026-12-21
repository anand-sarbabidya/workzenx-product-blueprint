# Phase 1 mandate coverage reconciliation

Date: 2026-12-21
Status: Preflight correction. The immutable original research mandate was not modified.

## Finding

The approved Phase 0 `data/mandate_coverage.csv` contained 59 records. The Phase 1 file contained 36 records after Batch B-1.4. Records MITEM-0104 through MITEM-0126 had disappeared.

## Recovery

The missing records were recovered from the last complete Phase 1 version, commit `d003df1`, which itself preserved the Phase 0 identifiers, descriptions, mandate references, responsibilities, completion criteria, and obligations. Legitimate Phase 1 updates already present on MITEM-0001 through MITEM-0103 were kept.

| Check | Result |
| --- | --- |
| Final deliverable records MITEM-0001 to MITEM-0033 | Present |
| Mandatory requirement records MITEM-0101 to MITEM-0126 | Present |
| Final deliverables DEL-01 to DEL-33 | Present |
| Original mandate file | Unchanged |
| Canonical coverage rows | 59 |

## Restored obligations

MITEM-0104 through MITEM-0126 remain mandatory. Restoration does not mark later-phase work complete. Phase 1 discovery progress is recorded only in the limitations column where it does not remove the original obligation.

## Validation

`validate_workspace.py --phase immediate` now fails if any original mandatory record or any of the 33 final deliverables is missing.
