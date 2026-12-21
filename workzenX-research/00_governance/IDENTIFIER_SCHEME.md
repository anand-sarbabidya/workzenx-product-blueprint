# Identifier scheme

Status: Approved under DEC-011 and DEC-029; B-1.3 and B-1.4 identifiers added for newly required datasets
Date: 2026-12-21

Identifiers are permanent. A retired item keeps its identifier and is marked retired. Identifiers are not reused.

| Object | Pattern | Example |
| --- | --- | --- |
| Source | `SRC-000001` | `SRC-000001` |
| Evidence claim | `CLM-000001` | `CLM-000001` |
| Company | `CO-0001` | `CO-0001` |
| Product | `PR-0001` | `PR-0001` |
| Software category | `CAT-001` | `CAT-001` |
| Domain | `DOM-01` | `DOM-01` |
| Module | `MOD-001` | `MOD-001` |
| Submodule | `SUB-0001` | `SUB-0001` |
| Feature | `FEAT-00001` | `FEAT-00001` |
| Discovered capability | `DCAP-000001` | `DCAP-000001` |
| Capability normalization | `NORM-000001` | `NORM-000001` |
| Functional requirement | `FR-000001` | `FR-000001` |
| Non-functional requirement | `NFR-0001` | `NFR-0001` |
| Business rule | `BR-00001` | `BR-00001` |
| Workflow | `WF-00001` | `WF-00001` |
| Cross-module workflow | `XWF-0001` | `XWF-0001` |
| Use case | `UC-00001` | `UC-00001` |
| Acceptance criterion | `AC-000001` | `AC-000001` |
| Role | `ROLE-001` | `ROLE-001` |
| Permission | `PERM-0001` | `PERM-0001` |
| Role-permission assignment | `RPA-0001` | `RPA-0001` |
| Entity | `ENT-0001` | `ENT-0001` |
| Integration requirement | `INT-0001` | `INT-0001` |
| Report | `RPT-0001` | `RPT-0001` |
| KPI | `KPI-0001` | `KPI-0001` |
| Commercial offering | `OFF-0001` | `OFF-0001` |
| Package membership | `PKG-0001` | `PKG-0001` |
| Product-capability mapping | `PCM-0001` | `PCM-0001` |
| Matrix row | `MX-000001` | `MX-000001` |
| Module dependency | `DEP-0001` | `DEP-0001` |
| Regional requirement | `REGREQ-0001` | `REGREQ-0001` |
| Standards requirement | `STDREQ-0001` | `STDREQ-0001` |
| Coverage row | `COV-0001` | `COV-0001` |
| Mandate item | `MITEM-0001` | `MITEM-0001` |
| Deliverable | `DEL-01` | `DEL-01` |
| Trace row | `TR-000001` | `TR-000001` |
| Research gap | `GAP-0001` | `GAP-0001` |
| Decision | `DEC-001` | `DEC-001` |
| Batch | `B-0.1` | `B-1.1` |
| Interface pattern | `IFP-001` | `IFP-001` |
| Regional pack | `REG-001` | `REG-001` |
| Saturation pass | `PASS-0001` | `PASS-0001` |
| Customer segment | `SEG-001` | `SEG-001` |
| Operating model | `OPM-001` | `OPM-001` |
| Segment or model to category relevance | `REL-000001` | `REL-000001` |
| Operating model comparison | `OMC-0001` | `OMC-0001` |
| Jurisdiction | `JUR-001` | `JUR-001` |
| Regional requirement pattern | `RPAT-001` | `RPAT-001` |
| Regional applicability row | `RAPP-000001` | `RAPP-000001` |
| Localization requirement | `LOC-0001` | `LOC-0001` |
| Regional discovery lead | `LEAD-0001` | `LEAD-0001` |
| Claim to regional requirement | `CLR-000001` | `CLR-000001` |
| Company category mapping | `CCM-000001` | `CCM-000001` |
| Product category mapping | `PCT-000001` | `PCT-000001` |
| Company product relationship | `CPR-000001` | `CPR-000001` |
| Discovery seed | `SEED-0001` | `SEED-0001` |
| Ownership research lead | `OWN-0001` | `OWN-0001` |
| Corporate group | `CG-0001` | `CG-0001` |
| Ownership relationship | `OWR-000001` | `OWR-000001` |
| Acquisition or merger | `ACQ-0001` | `ACQ-0001` |
| Product identity history | `PIH-0001` | `PIH-0001` |
| Duplicate or retired record | `DRR-0001` | `DRR-0001` |
| Identifier alias | `ALS-0001` | `ALS-0001` |

## Rules

- One identifier, one canonical owning record.
- Cross-references use identifiers, not only display names.
- Relationship datasets use their own primary IDs and enforce composite uniqueness where required.
- File names for specifications start with the identifier, for example `MOD-001-attendance-management.md`.
- Phase 0 tool-assessment sources use the source sequence and are marked `tool_assessment`.
- Free-text multi-ID fields are transitional only where a relationship dataset already exists or is not yet required for validation. Prefer relationship datasets for many-to-many links that must be validated.
