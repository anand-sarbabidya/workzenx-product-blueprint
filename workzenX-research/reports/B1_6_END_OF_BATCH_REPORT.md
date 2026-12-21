# Batch B-1.6 end-of-batch report

Date: 2026-12-21
Batch: B-1.6 Ownership, Acquisition, Rebranding and Duplicate Reconciliation
Authorization: Executed under the sponsor authorization that accepted B-1.5 and authorized B-1.6 only.
Next batch: B-1.7 is not authorized.

## Ownership leads investigated

All 29 preliminary leads, OWN-0001 through OWN-0029, were investigated. 27 are now VERIFIED. Two remain PARTIALLY VERIFIED: Actabl ultimate control, and 别样红 ownership. The 别样红 official page supports a Meituan ecosystem relationship and does not state ownership.

## Verified ownership relationships

Verified or partially verified relationships are recorded in [ownership_relationships.csv](../data/ownership_relationships.csv). Material completed or current relationships include Guestline and The Access Group, IDeaS and SAS, SevenRooms and DoorDash, OpenTable and Booking Holdings, 中软好泰 and Trip.com Group, Aven Hospitality and TPG, SKIDATA and ASSA ABLOY, MuleSoft and Salesforce, Planet and its named majority owners, Duetto and GrowthCurve Capital, and Clubessential and the Xplor merger. Flywire stated that it has acquired Sertifi; the examined Flywire page does not state the legal closing date. Duetto announced the HotStats acquisition; a separate completion statement was not examined.

Announced and completed transactions were kept distinct. The RateGain and Adara matter was recorded as a completed asset purchase. The Shiji and ReviewPro matter was recorded as a majority stake. The Yanolja and eZee matter was recorded as group membership with the stake percentage unresolved.

## Unresolved ownership relationships

110 company records have unresolved ultimate ownership. Unresolved ownership was not treated as independence. GAP-0023 records this limitation and remains open. Sponsor-dependent limitations were not marked accepted.

## Companies merged, retired, or reclassified

- Company records merged: 0
- Company records retired: 0
- Company identifiers renumbered: 0
- Company records reclassified away from provisional unreconciled ownership: 125 screened; 15 now carry a recorded owner, group, majority-owner, investment, or unresolved-percentage relationship; 110 remain ultimate-ownership unresolved
- MuleSoft parent identifier set to Salesforce, CO-0089
- SafetyCulture display name updated to Mitti; identifier CO-0043 retained
- Actabl legal name recorded as ASG II Hospitality Holdings, LLC
- IDeaS legal name recorded as Integrated Decisions and Systems, Inc.

## Products merged, retired, or reclassified

- Products merged: 0
- Products newly retired: 0
- PR-0034 remains retired and its identifier is preserved
- Delphi former name recorded as Amadeus Sales & Catering
- Screened possible duplicate or portfolio records were retained because this batch did not re-examine those product pages for a recount

## Rebranding and historical identity findings

Recorded rebrands and renames include eZee to Yanolja Cloud Solution, Protel to Planet, OTA Insight to Lighthouse, SafetyCulture to Mitti, Atomize to Mews RMS, Square, Inc. to Block with the Square brand retained, Sabre Hospitality Solutions to Hospitality Solutions to Aven Hospitality, and Delphi as former Amadeus Sales & Catering. Nineteen product identity-history rows were recorded, including retained brands, screened records, and the retired mobile client. Historical identities are in [product_identity_history.csv](../data/product_identity_history.csv) and [identifier_aliases.csv](../data/identifier_aliases.csv).

## Counts before and after reconciliation

| Measure | Before | After |
| --- | --- | --- |
| Company records | 125 | 125 |
| Current canonical company records | 125 | 125 |
| Distinct legal names recorded | 49 | 51 |
| Known independent corporate groups | Not established | 0 verified |
| Companies with unresolved ultimate ownership | 125 provisional | 110 |
| Subsidiary records | 0 reconciled | 8 |
| Retired or duplicate company records | 0 | 0 |
| Current distinct product records | 223 | 223 |
| Retired or duplicate product records | 1 | 1 |
| Products with unresolved company ownership | Not reconciled | 193 |

The 125 company records are not a verified independent competitor count. Planning targets of 100 companies and 150 products remain planning targets. Counts were not preserved by adding duplicates.

## Category coverage changes

No category mapping changed. 56 categories remain represented. 20 categories still have only one mapped current product.

## Source and evidence quality

- New sources: SRC-000264 through SRC-000306
- Research sources after the batch: 295
- Tool-assessment sources: 8
- Total sources: 303
- New claims: CLM-000180 through CLM-000195
- Evidence statuses used: VERIFIED, PARTIALLY VERIFIED, PROPOSED
- Tool-assessment sources were not used as sole support for verified claims
- Search snippets were not used as verification
- Business Wire refused retrieval for the Planet combination announcement. Planet rebrand and majority owners were verified from official Planet pages instead.

## Outstanding discovery gaps

All 22 previously open gaps remain open. GAP-0023 was added for unresolved ultimate ownership. Five original seeds remain unverified: Optii Solutions, Homebase, ClickUp, BirchStreet Systems, and Oracle MICROS. Headquarters remains unverified for 101 company records. Regional and non-English coverage remains incomplete. Global market saturation is not declared.

## Validation

Commands, run from `workzenX-research/`:

```bash
python3 16_validation_and_audits/validate_workspace.py --phase immediate
python3 16_validation_and_audits/tests/run_fixture_tests.py
```

Results:

```text
VALIDATION PASSED (immediate)
FIXTURE TESTS PASSED
```

Production records were not altered merely to make tests pass. Validator checks now cover ownership relationship types, ownership cycles, duplicate canonical identities, retired-record references, alias targets, and coverage-dashboard consistency.

## Recommended scope for Batch B-1.7

If later authorized, B-1.7 should consolidate the industry landscape from the reconciled registries, carry forward unresolved ownership rather than convert it into independence, and follow the residual discovery plan only to the extent that authorization allows. Recommended first residual items are alternate retrieval for the five unverified seeds and continued ultimate-ownership retrieval. B-1.7 was not started.

## Deliverables

1. [Corporate ownership reconciliation report](../01_industry_research/B1_6_CORPORATE_OWNERSHIP_RECONCILIATION_REPORT.md)
2. [Canonical company registry](../data/companies.csv)
3. [Canonical product registry](../data/products.csv)
4. [Corporate group registry](../data/corporate_groups.csv) and [ownership relationship registry](../data/ownership_relationships.csv)
5. [Parent-subsidiary and brand map](../01_industry_research/B1_6_PARENT_SUBSIDIARY_BRAND_MAP.md)
6. [Acquisition and merger history](../data/acquisition_history.csv)
7. [Product rebranding and historical identity registry](../data/product_identity_history.csv)
8. [Duplicate and retired record register](../data/duplicate_retired_records.csv)
9. [Identifier alias and redirect mapping](../data/identifier_aliases.csv)
10. [Independent competitor counting report](../01_industry_research/B1_6_INDEPENDENT_COMPETITOR_COUNTING_REPORT.md)
11. [Updated category coverage report](../01_industry_research/B1_6_UPDATED_CATEGORY_COVERAGE_REPORT.md)
12. [Source registry](../data/sources.csv)
13. [Research gap register](../data/research_gaps.csv)
14. [Residual discovery plan](../01_industry_research/B1_6_RESIDUAL_DISCOVERY_PLAN.md)
15. Progress, master index, batch register, and changelog updated
16. This end-of-batch report
