# End-of-batch report — Phase 1 Batch B-1.5

Date: 2026-12-21 (Asia/Dhaka reporting)  
Batch status: **Complete**  
Phase 1 overall: **Incomplete**  
Authorization boundary respected: B-1.6 ownership reconciliation, B-1.7, Phase 2 profiling, capability extraction, taxonomy finalization, specifications, architecture, and implementation were not started.

## B-1.4 acceptance and traceability correction

- The sponsor accepted Batch B-1.4 as provisional research input.
- Regional coverage, the jurisdiction register, regional requirement patterns, localization requirements, applicability mappings, discovery leads, and documentation deliverables remain provisional.
- All 22 unresolved research gaps and their future assignments were retained.
- Acceptance does not establish legal or regulatory compliance, waive unresolved requirements, or confirm universal jurisdiction coverage.
- Claims `CLM-000038` through `CLM-000047` are linked to regional requirements through `data/claim_regional_requirements.csv`. Free-text notes are not the permanent traceability method. Functional requirements were not created to satisfy the validator. Batch B-1.4 research was not reopened.

## 1. Research objective covered

Evidence-based discovery of relevant global software companies and products across hospitality software and associated horizontal enterprise markets. The batch establishes a company and product registry for later Phase 2 research. It does not profile competitors or specify workzenX modules.

## 2. Counts

| Measure | Count |
| --- | --- |
| Company records | 125 |
| VERIFIED company records | 52 |
| PARTIALLY VERIFIED company records | 73 |
| Provisional corporate-group count | 125, ownership unreconciled |
| Distinct current product records | 223 |
| Retired product records retained | 1 (`PR-0034`) |
| VERIFIED current product records | 84 |
| PARTIALLY VERIFIED current product records | 139 |
| Software categories represented | 56 of 56 |
| Categories with fewer than two mapped current products | 20 |
| Headquarters country verified | 24 of 125 |
| Original seeds reviewed | 110 |
| Seeds not yet verified | 5 |

The provisional corporate-group count equals the company-record count only as a working figure. It is not an independent-competitor census. Related brands were not counted as separate companies. Unreconciled parents may later collapse records.

`PR-0034` DJUBO Mobile App was retired from the current-product count after re-examination showed it is a mobile client of DJUBO PMS. The identifier is retained.

## 3. Category coverage

All 56 current software categories have at least one mapped current product. No category has zero mapped products.

Categories with only one mapped current product, treated as insufficient for later comparison:

`CAT-004`, `CAT-008`, `CAT-014`, `CAT-018`, `CAT-023`, `CAT-024`, `CAT-025`, `CAT-026`, `CAT-027`, `CAT-030`, `CAT-034`, `CAT-048`, `CAT-049`, `CAT-050`, `CAT-051`, `CAT-052`, `CAT-053`, `CAT-054`, `CAT-055`, `CAT-056`.

Traditional hotel PMS is not the only researched category. Underrepresented categories received a dedicated discovery pass. Single-product categories remain discovery gaps. No equal provider quota was imposed.

Category assignment is a discovery mapping. It is not a finalized workzenX module.

## 4. Regional coverage

Regions investigated: North America, Europe, Asia-Pacific, South Asia, Middle East, Africa, and Latin America.

Headquarters was verified for 24 company records: Bangladesh 3, United States 3, South Africa 3, Singapore 2, United Arab Emirates 2, China 2, and one each for India, Japan, Australia, Switzerland, Ireland, Brazil, Argentina, Mexico, and Chile. Headquarters is blank on the other 101 records.

Bangladesh providers examined include FLEX, bedsKey, NICE, BookingOS, and LodgeOS. bedsKey’s examined footer names a Singapore legal entity.

Portuguese, Spanish, and Chinese official pages were examined where retrieval succeeded. Translation was researcher reading, not certified translation. Shiji China and GreenCloud pages timed out and were not retried. Japanese-language Tap pages were not fully examined.

`GAP-0007`, `GAP-0008`, and `GAP-0021` remain open.

## 5. Hospitality-specific and horizontal coverage

Current product positioning:

- Hospitality-specific: 145
- Horizontal: 45
- Hybrid: 33

Horizontal providers were included where they define capabilities relevant to independently marketable workzenX products, including HR, payroll, time tracking, work management, accounting, ERP, CRM, CMMS, identity, and integration.

This classification does not decide which products workzenX will build.

## 6. Original seed reconciliation

All 110 seeds in original mandate sections 5.1 through 5.8 received a disposition.

| Disposition | Count |
| --- | --- |
| Discovered and included | 85 |
| Related brand or subsidiary | 11 |
| Included under its current name | 6 |
| Rebranded product | 3 |
| Not yet verified | 5 |

Seeds still not verified:

- Optii Solutions: official site dropped the connection and was not retried.
- Homebase: official site timed out and was not retried.
- ClickUp: official site timed out and was not retried.
- BirchStreet Systems: official site timed out and was not retried.
- Oracle MICROS: examined Oracle pages named Simphony. The MICROS name was not stated in the examined page text.

SynXis was recorded from the examined Aven Hospitality page, not as an Amadeus product. HotSOS and Delphi were recorded as Amadeus Hospitality products.

## 7. Evidence quality

Official company and product pages were fetched and examined on 2026-12-21. Search snippets identified leads only and were not used as verification.

Customer counts, analyst rankings, and market-leadership statements on vendor pages were not adopted as findings.

Weaker records remain partially verified where legal name, headquarters, or ownership was not stated. Ownership findings remain provisional until Batch B-1.6.

No company identity, market position, ownership relationship, geographical coverage, or customer number was invented.

## 8. Discovery passes

Passes `PASS-0008` through `PASS-0014` are recorded. Saturation is not declared. Numerical minima were exceeded. Five seeds, twenty single-product categories, and many unexamined countries remain incomplete.

## 9. Ownership uncertainties

Preliminary leads `OWN-0001` through `OWN-0029` are recorded for Batch B-1.6. They include rebrands, related brands, and unresolved parent relationships such as Yanolja, Planet, Access Hospitality, SiteMinder, Actabl, Mews, Shiji, SafetyCulture, Lighthouse, Agilysys, Duetto, RateGain, Oracle, Block, DoorDash, Booking Holdings, Atlassian, Meituan, Ctrip, Tap affiliates, Aven Hospitality, Xplor, ASSA ABLOY, Flywire, and Salesforce.

These leads are not reconciled ownership findings.

## 10. Deliverables

1. Global company and product discovery report — [B1_5_GLOBAL_COMPANY_AND_PRODUCT_DISCOVERY_REPORT.md](../01_industry_research/B1_5_GLOBAL_COMPANY_AND_PRODUCT_DISCOVERY_REPORT.md)
2. Company registry — [B1_5_COMPANY_REGISTRY.md](../01_industry_research/B1_5_COMPANY_REGISTRY.md) and [companies.csv](../data/companies.csv)
3. Product registry — [B1_5_PRODUCT_REGISTRY.md](../01_industry_research/B1_5_PRODUCT_REGISTRY.md) and [products.csv](../data/products.csv)
4. Company-to-product relationship inventory — [B1_5_COMPANY_PRODUCT_RELATIONSHIPS.md](../01_industry_research/B1_5_COMPANY_PRODUCT_RELATIONSHIPS.md)
5. Product-to-software-category mapping — [B1_5_PRODUCT_CATEGORY_MAPPING.md](../01_industry_research/B1_5_PRODUCT_CATEGORY_MAPPING.md)
6. Category-level competitor coverage report — [B1_5_CATEGORY_COVERAGE.md](../01_industry_research/B1_5_CATEGORY_COVERAGE.md)
7. Regional company and product coverage report — [B1_5_REGIONAL_COVERAGE.md](../01_industry_research/B1_5_REGIONAL_COVERAGE.md)
8. Hospitality-specific versus horizontal classification — [B1_5_HOSPITALITY_VS_HORIZONTAL.md](../01_industry_research/B1_5_HOSPITALITY_VS_HORIZONTAL.md)
9. Original discovery seed reconciliation — [B1_5_SEED_RECONCILIATION.md](../01_industry_research/B1_5_SEED_RECONCILIATION.md)
10. Preliminary ownership leads — [B1_5_OWNERSHIP_LEADS.md](../01_industry_research/B1_5_OWNERSHIP_LEADS.md)
11. Underrepresented category and discovery gap analysis — [B1_5_UNDERREPRESENTED_CATEGORIES_AND_GAPS.md](../01_industry_research/B1_5_UNDERREPRESENTED_CATEGORIES_AND_GAPS.md)
12. Discovery-pass and saturation records — [B1_5_DISCOVERY_PASSES.md](../01_industry_research/B1_5_DISCOVERY_PASSES.md)
13. Updated source and evidence registries
14. Updated research gap register; all 22 gaps remain open
15. Updated master index, progress tracker, batch register, and changelog
16. This end-of-batch report

Counting rules are in [B1_5_COUNTING_RULES.md](../01_industry_research/B1_5_COUNTING_RULES.md).

## 11. Remaining gaps

All 22 gaps remain open. None was marked sponsor-accepted in this batch.

`GAP-0009` through `GAP-0012` remain open because company discovery did not collect the buyer, hostel-manual, outsourcing, or centralization evidence those gaps require.

`GAP-0022` still requires specialist verification before any compliance claim.

## 12. Recommended scope for Batch B-1.6

If authorized, Batch B-1.6 should reconcile ownership, acquisitions, rebrands, and duplicates only:

- Review the preliminary ownership leads
- Collapse or confirm parent, subsidiary, and brand relationships without inflating independent competitor counts
- Preserve alternative and former names
- Not begin detailed competitor profiling, capability extraction, taxonomy finalization, or implementation

Unverified seeds and single-product categories remain later discovery residuals. They are not closed by ownership reconciliation.

## 13. Validation commands and results

Executed from `workzenX-research/` on 2026-12-21.

An earlier immediate-validation run failed only because this end-of-batch report had not yet been written, leaving broken links in `RESEARCH_PROGRESS.md` and `reports/README.md`. Fixture tests passed on that run. The report was then written and validation was rerun.

```bash
python3 16_validation_and_audits/validate_workspace.py --phase immediate
python3 16_validation_and_audits/tests/run_fixture_tests.py
```

```text
VALIDATION PASSED (immediate)
FIXTURE TESTS PASSED
```

Both commands exited 0.
