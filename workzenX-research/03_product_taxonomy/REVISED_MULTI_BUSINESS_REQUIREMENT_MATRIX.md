# Multi-business and workflow requirement coverage matrix

Date: 2026-12-22
Status: Proposed functional design directions. Stakeholder confirmation is still required.

These directions do not select a database architecture. The original unresolved-decision record remains in force until the sponsor confirms or revises them.

Structured records: [datasets/multi_business_requirement_matrix.csv](datasets/multi_business_requirement_matrix.csv).

| Decision | Proposed direction | Taxonomy applicability | Scope | Status |
| --- | --- | --- | --- | --- |
| MBD-001 | A tenant represents a customer organizational account with tenant-level isolation. | R3V-003 R3F-0155 | All domains | Proposed. Competitor account switching is not treated as tenant isolation. |
| MBD-002 | A business is a configurable operating business that may belong to a legal entity. | R3V-003 R3F-0105 R3F-0187 | All business domains | Proposed. Legal-entity and Deputy business evidence exists. The workzenX meaning is not approved. |
| MBD-003 | Support flexible organizational structures covering subsidiaries, business units, branches, properties, and departments. | R3V-003 R3F-0122 | All business domains | Proposed. Competitor hierarchies differ. |
| MBD-004 | Employees may have memberships and scoped roles in multiple businesses. | R3V-002 R3M-029 R3F-0013 | People, work, and shared access | Proposed. Cross-business role evidence remains incomplete. |
| MBD-005 | Support shared tenant master data and isolated business operational data, subject to explicit data ownership policies. | R3S-020 R3V-010 R3F-0189 | Guest, finance, procurement, and shared master data | Proposed. Shared versus isolated data is not decided. |
| MBD-006 | Support multiple concurrent workflows of the same or different types within each business. Cross-business execution requires explicit ownership and authorization rules. | R3M-025 R3V-004 R3F-0124 R3F-0156 | Work, people, finance, and procurement | Proposed. HubSpot pipelines show multiple workflows in one account, not cross-business execution. |
| MBD-007 | Support both platform-provided and customer-created workflow templates. | R3M-025 R3F-0060 R3F-0099 | Work and configurable workflow | Proposed. Template authority is not approved. |
| MBD-008 | Permit authorized consolidated reporting while preserving business-level data restrictions. | R3V-009 R3F-0197 R3F-0128 | All business domains | Proposed. Access rules are not decided. |
| MBD-009 | Separate customer-level commercial entitlements from business-level module activation. | R3V-010 R3F-0155 | Shared platform and all modules | Proposed. Packaging remains a later decision. |
| MBD-010 | Provide configurable industry workflow templates rather than mandatory rigid workflows. | R3M-025 R3B-006 R3F-0153 | Hospitality, horizontal, and software-company bundles | Proposed. Industry defaults are not approved. |

Switching organizations, accounts, or businesses in a competitor product is not treated as proof of multi-business operation inside one tenant.
