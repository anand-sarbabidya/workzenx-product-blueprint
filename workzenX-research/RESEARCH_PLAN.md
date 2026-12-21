# Research plan

Date: 2026-12-21
Status: Phase 0 plan for sponsor review
Next gate: Explicit approval before Phase 1

## 1. Objective

Build an evidence-based functional knowledge base for workzenX. The knowledge base must support later requirements, architecture, design, testing, and commercialization.

Phase 0 establishes how that work will be done. It does not perform the market study.

## 2. Product principle under study

Every major module should be a complete commercial product on its own and a participant in the workzenX ecosystem. Customers may buy one module, several modules, an industry bundle, or the full suite.

The research will classify each capability as hospitality-specific, industry-agnostic, shared platform, independently marketable, dependent, optional, or externally integrated.

## 3. Scope

In scope:

- Lodging and hospitality operating businesses named in the mandate
- Global regions named in the mandate
- Hospitality software and the adjacent categories needed to understand hotel operations, workforce, finance, distribution, guest experience, and enterprise control
- Functional requirements, workflows, use cases, roles, data ownership, integrations, packaging, and prioritization

Out of scope for this stage:

- Software implementation
- Screen design
- Technology-stack selection
- Final price setting

Proposed scope refinements are in [00_governance/APPROVAL_REQUEST.md](00_governance/APPROVAL_REQUEST.md). They add dimensions and measurement rules. They do not remove mandated coverage.

## 4. Improvements proposed without reducing scope

1. Add operating-model research: owner, brand, franchisee, and management company.
2. Add inventory models beyond the single hotel room.
3. Add fiscal, folio, commission, and owner-reporting processes.
4. Add regulated interfaces: guest registration, fiscal devices, payments, locks, and outlet posting.
5. Add standards, regional packs, and interface patterns as first-class research folders.
6. Fix classification criteria before any taxonomy.
7. Require placement classes so platform services are not mistaken for products.
8. Measure regional coverage by pattern and named jurisdiction, with explicit gaps.
9. Keep review-site opinion separate from verified capability evidence.
10. Validate identifiers, links, and datasets after each major batch.
11. Record saturation by discovery pass.

Details: [00_governance/MISSING_DIMENSIONS.md](00_governance/MISSING_DIMENSIONS.md) and [00_governance/MANDATE_ANALYSIS.md](00_governance/MANDATE_ANALYSIS.md).

## 5. Workspace structure

The mandated folders are retained. Phase 0 proposes these additions:

- `00_governance/` for decisions, approvals, identifiers, and phase controls
- `templates/` for document templates
- `schemas/` for dataset schemas
- `17_standards_and_regulations/`
- `18_regional_requirements/`
- `19_interface_patterns/`
- Extra control files: `GLOSSARY.md`, batch register, decision datasets

The proposed structure is already created so it can be reviewed in place. If a proposed folder is rejected, it can be removed before Phase 1. No research findings have been filed in those folders yet.

## 6. Evidence and quality

The binding rules are in [RESEARCH_METHODOLOGY.md](RESEARCH_METHODOLOGY.md).

Tool access was checked on 2026-12-21. Search and official-document retrieval work for several primary sources. Some review sites block direct retrieval. Some standards pages return thin text. Those limits are recorded in [00_governance/TOOL_CAPABILITY_ASSESSMENT.md](00_governance/TOOL_CAPABILITY_ASSESSMENT.md).

## 7. Execution strategy

Work proceeds in the mandated phases. Each phase is split into batches. A batch ends by updating datasets, profiles or notes, the progress file, and the changelog.

```mermaid
flowchart TD
  P0[Phase 0 planning] --> Gate{Sponsor approval}
  Gate -->|Approved| P1[Phase 1 industry discovery]
  Gate -->|Changes requested| P0
  P1 --> P2[Phase 2 competitor research]
  P2 --> P3[Phase 3 taxonomy]
  P3 --> TaxGate{Taxonomy review}
  TaxGate -->|Approved| P4[Phase 4 specifications]
  TaxGate -->|Changes requested| P3
  P4 --> P5[Phase 5 workflows and use cases]
  P5 --> P6[Phase 6 standalone and integration analysis]
  P6 --> P7[Phase 7 gaps packaging and roadmap]
  P7 --> P8[Phase 8 validation and audit]
```

Phase 3 has an extra review gate because later specifications depend on canonical ownership.

## 8. Batch structure

Full assignment rules are in [00_governance/BATCH_REGISTER.md](00_governance/BATCH_REGISTER.md).

### Phase 1

| Batch | Work | Output |
| --- | --- | --- |
| 1.1 | Standards, associations, and industry structure | Standards source pack and category leads |
| 1.2 | Software category discovery | Category register |
| 1.3 | Customer segments and operating models | Segment and operating-model notes |
| 1.4 | Regional difference patterns | Regional pattern register |
| 1.5 | Company and product discovery | Discovery rows in company and product datasets |
| 1.6 | Ownership and rebrand reconciliation | Parent-subsidiary notes |
| 1.7 | Landscape consolidation | Industry landscape report |

### Phase 2

Competitor batches are split by category so two workers do not profile the same company.

| Batch group | Category |
| --- | --- |
| 2.A | PMS and hospitality suites |
| 2.B | Operations, housekeeping, and maintenance |
| 2.C | HR, attendance, workforce, and payroll |
| 2.D | Task, workflow, and project tools |
| 2.E | Revenue, reservations, and distribution |
| 2.F | Accounting, procurement, inventory, and ERP |
| 2.G | Guest experience, CRM, and reputation |
| 2.H | Restaurant, POS, events, and ancillary services |
| 2.I | Newly discovered categories, including payments, locks, fiscal compliance, and benchmarking |
| 2.J | Feature-matrix consolidation |

Each company batch records official sources first. Review sites are used only after primary sources, and only as secondary opinion.

### Phase 3

| Batch | Work |
| --- | --- |
| 3.1 | Capability consolidation and duplicate removal |
| 3.2 | Canonical ownership and placement classes |
| 3.3 | Standalone candidate assessment at taxonomy level |
| 3.4 | Master hierarchy and sponsor review pack |

### Phases 4 and 5

Specification and workflow batches follow approved modules. A module batch includes its submodules, requirements, rules, roles, reports, workflows, and use cases. Cross-module workflows are a separate batch after the participating modules have drafts.

### Phases 6 to 8

Standalone scenarios, dependency matrices, gap analysis, packaging, roadmap, and the completeness audit each have their own batches. The audit corrects inconsistencies before the executive summary and product blueprint are written.

## 9. Effort and limitations

Effort is expressed as work units, not calendar duration.

| Work unit | Planning estimate | What drives the size |
| --- | --- | --- |
| Phase 1 batches | 7 batches | Category discovery, regional patterns, and ownership cleanup |
| Phase 2 company and product review | At least 100 companies and 150 products, if discovery supports those counts | Official documentation depth varies widely |
| Phase 2 category groups | At least 20 categories, plus newly discovered categories | Matrix consolidation across categories |
| Phase 3 | 4 batches | Ownership conflicts across guest, worker, money, task, and inventory records |
| Phases 4 and 5 | One specification batch per approved module, plus cross-module workflows | Submodule count, exception paths, and diagram consistency |
| Phases 6 to 8 | 3 phase groups | Matrix consistency, evidence audit, and gap closure |

These are planning ranges for sequencing. They are not a promise that discovery will stop at the numerical targets.

Likely limitations:

- Public documentation will be incomplete for some enterprise products.
- Prices will be missing for many vendors.
- Some review sites and manuals will be inaccessible.
- Country-level legal detail will be uneven.
- Customer reviews will be biased and incomplete.
- Product names and ownership will change during the research and must be dated.
- Absolute exhaustiveness is not achievable. The audit will report achieved coverage and residual gaps.

## 10. Decisions requiring approval

See [00_governance/APPROVAL_REQUEST.md](00_governance/APPROVAL_REQUEST.md).

## 11. Resume rule

Phase 1 starts only after explicit approval. The first task is Batch 1.1. The progress file must be updated before any later pause.
