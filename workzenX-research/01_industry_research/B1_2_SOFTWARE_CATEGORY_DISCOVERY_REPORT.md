# Batch B-1.2 — Software category discovery report

Access date: 2026-12-21 (Asia/Dhaka reporting)  
Batch status: **Complete**  
Phase 1 overall status: **Incomplete**  
Sponsor note: Open gaps remain open. No sponsor-accepted limitation is claimed for unresolved items in this batch.

## 1. Objective and method

Discover hospitality and relevant horizontal software categories that could contribute to the workzenX ecosystem or independently marketable products. Hospitality-first does not mean hospitality-exclusive.

Discovery seeds from the authorization brief were treated as starting points only. Four independent discovery passes used different source types:

| Pass | Focus | Primary source types |
| --- | --- | --- |
| PASS-0001 | Core hotel stack | ExploreTECH glossary; Mews tech-stack guide; Oracle Hospitality product family |
| PASS-0002 | Specialized ops/commercial | HotelTechReport operations guide and 2026 awards category labels |
| PASS-0003 | Horizontal enterprise | Apps Run The World taxonomy; enterprise-systems references |
| PASS-0004 | Marketing/guest long-tail | HotelTechReport hospitality technology guide |

Alternate-source procedure: where interactive review-platform features remain gated, category labels and publicly retrieved guide pages were used; rankings were treated as discovery leads only, not verified competitive rankings.

## 2. Inventory summary

| Measure | Value |
| --- | --- |
| Categories recorded | 55 (`CAT-001`–`CAT-055`) |
| Planning target | ≥20 (met; not used as a stop condition) |
| Hospitality-specific | majority of lodging ops/distribution/guest categories |
| Hybrid | CRM, POS, payments, labor, spa/leisure, maintenance, etc. |
| Horizontal | ERP, HCM/HRIS, payroll, WFM, SCM, EAM, BPM, project/work, expense, IAM, iPaaS, LMS |
| Classification types used | broad market; specialized; shared platform service; integration ecosystem; emerging |

Canonical dataset: `data/software_categories.csv` (expanded schema).

## 3. Classification controls applied

Each row distinguishes classification type and hospitality-vs-horizontal orientation. Explicitly **not** finalized in this batch:

- workzenX functional taxonomy / modules / submodules
- commercial product boundaries or packaging
- discovered capabilities (Phase 2)
- competitor feature matrices

Overlaps are retained (for example PMS↔CRS↔channel manager↔booking engine; RMS↔market intelligence↔parity; hotel CMMS↔horizontal EAM; hospitality WFM↔horizontal WFM). See the overlap analysis artifact.

## 4. Key category families

1. **Core stay systems** — PMS, CRS, booking engine, channel manager, content/attribute modeling  
2. **Commercial optimization** — RMS, market intelligence, parity, upselling, BI  
3. **Guest relationship and journey** — hospitality CRM, loyalty, reputation, messaging/contactless, digital key, IPTV, Wi-Fi  
4. **On-property operations** — housekeeping, maintenance, staff collaboration, concierge, spa, POS, events/SEM, golf/leisure, membership, parking, energy, sustainability, staff alert  
5. **Finance and payments** — hospitality payments, hotel accounting, budgeting/forecasting, procurement  
6. **Workforce** — hospitality labor scheduling; horizontal HCM, payroll, WFM, time & attendance, LMS  
7. **Enterprise horizontal** — ERP, horizontal CRM, SCM/WMS, EAM/CMMS, expense, BPM, project/work  
8. **Platform/integration** — hospitality integration platforms/API ecosystems; IAM; iPaaS  
9. **Acquisition tech** — hotel CMS, metasearch/ad tech, group RFP/meetings intelligence  

## 5. Standalone relevance (provisional, category-level only)

High standalone relevance examples: PMS, channel managers, RMS, hospitality CRM, POS, payments, hotel accounting, hospitality WFM, spa software, ERP, HCM, payroll, horizontal WFM, SCM, EAM, BPM, project/work management.

Lower / unclear: content/attribute modeling, some niche ops add-ons, emerging sustainability tooling, Wi-Fi/IPTV when hardware/MSP dominated.

These ratings are provisional discovery judgments, not product decisions.

## 6. Evidence quality and limitations

- Verified category existence and definitions from examined pages/guides/official product families.  
- Representative companies/products are **discovery leads only**.  
- Review-platform award rankings are not treated as verified competitive truth.  
- Market-share statistics from secondary research pages were not promoted into verified claims.  
- Regional stacks (e.g., China/India domestic suites), cruise/casino verticals remain under-covered (`GAP-0007`).  
- Some rows remain `PARTIALLY VERIFIED` (`GAP-0008`).  
- B-1.1 standards gaps `GAP-0001`–`GAP-0006` remain open and assigned to future batches; B-1.1 acceptance did not close them.

## 7. Artifacts

- This report  
- `data/software_categories.csv`  
- Relationship map, terminology/overlap analysis, hospitality-vs-horizontal classification, leads register, provisional standalone assessment  
- Updated sources/claims/saturation/coverage/gaps/progress  
- `reports/B1_2_END_OF_BATCH_REPORT.md`
