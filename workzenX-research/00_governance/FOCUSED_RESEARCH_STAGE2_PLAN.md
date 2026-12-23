# Stage 2 plan: focused research and preliminary blueprint strategy

Date: 2026-12-23
Status: Proposed for stakeholder approval. Stage 3 has not started.
Depends on: [STAKEHOLDER_REFERENCE_ANALYSIS.md](STAKEHOLDER_REFERENCE_ANALYSIS.md)
Approval gate: Stage 3 starts only after explicit approval of this plan.

## Decision requested

Approve, amend, or reject:

1. The focused research questions and Workforce Management starting scope.
2. The competitor selection criteria and shortlist method.
3. The expected product outcomes for Stages 3 through 6.
4. The preliminary visual blueprint strategy.

Approval of this plan does not approve competitor findings, a revised functional hierarchy, the interactive prototype, architecture, pricing, or implementation.

## Why the research is being narrowed

The existing workspace already contains Phase 0–5 discovery, a functional baseline of 59 modules, 197 draft workflows, and 99 draft use cases. Phase 2 competitor coverage remains partial. Workforce, local tax, privacy depth, and several documentation gaps remain open, including GAP-0018 through GAP-0021.

The product-direction review asks for a more specific method. The useful question is which customer problems relevant market leaders address, where reliable evidence shows a limitation or opportunity, and what workzenX should propose. A larger feature list is not the goal.

The earlier documents remain preserved and may be used as references. They are not discarded, and they are not treated as completed focused research.

## Research questions

1. Which workforce problems are material for the target customers, especially attendance, scheduling, leave, task assignment, approval, and handover across more than one location or business unit?
2. How do relevant market leaders and specialist products handle those problems in their systems, modules, workflows, and configuration?
3. Where does reliable evidence show a limitation, a gap, or a repeated customer difficulty?
4. Which workzenX capability could address a verified problem, and what customer value should be checked?
5. Which shared workforce capabilities should be researched before hotel, restaurant, and other industry workflows?
6. Which existing baseline modules, workflows, and unresolved decisions, including MBD-001 through MBD-010, does the focused evidence confirm, challenge, or leave open?

Industry research for hotel, restaurant, and other business types follows the Workforce Management findings. The later priority is set by those findings.

## Target customer for this pass

The first pass studies organizations that need configurable workforce operations, including a customer who may run more than one business type in one tenant. Hotel, restaurant, and software-company examples remain illustrative until research refines them.

Standalone Attendance Management and standalone Workforce Management are in scope because the product direction allows a customer to select only the functions required, subject to mandatory dependencies.

## Competitor selection criteria

A product is selected for focused study only when all of the following can be stated before deep analysis:

| Criterion | What must be true |
| --- | --- |
| Problem relevance | The product addresses a workforce problem named in the research questions. |
| Customer relevance | Its intended customer overlaps the target customer, or it sets a clear category standard for a standalone workforce module. |
| Market position | It is a recognized market leader or a specialist with material adoption, supported by a public source. A seed-list name alone is not enough. |
| Functional depth | Public material shows systems, modules, workflows, roles, or configuration, beyond a marketing feature list. |
| Evidence access | Official documentation, product pages, or other permitted sources can be retrieved. Inaccessible documentation is not evidence of absence. |
| Comparison value | The product can show an existing solution, a verified limitation, or a meaningful alternative approach. |
| Independence | Ownership and product identity are checked before two names are treated as separate competitors. |

Exclusion rules:

- Do not select a product only because it appeared in the earlier broad catalog.
- Do not treat the stakeholder reference HTML as a competitor.
- Do not infer a missing feature from silence in public documentation.
- Do not use review scores as the primary selection basis.
- Do not expand into unrelated industries during the Workforce Management pass.

## Shortlist method

1. Start from the existing company and product registers as a discovery pool.
2. Apply the criteria above and record the reason for inclusion or exclusion.
3. Propose a short focused set for Workforce Management: market leaders for workforce management, attendance, and scheduling, plus specialist products where they change the comparison.
4. Add a hospitality or multi-location operator product only when it changes the workforce workflow comparison.
5. Present the shortlist with sources before deep analysis if the approved criteria do not uniquely determine the set.

The numerical discovery counts in the earlier mandate remain historical context. This pass is judged by problem coverage and evidence quality, not by adding companies.

## Method after approval

For each selected product:

1. Record the target customer and the problem the product addresses.
2. Examine systems, modules, workflows, roles, and configuration from permitted sources.
3. Separate source documents from evidence claims.
4. Validate the customer problem and any market gap against that evidence.
5. Draft a workzenX proposal only against a validated problem.
6. Trace the proposal to expected customer value: time saved, manual work reduced, or approval made clearer, where those outcomes can be checked.

Each important conclusion keeps company, product, source, claim, and the affected workzenX feature or workflow. Verified competitor behavior, proposed workzenX behavior, and unverified hypotheses stay labeled separately.

## Expected product outcomes

Stage 3 and Stage 4, after this approval, should produce:

- A prioritized competitor analysis for the approved shortlist.
- A register of validated business problems.
- A market-gap register tied to evidence.
- A problem-to-solution and customer-value matrix.
- A clear statement of what remains unverified.

Stage 5 and Stage 6, after those findings are reviewed, should produce:

- A reconciled configurable product blueprint.
- A revised module and submodule hierarchy, if the evidence requires a change.
- Core operational scenarios and workflow definitions.
- The customer journey from solution selection through daily operation.
- The visual prototype plan for the second approval gate.

The existing functional baseline stays the starting point for reconciliation. This plan does not approve changes to that baseline.

## Preliminary visual blueprint strategy

The later prototype, if authorized at Stage 7, will be an original workzenX demonstration. It will use the reconciled research outputs. It will not reuse the stakeholder reference design, sample data, or workflows.

The preliminary structure follows the requested conceptual areas, and the exact navigation will be adjusted after research:

1. Product ecosystem, with product hierarchy, organizational hierarchy, and permission hierarchy shown separately.
2. Management Solution Builder, showing selected functions, mandatory dependencies, optional functions, and unavailable functions.
3. Business workspace examples for restaurant, hotel, software company, standalone workforce, standalone attendance, and a multi-business tenant, refined by research.
4. Role perspectives for the approved actor set, without mixing entitlement, activation, and permission.
5. End-to-end scenario simulation for the prioritized workflows, including failure and recovery.
6. Cross-module and external exchange, described as functional behavior.
7. Research traceability, opened on demand.
8. Developer and QA records, opened on demand.

Presentation rules for that later work:

- Original workzenX identity, consistent with the existing product-direction deck rather than the reference HTML.
- A first screen that explains the product, the user, and the next action, without exposing the full feature inventory.
- Visual scenarios over long catalogs.
- Fictional demonstration data.
- Desktop and mobile layouts.
- A visible statement that the prototype is not the production application.

Stage 2 does not build that prototype.

## Out of scope until later approval

- Stage 3 focused competitor research.
- Stage 7 interactive prototype.
- Changes to Phase 0–5 records, the deployed workflow portal, or the product-direction deck.
- Application architecture, database schema, API design, pricing, and implementation.

## Stop

Work stops here for stakeholder approval. Stage 3 will not begin until that approval is recorded.
