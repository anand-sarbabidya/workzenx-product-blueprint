# Combined tranche completion and validation report

Date: 2026-12-23
Status: Combined Hospitality Management and Restaurant Management tranche complete for stakeholder review.
Hierarchies, configurations, and differentiation remain provisional.

This tranche did not modify `workzenX-research/`. It did not change the deployed portal. It did not start technical architecture, application implementation, pricing, canonical reconciliation, or interactive HTML.

## Deliverables

1. [01_JUSTIFIED_COMPETITOR_SHORTLISTS.md](01_JUSTIFIED_COMPETITOR_SHORTLISTS.md)
2. [02_DEEP_COMPETITOR_ANALYSES.md](02_DEEP_COMPETITOR_ANALYSES.md)
3. [03_EVIDENCE_AND_REFERENCE_REGISTER.md](03_EVIDENCE_AND_REFERENCE_REGISTER.md)
4. [04_COMPARATIVE_OPERATIONAL_WORKFLOW_ANALYSIS.md](04_COMPARATIVE_OPERATIONAL_WORKFLOW_ANALYSIS.md)
5. [05_VALIDATED_BUSINESS_PROBLEM_REGISTER.md](05_VALIDATED_BUSINESS_PROBLEM_REGISTER.md)
6. [06_PROBLEM_TO_SOLUTION_AND_CUSTOMER_VALUE_MATRIX.md](06_PROBLEM_TO_SOLUTION_AND_CUSTOMER_VALUE_MATRIX.md)
7. [07_POTENTIAL_PRODUCT_DIFFERENTIATION_ASSESSMENT.md](07_POTENTIAL_PRODUCT_DIFFERENTIATION_ASSESSMENT.md)
8. [08_PROVISIONAL_HOSPITALITY_MANAGEMENT_HIERARCHY.md](08_PROVISIONAL_HOSPITALITY_MANAGEMENT_HIERARCHY.md)
9. [09_PROVISIONAL_RESTAURANT_MANAGEMENT_HIERARCHY.md](09_PROVISIONAL_RESTAURANT_MANAGEMENT_HIERARCHY.md)
10. [10_SHARED_MANAGEMENT_SYSTEM_AND_REUSABLE_MODULE_ASSESSMENT.md](10_SHARED_MANAGEMENT_SYSTEM_AND_REUSABLE_MODULE_ASSESSMENT.md)
11. [11_STANDALONE_AND_INTEGRATED_CONFIGURATION_ASSESSMENT.md](11_STANDALONE_AND_INTEGRATED_CONFIGURATION_ASSESSMENT.md)
12. [12_CROSS_MODULE_DEPENDENCY_AND_DATA_OWNERSHIP_MAP.md](12_CROSS_MODULE_DEPENDENCY_AND_DATA_OWNERSHIP_MAP.md)
13. [13_END_TO_END_OPERATIONAL_SCENARIO_CATALOG.md](13_END_TO_END_OPERATIONAL_SCENARIO_CATALOG.md)
14. [14_PROPOSED_INTERACTIVE_DEMONSTRATION_CATALOG.md](14_PROPOSED_INTERACTIVE_DEMONSTRATION_CATALOG.md)
15. [15_RESEARCH_LIMITATIONS_AND_UNRESOLVED_STAKEHOLDER_DECISIONS.md](15_RESEARCH_LIMITATIONS_AND_UNRESOLVED_STAKEHOLDER_DECISIONS.md)
16. This report

Consolidated strategy: [00_CONSOLIDATED_CROSS_INDUSTRY_STRATEGY.md](00_CONSOLIDATED_CROSS_INDUSTRY_STRATEGY.md)

## Management summary

### Shortlists

Hospitality primary: OPERA Cloud, Cloudbeds, Mews, ALICE, Flexkeeping.
Restaurant primary: Toast, Square for Restaurants, Simphony Cloud, SevenRooms, Restaurant365, MarketMan.
The Phase 0–5 catalog was the discovery pool. No new catalog records were created.

### Most important verified operating problems

After challenge, the problems that still justify a workzenX response are coordination rules:

1. Room sellability, occupancy, cleanliness, and restriction are different states.
2. An arriving guest can face a room that is not ready. Products already queue, warn, block, or allow continuation under different rules.
3. Checkout and some external housekeeping completions do not by themselves make a room ready.
4. A local channel change can still need an external update.
5. A hotel restaurant can charge a folio only for an eligible in-house guest, and assignment is not the charge.
6. Restaurant hold, send, void, and refund change stock, kitchen, and payment at different times.
7. Square close of day can exclude open checks and can be overridden.
8. Waste can be missed or recorded twice.

Seating and recipe depletion remain evidence-incomplete. Workforce leave overlap remains the accepted Stage 4 finding.

### Proposed workzenX responses

- Keep room states separate and honor the property’s readiness and restriction rules.
- Do not treat checkout, or an external ticket completion, as room release.
- Keep channel and delivery status pending until the external result is recorded.
- Post a room charge only after an eligible stay accepts the tender.
- Keep restaurant exception states aligned, record waste once, and show close overrides.
- Reuse Stage 4 workforce handoffs only when those modules are active.

### Strongest potential differentiators

No superiority is claimed. The review candidates are recorded readiness continuation, owning-record room release, visible close override, pending external status, and configurable module selection.

### Expected measurable customer value

- Arrivals that do not finish against an unmet required readiness rule without a recorded continuation.
- Rooms released only at the required ready state.
- Business dates not closed over unresolved required lodging items.
- Payment exceptions whose stock and payment result are recorded.
- Close records that show excluded checks and overrides.
- Waste recorded once.

No target values are set. No customer measurement was collected.

### Recommended later demonstrations

HM-DEM-001 through HM-DEM-006, RM-DEM-001 through RM-DEM-004, X-DEM-001, and X-DEM-002.

### Remaining uncertainties

See the limitations and decisions register. The decisions that most affect later design are check-in continuation, Out of Service sellability, inspection, close hard stops, restaurant close override, stock-consumption timing, waste ownership, and the open multi-business decisions.

## Manual semantic review

The important procedure pages were reopened on 2026-12-23 and compared with the conclusions.

| Claim reviewed | Source statement used | Review result |
| --- | --- | --- |
| Cloudbeds dirty room blocks check-in only when the rule requires it | Checklist article: required dirty-room check blocks check-in; warn can be bypassed; API and bulk check-in are outside the checklist | Kept. Not stated as an unconditional block. |
| Dirty rooms remain bookable in Cloudbeds | Room-conditions article: housekeeping status does not impact availability | Kept. |
| Whistle completion does not update Cloudbeds condition | Same article | Kept as a documented integration limit for that connection only. |
| OPERA can queue or prompt continuation | Queue article: prompt whether to continue or stop; finish after vacant and clean or inspected | Kept both statements. |
| OPERA Out of Service can remain sellable; Out of Order cannot | Housekeeping board | Kept. |
| OPERA Out of Order returns at end of day | Out of order article: through date returns during end of day; same-day status change removes the status earlier | Kept. Not treated as a proven unmet need. |
| OPERA end of day stops for due-outs, moves, and open folios | End of day article | Kept. |
| Cloudbeds night audit cannot be stopped | Night audit article | Kept. Close blockers were not claimed absent. |
| Toast Hold reduces item count before kitchen fire | Send, Stay, and Hold article | Kept. |
| Toast void does not itself refund | Void versus refund article | Kept. |
| Square close excludes open checks and can be overridden | Close of day article | Kept as a Square finding only. |
| Square recall may leave third-party Ready status | KDS article | Kept for that setting only. |
| Simphony assignment does not charge; No Post is excluded from room charge | Guest lookup and room charge articles | Kept. |
| MarketMan warns against double waste entry | Waste events article | Kept. |
| SevenRooms seating | Training manual only | Kept as partial. |
| Mews current procedures | Pages did not render | No new Mews claim added. |

## Validation

| Check | Result |
| --- | --- |
| Work remained inside the strategy workspace | Met |
| Research baseline preserved | Met. `workzenX-research/` has no diff. Stage 3 and Stage 4 files have no diff. |
| Workforce records preserved and not reopened | Met. Stage 3 and Stage 4 files were not edited. |
| Separate hospitality and restaurant tracks | Met |
| Shortlists justified from the catalog | Met |
| Market-standard functions not claimed as gaps | Met |
| Problem-to-solution records include the requested fields | Met |
| No new canonical modules | Met |
| Ten configurations assessed as functional examples | Met |
| Scenarios include the requested journey fields | Met |
| Prototype not built | Met |
| Later enterprise research not started | Met |
| Stop for stakeholder approval | Met |

## Review request

Please review the challenged problem classes, the proposed operating rules for room readiness, room release, restaurant close, and waste ownership, the provisional hierarchies, the ten configuration examples, and the open decisions. Later reconciliation, prototype work, and other enterprise research should wait for that review.
