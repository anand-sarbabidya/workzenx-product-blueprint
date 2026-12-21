# Research methodology

Date: 2026-12-21
Status: Proposed Phase 0 methodology. Binding after approval.

## 1. Purpose

This methodology governs how workzenX research is discovered, evidenced, classified, specified, and audited. It applies to every later phase.

## 2. Research questions

The research must answer the mandate questions on systems in use, vendors, products, capabilities, workflows, roles, rules, regional differences, market gaps, standalone modules, shared services, and overlaps.

Each answer is labeled as a finding, an inference, or a workzenX proposal.

## 3. Source priority

Use sources in this order:

1. Official product documentation and help centers.
2. Official product websites and feature descriptions.
3. Official API and integration documentation.
4. Official manuals and implementation guides.
5. Official demonstrations, webinars, and training materials.
6. Release notes and changelogs.
7. Hospitality standards and professional organizations.
8. Credible industry research.
9. Independent review platforms.
10. Customer reviews, case studies, and practitioner discussion.

A lower-priority source may discover a lead. It does not outrank a higher-priority source on the same fact.

## 4. Evidence record

Every significant finding records:

- Source ID
- Company name
- Product name
- Source title
- Exact URL
- Source type
- Publication or update date, if available
- Access date
- Relevant module or feature
- Evidence summary
- Confidence level
- Verification status

If a page cannot be retrieved, the source record still exists, with the limitation stated.

## 5. Verification statuses

| Status | Use when |
| --- | --- |
| VERIFIED | A reliable source directly supports the finding. |
| PARTIALLY VERIFIED | Reliable evidence supports part of the finding, and a material detail is missing. |
| INFERRED | The finding is a reasoned derivation from documented capabilities, and the derivation is stated. |
| PROPOSED | The statement is a workzenX recommendation. |
| UNVERIFIED | Evidence is insufficient. |

Additional documentation status for competitor comparison:

| Status | Use when |
| --- | --- |
| Native | The product documentation shows the capability in that product. |
| Available through integration | Documentation shows the capability through a named integration. |
| Available through an additional product | Documentation shows the capability in a separately named product. |
| Limited or partial support | Documentation shows a constrained form of the capability. |
| Explicitly unsupported | A reliable source states that the capability is unsupported. |
| Not publicly documented | Reviewed public sources do not confirm presence or absence. |
| Not applicable | The capability does not apply to that product class. |

Do not convert `Not publicly documented` into `Explicitly unsupported`.

## 6. Confidence

| Confidence | Meaning |
| --- | --- |
| High | Official primary source, specific, and current enough for the claim. |
| Medium | Official but general, or a strong secondary source that still needs primary confirmation. |
| Low | Indirect, dated, promotional, or opinion-based. |

Confidence and verification status are separate. A vendor homepage claim can be high confidence as a vendor claim and still only partially verified as an implemented capability.

## 7. Claim types

Every narrative claim is one of:

- Vendor claim
- Independently documented capability
- Customer or practitioner opinion
- Research inference
- workzenX proposal

These types are not merged into one sentence without labels.

## 8. What must not be done

- Do not fabricate sources, URLs, features, prices, workflows, statistics, or limitations.
- Do not treat pretrained recollection as evidence.
- Do not pad company, product, or feature counts.
- Do not count related brands as independent competitors without recording ownership.
- Do not overwrite a verified finding without a changelog reason.
- Do not start a later phase early to make the workspace look fuller.

## 9. Retrieval procedure

1. Search for the official source.
2. Fetch the page.
3. If the page is blocked, thin, or script-rendered, try an alternate official URL, a downloadable document, or browser retrieval.
4. Record the excerpt that supports the finding.
5. If retrieval fails, record the limitation.

Search snippets may locate a source. A VERIFIED capability claim requires the retrieved source, not the snippet alone.

## 10. Regional method

Regional research separates:

- Globally applicable functionality
- Pattern-level requirements, such as clearance e-invoicing or police guest registration
- Jurisdiction-specific rules

For each pattern, later phases name representative jurisdictions across North America, Europe, Asia-Pacific, South Asia, the Middle East, Africa, and Latin America. Countries not yet verified remain gaps. The research does not claim that an unverified country has the same rule as a neighbor.

## 11. Classification method

Apply [00_governance/CLASSIFICATION_RISKS.md](00_governance/CLASSIFICATION_RISKS.md) before creating the taxonomy.

Where a capability could sit in more than one module, assign one canonical owner and cross-reference it.

## 12. Specification method

Module and submodule documents follow the templates. A section that does not apply is retained and marked not applicable, with a reason. A missing section means the document is incomplete.

Requirements use stable identifiers and trace to sources, features, workflows, use cases, and acceptance criteria.

## 13. Workflow method

Each workflow includes the mandated fields, numbered steps, actors, system behavior, decisions, exceptions, and audit trail.

Diagrams required:

1. Textual steps.
2. Mermaid flowchart.
3. Role-based process diagram. Use a Mermaid swimlane if the renderer supports it. Otherwise use a Mermaid flowchart with one subgraph per actor, and keep the step numbers identical to the text.
4. State diagram where a record has a lifecycle.
5. Sequence diagram for complex cross-module interaction.

A happy-path diagram alone is insufficient when the process has approvals, decisions, exceptions, or multiple actors.

Diagram step numbers must match the textual steps. A diagram that contradicts the text is a defect.

## 14. Use-case method

Use cases follow the mandated field list. Acceptance criteria use Given-When-Then where that form fits. The number of use cases follows functional scope. There is no fixed quota per module.

## 15. Standalone test

A module is a credible standalone product only if the research can show:

- Minimum shared services
- How required master data is created or imported
- How configuration and administration work without other workzenX modules
- Which gaps can be filled by manual entry or a third-party system
- Which operational reports the module can produce alone
- Which workflows degrade, and how the user is told

Commercial modularity does not decide technical deployment.

## 16. Canonical data rule

Structured CSV files own identifiers and relationships. Markdown owns explanation. If they disagree, the discrepancy is a defect and is corrected in both places, with a changelog note if a verified finding changes.

## 17. Batch rule

Each batch has one owner, a source set, an output set, and a consolidation step. Two batches do not edit the same canonical profile at the same time.

## 18. Quality checks after each major batch

- Identifiers are unique and well formed.
- CSV headers match the schema.
- Source IDs cited in profiles exist.
- Relative links resolve.
- Verification statuses use the allowed values.
- Progress counts match the datasets.
- The next task is updated.

## 19. Saturation

Each discovery pass appends [data/saturation_log.csv](data/saturation_log.csv) with new categories, companies, products, and capability classes. The audit reports those counts and the remaining uncertainty.

## 20. Language and dates

Deliverables are written in English unless a decision changes that. Access dates use ISO dates. Times reported to the sponsor use Asia/Dhaka when a time of day is relevant.

## 21. Out of scope for this research stage

- Application implementation
- UI design
- Final technology selection
- Final commercial prices
- Legal advice. Regulatory notes are research inputs for later product decisions, not legal opinions.
