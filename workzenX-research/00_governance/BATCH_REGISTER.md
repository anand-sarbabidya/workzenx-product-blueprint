# Batch register and phase gates

Status: Updated 2026-12-22 after the revised provisional Phase 3 taxonomy draft
Phase 0: Approved and closed

## Authorization rules

1. No batch starts without explicit sponsor authorization for that batch or an explicitly authorized batch range.
2. At the end of each authorized batch: save findings, update datasets, run applicable validation, update progress, record gaps, and report next recommended tasks.
3. Do not start unauthorized later phases.
4. Keep the taxonomy approval gate before large-scale detailed module specification.
5. Do not unnecessarily restart an approved phase unless later evidence shows a material defect.
6. Later-phase validation improvements listed below must be implemented before the corresponding research records are populated.

## Register

| Batch | Phase | Assignment | Status | Authorization |
| --- | --- | --- | --- | --- |
| B-0.1 | 0 | Mandate analysis and methodology | Complete | Executed |
| B-0.2 | 0 | Tool assessment | Complete | Executed |
| B-0.3 | 0 | Workspace templates schemas and criteria | Complete | Executed |
| B-0.4 | 0 | Clarification review package | Complete | Executed |
| B-0.5 | 0 | Approved remediation and validator hardening | Complete | Executed |
| B-0.6 | 0 | Preflight completion-criteria restore and evidence-validation hardening | Complete | Executed under Phase 1 launch authorization |
| B-1.1 | 1 | Standards, associations, and industry structure | Complete with sponsor-accepted limitations | Accepted by sponsor 2026-12-21; gaps remain open |
| B-1.2 | 1 | Software category discovery | Complete | Accepted by sponsor 2026-12-21; gaps remain open; categories remain provisional |
| B-1.3 | 1 | Segments and operating models | Complete | Accepted by sponsor 2026-12-21; gaps remain open; relevance rows retain individual evidence status |
| B-1.4 | 1 | Regional difference patterns | Complete | Accepted by sponsor 2026-12-21 subject to traceability correction; gaps remain open |
| B-1.5 | 1 | Company and product discovery | Complete | Accepted by sponsor 2026-12-21 as provisional discovery; 125 company records are not a verified independent competitor count |
| B-1.6 | 1 | Ownership and rebrand reconciliation | Complete | Accepted by sponsor 2026-12-21 with documented limitations; 23 gaps retained |
| B-1.7 | 1 | Landscape consolidation and targeted residual discovery | Complete | Phase 1 recorded Complete with sponsor-accepted limitations after preflight corrections. Limitations and 23 gaps remain. |
| B-2.P1 | 2 | Representative product research pilot | Complete, pending sponsor review | Pilot accepted as methodology execution; product profiles were not accepted as completed investigations |
| B-2.P1 deepening | 2 | Corrected methodology applied to the four pilot products | Complete, partial coverage | Authorized corrective deepening only |
| B-2.B1.1 | 2 | Controlled tranche for PR-0011, PR-0013, and PR-0014 | Complete, partial coverage | Authorized only after corrective validation gates passed |
| B-2.B1.2 | 2 | Controlled tranche for PR-0019, PR-0020, PR-0022, PR-0027, PR-0028, PR-0051, PR-0054, PR-0061, PR-0062, and PR-0065 | Complete, partial coverage | Authorized after the capability-detail correction gate |
| B-2.XD | 2 | Controlled cross-domain tranche for 24 representative products | Complete, partial coverage | Authorized by the sponsor Phase 2 strategy revision. Canonical batch assignments unchanged. |
| B-2.XG | 2 | Targeted Domain and Workflow Gap Research | Complete, partial coverage | Authorized after B-2.XD acceptance. Remaining competitor research is not complete. |
| Remaining products in B-2.B1 through B-2.B4 | 2 | Planned category research batches | Not started | Not authorized as consecutive category batches |
| B-3.1 to B-3.4 | 3 | Taxonomy and capability mapping | Functional baseline approved | Revised taxonomy approved as the initial functional scope baseline. Packaging and architecture are not approved. |
| B-4.x | 4 | Module specification batches | Priority tranche drafted | First tranche authorized for tenant, identity, roles, entitlement, HR, attendance, workflow, and tasks. Remaining modules are not authorized. |
| B-5.x | 5 | Workflow and use-case batches | Priority tranche drafted | Draft workflows and use cases prepared for the same authorized scope. |
| B-6.1 | 6 | Standalone and integration analysis | Not started | Not authorized |
| B-7.1 | 7 | Gaps, packaging, prioritization, roadmap | Not started | Not authorized |
| B-8.1 | 8 | Completeness audit and blueprint | Not started | Not authorized |

## Validation backlog to implement before related records are populated

| Backlog ID | Required before | Improvement |
| --- | --- | --- |
| VAL-B2 | Phase 2 competitor rows | Implemented in pre_phase2: capability evidence, company-product consistency, research-purpose sources, mapping integrity, and unresolved feature-ID rejection |
| VAL-B3 | Phase 3 taxonomy population | Taxonomy relationship integrity: domain-module-submodule-feature ownership and placement consistency |
| VAL-B4 | Phase 4 specifications | Specification completeness checks against template-required sections |
| VAL-B5 | Phase 5 workflows and use cases | Traceability coverage and Mermaid syntax validation for workflow diagrams |
| VAL-B6 | Phase 6 matrices | Dependency, data-ownership, and standalone-assessment consistency checks |
| VAL-B8 | Phase 8 audit | Full traceability coverage audit across sources, claims, requirements, workflows, use cases, and acceptance criteria |

Immediate and Phase 1 evidence checks are active now: verified or partially verified research claims and standards requirements require non-tool-assessment evidence sources, and provided canonical IDs must resolve.

## Open gaps retained after B-1.1, B-1.2, and B-1.3 acceptance

Batch acceptance closed those batches only. Acceptance did not close unresolved research gaps, waive future standards-compliance research, treat the B-1.3 relevance matrix as universal verification, or establish exhaustive market coverage.

| Gap | Future assignment |
| --- | --- |
| GAP-0001 | B-1.5 / B-2.x residual |
| GAP-0002 | standards residual / Phase 4 integrations |
| GAP-0003 | enterprise payment controls / standards residual |
| GAP-0004 | finance specs / standards residual |
| GAP-0005 | later regional residual; primary-site retry only through legitimate access |
| GAP-0006 | standards residual |
| GAP-0007 | B-1.5 company and product discovery; later residual for China and other unexamined software markets |
| GAP-0008 | B-1.5 / B-2.x |
| GAP-0009 | B-1.5 / B-2.x |
| GAP-0010 | B-1.5 / B-2.x |
| GAP-0011 | B-1.5 / later operations research |
| GAP-0012 | B-1.5 / B-2.x |
| GAP-0013 | later standalone analysis |
| GAP-0014 | later regional residual and B-1.5 product terminology; specialist legal review |
| GAP-0015 | specialist tax review; later regional residual |
| GAP-0016 | specialist tax review; later regional residual |
| GAP-0017 | later regional residual |
| GAP-0018 | later workforce regional residual; specialist employment review |
| GAP-0019 | later regional residual; specialist tax review |
| GAP-0020 | later privacy residual; specialist legal review |
| GAP-0021 | B-1.5 and later regional residual |
| GAP-0022 | specialist legal review before any compliance claim; sponsor approval required before a compliance claim |
| GAP-0023 | B-1.7 or later authorized ownership follow-up; unresolved ownership is not independence |
