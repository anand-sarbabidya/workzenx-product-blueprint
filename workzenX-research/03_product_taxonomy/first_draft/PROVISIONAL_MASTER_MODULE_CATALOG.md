# Provisional master module catalog

Date: 2026-12-22
Status: Draft for sponsor review. Not approved.

Provisional identifiers use the `P3` prefix. They are not canonical `DOM`, `MOD`, `SUB`, or `FEAT` identifiers. Canonical taxonomy tables remain empty.

Functional hierarchy is separate from commercial packaging and from technical deployment.

Origin labels:

- Competitor-supported: examined competitor evidence shows the function.
- Stakeholder-requested: required by the mandate or the multi-business addendum.
- Proposed innovation: a workzenX placement proposal that is not yet approved.

## Business domains

| Provisional domain | Name | Purpose |
| --- | --- | --- |
| P3D-01 | Stay and property operations | Run the lodging stay, rooms, and property service work. |
| P3D-02 | Commercial management | Price, distribute, and present what the business sells. |
| P3D-03 | Guest and customer relationships | Identify customers, communicate, and retain them. |
| P3D-04 | Outlets and leisure | Operate restaurants, spa, golf, events, and related outlets. |
| P3D-05 | Finance and supply | Record money, plan, buy, and control stock. |
| P3D-06 | People | Schedule, pay, and develop staff. |
| P3D-07 | Assets and responsible operations | Maintain assets and manage energy and sustainability records. |
| P3D-08 | Shared platform | Provide services used by more than one business domain. |

## Modules

Each module below is a provisional functional candidate. Standalone commercial potential is assessed separately and is not a packaging decision.

### P3M-001 Property operations

- Business purpose: Manage rooms, stays, folios, and front-office work.
- Target users: Front office, night audit, duty managers.
- Applicable industries: Hospitality lodging.
- Functional scope: Reservations held at the property, room status, check-in and check-out, guest folio, room assignment.
- Proposed capabilities and features: See provisional submodule catalog P3S-001 through P3S-004.
- Supporting competitor capability references: PMS capabilities DCAP-000001 through the investigated PMS set, including OPERA Cloud, Mews, and Cloudbeds.
- Dependencies: Shared profiles, payments, housekeeping status, permissions.
- Shared-service requirements: Identity, workflow, notifications, audit history.
- Standalone product potential: Competitor PMS products are marketed as hotel operating systems. Independent commercialization of a workzenX property module is plausible and not decided.
- Multi-business and multi-workflow applicability: A lodging business needs its own stay workflow. A non-lodging business in the same tenant should not inherit room workflows by default. This remains MBD-009 and MBD-010.
- Research confidence: High for core stay operations; lower for multi-business boundaries.
- Unresolved questions: Whether property is a business, a site, or both. MBD-002.
- Evidence gaps: Many registered PMS products remain uninvestigated.
- Origin: Competitor-supported core, with stakeholder-requested multi-property operation.

### P3M-002 Distribution and booking

- Business purpose: Sell availability through direct and indirect channels.
- Target users: Reservations, distribution, e-commerce.
- Applicable industries: Hospitality; analogous booking in other reservation businesses.
- Functional scope: Channel inventory, booking engine, central reservations, content distribution.
- Proposed capabilities and features: P3S-005 through P3S-008.
- Supporting competitor capability references: SiteMinder, STAAH, SynXis, Iceportal, Leonardo.
- Dependencies: Property inventory, rates, content, payments.
- Shared-service requirements: Integration services, content store, audit.
- Standalone product potential: Channel managers and booking engines are commonly sold separately. Not a workzenX packaging decision.
- Multi-business and multi-workflow applicability: Each selling business needs its own channel rules. Shared distribution services are possible.
- Research confidence: Medium. Several distribution products remain overview or partial.
- Unresolved questions: Whether content management is inside distribution or a shared content service.
- Evidence gaps: CAT-004 procedures were not retrieved.
- Origin: Competitor-supported.

### P3M-003 Revenue and market intelligence

- Business purpose: Set prices and read market position.
- Target users: Revenue managers.
- Applicable industries: Hospitality; pricing patterns may apply to other inventory businesses.
- Functional scope: Forecasting, price upload, rate shopping, parity monitoring.
- Proposed capabilities and features: P3S-009 through P3S-011.
- Supporting competitor capability references: RoomPriceGenie DCAP records, IDeaS overview, Lighthouse overview, Parity+ overview.
- Dependencies: Property inventory, channel rates, historical performance.
- Shared-service requirements: Reporting, integration, approval of rate changes where configured.
- Standalone product potential: RMS and parity tools are marketed separately. Not decided for workzenX.
- Multi-business and multi-workflow applicability: Pricing rules are business-specific. Consolidated portfolio views are a reporting concern.
- Research confidence: Medium. Operational evidence exists for RoomPriceGenie; IDeaS remains overview-only.
- Unresolved questions: Property versus chain control of rates.
- Evidence gaps: IDeaS help remained unavailable.
- Origin: Competitor-supported.

### P3M-004 Guest relationship and loyalty

- Business purpose: Keep a usable customer record and recognize repeat guests.
- Target users: Marketing, front office, loyalty administrators.
- Applicable industries: Hospitality; customer records also apply horizontally.
- Functional scope: Profiles, segmentation, campaigns, loyalty tiers, reputation.
- Proposed capabilities and features: P3S-012 through P3S-015.
- Supporting competitor capability references: Revinate, SevenRooms, OPERA Cloud Loyalty, TrustYou, HubSpot.
- Dependencies: Stay and outlet transactions, consent, messaging.
- Shared-service requirements: Master data, permissions, notifications.
- Standalone product potential: Hospitality CRM and loyalty products are marketed separately. Horizontal CRM is also a separate market.
- Multi-business and multi-workflow applicability: A guest profile may be shared, while campaigns and workflows remain business-specific. MBD-005.
- Research confidence: Medium. Several CRM procedures were not retrieved.
- Unresolved questions: Whether hospitality CRM and horizontal CRM are one module or two.
- Evidence gaps: Revinate and SevenRooms current help procedures were limited.
- Origin: Competitor-supported, plus stakeholder-requested shared customer services.

### P3M-005 Service operations and tasks

- Business purpose: Assign and complete guest and internal work.
- Target users: Housekeeping, engineering, guest services, supervisors.
- Applicable industries: Hospitality; task management also applies horizontally.
- Functional scope: Tickets, work orders, housekeeping assignment, concierge itineraries.
- Proposed capabilities and features: P3S-016 through P3S-019.
- Supporting competitor capability references: ALICE, Quore, MaintainX, Flexkeeping, Alliants Concierge.
- Dependencies: Room status, staff roster, permissions, notifications.
- Shared-service requirements: Workflow engine, escalation, SLA, mobile access.
- Standalone product potential: Hotel task and CMMS products are sold separately. A shared task service may also sit under the platform.
- Multi-business and multi-workflow applicability: Each business needs its own task types and statuses. Cross-business assignment is unresolved. MBD-004 and MBD-006.
- Research confidence: High for ticket and work-order sequences; lower for concierge procedures.
- Unresolved questions: Whether hotel tasks and horizontal CMMS share one work-order model.
- Evidence gaps: Concierge procedures were not retrieved.
- Origin: Competitor-supported, with stakeholder-requested configurable workflows.

### P3M-006 Outlet operations

- Business purpose: Operate restaurants, spa, golf, and other outlets.
- Target users: Outlet managers and outlet staff.
- Applicable industries: Hospitality outlets; restaurant operations also stand alone.
- Functional scope: POS, spa schedule, tee sheet, outlet inventory.
- Proposed capabilities and features: P3S-020 through P3S-023.
- Supporting competitor capability references: Toast, Book4Time, foreUP, Club Caddie.
- Dependencies: Payments, customer record, inventory.
- Shared-service requirements: Payments, reporting, permissions.
- Standalone product potential: POS, spa, and golf systems are established standalone markets.
- Multi-business and multi-workflow applicability: An outlet can be a business with its own workflows inside a hotel tenant. This is a stakeholder example and is not yet a decided hierarchy.
- Research confidence: Medium for POS sequences; overview-only for spa and golf.
- Unresolved questions: Whether an outlet is a business unit or a department. MBD-002.
- Evidence gaps: Spa and golf procedures were not retrieved.
- Origin: Competitor-supported.

### P3M-007 Sales, events, and groups

- Business purpose: Sell and deliver meetings, events, and group stays.
- Target users: Sales managers, event coordinators.
- Applicable industries: Hospitality; event venues.
- Functional scope: Leads, events, contracts, group intelligence.
- Proposed capabilities and features: P3S-024 through P3S-025.
- Supporting competitor capability references: Tripleseat, Knowland, OPERA sales evidence from earlier research.
- Dependencies: Availability, customer accounts, payments, documents.
- Shared-service requirements: Documents, approvals, reporting.
- Standalone product potential: Sales and catering systems are marketed separately.
- Multi-business and multi-workflow applicability: Event workflows differ from stay workflows and may need their own statuses.
- Research confidence: Medium. Tripleseat sequence is dated 2022. Knowland is overview-only.
- Unresolved questions: Group block ownership between sales and property operations.
- Evidence gaps: Several registered sales products remain uninvestigated.
- Origin: Competitor-supported.

### P3M-008 Payments and settlement

- Business purpose: Take payment and settle a customer account.
- Target users: Front office, finance, outlet cashiers.
- Applicable industries: Hospitality and other businesses that take payment.
- Functional scope: Authorization, capture, folio settlement, fraud scoring.
- Proposed capabilities and features: P3S-026 through P3S-027.
- Supporting competitor capability references: Apaleo Pay, Agilysys Pay overview, Sertifi overview.
- Dependencies: Folio or invoice, payment provider, permissions.
- Shared-service requirements: Payment service, audit, fraud review workflow.
- Standalone product potential: Payment products are often sold as integrations. Standalone workzenX payment commercialization is not supported by current evidence.
- Multi-business and multi-workflow applicability: Settlement rules may differ by business and legal entity. MBD-002.
- Research confidence: Medium. Apaleo evidence is an API sequence.
- Unresolved questions: Whether payment is a shared platform service or a finance module.
- Evidence gaps: Hotelier click paths for several payment products were not retrieved.
- Origin: Competitor-supported. Integration-dependent.

### P3M-009 Finance, planning, and expense

- Business purpose: Account, budget, and control spend.
- Target users: Finance, department managers, employees submitting expenses.
- Applicable industries: Horizontal, including hospitality.
- Functional scope: Accounting records, budgets, forecasts, expense reports.
- Proposed capabilities and features: P3S-028 through P3S-030.
- Supporting competitor capability references: Xero partial invoice evidence, Sage Intacct Planning, FairPlanner overview, Sage Expense Management, ProfitSword.
- Dependencies: Operational revenue feeds, approvals, legal-entity structure.
- Shared-service requirements: Approvals, reporting, permissions.
- Standalone product potential: Accounting, planning, and expense products are sold separately. Hospitality-specific planning may be a bundle rather than a separate functional domain.
- Multi-business and multi-workflow applicability: Budgets and expenses need business or entity scope. Consolidated reporting remains MBD-008.
- Research confidence: Medium to high for examined procedures; FairPlanner remains overview-only.
- Unresolved questions: USALI treatment remains blocked by GAP-0004.
- Evidence gaps: FairPlanner procedures were not retrieved.
- Origin: Competitor-supported.

### P3M-010 Procurement and inventory

- Business purpose: Buy, receive, and control stock.
- Target users: Purchasing, storekeepers, outlet managers.
- Applicable industries: Horizontal and hospitality.
- Functional scope: Requisitions, purchase orders, receiving, storerooms.
- Proposed capabilities and features: P3S-031.
- Supporting competitor capability references: BirchStreet and Eatec capabilities from earlier tranches.
- Dependencies: Approvals, suppliers, finance.
- Shared-service requirements: Workflow, master data, reporting.
- Standalone product potential: Procurement suites are sold separately.
- Multi-business and multi-workflow applicability: Sites and storerooms may isolate stock while purchasing rules differ by business.
- Research confidence: Medium. Earlier investigations remain partial.
- Unresolved questions: Shared supplier master versus business-level stock. MBD-005.
- Evidence gaps: Remaining procurement products were not investigated in this tranche.
- Origin: Competitor-supported.

### P3M-011 Workforce

- Business purpose: Schedule work, record time, and pay people.
- Target users: Managers, employees, payroll.
- Applicable industries: Horizontal and hospitality.
- Functional scope: Scheduling, attendance, leave, payroll inputs.
- Proposed capabilities and features: P3S-032.
- Supporting competitor capability references: Deputy, Homebase, Jibble, ADP, Zoho People.
- Dependencies: Organization structure, approvals, payroll rules.
- Shared-service requirements: Identity, permissions, notifications.
- Standalone product potential: Workforce and payroll products are established standalone markets.
- Multi-business and multi-workflow applicability: An employee may work in more than one business. Role applicability is MBD-004.
- Research confidence: Medium to high for examined procedures. Regional workforce rules remain incomplete.
- Unresolved questions: Which role applies to a cross-business task.
- Evidence gaps: GAP-0018 and dated ADP evidence.
- Origin: Competitor-supported, plus stakeholder-requested multi-business employment.

### P3M-012 Learning and standards

- Business purpose: Train staff and keep operating standards visible.
- Target users: Managers and employees.
- Applicable industries: Hospitality and other multi-site operators.
- Functional scope: Courses, assignment, completion, standards content.
- Proposed capabilities and features: P3S-033.
- Supporting competitor capability references: Typsy overview.
- Dependencies: Roles, locations, optional external LMS.
- Shared-service requirements: Identity, notifications, reporting.
- Standalone product potential: Hospitality LMS products are marketed separately. Evidence is overview-only.
- Multi-business and multi-workflow applicability: Training can be assigned by role and location.
- Research confidence: Low to medium.
- Unresolved questions: Whether learning is a shared service or a people module.
- Evidence gaps: Assignment procedure was not retrieved.
- Origin: Competitor-supported.

### P3M-013 Guest technology and access

- Business purpose: Control room access, guest connectivity, and in-room media.
- Target users: Front office, IT, security.
- Applicable industries: Hospitality.
- Functional scope: Digital keys, Wi-Fi access, interactive television.
- Proposed capabilities and features: P3S-034 through P3S-036.
- Supporting competitor capability references: Ambiance Cloud, ElevenOS, SONIFI.
- Dependencies: Stay record, devices, optional loyalty.
- Shared-service requirements: Identity, integration, device management.
- Standalone product potential: These are commonly specialist products. Independent workzenX commercialization is not established by the overview evidence.
- Multi-business and multi-workflow applicability: Property-specific configuration is likely. Not examined at procedure level.
- Research confidence: Low to medium.
- Unresolved questions: Which functions are native and which remain integrations.
- Evidence gaps: No operator procedures were retrieved.
- Origin: Competitor-supported. Integration-dependent.

### P3M-014 Facilities, energy, and sustainability

- Business purpose: Maintain assets and record environmental performance.
- Target users: Engineering, sustainability, finance.
- Applicable industries: Hospitality and other facilities.
- Functional scope: Work orders, guestroom energy, sustainability data, parking access.
- Proposed capabilities and features: P3S-037 through P3S-039.
- Supporting competitor capability references: MaintainX, Transcendent, INNCOM, Greenview Portal, SKIDATA.
- Dependencies: Assets, meters or invoices, work workflows.
- Shared-service requirements: Tasks, reporting, documents.
- Standalone product potential: CMMS, energy, sustainability, and parking are separate markets. Parking and casino integration are specialist.
- Multi-business and multi-workflow applicability: Portfolio reporting and property-level data collection both appear in competitor overviews.
- Research confidence: Medium for MaintainX work orders; overview-only for energy, sustainability, and parking.
- Unresolved questions: Whether parking belongs with guest technology or facilities.
- Evidence gaps: Procedures for energy, sustainability, and parking were not retrieved.
- Origin: Competitor-supported.

### P3M-015 Demand generation

- Business purpose: Attract direct demand through websites, metasearch, and offers.
- Target users: Marketing and e-commerce.
- Applicable industries: Hospitality.
- Functional scope: Website content, metasearch, ancillary offers, call-center booking support.
- Proposed capabilities and features: P3S-040 through P3S-042.
- Supporting competitor capability references: Milestone, Triptease, Aven Retailing, Aven Voice Agent.
- Dependencies: Rates, availability, content, payments.
- Shared-service requirements: Content, integration, reporting.
- Standalone product potential: Website, metasearch, and upsell products are marketed separately.
- Multi-business and multi-workflow applicability: Offers and websites are usually property or brand specific.
- Research confidence: Low to medium. Overview evidence only.
- Unresolved questions: Boundary between booking engine, website, and retailing.
- Evidence gaps: No operator procedures were retrieved.
- Origin: Competitor-supported.

### P3M-016 Membership and specialist operations

- Business purpose: Cover club membership and casino hospitality operations that are not core hotel stay functions.
- Target users: Club operators, casino operators.
- Applicable industries: Clubs, golf and country clubs, casino hotels.
- Functional scope: Membership billing, club operations, casino system integration.
- Proposed capabilities and features: P3S-043 through P3S-044.
- Supporting competitor capability references: Clubessential overview, Club Caddie membership billing overview. OASIS page was inaccessible.
- Dependencies: Customer records, payments, specialist external systems.
- Shared-service requirements: Identity, payments, reporting.
- Standalone product potential: Club and casino systems are specialist markets. Casino capability evidence was not retrieved in this tranche.
- Multi-business and multi-workflow applicability: A tenant may operate a hotel and a club or casino as different businesses. Not decided.
- Research confidence: Low.
- Unresolved questions: Whether casino integration is in scope as a native module or only as an integration.
- Evidence gaps: OASIS HTTP 403. GAP-0026.
- Origin: Competitor-supported where examined; casino function remains an evidence gap.

## Views

Hospitality-specific modules: P3M-001, P3M-002, P3M-003, P3M-007, P3M-013, P3M-015, and the hospitality parts of P3M-004, P3M-005, P3M-006, and P3M-016.

Horizontal and cross-industry modules: P3M-008 through P3M-012, P3M-014, and the shared platform services in [SHARED_PLATFORM_SERVICES_CATALOG.md](SHARED_PLATFORM_SERVICES_CATALOG.md).

A module can contain both hospitality-specific and horizontal functions. The split is a review view, not a packaging decision.
