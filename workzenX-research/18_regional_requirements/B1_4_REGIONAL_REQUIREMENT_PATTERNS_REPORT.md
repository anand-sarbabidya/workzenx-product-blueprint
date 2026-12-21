# B-1.4 Regional requirement patterns research report

Date: 2026-12-21 (Asia/Dhaka reporting)  
Batch: Phase 1 Batch B-1.4  
Status: research findings only. Not a product specification, legal opinion, or compliance claim.

## Objective

Identify regional and jurisdiction-specific differences that affect hospitality operations and candidate standalone workzenX products. Research used documented requirement patterns and named representative jurisdictions. Equal legal coverage of every country is not claimed.

Inclusion of Bangladesh or any other jurisdiction is not a commercial market-entry decision.

## Method

- Followed the approved regional pattern-pack approach: regions are organizing frames; requirements are recorded against named jurisdictions.
- A rule examined for one country was not applied to the rest of its region.
- Country, state, emirate, and supranational instruments are distinguished.
- Material regulatory claims use official government, tax, immigration, labour, or standards sources examined on 2026-12-21.
- Search snippets were not treated as examined evidence.
- Inaccessible sources were recorded. Access controls were not bypassed.
- Companies and products found during this work are discovery leads only. `companies.csv` and `products.csv` were not populated.

## Coverage achieved

Seven required regions were covered at representative depth:

| Region pack | Region | Named jurisdictions examined |
| --- | --- | --- |
| REG-001 | North America | United States federal, California, Canada, Puerto Rico |
| REG-002 | Europe | United Kingdom, Spain, European Union instruments |
| REG-003 | Asia-Pacific | Japan, Australia, Singapore |
| REG-004 | South Asia | Bangladesh, India |
| REG-005 | Middle East | Saudi Arabia, United Arab Emirates, Dubai as a limited subnational lead |
| REG-006 | Africa | South Africa, Kenya |
| REG-007 | Latin America | Brazil, Mexico |
| REG-008 | Cross-region references | ISO 4217, IANA time zones, ITU E.164, W3C direction guidance, UNWTO 2015 classification report |

Register: [data/jurisdiction_register.csv](../data/jurisdiction_register.csv).  
Requirement rows: [data/regional_requirements.csv](../data/regional_requirements.csv), `REGREQ-0001` to `REGREQ-0043`.

## Main findings

Lodging labels are jurisdictional. Bangladesh defines a hotel by a 10-bedroom commercial threshold and expressly includes guest house, motel, resort, and rest house. Japan separates inn or hotel business, common lodging-house business, and boarding-house business. The United Kingdom treats motels, guesthouses, bed and breakfast establishments, hostels, and certain serviced flats as similar establishments for VAT. Kenya’s VAT definition includes service apartments, game lodges, safari camps, and bandas, with lease exclusions. Brazil defines meios de hospedagem and names apart-hotel and condo-hotel forms for registration. Spain’s hospedaje definition includes apartments and intermediating platforms. These findings advance `GAP-0014`. They do not create a global property taxonomy.

Guest-reporting duties also differ. Bangladesh requires prescribed foreigner information and leaves manner and retention to prescribed rules that were not examined. India requires electronic Form III transmission within 24 hours and at least one year of electronic records. Spain requires communication within 24 hours and three-year retention. Japan requires a guest register and, for foreign nationals without a Japanese address, passport presentation and copying. Saudi accommodation rules require electronic registration linked to Shomoos and at least one year of retention. These duties were not generalized.

Tax systems differ in kind, not only in rate. Examined examples include UK VAT, Canada GST/HST with provincial rates, Japan consumption tax, Singapore GST, UAE VAT, South Africa VAT, Kenya VAT with eTIMS invoicing, EU reduced-rate options that Member States may or may not use, and US state and local lodging taxes. Long-stay treatment differs among the United Kingdom, Canada, and Australia. Current Bangladesh hotel VAT and current India hotel GST remain unresolved.

Workforce rules differ. Bangladesh hours, weekly holidays, overtime, and night-work consent rules were examined from the Labour Act chapter, with hotel coverage still needing specialist confirmation. US federal overtime is based on a 40-hour workweek and does not arise merely because work falls on a weekend or holiday. The EU Working Time Directive sets minima that Member States implement. A Mexico labour FAQ describes a staged reduction from 48 toward 40 weekly hours starting in 2027. Leave, public holidays, biometric attendance restrictions, and contractor statutes remain largely unexamined.

Privacy instruments differ. GDPR, California CCPA, India’s DPDP Act, Bangladesh’s Personal Data Protection Act 2026, and Brazil’s LGPD were examined at scope level. India’s Act commences on notified dates. Bangladesh’s Act is in Bangla, and some sections commence later. Brazil’s 2026 amendment was identified and not fully examined. None of these records is a compliance claim.

## Evidence quality

Stronger rows are those tied to an examined statute, official tax page, or standards page. Partial rows include unofficial translations, FAQs that may be outdated, NCSL summaries of US state taxes, and commencement or amendment questions. Unverified rows include Bangladesh current hotel VAT, India current hotel GST, and Dubai fees.

The primary UN Tourism site refused retrieval with HTTP 403. The alternate official 2015 classification PDF was examined. `GAP-0005` remains open.

## What this batch does not establish

- Universal regional or regulatory coverage
- Exhaustive lodging definitions
- Current tax rates where the current instrument was not examined
- workzenX compliance with any law or standard
- Final accounting, payroll, or localization modules
- Competitor profiles

Canonical pattern fields are in `data/regional_requirements.csv`. Supporting analyses are in the other B-1.4 files in this folder.
