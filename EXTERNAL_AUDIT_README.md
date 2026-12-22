# External audit README

This package is a self-contained snapshot of the workzenX research workspace for independent review. It covers Phase 0 through Phase 5 documentation. It is not a visual workflow design, not a technical architecture, and not an implementation.

Archive name: `workzenX_Phase0_to_Phase5_Complete_Audit_Package.zip`

Audit date: 2026-12-22

## Project overview and original objectives

workzenX is a proposed modular software ecosystem. The original mandate asks for global hospitality-software research, competitor capability evidence, a functional taxonomy, requirements, workflows, and use cases. The original mandate is preserved unchanged at `workzenX-research/00_governance/mandates/ORIGINAL_RESEARCH_MANDATE.md`. The living approved mandate is `workzenX-research/00_governance/mandates/APPROVED_RESEARCH_MANDATE.md`.

A later stakeholder addendum requires one tenant to operate multiple business types, with business-specific workflows, permissions, statuses, approvals, and policies. That addendum is `workzenX-research/00_governance/mandates/STAKEHOLDER_REQUIREMENT_ADDENDUM_MULTI_BUSINESS.md`. It does not reopen the original mandate.

The research objective of this snapshot is to let an independent auditor judge whether the collected research, canonical taxonomy, draft specifications, business rules, workflows, and use cases satisfy that mandate before any visual workflow design.

## Phase-by-phase completion status

| Phase | Status in this snapshot | Authority note |
| --- | --- | --- |
| Phase 0 Governance and research planning | Closed | Original mandate, plans, decisions, and coverage matrix are present. |
| Phase 1 Industry and competitor discovery | Complete with sponsor-accepted limitations | Discovery records remain provisional where the progress record says so. |
| Phase 2 Competitor capability research | Partial | Pilot and controlled batches exist. Remaining competitor investigations are not complete. |
| Phase 3 Canonical taxonomy | Approved functional baseline | Canonical datasets are authoritative. First-draft taxonomy files are historical. |
| Phase 4 Functional specifications | Draft documentation for all 59 modules | Drafts are not stakeholder approval and not implementation-ready. |
| Phase 5 Workflows and use cases | Draft documentation for the specification baseline | Existing and later drafts are preserved. Not implementation approval. |
| Phase 6 and later | Not started | Packaging, roadmap, architecture, and implementation folders remain placeholders. |

Current progress record: `workzenX-research/RESEARCH_PROGRESS.md`.

## Current authoritative record counts

These counts were reconciled against the datasets on 2026-12-22. They were not adjusted to match an expected figure.

| Record | Count | Authoritative source |
| --- | --- | --- |
| Domains | 10 | `workzenX-research/data/domains.csv` |
| Modules | 59 | `workzenX-research/data/modules.csv` |
| Business modules | 47 | `modules.csv` functional placement |
| Shared platform services | 12 | `modules.csv` functional placement |
| Submodules | 86 | `workzenX-research/data/submodules.csv` |
| Features | 443 | `workzenX-research/data/features.csv` |
| Functional requirements | 443 | `workzenX-research/data/functional_requirements.csv` |
| Business rules | 448 | `workzenX-research/data/business_rules.csv` |
| Acceptance criteria | 453 | `workzenX-research/data/acceptance_criteria.csv` |
| Workflows | 186 | `workzenX-research/data/workflows.csv` |
| Use cases | 99 | `workzenX-research/data/use_cases.csv` |
| Requirement traces | 443 | `workzenX-research/data/requirements_traceability.csv` |
| Traces with a workflow | 443 | same file |
| Traces with a named use case | 335 | same file |
| Open research gaps | 26 | `workzenX-research/data/research_gaps.csv` |
| Mandate seed rows | 153 | `workzenX-research/03_product_taxonomy/datasets/mandate_seed_reconciliation.csv` |
| Unresolved mandate seeds | 38 | classification `Deferred or unresolved item` |
| Decisions | 34 | `workzenX-research/data/decisions.csv` |
| Companies | 147 | `workzenX-research/data/companies.csv` |
| Products | 251 | `workzenX-research/data/products.csv` |
| Sources | 582 | `workzenX-research/data/sources.csv` |
| Evidence claims | 517 | `workzenX-research/data/evidence_claims.csv` |
| Discovered capabilities | 291 | `workzenX-research/data/discovered_capabilities.csv` |
| Roles | 62 | `workzenX-research/data/roles.csv` |
| Permissions | 79 | `workzenX-research/data/permissions.csv` |
| Role-permission assignments | 86 | `workzenX-research/data/role_permission_assignments.csv` |
| Module dependencies | 95 | `workzenX-research/data/module_dependencies.csv` |

Expected baseline figures in the audit request match these reconciled counts for modules, submodules, features, requirements, rules, acceptance criteria, workflows, use cases, open gaps, and MBD-001 through MBD-010.

## Directory structure

```text
EXTERNAL_AUDIT_README.md
AUDIT_FILE_MANIFEST.csv
VALIDATION_RESULTS_PHASE0_TO_PHASE5_AUDIT.txt
README.md
WORKZENX_MASTER_MODULE_OVERVIEW.md
WORKZENX_PRIORITY_TRANCHE_OVERVIEW.md
workzenX_Phase*_Review.zip and related historical manifests
workzenX-research/
  00_governance/
  01_industry_research/
  02_competitor_research/
  03_product_taxonomy/
  04_module_specifications/
  05_workflows/
  06_use_cases/
  07_business_rules/
  08_roles_and_permissions/
  09_data_and_integrations/          placeholder, later phase
  10_shared_platform/                placeholder, later phase
  11_enterprise_requirements/        placeholder, later phase
  12_market_gap_analysis/            placeholder, later phase
  13_product_packaging/              placeholder, later phase
  14_product_roadmap/                placeholder, later phase
  15_source_registry/
  16_validation_and_audits/
  17_standards_and_regulations/
  18_regional_requirements/
  19_interface_patterns/             placeholder, later phase
  data/
  reports/
  schemas/
  templates/
  RESEARCH_PLAN.md
  RESEARCH_METHODOLOGY.md
  RESEARCH_PROGRESS.md
  CHANGELOG.md
  MASTER_INDEX.md
```

The original workspace structure is preserved. Detailed documents are included in full. Historical review ZIP files from earlier sponsor reviews are included as historical packages and are not the current authoritative datasets.

## Primary catalogs and registers

| Subject | Location |
| --- | --- |
| Original mandate | `workzenX-research/00_governance/mandates/ORIGINAL_RESEARCH_MANDATE.md` |
| Approved mandate | `workzenX-research/00_governance/mandates/APPROVED_RESEARCH_MANDATE.md` |
| Multi-business addendum | `workzenX-research/00_governance/mandates/STAKEHOLDER_REQUIREMENT_ADDENDUM_MULTI_BUSINESS.md` |
| MBD-001 through MBD-010 | `workzenX-research/00_governance/mandates/MULTI_BUSINESS_UNRESOLVED_DECISIONS.md` |
| Mandate coverage | `workzenX-research/00_governance/mandates/MANDATE_COVERAGE_MATRIX.md` and `workzenX-research/data/mandate_coverage.csv` |
| Decision log | `workzenX-research/00_governance/DECISION_LOG.md` and `workzenX-research/data/decisions.csv` |
| Research plan and methodology | `workzenX-research/RESEARCH_PLAN.md`, `workzenX-research/RESEARCH_METHODOLOGY.md` |
| Industry research | `workzenX-research/01_industry_research/` |
| Regional coverage | `workzenX-research/18_regional_requirements/` |
| Competitor profiles | `workzenX-research/02_competitor_research/` |
| Sources | `workzenX-research/data/sources.csv` and `workzenX-research/15_source_registry/` |
| Capabilities and claims | `workzenX-research/data/discovered_capabilities.csv`, `workzenX-research/data/evidence_claims.csv` |
| Competitor feature matrix | `workzenX-research/data/competitor_feature_matrix.csv` |
| Native versus integration | `workzenX-research/reports/B2_P1_NATIVE_VS_INTEGRATION.md` |
| Documentation coverage | `workzenX-research/data/documentation_coverage.csv`, `workzenX-research/reports/B2_DOCUMENTATION_COVERAGE_REGISTERS.md` |
| Research gaps | `workzenX-research/data/research_gaps.csv`, `workzenX-research/reports/B2_RESEARCH_GAP_REGISTER.md` |
| Domain and module catalog | `workzenX-research/data/domains.csv`, `workzenX-research/data/modules.csv`, `workzenX-research/03_product_taxonomy/REVISED_MASTER_DOMAIN_AND_MODULE_CATALOG.md` |
| Submodules and features | `workzenX-research/data/submodules.csv`, `workzenX-research/data/features.csv` |
| Shared services | `workzenX-research/03_product_taxonomy/REVISED_SHARED_PLATFORM_SERVICES_CATALOG.md` |
| Industry bundles | `workzenX-research/03_product_taxonomy/REVISED_INDUSTRY_SOLUTION_BUNDLES.md` |
| Standalone candidates | `workzenX-research/03_product_taxonomy/EXPANDED_STANDALONE_PRODUCT_CATALOG.md` |
| Dependencies | `workzenX-research/data/module_dependencies.csv`, `workzenX-research/03_product_taxonomy/MODULE_DEPENDENCY_AND_OWNERSHIP_MATRIX.md` |
| Crosswalk | `workzenX-research/03_product_taxonomy/CANONICAL_PROVISIONAL_CROSSWALK.csv` |
| Capability-to-feature mapping | `workzenX-research/03_product_taxonomy/CAPABILITY_TO_FEATURE_TRACEABILITY.md` |
| Mandate seed reconciliation | `workzenX-research/03_product_taxonomy/MANDATE_SEED_RECONCILIATION.md` |
| Controlled changes | `workzenX-research/03_product_taxonomy/CONTROLLED_SPECIFICATION_CHANGE_RECORDS.md`, `workzenX-research/CHANGELOG.md` |
| Specification catalog | `workzenX-research/04_module_specifications/FUNCTIONAL_SPECIFICATION_CATALOG.md` |
| Module specifications | `workzenX-research/04_module_specifications/MOD-*.md` |
| Submodule specifications | `workzenX-research/04_module_specifications/submodules/SUB-*.md` |
| Requirements, rules, acceptance | `workzenX-research/data/functional_requirements.csv`, `business_rules.csv`, `acceptance_criteria.csv` |
| Current rule and permission registers | `workzenX-research/04_module_specifications/BUSINESS_RULE_REGISTER.md`, `ROLE_PERMISSION_MATRIX.md` |
| Workflows | `workzenX-research/05_workflows/` and `workzenX-research/data/workflows.csv` |
| Use cases | `workzenX-research/06_use_cases/` and `workzenX-research/data/use_cases.csv` |
| Traceability | `workzenX-research/data/requirements_traceability.csv`, `workzenX-research/04_module_specifications/REQUIREMENT_TRACEABILITY_MATRIX.md` |
| Use-case justifications | `workzenX-research/06_use_cases/PHASE5_COVERAGE_JUSTIFICATIONS.md` |
| Phase 4 gate | `workzenX-research/04_module_specifications/PHASE4_COMPLETION_ASSESSMENT.md` |
| Sponsor review package | `workzenX-research/reports/PHASE4_PHASE5_SPONSOR_REVIEW_PACKAGE.md` |
| Content-quality assessment | `workzenX-research/reports/PHASE4_PHASE5_CONTENT_QUALITY_ASSESSMENT.md` |
| Unresolved seeds and open backlog | `workzenX-research/04_module_specifications/REMAINING_MODULE_SPECIFICATION_BACKLOG.md` |
| Validation scripts | `workzenX-research/16_validation_and_audits/validate_workspace.py`, `tests/run_fixture_tests.py` |
| Schemas | `workzenX-research/schemas/` |

## Stakeholder multi-business requirements

The auditor should read these together:

- `workzenX-research/00_governance/mandates/STAKEHOLDER_REQUIREMENT_ADDENDUM_MULTI_BUSINESS.md`
- `workzenX-research/00_governance/mandates/MULTI_BUSINESS_UNRESOLVED_DECISIONS.md`
- `workzenX-research/03_product_taxonomy/REVISED_MULTI_BUSINESS_REQUIREMENT_MATRIX.md`
- `workzenX-research/04_module_specifications/MBD_PROPOSED_DECISIONS_AND_ASSUMPTIONS.md`
- `workzenX-research/06_use_cases/MULTI_BUSINESS_DEMONSTRATION_USE_CASES.md`
- demonstration use cases `UC-00011` through `UC-00015`
- multi-business workflows `WF-00152` and `WF-00153`
- module specifications for tenant structure, identity, roles, master data, and configurable workflow: MOD-050, MOD-048, MOD-049, MOD-057, MOD-025

MBD-001 through MBD-010 remain unresolved. Recording a proposed direction is not a stakeholder decision.

## How to run validators

From the extracted archive root:

```bash
cd workzenX-research
python3 16_validation_and_audits/validate_workspace.py --phase immediate
python3 16_validation_and_audits/validate_workspace.py --phase pre_phase2
python3 16_validation_and_audits/validate_workspace.py --phase taxonomy
python3 16_validation_and_audits/validate_workspace.py --phase specs
python3 16_validation_and_audits/tests/run_fixture_tests.py
```

The results captured for this package are in `VALIDATION_RESULTS_PHASE0_TO_PHASE5_AUDIT.txt`. Passing structural validation does not prove semantic completeness.

## Known limitations and unresolved issues

- Phase 2 competitor research is partial. Inaccessible documentation is not evidence that a capability is absent.
- All 26 research gaps remain open.
- 38 mandate seeds remain classified as deferred or unresolved.
- MBD-001 through MBD-010 remain unresolved.
- Phase 4 and Phase 5 records are drafts. No module is marked fully specified, stakeholder-approved, or implementation-ready.
- 108 requirement traces have workflow coverage and no named use case. The justification is in `workzenX-research/06_use_cases/PHASE5_COVERAGE_JUSTIFICATIONS.md`.
- New submodule workflows share a document frame. Earlier workflows are preserved and are less detailed.
- Acceptance criteria often append a repeated draft-status sentence.
- Some narrative indexes still describe an earlier tranche scope. See the discrepancy list below.
- Later folders `09` through `14` and `19` are placeholders. Phases 6 through 8 were not started.
- No jurisdiction-specific tax, payroll, privacy, licensing, or gaming obligation is approved by these drafts.

## Discrepancies found during packaging

These were observed and left unchanged.

- `README.md` at the archive root still describes an earlier Phase 1 and Phase 2 review state.
- `workzenX-research/MASTER_INDEX.md` still describes specifications, workflows, and use cases as Tranche 1 and Tranche 2 drafts.
- `workzenX-research/04_module_specifications/README.md`, `05_workflows/README.md` was updated later, but the specification README still says Tranche 1 and Tranche 2.
- `workzenX-research/07_business_rules/` and `08_roles_and_permissions/` are earlier tranche registers. The current full rule register is `04_module_specifications/BUSINESS_RULE_REGISTER.md`. The current permission matrix is `04_module_specifications/ROLE_PERMISSION_MATRIX.md`. The datasets remain the machine-readable authority.
- `workzenX-research/04_module_specifications/REQUIREMENT_FEATURE_WORKFLOW_USE_CASE_TRACEABILITY.md` is an earlier trace document. The current matrix is `REQUIREMENT_TRACEABILITY_MATRIX.md`, and the current machine-readable traces are in `data/requirements_traceability.csv`.
- `workzenX-research/04_module_specifications/REMAINING_MODULE_SPECIFICATION_BACKLOG.md` opens with a Tranche 4 sentence, while a later section records 0 unstarted modules after Tranche 7.
- `workzenX-research/data/requirements_traceability.csv` has 443 workflow links and 335 named use-case links.

## Authoritative versus historical files

Authoritative current records:

- Canonical datasets in `workzenX-research/data/`
- Approved Phase 3 revised catalogs in `workzenX-research/03_product_taxonomy/`, excluding `first_draft/` and the earlier provisional filenames that the taxonomy README identifies as the prior review set
- Current module and submodule specifications
- Current workflow and use-case files whose identifiers appear in `workflows.csv` and `use_cases.csv`
- Current Phase 4 registers in `workzenX-research/04_module_specifications/` whose titles begin with the Phase 4 catalog and register names
- `RESEARCH_PROGRESS.md`, `CHANGELOG.md`, and the Phase 4 and Phase 5 review reports

Historical or superseded records, retained on purpose:

- `workzenX-research/03_product_taxonomy/first_draft/`
- Earlier provisional taxonomy filenames listed beside the revised catalogs
- `workzenX-research/00_governance/phase0_review/`
- Earlier sponsor review ZIP files and their manifests at the archive root
- Earlier tranche registers in `07_business_rules/` and `08_roles_and_permissions/`
- Earlier trace narrative `REQUIREMENT_FEATURE_WORKFLOW_USE_CASE_TRACEABILITY.md`

`AUDIT_FILE_MANIFEST.csv` marks each included file with an authority status.

## Recommended reading order

1. This README and `VALIDATION_RESULTS_PHASE0_TO_PHASE5_AUDIT.txt`.
2. Original mandate, approved mandate, multi-business addendum, and MBD decisions.
3. `RESEARCH_PROGRESS.md`, `CHANGELOG.md`, and `00_governance/DECISION_LOG.md`.
4. Phase 1 and Phase 2 limitation reports and the open gap register.
5. Canonical datasets for domains, modules, submodules, and features, then the crosswalk and seed reconciliation.
6. Specification catalog, one early module specification, and one later module specification.
7. Business-rule, acceptance, permission, and dependency registers.
8. Workflow catalog, one submodule workflow, one cross-module workflow, and one multi-business workflow.
9. Use-case catalog, one demonstration use case, and the coverage justifications.
10. Phase 4 completion assessment, content-quality assessment, and sponsor review package.
11. Re-run the validators and compare `AUDIT_FILE_MANIFEST.csv` hashes if the archive is copied.

## Packaging exclusions

The archive excludes `.git`, Python caches, and compiled Python files. No credential, secret key, or environment secret file was found in the workspace. The ZIP file itself is the deliverable and is not stored inside itself.
