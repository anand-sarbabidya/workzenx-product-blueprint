# Archive validation results

Date: 2026-12-24
Status: Validation of existing registers and contracts for the pre-Stage 13 archive.
The historical checks below remain unchanged. A later section records the cross-industry coverage addition. Stage 13 remains unstarted.

## Checks

| Check | Result |
| --- | --- |
| Original requirement register rows | 500 |
| Historical classifications | 254 missing, 177 partially covered, 51 previously deferred, 7 enhanced, 6 requiring clarification, 3 retained, 2 conflicting |
| Semantic coverage rows | 500 |
| Functional completeness rows | 498. Two blank-page notes excluded |
| Semantic status | 151 fully specified, 131 referenced, 101 partially specified, 88 specified with open limitation, 14 awaiting clarification, 11 proposed, 2 conflicting, 2 document observations |
| Corrected mapping rows | 500 |
| Mapping corrections recorded | 22 |
| Remaining corrected parent mismatches | 0 |
| Workflow references classified | 175: 150 proposed workflows, 23 local scenario aliases, 2 misfiled decision references |
| JSON contracts parsed | 7 |
| Original PDF pages | 44 |
| Disposition rows | 500 |
| Historical research baseline modified | No |

## Tools

- `tools/build_registers.py` remains the Stage 8 register builder. It was not rerun, because the PDF extract path is not part of this archive step and the historical register was preserved.
- `tools/build_semantic_closure.py` was rerun and reproduced the semantic coverage and corrected traceability registers.
- `tools/build_requirement_disposition.py` produced the four-group review classification from the existing registers.

## Archive integrity

The ZIP manifest records each packaged file path, byte size, and SHA-256. Archive validation confirms that every manifested file is present and that each checksum matches.

## Cross-industry coverage addition

Date: 2026-12-24
The cross-industry assessment reuses the existing research. It does not change the historical classifications above. Stage 13 remains unstarted.

| Check | Result |
| --- | --- |
| Coverage matrix rows | 944 |
| Modules assessed | 59 |
| Assessment dimensions | 16 |
| Fully specified rows | 59, all canonical hierarchy |
| Partially specified rows | 621 |
| Further technical investigation rows | 260 |
| Deferred rows | 4, asset-management lifecycle |
| Historical research baseline modified | No |
