# Proposed classification hierarchy

Status: Proposed. Not the final taxonomy. Not applied to pending decisions.

## Purpose

Separate functional hierarchy from commercial packaging, and prevent every capability from being labeled a sellable product.

## Functional hierarchy

| Level | Class | Definition | Example, illustrative only |
| --- | --- | --- | --- |
| 0 | Ecosystem | The complete workzenX product family and shared platform. | workzenX |
| 1 | Business domain | A business area that can contain multiple products or services. | Workforce Management |
| 2a | Commercial product suite | A marketable package of multiple functional modules sold together. | Hotel PMS suite |
| 2b | Standalone commercial product or module | A complete, independently sellable product with its own administration, configuration, and reporting. | Attendance Management |
| 2c | Dependent functional module | A coherent functional area that is not independently marketable without a parent product or suite. | Night Audit |
| 3 | Submodule | A distinct business-process area inside a module. | Attendance Capture |
| 4 | Feature | A user- or system-visible capability. | Mobile clock-in |
| 5 | Functional requirement | A testable statement of required behavior. | System records timestamp and configured location |
| 6 | Business rule | A policy, validation, calculation, approval, or exception rule. | Late clock-in creates an exception after grace period |

## Platform and packaging classes

These are not levels in the same stack. They are placement classes used with the hierarchy.

| Class | Definition |
| --- | --- |
| Shared platform service | Required by many products, not sold as a hospitality module. Example: authentication. |
| Optional extension or add-on | Extends a product and may be sold separately, but depends on a parent product. |
| External integration | Capability delivered by connecting to a third-party system. |
| Commercial package or bundle | A commercial offering that groups one or more suites, modules, or add-ons for sale. |

## Rules

1. Every capability has one canonical functional owner.
2. A capability may appear in many commercial packages.
3. Commercial packaging never duplicates the canonical specification.
4. Illustrative examples do not freeze taxonomy decisions.
5. Final product boundaries wait for market research and taxonomy review.
6. A dependent functional module may later be reclassified as standalone if evidence supports commercial independence. The reverse is also allowed.
7. Screens, reports, buttons, and single actions are not automatically features, modules, or products.

## Distinction that Phase 0 previously blurred

| Concept | Functional question | Commercial question |
| --- | --- | --- |
| Hotel PMS | Which capabilities belong together for property operations? | Is it sold as one suite, several modules, or both? |
| Room Management | Is it a coherent module with its own records and workflows? | Can it be sold alone, only inside a suite, or both? |
| Night Audit | Is it a process inside front-office or financial close? | Is it sellable alone? Usually no. |
| Authentication | Is it a shared service? | Is it a hospitality product? No. |

## Relationship to earlier placement classes

The earlier list remains directionally useful. This proposal replaces it if DEC-013 is amended.
