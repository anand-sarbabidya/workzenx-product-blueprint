# Mandate analysis

Date: 2026-12-21
Status: Phase 0 analysis. No competitor research has been performed.

## What the mandate asks for

The mandate asks for a long-lived functional knowledge base for workzenX. The knowledge base must explain the hospitality software market, the capabilities of current products, and the complete functional design of a modular workzenX ecosystem.

The central product rule is commercial modularity. Each major module should be sellable alone, configurable alone, and still able to join the wider ecosystem. A module must not be assumed to depend on a hotel PMS.

The mandate also requires evidence. Competitor claims, verified findings, customer opinion, inference, and workzenX recommendations must stay separate.

## Boundaries accepted for Phase 0

- No application code, screens, or technology-stack selection.
- No large-scale competitor research.
- No final module catalog.
- No claim that research is exhaustive.
- Phase 1 waits for explicit approval.

## What is already strong in the mandate

- The hierarchy from ecosystem to business rule is usable if classification criteria are fixed first.
- The evidence labels and the ban on fabricated sources are appropriate for a commercial knowledge base.
- The standalone, partial, full, and third-party scenarios are the right test for modularity.
- The instruction not to treat missing public documentation as confirmed absence is essential.
- The separation of research findings from product recommendations is essential.
- The requirement to persist progress and resume from a recorded next task matches the size of the work.

## Weaknesses and ambiguities

### 1. The seed list mixes taxonomy levels

The initial domain list places unlike items side by side. Property Management System, Room Management, Check-In and Check-Out, and Night Audit are not peer domains. Treating them as peers would duplicate requirements and hide ownership.

Phase 0 therefore treats that list as a discovery checklist. The final taxonomy is a Phase 3 deliverable.

### 2. "Module" is used for products, components, and platform services

Attendance Management can plausibly be sold alone. Night Audit cannot be specified honestly as an independent commercial product without folio, payments, and business-date control. Authentication is required by every module and should not be sold as a hospitality module.

Every capability needs a placement class before it is called a module.

### 3. Completeness criteria are open-ended

"Every submodule" with full workflows, diagrams, use cases, and acceptance criteria will produce a very large repository. The scope should stay complete. The work must still be sequenced, or later phases will collapse into summaries. DEC-007 proposes sequencing without dropping deliverables.

### 4. Global coverage is required, but equal depth for every country is not defined

Taxation, payroll, guest registration, privacy, and payments differ by jurisdiction. A first pass cannot honestly verify every national rule. The plan proposes pattern packs and named jurisdictions, with explicit gaps. This needs approval because it changes how "cover" is measured.

### 5. Numerical targets can distort discovery

The targets of 100 companies, 150 products, and 20 categories are useful minimums. They are not permission to add irrelevant vendors, duplicate brands, or unsupported features. A brand owned by another researched company is recorded as a related product, not as an independent competitor.

### 6. Pricing and packaging evidence will be uneven

Many hospitality vendors do not publish prices. The research can compare packaging units that are public. It cannot invent market prices or recommend a final price list from incomplete evidence.

### 7. Commercial independence is not defined as a test

The mandate says each major module must be independently marketable. It does not yet define the minimum master data, reports, and fallbacks required for that claim. Phase 0 adds a standalone viability test. The test is a method, not a completed assessment.

### 8. Several hospitality operating models are under-specified

The mandate lists property types and regions. It gives less explicit attention to owner versus operator versus brand, management-company accounting, franchise reporting, and outsourced labor. Those models change permissions, billing, and reporting.

### 9. Hardware and regulated interfaces are easy to miss

Door locks, fiscal devices, police registration, payment terminals, and POS-to-folio posting often sit outside a narrow PMS feature list. They still shape hospitality workflows.

### 10. Diagram requirements need a notation rule

Mermaid can show flowcharts, sequence diagrams, and state diagrams. Swimlanes are only partly supported, depending on renderer. The methodology defines an equivalent role-based diagram rule so workflows stay consistent when a true swimlane rendering is unavailable.

## Scope that stays unchanged

The improvements in this Phase 0 package add research dimensions, classification rules, and measurement. They do not remove property types, regions, competitor categories, module specifications, workflows, use cases, or commercialization research.
