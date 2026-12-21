# Phase 1 coverage and completeness audit

Date: 2026-12-21
Canonical dashboard: [coverage_dimensions.csv](../data/coverage_dimensions.csv)

All counts below were calculated from canonical datasets.

## Coverage dashboard

| Measure | Count | Counting rule |
| --- | --- | --- |
| Software categories | 56 | Category records |
| Hospitality-specific categories | 19 | hospitality_vs_horizontal = hospitality_specific |
| Hybrid categories | 23 | hospitality_vs_horizontal = hybrid |
| Horizontal categories | 14 | hospitality_vs_horizontal = horizontal |
| Customer segments | 44 | Segment records |
| Operating models | 37 | Operating-model records |
| Representative jurisdictions | 20 | Jurisdiction records; not equal legal coverage |
| Regional requirement patterns | 43 | Requirement records |
| Localization requirements | 14 | Localization records |
| Company records | 145 | Company identifiers; not independent competitors |
| Confirmed legal names | 62 | Non-blank legal_name |
| Headquarters country recorded | 27 | Non-blank hq_country |
| Corporate-group records | 23 | Group register rows |
| Verified independent corporate groups | 0 | No examined source established an unowned independent group |
| Ultimate ownership unresolved | 127 | ownership_status = ultimate_ownership_unresolved |
| Product records | 249 | All product identifiers |
| Current product records | 247 | product_status = current |
| Retired product records | 1 | PR-0034 |
| Transitional product records | 1 | PR-0225 |
| VERIFIED companies | 72 | Discovery verification |
| PARTIALLY VERIFIED companies | 73 | Discovery verification |
| VERIFIED current products | 109 | Current products only |
| PARTIALLY VERIFIED current products | 138 | Current products only |
| Original seeds reconciled | 110 | Every seed has a disposition |
| Research sources | 345 | record_purpose = research |
| Tool-assessment sources | 8 | record_purpose = tool_assessment |
| Evidence claims | 211 | Claim records |
| Discovery passes recorded | 16 | saturation_log rows |
| Open research gaps | 23 | status = open |

Company, operating-vendor, corporate-group, brand, and product counts are different measures and are not interchangeable.

## Completeness

A populated dataset, a written report, or a passing validator does not prove substantive research completeness. Global market saturation is not declared. Phase 1 remains incomplete pending independent review and sponsor decision. See [PHASE1_MANDATE_COVERAGE_ASSESSMENT.md](PHASE1_MANDATE_COVERAGE_ASSESSMENT.md).
