# Proposed saturation and coverage methodology

Status: Proposed. Not applied until approved.

## Principle

Numerical company and product targets are minimum planning targets. They are not stopping conditions and not completeness proofs.

Discovery continues while genuinely new in-scope categories, capability classes, workflow classes, or unresolved research gaps remain. The research never claims absolute exhaustiveness.

## Coverage dimensions

Track and report these dimensions separately.

| Dimension | What is measured | Incomplete if |
| --- | --- | --- |
| Breadth of market coverage | Categories, regions, customer segments, operating models, and discovered vendors | Seed lists were only copied, or major category classes remain unexamined |
| Depth of product investigation | Completeness of company and product profiles, official-source coverage, and ownership reconciliation | Products are named without profile fields or sources |
| Functional capability coverage | Domains, modules, submodules, features, and placement classes | Capabilities are listed without ownership or requirements |
| Workflow coverage | Module, submodule, alternative, exception, and cross-module workflows | Happy paths exist without decisions, exceptions, or actors |
| Use-case coverage | Formal use cases across normal, admin, approval, exception, negative, integration, and standalone scenarios | Features have no use cases or acceptance criteria |
| Evidence quality | Share of VERIFIED, PARTIALLY VERIFIED, INFERRED, UNVERIFIED, and inaccessible sources | Counts rise while verification quality falls |
| Regional coverage | Pattern packs and named jurisdictions across required regions | One region is treated as global, or uncovered countries are hidden |

## Discovery passes

Each discovery pass records:

- Pass ID and date
- New software categories
- New companies
- New products
- New capability classes
- New workflow classes
- New research gaps closed and opened
- Evidence-quality shift
- Regions or patterns newly covered
- Whether the finds were hospitality-specific, cross-industry for standalone modules, or platform-related

## Saturation signals

Saturation is approached only when, across successive passes:

1. No new in-scope software category class is found.
2. No new capability class is found.
3. New vendors are mostly duplicates, rebrands, or ownership variants already recorded.
4. New findings do not create material workflow or requirement gaps.
5. Residual gaps are explicit, owned, and not hiding unexamined categories.

Any one of these alone is insufficient.

## Anti-patterns

- Stopping because 100 companies or 150 products were reached.
- Adding irrelevant vendors to meet a count.
- Counting related brands as independent competitors.
- Declaring completeness from a feature list without workflows and use cases.
- Treating review-site rankings as capability verification.
- Treating one country’s rules as global.

## Proposed schema impact

If approved, expand `saturation_log.csv` beyond category, company, product, and capability-class counts to include the dimensions above. Until approved, the current schema remains unchanged.
