# Identifier scheme

Status: Proposed in Phase 0. Stable once approved.

Identifiers are permanent. A retired item keeps its identifier and is marked retired. Identifiers are not reused.

| Object | Pattern | Example |
| --- | --- | --- |
| Source | `SRC-000001` | `SRC-000001` |
| Company | `CO-0001` | `CO-0001` |
| Product | `PR-0001` | `PR-0001` |
| Domain | `DOM-01` | `DOM-01` |
| Module | `MOD-001` | `MOD-001` |
| Submodule | `SUB-0001` | `SUB-0001` |
| Feature | `FEAT-00001` | `FEAT-00001` |
| Functional requirement | `FR-000001` | `FR-000001` |
| Non-functional requirement | `NFR-0001` | `NFR-0001` |
| Business rule | `BR-00001` | `BR-00001` |
| Workflow | `WF-00001` | `WF-00001` |
| Cross-module workflow | `XWF-0001` | `XWF-0001` |
| Use case | `UC-00001` | `UC-00001` |
| Role | `ROLE-001` | `ROLE-001` |
| Permission | `PERM-0001` | `PERM-0001` |
| Entity | `ENT-0001` | `ENT-0001` |
| Integration | `INT-0001` | `INT-0001` |
| Report | `RPT-0001` | `RPT-0001` |
| KPI | `KPI-0001` | `KPI-0001` |
| Research gap | `GAP-0001` | `GAP-0001` |
| Decision | `DEC-001` | `DEC-001` |
| Batch | `B-0.1` | `B-1.1` |
| Interface pattern | `IFP-001` | `IFP-001` |
| Regional pack | `REG-001` | `REG-001` |
| Acceptance criterion | `AC-000001` | `AC-000001` |

## Rules

- One identifier, one canonical record.
- Cross-references use the identifier, not only the display name.
- File names for specifications start with the identifier, for example `MOD-001-attendance-management.md`.
- A finding may cite many sources. Each citation uses a source identifier.
- Phase 0 tool-assessment sources use the same source sequence and are marked `tool_assessment` so they are not counted as product evidence.
