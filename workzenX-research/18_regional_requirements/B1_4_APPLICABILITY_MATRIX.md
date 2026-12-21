# B-1.4 Regional applicability and category relevance matrix

Canonical rows: [data/regional_applicability.csv](../data/regional_applicability.csv).

## Rule

A matrix row was added only where an examined source supports a named jurisdiction finding, or where a source expressly excludes a case. Applicability was not inferred from geographical proximity. A cartesian product of every pattern, jurisdiction, segment, and category was not generated.

## Statuses used

- documented applicable
- conditionally applicable
- not applicable
- insufficient evidence

## Scope of the matrix

46 rows were recorded:

- 43 rows link each regional requirement to its named jurisdiction, and to one relevant segment or category only when the requirement row already named one.
- `RAPP-000044` records that Australia’s commercial-residential short-stay GST treatment is not automatically applicable to a single holiday-apartment owner lease.
- `RAPP-000045` records Singapore service-apartment GST as conditionally applicable, split between exempt bare rental and taxable services.
- `RAPP-000046` records that California privacy rights are not applicable as United States federal law.

## Category relevance

Each applicability row cites one research category. Counts in this dataset are:

| Category | Rows |
| --- | --- |
| `CAT-028` Hospitality Payments and Folio Settlement | 19 |
| `CAT-001` Property Management Systems (PMS) | 18 |
| `CAT-032` Hospitality Workforce Scheduling and Labor Management | 4 |
| `CAT-039` Human Capital Management and HRIS | 2 |
| `CAT-005` Booking Engines | 1 |
| `CAT-010` Hospitality CRM and Guest Marketing Platforms | 1 |
| `CAT-042` Time and Attendance Systems | 1 |

Citation means the requirement may affect that research category. It does not mean the category is an Essential product requirement, and it does not verify every B-1.3 relevance mapping. Accounting and payroll categories are discussed in the fiscal and workforce reports, but they are not the categories cited on these applicability rows.

Fifteen segment cells and two operating-model cells are populated. The two operating-model cells cite `OPM-032`, unit-based inventory, for the Australia holiday-apartment and Singapore service-apartment findings. Other operating-model cells are empty because the examined sources did not support a broader operating-model distinction.

The B-1.3 matrix of 4,536 relevance mappings remains a separate dataset. Most of those rows are Insufficient evidence. This batch did not reclassify them.

## Limitations

Many segment and operating-model combinations were left unmapped because the examined legal sources speak to lodging activity generally or to a named property type, not to every B-1.3 segment. Absence of a row means the relationship was not evidenced in this batch.
