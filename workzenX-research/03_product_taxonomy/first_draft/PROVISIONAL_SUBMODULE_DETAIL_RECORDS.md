# Provisional submodule detail records

Date: 2026-12-22
Status: Draft for sponsor review. These records complete the required fields for submodules that are summarized in the submodule catalog.

## P3S-020 Restaurant POS

- Proposed name: Restaurant POS
- Parent module: P3M-006
- Business purpose: Take and record outlet sales.
- Target users: Outlet cashiers and managers.
- Applicable industries: Restaurants and hotel outlets.
- Functional scope: Menu items, checks, and outlet payment.
- Proposed capabilities and features: P3F-034; P3F-035
- Supporting competitor capability references: Toast payment and menu capabilities.
- Dependencies: Payments, inventory, permissions.
- Shared-service requirements: Payment service and reporting.
- Standalone product potential: POS products are sold separately.
- Multi-business and multi-workflow applicability: An outlet may need its own workflow inside a hotel tenant. Not decided.
- Research confidence: Medium
- Unresolved questions: Whether POS is a module or an outlet submodule.
- Evidence gaps: Other POS products remain uninvestigated.
- Origin: Competitor-supported

## P3S-021 Spa schedule

- Proposed name: Spa schedule
- Parent module: P3M-006
- Business purpose: Book and deliver spa services.
- Target users: Spa staff and guests.
- Applicable industries: Hotel spas and wellness operators.
- Functional scope: Scheduling, online booking, memberships, yield.
- Proposed capabilities and features: P3F-036
- Supporting competitor capability references: Book4Time overview.
- Dependencies: Rooms or therapists, payments, optional PMS room charge.
- Shared-service requirements: Payments, notifications.
- Standalone product potential: Spa systems are marketed separately. Overview evidence only.
- Multi-business and multi-workflow applicability: Spa may be an outlet business with its own booking workflow.
- Research confidence: Low
- Unresolved questions: PMS room-charge dependency.
- Evidence gaps: No spa procedure retrieved.
- Origin: Competitor-supported

## P3S-022 Golf tee sheet

- Proposed name: Golf tee sheet
- Parent module: P3M-006
- Business purpose: Book and operate golf play.
- Target users: Golf staff and golfers.
- Applicable industries: Golf courses and resort golf.
- Functional scope: Tee times, prepayment, starter sheet.
- Proposed capabilities and features: P3F-037
- Supporting competitor capability references: foreUP and Club Caddie overviews.
- Dependencies: Payments, customer record.
- Shared-service requirements: Payments, reporting.
- Standalone product potential: Golf systems are marketed separately.
- Multi-business and multi-workflow applicability: A golf operation may be a separate business in the same tenant. MBD-002.
- Research confidence: Low
- Unresolved questions: Whether golf is in the first commercial scope.
- Evidence gaps: No golf procedure retrieved.
- Origin: Competitor-supported

## P3S-023 Outlet inventory

- Proposed name: Outlet inventory
- Parent module: P3M-006
- Business purpose: Control outlet stock and retail items.
- Target users: Outlet managers.
- Applicable industries: Spa, golf, restaurant.
- Functional scope: Product usage, retail stock.
- Proposed capabilities and features: P3F-038
- Supporting competitor capability references: Book4Time and Club Caddie overviews.
- Dependencies: Purchasing and stock.
- Shared-service requirements: Reporting.
- Standalone product potential: Usually part of an outlet system. Independent commercialization not established.
- Multi-business and multi-workflow applicability: Stock isolation by outlet is unresolved. MBD-005.
- Research confidence: Low
- Unresolved questions: Shared versus outlet stock.
- Evidence gaps: No inventory procedure retrieved.
- Origin: Competitor-supported

## P3S-024 Event booking

- Proposed name: Event booking
- Parent module: P3M-007
- Business purpose: Create and progress an event.
- Target users: Sales and event staff.
- Applicable industries: Hotels and venues.
- Functional scope: Leads, event details, documents, status.
- Proposed capabilities and features: P3F-039
- Supporting competitor capability references: Tripleseat 2022 help article.
- Dependencies: Contacts, rooms, documents, payments.
- Shared-service requirements: Documents, approvals, notifications.
- Standalone product potential: Sales and catering systems are sold separately.
- Multi-business and multi-workflow applicability: Event statuses differ from stay statuses.
- Research confidence: Medium
- Unresolved questions: Current screen path may differ from the 2022 article.
- Evidence gaps: Other sales products uninvestigated.
- Origin: Competitor-supported

## P3S-025 Group intelligence

- Proposed name: Group intelligence
- Parent module: P3M-007
- Business purpose: Find and prioritize group opportunities.
- Target users: Hotel sales.
- Applicable industries: Hotels and destinations.
- Functional scope: Event history, leads, market comparison.
- Proposed capabilities and features: P3F-040
- Supporting competitor capability references: Knowland overview.
- Dependencies: Sales accounts.
- Shared-service requirements: Reporting.
- Standalone product potential: Meetings-intelligence products are sold separately.
- Multi-business and multi-workflow applicability: Portfolio sales views are a reporting question.
- Research confidence: Low
- Unresolved questions: Boundary with CRM.
- Evidence gaps: No Knowland procedure retrieved.
- Origin: Competitor-supported

## P3S-026 Payment capture

- Proposed name: Payment capture
- Parent module: P3M-008
- Business purpose: Take and settle a payment.
- Target users: Cashiers and finance.
- Applicable industries: Hospitality and other payment-taking businesses.
- Functional scope: Authorization, capture, link, terminal, timeout.
- Proposed capabilities and features: P3F-041
- Supporting competitor capability references: Apaleo Pay developer guide.
- Dependencies: Folio or invoice, payment provider.
- Shared-service requirements: Payment service, audit.
- Standalone product potential: Often an integration, not a standalone workzenX product.
- Multi-business and multi-workflow applicability: Settlement may follow legal entity. MBD-002.
- Research confidence: Medium
- Unresolved questions: Hotelier click path not retrieved.
- Evidence gaps: Other payment products remain overview or uninvestigated.
- Origin: Competitor-supported; integration-dependent

## P3S-027 Fraud review

- Proposed name: Fraud review
- Parent module: P3M-008
- Business purpose: Assess payment risk before accepting a transaction.
- Target users: Finance and front office.
- Applicable industries: Hospitality payments.
- Functional scope: Card checks, risk score, accept or reject.
- Proposed capabilities and features: P3F-042
- Supporting competitor capability references: Sertifi overview.
- Dependencies: Payment authorization.
- Shared-service requirements: Audit, permissions.
- Standalone product potential: Sold with authorization tools in the examined offer. Standalone workzenX sale not established.
- Multi-business and multi-workflow applicability: Review permissions may be business-scoped.
- Research confidence: Low
- Unresolved questions: Whether fraud review is a payment feature or a control service.
- Evidence gaps: No procedure retrieved.
- Origin: Competitor-supported

## P3S-028 Accounting records

- Proposed name: Accounting records
- Parent module: P3M-009
- Business purpose: Record financial documents.
- Target users: Finance users.
- Applicable industries: Horizontal and hospitality finance.
- Functional scope: Invoices and accounting entries.
- Proposed capabilities and features: P3F-043
- Supporting competitor capability references: Xero partial sequence.
- Dependencies: Customers, tax setup.
- Shared-service requirements: Permissions, audit.
- Standalone product potential: Accounting products are sold separately.
- Multi-business and multi-workflow applicability: Entity isolation remains open.
- Research confidence: Medium
- Unresolved questions: Xero Central remained unreadable in the prior tranche.
- Evidence gaps: GAP-0025.
- Origin: Competitor-supported

## P3S-029 Budget and forecast

- Proposed name: Budget and forecast
- Parent module: P3M-009
- Business purpose: Plan revenue, cost, and profit.
- Target users: Finance and hotel managers.
- Applicable industries: Hospitality and horizontal planning.
- Functional scope: Budget creation, dimensions, forecasts.
- Proposed capabilities and features: P3F-044
- Supporting competitor capability references: Sage Intacct Planning sequence; FairPlanner overview.
- Dependencies: Accounts, actuals, optional ERP.
- Shared-service requirements: Reporting, permissions.
- Standalone product potential: Planning products are sold separately.
- Multi-business and multi-workflow applicability: Multi-entity budget access was described for Planning.
- Research confidence: Medium
- Unresolved questions: FairPlanner procedure missing.
- Evidence gaps: GAP-0026.
- Origin: Competitor-supported

## P3S-030 Expense reports

- Proposed name: Expense reports
- Parent module: P3M-009
- Business purpose: Submit and approve employee expenses.
- Target users: Employees and approvers.
- Applicable industries: Horizontal.
- Functional scope: Report creation, submission, send-back, resubmission.
- Proposed capabilities and features: P3F-045
- Supporting competitor capability references: Sage Expense Management sequence.
- Dependencies: Expenses, approval roles.
- Shared-service requirements: Approvals, notifications.
- Standalone product potential: Expense products are sold separately. Sage page says the Intacct edition is not sold standalone; that is competitor packaging, not a workzenX decision.
- Multi-business and multi-workflow applicability: Approval chains may differ by business.
- Research confidence: High
- Unresolved questions: Accounting sync procedure not examined in this tranche.
- Evidence gaps: Other expense products uninvestigated.
- Origin: Competitor-supported

## P3S-031 Purchasing and stock

- Proposed name: Purchasing and stock
- Parent module: P3M-010
- Business purpose: Request, order, and hold stock.
- Target users: Purchasing and storekeepers.
- Applicable industries: Horizontal and hospitality.
- Functional scope: Requisitions, orders, sites, approvals.
- Proposed capabilities and features: P3F-046
- Supporting competitor capability references: BirchStreet and Eatec sequences.
- Dependencies: Suppliers, approvals, finance.
- Shared-service requirements: Workflow, master data.
- Standalone product potential: Procurement suites are sold separately.
- Multi-business and multi-workflow applicability: Site-level stock isolation was documented for Eatec.
- Research confidence: Medium
- Unresolved questions: Shared supplier master. MBD-005.
- Evidence gaps: Remaining procurement products.
- Origin: Competitor-supported

## P3S-032 Time and schedule

- Proposed name: Time and schedule
- Parent module: P3M-011
- Business purpose: Schedule staff and approve time.
- Target users: Managers and employees.
- Applicable industries: Horizontal and hospitality.
- Functional scope: Shifts, attendance, approval.
- Proposed capabilities and features: P3F-047; P3F-048
- Supporting competitor capability references: Deputy, Homebase, Jibble.
- Dependencies: Organization structure, roles.
- Shared-service requirements: Identity, notifications.
- Standalone product potential: Workforce products are sold separately.
- Multi-business and multi-workflow applicability: Employees may belong to more than one business. MBD-004.
- Research confidence: Medium
- Unresolved questions: Regional workforce rules incomplete.
- Evidence gaps: GAP-0018.
- Origin: Competitor-supported

## P3S-033 Training assignment

- Proposed name: Training assignment
- Parent module: P3M-012
- Business purpose: Assign learning to staff.
- Target users: Managers and learners.
- Applicable industries: Hospitality and multi-site operators.
- Functional scope: Courses, assignment, completion.
- Proposed capabilities and features: P3F-049
- Supporting competitor capability references: Typsy overview.
- Dependencies: Roles, locations, optional external LMS.
- Shared-service requirements: Identity, reporting.
- Standalone product potential: Hospitality LMS products are marketed separately.
- Multi-business and multi-workflow applicability: Assignment by role and location is stated, not procedurally verified.
- Research confidence: Low
- Unresolved questions: Shared service versus people module.
- Evidence gaps: No assignment procedure retrieved.
- Origin: Competitor-supported

## P3S-034 Digital access

- Proposed name: Digital access
- Parent module: P3M-013
- Business purpose: Issue and control guest and staff access.
- Target users: Front office and security.
- Applicable industries: Lodging.
- Functional scope: Credentials, locks, staff access profiles.
- Proposed capabilities and features: P3F-050
- Supporting competitor capability references: Ambiance Cloud overview.
- Dependencies: Stay record, locks, encoders, optional PMS.
- Shared-service requirements: Integration, audit.
- Standalone product potential: Access systems are specialist products.
- Multi-business and multi-workflow applicability: Multi-property administration was stated at overview level.
- Research confidence: Low
- Unresolved questions: Native versus integrated key issuance.
- Evidence gaps: No procedure retrieved.
- Origin: Competitor-supported; integration-dependent

## P3S-035 Guest Wi-Fi

- Proposed name: Guest Wi-Fi
- Parent module: P3M-013
- Business purpose: Give guests controlled internet access.
- Target users: Hotel IT and guests.
- Applicable industries: Lodging.
- Functional scope: Captive portal, tiers, loyalty enrollment.
- Proposed capabilities and features: P3F-051
- Supporting competitor capability references: ElevenOS overview.
- Dependencies: Network hardware, optional loyalty.
- Shared-service requirements: Identity, integration.
- Standalone product potential: Wi-Fi platforms are specialist products.
- Multi-business and multi-workflow applicability: Brand standards across properties were stated.
- Research confidence: Low
- Unresolved questions: Hardware dependency.
- Evidence gaps: No procedure retrieved. Enseo and Nomadix remain uninvestigated.
- Origin: Competitor-supported; integration-dependent

## P3S-036 In-room media

- Proposed name: In-room media
- Parent module: P3M-013
- Business purpose: Present entertainment and offers in the room.
- Target users: Guests and hotel marketing.
- Applicable industries: Lodging.
- Functional scope: Interactive TV, streaming, promotions.
- Proposed capabilities and features: P3F-052
- Supporting competitor capability references: SONIFI overview.
- Dependencies: PMS, CRM, loyalty where integrated.
- Shared-service requirements: Content, integration.
- Standalone product potential: In-room media is a specialist market.
- Multi-business and multi-workflow applicability: Property or brand configuration likely.
- Research confidence: Low
- Unresolved questions: Revenue share and offer fulfillment.
- Evidence gaps: No procedure retrieved.
- Origin: Competitor-supported; integration-dependent

## P3S-037 Energy control

- Proposed name: Energy control
- Parent module: P3M-014
- Business purpose: Reduce guestroom energy use.
- Target users: Engineering.
- Applicable industries: Lodging.
- Functional scope: Occupancy detection, setbacks, optional PMS status.
- Proposed capabilities and features: P3F-053
- Supporting competitor capability references: INNCOM overview.
- Dependencies: Thermostats, optional PMS.
- Shared-service requirements: Integration, reporting.
- Standalone product potential: Energy systems are specialist products.
- Multi-business and multi-workflow applicability: Property-level control; portfolio reporting not examined.
- Research confidence: Low
- Unresolved questions: Hardware and PMS dependency.
- Evidence gaps: No procedure retrieved.
- Origin: Competitor-supported; integration-dependent

## P3S-038 Sustainability records

- Proposed name: Sustainability records
- Parent module: P3M-014
- Business purpose: Collect and report environmental performance.
- Target users: Property and corporate sustainability teams.
- Applicable industries: Hospitality portfolios.
- Functional scope: Data requests, emissions calculation, certification evidence.
- Proposed capabilities and features: P3F-054
- Supporting competitor capability references: Greenview Portal overview.
- Dependencies: Utility data, documents.
- Shared-service requirements: Documents, reporting.
- Standalone product potential: Sustainability software is a specialist market.
- Multi-business and multi-workflow applicability: Property collection and portfolio reporting both appear in the overview.
- Research confidence: Low
- Unresolved questions: Methodology claims were not independently verified.
- Evidence gaps: No procedure retrieved.
- Origin: Competitor-supported

## P3S-039 Parking access

- Proposed name: Parking access
- Parent module: P3M-014
- Business purpose: Control parking entry, reservation, and payment.
- Target users: Parking operators.
- Applicable industries: Hospitality and other parking sites.
- Functional scope: Access, plate recognition, subscriptions, payment.
- Proposed capabilities and features: P3F-055
- Supporting competitor capability references: SKIDATA overview.
- Dependencies: Parking hardware, payments.
- Shared-service requirements: Integration, payments.
- Standalone product potential: Parking systems are a separate market.
- Multi-business and multi-workflow applicability: Hotel folio posting was not documented on the examined page.
- Research confidence: Low
- Unresolved questions: Placement under facilities versus guest technology.
- Evidence gaps: No procedure retrieved.
- Origin: Competitor-supported

## P3S-040 Website publishing

- Proposed name: Website publishing
- Parent module: P3M-015
- Business purpose: Publish the business website.
- Target users: Marketing.
- Applicable industries: Hospitality and other multi-location businesses.
- Functional scope: Pages, listings, content.
- Proposed capabilities and features: P3F-056
- Supporting competitor capability references: Milestone overview.
- Dependencies: Content, booking connection where used.
- Shared-service requirements: Content service.
- Standalone product potential: Website platforms are sold separately.
- Multi-business and multi-workflow applicability: Brand and property sites may differ.
- Research confidence: Low
- Unresolved questions: Direct-booking boundary.
- Evidence gaps: No publishing procedure retrieved.
- Origin: Competitor-supported

## P3S-041 Metasearch

- Proposed name: Metasearch
- Parent module: P3M-015
- Business purpose: Acquire demand from metasearch and ads.
- Target users: Digital marketing.
- Applicable industries: Lodging.
- Functional scope: Bidding, price match, paid search.
- Proposed capabilities and features: P3F-057
- Supporting competitor capability references: Triptease overview.
- Dependencies: Live rates, website.
- Shared-service requirements: Integration, reporting.
- Standalone product potential: Metasearch products are sold separately.
- Multi-business and multi-workflow applicability: Campaigns are usually property or brand specific.
- Research confidence: Low
- Unresolved questions: Price-match rules.
- Evidence gaps: No procedure retrieved.
- Origin: Competitor-supported; integration-dependent

## P3S-042 Ancillary offers

- Proposed name: Ancillary offers
- Parent module: P3M-015
- Business purpose: Sell services and goods beyond the room.
- Target users: Commercial and reservations staff.
- Applicable industries: Lodging.
- Functional scope: Offers, inventory, fulfillment.
- Proposed capabilities and features: P3F-058
- Supporting competitor capability references: Aven Retailing overview.
- Dependencies: Booking engine, CRS, optional PMS and tasks.
- Shared-service requirements: Payments, tasks.
- Standalone product potential: Upsell products are sold separately.
- Multi-business and multi-workflow applicability: Offers can be deployed across properties according to the overview.
- Research confidence: Low
- Unresolved questions: Fulfillment workflow.
- Evidence gaps: No procedure retrieved.
- Origin: Competitor-supported; integration-dependent

## P3S-043 Membership

- Proposed name: Membership
- Parent module: P3M-016
- Business purpose: Manage member records and billing.
- Target users: Club staff.
- Applicable industries: Clubs and membership businesses.
- Functional scope: Plans, dues, member portal.
- Proposed capabilities and features: P3F-059
- Supporting competitor capability references: Clubessential and Club Caddie overviews.
- Dependencies: Payments, customer record.
- Shared-service requirements: Payments, reporting.
- Standalone product potential: Club systems are a specialist market.
- Multi-business and multi-workflow applicability: Membership may be a business type inside a hospitality tenant.
- Research confidence: Low
- Unresolved questions: Club versus hotel membership boundary.
- Evidence gaps: No membership procedure retrieved.
- Origin: Competitor-supported

## P3S-044 Casino integration

- Proposed name: Casino integration
- Parent module: P3M-016
- Business purpose: Connect casino operations with hospitality guest records.
- Target users: Casino and hotel operators.
- Applicable industries: Casino hotels.
- Functional scope: Player and hotel integration, where a later examination supports it.
- Proposed capabilities and features: P3F-060
- Supporting competitor capability references: OASIS page inaccessible. Earlier category discovery retained.
- Dependencies: Casino system, hotel system.
- Shared-service requirements: Integration gateway.
- Standalone product potential: Casino systems are specialist. Current evidence does not support a workzenX commercialization claim.
- Multi-business and multi-workflow applicability: Casino and hotel may be separate businesses. Not decided.
- Research confidence: Low
- Unresolved questions: Whether this is a native module or an integration only.
- Evidence gaps: HTTP 403. GAP-0026.
- Origin: Evidence gap

## P3S-045 Organization structure

- Proposed name: Organization structure
- Parent module: P3M platform
- Business purpose: Represent tenant, business, and unit structure.
- Target users: Administrators.
- Applicable industries: All industries in scope.
- Functional scope: Business units, legal entities, membership of units.
- Proposed capabilities and features: P3F-061
- Supporting competitor capability references: Earlier Dynamics, Odoo, Zoho, Deputy, and Okta evidence; Revinate group overview.
- Dependencies: Identity.
- Shared-service requirements: Permissions, audit.
- Standalone product potential: Not a standalone commercial product.
- Multi-business and multi-workflow applicability: This is the stakeholder multi-business requirement.
- Research confidence: Medium for competitor variation; low for the workzenX model.
- Unresolved questions: MBD-001 through MBD-003.
- Evidence gaps: No stakeholder confirmation.
- Origin: Stakeholder-requested

## P3S-046 Workflow definition

- Proposed name: Workflow definition
- Parent module: P3M platform
- Business purpose: Define and run configurable workflows.
- Target users: Administrators and operators.
- Applicable industries: All industries in scope.
- Functional scope: Templates, definitions, instances, statuses, conditions.
- Proposed capabilities and features: P3F-062; P3F-063
- Supporting competitor capability references: Process Street, Jira, HubSpot pipelines.
- Dependencies: Roles, business scope.
- Shared-service requirements: Permissions, audit.
- Standalone product potential: Workflow products exist, but the platform service is not itself a packaging decision.
- Multi-business and multi-workflow applicability: Multiple workflows per business are required. MBD-006 and MBD-007.
- Research confidence: Medium
- Unresolved questions: Template authority.
- Evidence gaps: Cross-business workflow ownership unexamined.
- Origin: Competitor-supported and stakeholder-requested

## P3S-047 Approvals and escalation

- Proposed name: Approvals and escalation
- Parent module: P3M platform
- Business purpose: Route work for approval and escalate overdue work.
- Target users: Approvers and supervisors.
- Applicable industries: All industries in scope.
- Functional scope: Approval chains, send-back, escalation, due dates.
- Proposed capabilities and features: P3F-064; P3F-065
- Supporting competitor capability references: Sage Expense send-back; Quore guest-request escalation; earlier Deputy approval.
- Dependencies: Workflow, roles.
- Shared-service requirements: Notifications, SLA.
- Standalone product potential: Not separately commercialized in this draft.
- Multi-business and multi-workflow applicability: Approval scope across businesses is unresolved.
- Research confidence: Medium
- Unresolved questions: SLA configuration steps.
- Evidence gaps: SLA setup procedures not retrieved.
- Origin: Competitor-supported

## P3S-048 Roles and permissions

- Proposed name: Roles and permissions
- Parent module: P3M platform
- Business purpose: Limit actions by role and scope.
- Target users: Administrators.
- Applicable industries: All industries in scope.
- Functional scope: Scoped roles, business permissions.
- Proposed capabilities and features: P3F-066
- Supporting competitor capability references: ALICE, Quore, HubSpot, MaintainX permission statements.
- Dependencies: Organization structure.
- Shared-service requirements: Identity, audit.
- Standalone product potential: Not a standalone product.
- Multi-business and multi-workflow applicability: Scoped roles are stakeholder-requested.
- Research confidence: Medium
- Unresolved questions: Cross-business role rule. MBD-004.
- Evidence gaps: Permission matrices not fully examined.
- Origin: Stakeholder-requested

## P3S-049 Notifications

- Proposed name: Notifications
- Parent module: P3M platform
- Business purpose: Tell users that work or a guest event needs attention.
- Target users: All operational users.
- Applicable industries: All industries in scope.
- Functional scope: Task, escalation, and guest notifications.
- Proposed capabilities and features: P3F-067
- Supporting competitor capability references: Quore escalation notifications; ALICE ticket workflow.
- Dependencies: Workflow, staff alert devices where used.
- Shared-service requirements: Messaging.
- Standalone product potential: Notification services are usually platform services.
- Multi-business and multi-workflow applicability: Business-specific notification rules are likely.
- Research confidence: Medium
- Unresolved questions: Staff panic devices versus ordinary notifications.
- Evidence gaps: Staff-alert procedure not retrieved.
- Origin: Competitor-supported

## P3S-050 Audit and version history

- Proposed name: Audit and version history
- Parent module: P3M platform
- Business purpose: Keep a history of workflow and record changes.
- Target users: Administrators and auditors.
- Applicable industries: All industries in scope.
- Functional scope: Version numbers, restore, compare, activity history.
- Proposed capabilities and features: P3F-068
- Supporting competitor capability references: Process Street version-control help.
- Dependencies: Workflow definitions.
- Shared-service requirements: Audit store.
- Standalone product potential: Not a standalone product.
- Multi-business and multi-workflow applicability: Versioning across businesses was not examined.
- Research confidence: Medium
- Unresolved questions: Which records must be versioned.
- Evidence gaps: Other products' versioning not examined.
- Origin: Competitor-supported

## P3S-051 Integration gateway

- Proposed name: Integration gateway
- Parent module: P3M platform
- Business purpose: Exchange data with external systems.
- Target users: Integration administrators.
- Applicable industries: All industries in scope.
- Functional scope: Authentication, API calls, channel and PMS connections.
- Proposed capabilities and features: P3F-069
- Supporting competitor capability references: Oracle Hospitality Integration Platform sequence; earlier Boomi evidence.
- Dependencies: External systems, credentials.
- Shared-service requirements: Security, audit.
- Standalone product potential: Integration platforms are sold separately. Native gateway packaging is not decided.
- Multi-business and multi-workflow applicability: Connections may be tenant-wide or business-specific.
- Research confidence: Medium
- Unresolved questions: Tenant versus environment isolation.
- Evidence gaps: Shiji Platform product procedures not examined in this tranche.
- Origin: Competitor-supported; integration-dependent

## P3S-052 Reporting

- Proposed name: Reporting
- Parent module: P3M platform
- Business purpose: Report inside a business and across authorized businesses.
- Target users: Managers and finance.
- Applicable industries: All industries in scope.
- Functional scope: Operational reports, consolidated reports.
- Proposed capabilities and features: P3F-070
- Supporting competitor capability references: ProfitSword import and earlier reporting evidence; portfolio overviews.
- Dependencies: Source transactions, permissions.
- Shared-service requirements: Data isolation, audit.
- Standalone product potential: BI products are sold separately. Consolidated reporting is also a platform need.
- Multi-business and multi-workflow applicability: Consolidated reporting versus isolation is MBD-008.
- Research confidence: Medium
- Unresolved questions: Who may see another business's data.
- Evidence gaps: Hospitality BI procedures beyond actuals import remain limited.
- Origin: Stakeholder-requested
