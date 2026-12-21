# Batch B-1.3 customer segment research report

Date: 2026-12-21 (Asia/Dhaka)  
Batch: B-1.3 — Customer segments and operating models  
Status: Complete as a research batch. Findings remain provisional.  
Authorization boundary: B-1.4, later Phase 1 batches, Phase 2 profiling, taxonomy finalization, specifications, architecture, and implementation were not started.

## 1. Objective

Research hospitality customer segments, organizational structures, property types, ownership, management, and operating models, and determine how those differences affect software requirements, processes, configuration, reporting, permissions, integrations, and commercial packaging. Cross-industry research was limited to candidate standalone products under the approved inclusion criteria.

## 2. Method and evidence rules

External sources were retrieved and examined on 2026-12-21. Findings are labeled:

- **VERIFIED**: examined source supports the statement.
- **PARTIALLY VERIFIED**: source supports part of the statement, or the source is secondary or vendor-authored.
- **INFERRED**: reasoned from examined sources without direct segment proof.
- **PROPOSED**: workzenX implication, not a market finding.

Market sizes, adoption statistics, and universal size thresholds were not invented. Company-specific figures, such as IHG operating mix, are not treated as industry totals. STR glossary room counts and EU SME ceilings are recorded as source-specific definitions only.

Canonical registries:

- [customer segment registry](../data/customer_segments.csv)
- [operating model registry](../data/operating_models.csv)
- [relevance matrix](../data/segment_category_relevance.csv)
- [operating model comparison](../data/operating_model_comparisons.csv)

## 3. Classification principle

Hospitality customers are not one list. A property can simultaneously be a boutique hotel, a franchise, a third-party-managed operation, a single legal entity, and a seasonal business. STR separates hotel type, chain scale, class, location type, and operation type. IHG separates franchised, managed, and owned/leased models. HOP and HVS separate lease, management agreement, and franchise, and note that a franchised hotel may be run by a third-party operator.

Ownership, brand affiliation, management responsibility, legal entity, operating location, and software-purchasing responsibility are therefore recorded as distinct dimensions. Software purchasing remains incompletely evidenced for most segments.

## 4. Hospitality segments covered

All mandate and authorization segments were entered in the registry:

| Segment | ID | Evidence status |
| --- | --- | --- |
| Independent hotels | SEG-001 | VERIFIED definition |
| Boutique hotels | SEG-002 | PARTIALLY VERIFIED; size descriptions conflict |
| Budget hotels | SEG-003 | PARTIALLY VERIFIED; no single global definition |
| Limited-service hotels | SEG-004 | VERIFIED STR definition |
| Full-service hotels | SEG-005 | VERIFIED STR definition |
| Business hotels | SEG-006 | PARTIALLY VERIFIED textbook demand focus |
| Luxury hotels | SEG-007 | PARTIALLY VERIFIED; STR class is rate-based |
| International hotel chains | SEG-008 | VERIFIED from STR and IHG |
| Multi-property hotel groups | SEG-009 | PARTIALLY VERIFIED |
| Resorts | SEG-010 | VERIFIED STR destination-resort and location definitions |
| All-inclusive resorts | SEG-011 | VERIFIED STR and USALI |
| Casino hotels | SEG-012 | VERIFIED STR type and Oracle gaming integration |
| Conference and convention hotels | SEG-013 | PARTIALLY VERIFIED; STR convention threshold is source-specific |
| Motels | SEG-014 | PARTIALLY VERIFIED; STR uses Hotel/Motel |
| Hostels | SEG-015 | PARTIALLY VERIFIED |
| Guesthouses | SEG-016 | PARTIALLY VERIFIED; Puerto Rico definition only |
| Bed and breakfast | SEG-017 | VERIFIED STR definition; other jurisdictions differ |
| Serviced apartments | SEG-018 | PARTIALLY VERIFIED secondary sources |
| Aparthotels | SEG-019 | PARTIALLY VERIFIED secondary sources |
| Extended-stay properties | SEG-020 | VERIFIED STR definition |
| Vacation rentals | SEG-021 | PARTIALLY VERIFIED |
| Mixed-use hospitality | SEG-022 | PARTIALLY VERIFIED |
| Hotel franchises | SEG-023 | VERIFIED |
| Hospitality management companies | SEG-024 | VERIFIED |

Additional segments discovered or required by the size and complexity brief are `SEG-025` through `SEG-044`: all-suite, condo rental pools, soft brand and lifestyle, timeshare, airport, highway, EU-referenced size classes, location and entity complexity, and seven bounded cross-industry segments.

## 5. Material findings

### Service level and billing

STR Benchmark defines limited service as less than 5 percent of total revenue from food and beverage, and full service as more than 5 percent. These are measurement definitions, not proof that limited-service hotels have no food operation.

STR defines all-inclusive hotels as selling rooms only as a package. USALI separately requires all-inclusive reporting when package revenue exceeds 50 percent of total revenue on a three-year rolling average. Hotels that offer both all-inclusive and European Plan rates must use one reporting format. Package revenue is not allocated across included services. Breakfast included with a room is not automatically all-inclusive reporting.

### Inventory models

Hotel demand is measured in room nights. AirDNA measures vacation-rental demand in listing nights, so a multi-room listing counts as one occupied night. AirDNA can also compute room nights as listing nights multiplied by bedrooms. Rental supply can enter or leave the market; hotel room supply is comparatively stable. These are measurement findings. They support treating unit inventory as different from hotel room inventory, but they do not by themselves specify software screens.

Hostel dual bed-and-room inventory is described in a 2016 Mews executive article and in secondary hostel descriptions. That lead remains partially verified.

### Chains, franchises, and management companies

STR defines franchise companies as sharing brand identity, advertising, centralized reservations, training, and volume purchasing. IHG states that franchisees are third-party owners with third-party employees, while IHG provides brand, marketing, and distribution. In IHG’s managed model, the owner keeps the building and senior roles such as general manager and financial controller are typically IHG employees. IHG’s reported room mix is company-specific.

Oracle OPERA Cloud Central documents central reservations and sales while property teams retain day-to-day control, plus enterprise templates with property exceptions. That is vendor documentation for one platform.

### Casino hotels

STR defines a gaming/casino hotel as having a major focus on casino operations. Oracle documents an optional PMS integration with patron tracking systems for player lookup, enrollment, offers, reservation notifications, and comp posting. Category `CAT-056` was added for this specialized capability. Existing category identifiers were preserved.

### Size and complexity

No hospitality-universal employee or room-count threshold was adopted. STR boutique “fewer than 200 rooms,” STR B&B “20 rooms or fewer,” SUNY boutique “fewer than 50,” and Puerto Rico guesthouse “7 to 25 rooms” conflict or are jurisdictional. EU micro, small, and medium ceilings are official for EU SME status and are not hospitality rules.

Complexity dimensions that change software needs more reliably than a size label are number of locations, number of legal entities, brand count, and whether reservations, finance, procurement, HR, or revenue management are centralized.

## 6. What remains unresolved

- Software purchasing decision-makers for most segments
- Centralized versus property-level finance, HR, procurement, and revenue-management practice
- Outsourced maintenance and security
- Official hostel and vacation-rental software requirements
- Non-English and regional segment definitions, assigned to B-1.4
- Casino jurisdictional controls and cruise adjacency

`GAP-0007` remains open. This batch addressed the customer-segment and category-depth portion for an English-language global corpus. It does not claim exhaustive global coverage.

## 7. Separation from workzenX proposals

Market findings describe how lodging and adjacent businesses are classified and operated. Proposed workzenX implications are collected separately in [B1_3_PROVISIONAL_WORKZENX_IMPLICATIONS.md](B1_3_PROVISIONAL_WORKZENX_IMPLICATIONS.md). No module boundary is finalized.
