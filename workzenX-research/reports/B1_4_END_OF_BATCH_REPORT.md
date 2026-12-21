# End-of-batch report — Phase 1 Batch B-1.4

Date: 2026-12-21 (Asia/Dhaka reporting)  
Batch status: **Complete**  
Phase 1 overall: **Incomplete**  
Authorization boundary respected: B-1.5, later Phase 1 batches, Phase 2 profiling, taxonomy finalization, specifications, architecture, and implementation were not started.

## B-1.3 acceptance confirmation

- Sponsor accepted Batch B-1.3.
- The reported discovery of 44 customer segments, 37 operating models, 56 software categories, 4,536 category relevance mappings, and associated deliverables is accepted for that batch.
- Acceptance does not waive unresolved requirements or establish exhaustive global coverage.
- The 4,536 relevance mappings retain their individual evidence status, rationale, and limitations. The populated matrix is not independent verification of every relationship.
- Discovered software categories, customer segments, operating models, and preliminary workzenX implications remain research entities rather than finalized product specifications.

## 1. Research objectives covered

Evidence-based research into regional and jurisdiction-specific differences affecting hospitality operations and candidate standalone workzenX products: functional requirements, business rules, configuration, localization, integrations, reporting, regulatory patterns, and commercial suitability.

Research used documented requirement patterns and named representative jurisdictions. Equal legal or regulatory coverage of every country is not claimed. Inclusion of Bangladesh or any other jurisdiction is not a commercial market-entry decision.

## 2. Coverage achieved

Regions covered:

- North America
- Europe
- Asia-Pacific
- South Asia, including Bangladesh
- Middle East
- Africa
- Latin America

Jurisdictions investigated: 20 register rows.

- United States federal, California, Canada, Puerto Rico
- United Kingdom, Spain, European Union instruments
- Japan, Australia, Singapore
- Bangladesh, India
- Saudi Arabia, United Arab Emirates, Dubai
- South Africa, Kenya
- Brazil, Mexico
- International reference instruments

Requirement patterns recorded: 43 regional requirement rows across 14 pattern names, plus 14 localization rows. `RPAT-013` was not used.

Applicability rows: 46. Statuses used: documented applicable, conditionally applicable, not applicable, and insufficient evidence. Applicability was not inferred from geographical proximity. A cartesian matrix was not generated.

Discovery leads: 12. `companies.csv` and `products.csv` remain empty.

Uncovered jurisdictions: most countries in every required region, including China, most EU Member States, most US states, other Indian jurisdictions, other Gulf jurisdictions, most African countries, and most Latin American countries. Uncovered countries are gaps.

## 3. Evidence quality

Stronger findings are tied to examined official statutes, tax pages, immigration pages, labour pages, or standards pages accessed on 2026-12-21.

Requirement-row verification status:

- VERIFIED: 27
- PARTIALLY VERIFIED: 13
- UNVERIFIED: 3

Weaker or incomplete evidence includes unofficial translations, FAQs that may be outdated, NCSL summaries, Saudi English guidance where Arabic governs, commencement questions, and rate tables or notifications that were not current enough to establish enacted rates.

No market-size statistic was invented. No compliance claim was made.

## 4. Key findings

- Lodging definitions differ by jurisdiction. Bangladesh uses a 10-bedroom hotel definition that includes named lodging forms. Japan, the United Kingdom, Spain, Kenya, Brazil, Australia, Singapore, and Puerto Rico use different statutory or tax definitions.
- There is no worldwide standard for official hotel classification, based on the examined 2015 UNWTO report.
- Guest-registration and retention duties differ among Bangladesh, India, Spain, Japan, and Saudi Arabia.
- Tax systems differ in kind. Long-stay treatment also differs. Current Bangladesh hotel VAT and current India hotel GST remain unresolved.
- Workforce rules differ. Bangladesh hours, US federal overtime, EU working-time minima, and a Mexico official FAQ are not one global policy.
- Privacy instruments differ in scope and commencement. Recording them is not a compliance claim.
- Localization needs include language, right-to-left text, time zones, currency precision, and jurisdiction-specific invoice or identity workflows. Address formats and measurement units remain insufficiently evidenced.
- Regional software-ecosystem findings are government and payment interface leads, not competitor profiles.

## 5. Deliverables checklist

1. Comprehensive regional requirement patterns research report — [B1_4_REGIONAL_REQUIREMENT_PATTERNS_REPORT.md](../18_regional_requirements/B1_4_REGIONAL_REQUIREMENT_PATTERNS_REPORT.md)
2. Representative jurisdiction coverage register — [B1_4_JURISDICTION_COVERAGE_REGISTER.md](../18_regional_requirements/B1_4_JURISDICTION_COVERAGE_REGISTER.md) and [jurisdiction_register.csv](../data/jurisdiction_register.csv)
3. Regional hospitality terminology and property classification analysis — [B1_4_TERMINOLOGY_AND_PROPERTY_CLASSIFICATION.md](../18_regional_requirements/B1_4_TERMINOLOGY_AND_PROPERTY_CLASSIFICATION.md)
4. Regional operational and business model comparison — [B1_4_OPERATIONAL_AND_BUSINESS_MODEL_COMPARISON.md](../18_regional_requirements/B1_4_OPERATIONAL_AND_BUSINESS_MODEL_COMPARISON.md)
5. Regional fiscal and financial requirement patterns — [B1_4_FISCAL_AND_FINANCIAL_PATTERNS.md](../18_regional_requirements/B1_4_FISCAL_AND_FINANCIAL_PATTERNS.md)
6. Regional workforce requirement patterns — [B1_4_WORKFORCE_REQUIREMENT_PATTERNS.md](../18_regional_requirements/B1_4_WORKFORCE_REQUIREMENT_PATTERNS.md)
7. Privacy, security, accessibility, and regulatory requirement patterns — [B1_4_PRIVACY_SECURITY_ACCESSIBILITY_PATTERNS.md](../18_regional_requirements/B1_4_PRIVACY_SECURITY_ACCESSIBILITY_PATTERNS.md)
8. Localization requirements inventory — [B1_4_LOCALIZATION_REQUIREMENTS_INVENTORY.md](../18_regional_requirements/B1_4_LOCALIZATION_REQUIREMENTS_INVENTORY.md)
9. Regional software ecosystem analysis — [B1_4_REGIONAL_SOFTWARE_ECOSYSTEM.md](../18_regional_requirements/B1_4_REGIONAL_SOFTWARE_ECOSYSTEM.md)
10. Regional applicability and category relevance matrix — [B1_4_APPLICABILITY_MATRIX.md](../18_regional_requirements/B1_4_APPLICABILITY_MATRIX.md) and [regional_applicability.csv](../data/regional_applicability.csv)
11. Provisional workzenX localization and configuration implications — [B1_4_PROVISIONAL_LOCALIZATION_IMPLICATIONS.md](../18_regional_requirements/B1_4_PROVISIONAL_LOCALIZATION_IMPLICATIONS.md)
12. Updated company and product discovery leads — [B1_4_DISCOVERY_LEADS.md](../18_regional_requirements/B1_4_DISCOVERY_LEADS.md)
13. Updated source, evidence, category, and research gap registries — [B1_4_REGISTRY_UPDATES.md](../18_regional_requirements/B1_4_REGISTRY_UPDATES.md)
14. Updated master index, progress tracker, batch register, and changelog
15. This end-of-batch report

## 6. Validation commands and results

Commands executed from `workzenX-research/`:

```bash
python3 16_validation_and_audits/validate_workspace.py --phase immediate
python3 16_validation_and_audits/tests/run_fixture_tests.py
```

Actual results are recorded in section 10.

## 7. Regulatory documentation limitations and unresolved gaps

Open gaps retained:

- `GAP-0001` through `GAP-0014` remain open
- `GAP-0005`: UN Tourism primary site returned HTTP 403; alternate official PDF used
- `GAP-0007`: regional category depth incomplete; company discovery deferred to B-1.5
- `GAP-0014`: jurisdictional lodging definitions advanced but not exhaustive

Gaps added:

- `GAP-0015` Bangladesh current hotel VAT
- `GAP-0016` India enacted hotel GST
- `GAP-0017` Dubai and other subnational lodging fees
- `GAP-0018` workforce leave, holidays, biometric attendance, and contractors
- `GAP-0019` local lodging-tax inventories
- `GAP-0020` data residency, transfer, and retention
- `GAP-0021` China and other non-English hospitality software ecosystems
- `GAP-0022` specialist legal and regulatory verification before any compliance claim

Required future specialist verification includes tax rates and notifications, employment coverage, privacy commencement and transfer rules, guest-reporting regulations, and any later compliance statement. `GAP-0022` requires sponsor approval before a compliance claim. No sponsor-dependent limitation was marked accepted.

## 8. Effect of unresolved gaps

The recorded patterns are usable as provisional research inputs for later discovery. They are not sufficient to specify modules, select architecture, or claim that any product meets a named law. Universal regional or regulatory compliance is not declared.

## 9. Recommended scope for Batch B-1.5

If authorized, Batch B-1.5 should perform company and product discovery only:

- Discover companies and products in the provisional software categories
- Use B-1.4 leads only as discovery inputs, not as completed profiles
- Include regional and non-English markets where sources can be examined, while keeping `GAP-0021` open where evidence remains incomplete
- Preserve ownership, product-name, and source evidence for later B-1.6 reconciliation
- Not begin detailed competitor profiling, taxonomy finalization, module specification, or implementation

## 10. Validation results

Executed from `workzenX-research/` on 2026-12-21:

```bash
python3 16_validation_and_audits/validate_workspace.py --phase immediate
python3 16_validation_and_audits/tests/run_fixture_tests.py
```

```text
VALIDATION PASSED (immediate)
FIXTURE TESTS PASSED
```

Both commands exited 0.

An earlier immediate-validation run failed because claims `CLM-000038` through `CLM-000047` stored regional requirement identifiers in `requirement_id`, which the validator resolves against `functional_requirements.csv`. Those identifiers were first moved to the claim notes. The sponsor later required a structured relationship. The permanent correction is `data/claim_regional_requirements.csv`. No functional-requirement rows were created. Batch B-1.4 research was not reopened.
