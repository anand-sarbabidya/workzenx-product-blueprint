# Batch B-1.1 — Standards, associations, and industry structure

Access date: 2026-12-21 (Asia/Dhaka reporting zone; machine retrieval timestamps UTC)
Batch status: Complete with sponsor-accepted limitations where full standard texts remain gated
Phase status: Phase 1 overall remains Incomplete

## Objectives covered

- Identify international hospitality technology standards and interoperability frameworks.
- Identify major industry associations and their roles.
- Capture industry terminology and operating structure implications for workzenX.
- Record regulatory research leads relevant to guest data and payments.
- Distinguish verified findings from partial findings, inferences, and proposed implications.

## 1. Interoperability and technology standards

### 1.1 HTNG / AHLA

**Verified**

- HTNG technical specifications and playbooks are published through AHLA at `https://www.ahla.com/htng-technical-specifications` (SRC-000009).
- Current HTNG materials visible on that page include the AI Distribution Readiness Playbook, Payment Optimization Playbook, Attribute Modeling for the Distribution Ecosystem, Staff Alert buyer guidance, and related deliverables (SRC-000009).
- HTNG Express PMS Integration Spec V1.0 is documented in the official GitHub repository `https://github.com/HTNG/htng-express` (SRC-000010).
- HTNG Express is positioned for limited post-booking PMS integrations requiring Reservation, Guest, and Room information; it explicitly states it is not intended for full CRS-to-PMS integrations, which should continue using broader HTNG and OpenTravel messages (SRC-000010).
- HTNG Express relates to prior HTNG specs including Folio Detail, Single Guest Itinerary, Guest Room Status Messaging, and Intelligent Guest Room, and references OpenTravel methodology as of 1 November 2022 (SRC-000010).
- HEDNA documents that HTNG completed a strategic combination with AHLA in 2021 and continues workgroups under that structure (SRC-000016).

**Partially verified / limitations**

- Stoplight API documentation for HTNG Express is publicly referenced and reachable at the HTTP layer, but detailed interactive docs were not fully extracted in this batch beyond search-accessible entity listings (SRC-000011).
- Individual downloadable HTNG PDF/playbook files linked from AHLA were not each opened and audited line-by-line in this batch.

**Proposed workzenX implications**

- PMS and operations modules should anticipate limited post-booking integration profiles separate from full distribution messaging.
- Guest, reservation, room status, and folio posting are recurring shared entities across interoperability specs.

### 1.2 OpenTravel Alliance

**Verified**

- OpenTravel publishes a 2.0 Object Model described as supporting object-oriented travel messaging with JSON and XML exchange, reusable libraries, repository versioning, and REST-oriented lighter messaging (SRC-000012).
- OpenTravel provides download and repository access paths for specifications; repository access may require request/credentials (SRC-000013, SRC-000014).

**Limitations**

- Full OpenTravel specification package contents were not downloaded in this batch. Detailed message inventories remain a research gap (GAP-0002 remains open; see updated gaps).

**Proposed workzenX implications**

- Distribution, CRS, and booking-engine interfaces should be designed for standards-aligned message objects rather than only proprietary APIs.
- workzenX integration patterns should distinguish lightweight operational APIs from full booking/distribution message sets.

### 1.3 PCI DSS

**Verified**

- PCI SSC Document Library lists PCI DSS v4.0.1 as a current library document (SRC-000015).
- Official PCI SSC communications state PCI DSS v4.0.1 is a limited revision of v4.0 with clarifications and no new or deleted requirements; PCI DSS v4.0 was to be retired on 31 December 2024 after which v4.0.1 remains the active version supported by PCI SSC (SRC-000017).
- The same communication states the limited revision does not change the 31 March 2025 effective date for new requirements introduced with v4.0 (SRC-000017).

**Limitations**

- The full PCI DSS v4.0.1 PDF body was not ingested into the research corpus in this batch. Requirement-level drafting for workzenX payment modules remains pending full-text review (GAP-0003 updated).

**Proposed workzenX implications**

- Payment capture, tokenization, folio settlement, and any cardholder-data handling paths are enterprise controls, not optional hospitality features.
- Third-party payment service provider relationships need explicit responsibility and evidence mapping.

### 1.4 WCAG / accessibility

**Verified**

- WCAG 2.2 is a W3C Recommendation; the current recommendation page retrieved for this batch is dated 12 December 2024 (SRC-000018).
- WCAG 2 is organized under four principles: perceivable, operable, understandable, and robust; WCAG 2.2 has 13 guidelines and success criteria at levels A, AA, and AAA (SRC-000019).
- W3C states WCAG 2.2 adds 9 success criteria relative to WCAG 2.1 and that conforming to WCAG 2.2 also conforms to WCAG 2.1 and 2.0 (SRC-000019).
- W3C notes WCAG 2.2 is approved as ISO/IEC 40500:2025 and that EN 301 549 2026 uses WCAG 2.2 in the European Accessibility Act context (SRC-000019).

**Proposed workzenX implications**

- Guest-facing portals, booking engines, kiosks, and staff web apps need accessibility requirements as platform NFRs.
- Accessibility is cross-module, not isolated to marketing websites.

### 1.5 USALI

**Verified**

- HFTP publishes USALI and identifies USALI as a registered HFTP service mark (SRC-000023).
- The USALI 12th Revised Edition overview PDF states the adoption date is 1 January 2026 and documents major themes including Energy/Water/Waste (replacing Utilities), all-inclusive hotel reporting, loyalty cost categories, Schedule 15 FTE, and Schedule 16 Annual Mandatory Brand and Operator Costs (SRC-000020).
- HFTP FAQ and readiness materials confirm July 2024 publication, AHLA/HFTP Global Finance Committee sponsorship, and the 1 January 2026 effective/adoption timing (SRC-000021, SRC-000022).
- FAQ materials state Schedule 16 is not recommended for brand/operator benchmarking (SRC-000022).

**Limitations**

- The usali.hftp.org marketing/news site returned Cloudflare challenges in this environment; research relied on HFTP-hosted PDFs and articles instead.
- Full USALI text remains purchase-gated. Detailed chart-of-accounts mapping cannot be completed from public overview materials alone (GAP-0004).

**Proposed workzenX implications**

- Financial reporting and departmental P&L structures for hospitality deployments should be USALI-aware.
- Owner/operator/brand cost visibility and labor FTE reporting are likely differentiators for multi-property finance modules.

## 2. Industry associations and structure

### Verified association landscape

| Organization | Role evidenced | Source |
| --- | --- | --- |
| AHLA | US lodging association hosting HTNG technical specifications and industry advocacy | SRC-000009 |
| HTNG (under AHLA) | Hospitality technology standards/workgroups; combined with AHLA in 2021 per HEDNA | SRC-000009, SRC-000016 |
| OpenTravel Alliance | Cross-travel interoperability specifications and object model | SRC-000012 |
| HFTP | Publisher of USALI; hospitality finance and technology professionals | SRC-000020, SRC-000023 |
| HEDNA | Global hotel distribution community; content, connectivity, revenue/data, payments disciplines | SRC-000016, SRC-000017 |
| HOTREC | European hotels, restaurants, and cafés association representing hospitality to EU institutions | SRC-000024 |
| UN Tourism (formerly UNWTO) | UN specialized agency for tourism; rebranded from UNWTO in January 2024 | SRC-000028, SRC-000029 |
| PATA | Pacific Asia travel association focused on Asia-Pacific tourism economy | SRC-000025 |
| HSMAI | Hospitality sales, marketing, and revenue management association | SRC-000026 |
| PCI SSC | Payment card data security standards body | SRC-000014, SRC-000015 |
| W3C WAI | Accessibility standards including WCAG | SRC-000018, SRC-000019 |

### Industry structure findings

**Verified / strongly evidenced**

- Hotel technology standards activity is split across interoperability bodies (HTNG/OpenTravel), distribution forums (HEDNA), finance standards (HFTP/USALI), and general digital standards (PCI, WCAG).
- Distribution is treated as its own professional and standards domain, not merely a PMS submenu (SRC-000016, SRC-000022).
- Owner, brand, operator, and technology-provider roles appear repeatedly in association membership models and USALI brand/operator cost schedules (SRC-000016, SRC-000020).

**Inferred**

- workzenX commercial packaging will need separate paths for independent hotels, management companies, brands/franchisors, and multi-property groups because association and standards structures already separate those interests.

## 3. Regulatory research leads

### GDPR

**Verified**

- Regulation (EU) 2016/679 (GDPR) establishes rules for protection of natural persons regarding personal data processing and free movement of personal data (SRC-000027).
- Material scope covers automated processing and filing systems; territorial and material scope rules are defined in Articles 2 and 3 of the retrieved official text (SRC-000027).

**Proposed workzenX implications**

- Guest profiles, employee records, loyalty, messaging, and analytics require privacy-by-design controls, lawful basis tracking, retention, and data-subject rights workflows.
- GDPR is a regional pack lead for Europe, not a claim that every jurisdiction matches GDPR.

### Additional leads identified for later batches

- Local police/immigration guest registration regimes
- Fiscal e-invoicing and tax invoice mandates by country
- EN 301 549 / European Accessibility Act implementation details
- National labor and working-time rules for attendance and payroll modules
- HTNG playbook deep dives (AI distribution readiness, payment optimization, lithium battery safety)

## 4. Newly identified research categories and leads

Beyond seed lists:

1. AI distribution readiness and hotel content modeling (HTNG playbooks)
2. Staff alert / panic-button technology category (HTNG buyer guidance)
3. Attribute modeling for distribution content
4. Hotel distribution as a distinct standards and association domain (HEDNA disciplines: content, connectivity, revenue/data, payments)
5. Sustainability reporting schedules inside lodging accounting (USALI EWW)
6. All-inclusive resort accounting as a specialized financial reporting mode
7. Accessibility as ISO/IEC 40500-aligned enterprise requirement, not only web marketing
8. Post-booking operational integration profile distinct from booking/CRS integrations

## 5. Terminology captured for later glossary confirmation

PMS, CRS, folio, room status, post-booking integration, rate plan, property/chain codes, USALI departmental schedules, CDE (cardholder data environment), TPSP (third-party service provider), WCAG conformance levels A/AA/AAA, distribution connectivity, owner/operator/brand cost schedules.

## 6. Batch limitations

- Some association news pages and review platforms remain Cloudflare-blocked.
- OpenTravel and PCI full specification packages not fully downloaded.
- USALI full text is paid/gated.
- No claim is made that the association list is exhaustive.
