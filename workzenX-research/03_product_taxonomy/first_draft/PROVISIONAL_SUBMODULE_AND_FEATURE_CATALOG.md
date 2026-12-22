# Provisional submodule and feature catalog

Date: 2026-12-22
Status: Draft for sponsor review. Identifiers are provisional and are not approved feature IDs.

Each submodule records the fields required for sponsor review. Features are proposed names only.

## P3M-001 Property operations

### P3S-001 Stay reservations

- Proposed name: Stay reservations
- Business purpose: Create and change a lodging reservation.
- Target users: Front office and reservations.
- Applicable industries: Lodging.
- Functional scope: Availability, reservation create and change, cancellation.
- Proposed capabilities and features: P3F-001 Create reservation; P3F-002 Modify reservation; P3F-003 Cancel reservation.
- Supporting competitor capability references: Investigated PMS reservation capabilities, including OPERA Cloud and Mews.
- Dependencies: Inventory, rates, guest profile.
- Shared-service requirements: Permissions, audit, notifications.
- Standalone product potential: Usually part of a PMS; reservation products also exist. Not decided.
- Multi-business and multi-workflow applicability: Lodging-specific workflow.
- Research confidence: High for examined PMS products.
- Unresolved questions: Central versus property reservation ownership.
- Evidence gaps: Uninvestigated PMS products remain.
- Origin: Competitor-supported.

### P3S-002 Room inventory and status

- Proposed name: Room inventory and status
- Business purpose: Know which rooms can be sold and their current condition.
- Target users: Front office and housekeeping.
- Applicable industries: Lodging.
- Functional scope: Room status, assignment, out-of-order control.
- Proposed capabilities and features: P3F-004 Update room status; P3F-005 Assign room.
- Supporting competitor capability references: Examined PMS room-status capabilities.
- Dependencies: Housekeeping and maintenance tasks.
- Shared-service requirements: Audit and permissions.
- Standalone product potential: Not supported as a separate commercial product by current evidence.
- Multi-business and multi-workflow applicability: Property-specific.
- Research confidence: High for examined products.
- Unresolved questions: Shared inventory across businesses is not applicable to a non-lodging business.
- Evidence gaps: Remaining PMS products.
- Origin: Competitor-supported.

### P3S-003 Arrival and departure

- Proposed name: Arrival and departure
- Business purpose: Check a guest in and out.
- Target users: Front office.
- Applicable industries: Lodging.
- Functional scope: Check-in, check-out, registration details.
- Proposed capabilities and features: P3F-006 Check in; P3F-007 Check out.
- Supporting competitor capability references: Examined PMS arrival and departure capabilities.
- Dependencies: Reservation, room status, folio, optional digital key.
- Shared-service requirements: Identity checks where configured, notifications.
- Standalone product potential: Not supported as a separate product by current evidence.
- Multi-business and multi-workflow applicability: Lodging-specific.
- Research confidence: High for examined products.
- Unresolved questions: Mobile check-in boundary with guest journey tools.
- Evidence gaps: Some PMS mobile procedures remain incomplete.
- Origin: Competitor-supported.

### P3S-004 Guest folio

- Proposed name: Guest folio
- Business purpose: Record charges and settlement for a stay.
- Target users: Front office and finance.
- Applicable industries: Lodging.
- Functional scope: Post charges, transfer charges, settle folio.
- Proposed capabilities and features: P3F-008 Post charge; P3F-009 Settle folio.
- Supporting competitor capability references: PMS folio capabilities; Apaleo Pay folio payment sequence.
- Dependencies: Payments, taxes, outlet charges.
- Shared-service requirements: Audit, permissions, payment service.
- Standalone product potential: Not supported as a separate product by current evidence.
- Multi-business and multi-workflow applicability: Folio rules may differ by property and legal entity.
- Research confidence: Medium to high.
- Unresolved questions: Tax engines remain regionally incomplete.
- Evidence gaps: GAP-0015, GAP-0016, GAP-0019.
- Origin: Competitor-supported.

## P3M-002 Distribution and booking

### P3S-005 Channel inventory

- Proposed name: Channel inventory
- Business purpose: Keep channel availability and restrictions consistent.
- Target users: Distribution users.
- Applicable industries: Lodging distribution.
- Functional scope: Rate, availability, and restriction updates.
- Proposed capabilities and features: P3F-010 Publish availability; P3F-011 Update restrictions.
- Supporting competitor capability references: SiteMinder capabilities.
- Dependencies: PMS or CRS inventory.
- Shared-service requirements: Integration services.
- Standalone product potential: Channel managers are sold separately.
- Multi-business and multi-workflow applicability: Channel rules are property or brand specific.
- Research confidence: Medium.
- Unresolved questions: PMS-native distribution versus separate channel manager.
- Evidence gaps: Other channel managers remain uninvestigated.
- Origin: Competitor-supported. Integration-dependent.

### P3S-006 Direct booking

- Proposed name: Direct booking
- Business purpose: Accept a booking on the business's own channel.
- Target users: Guests and reservations staff.
- Applicable industries: Lodging.
- Functional scope: Booking widget or booking engine checkout.
- Proposed capabilities and features: P3F-012 Complete a direct booking.
- Supporting competitor capability references: STAAH booking-engine capability.
- Dependencies: Inventory, rates, payments.
- Shared-service requirements: Payment service, content.
- Standalone product potential: Booking engines are sold separately.
- Multi-business and multi-workflow applicability: Each selling business needs its own booking configuration.
- Research confidence: Medium.
- Unresolved questions: Website CMS versus booking engine boundary.
- Evidence gaps: Milestone direct-booking procedure was not retrieved.
- Origin: Competitor-supported.

### P3S-007 Central reservations

- Proposed name: Central reservations
- Business purpose: Hold inventory and reservations above a single property.
- Target users: Central reservations.
- Applicable industries: Hotel groups.
- Functional scope: Multi-property availability and reservation intake.
- Proposed capabilities and features: P3F-013 Create a central reservation.
- Supporting competitor capability references: SynXis partial sequence.
- Dependencies: Property inventory, chain identifiers.
- Shared-service requirements: Integration, permissions.
- Standalone product potential: CRS products are sold separately.
- Multi-business and multi-workflow applicability: Chain versus tenant boundary is unresolved.
- Research confidence: Medium.
- Unresolved questions: MBD-001 and MBD-003.
- Evidence gaps: Later SynXis retrieval limits remain in GAP-0025.
- Origin: Competitor-supported.

### P3S-008 Hotel content

- Proposed name: Hotel content
- Business purpose: Keep descriptions, attributes, and media consistent across channels.
- Target users: Content and distribution teams.
- Applicable industries: Lodging.
- Functional scope: Attributes, images, policies, channel distribution of content.
- Proposed capabilities and features: P3F-014 Maintain property content; P3F-015 Distribute content.
- Supporting competitor capability references: Iceportal and Leonardo overview capabilities.
- Dependencies: Channel connections, PMS or CRS where stated.
- Shared-service requirements: Content store, integration.
- Standalone product potential: Content platforms are marketed separately. Procedure evidence is missing.
- Multi-business and multi-workflow applicability: Brand content may be shared; property content may be local.
- Research confidence: Low to medium.
- Unresolved questions: Shared content service versus distribution submodule.
- Evidence gaps: No content-management procedure was retrieved.
- Origin: Competitor-supported.

## P3M-003 Revenue and market intelligence

### P3S-009 Pricing controls

- Proposed name: Pricing controls
- Business purpose: Set and publish selling prices.
- Target users: Revenue managers.
- Applicable industries: Lodging.
- Functional scope: Base price, minimum price, price upload.
- Proposed capabilities and features: P3F-016 Set base price; P3F-017 Upload prices.
- Supporting competitor capability references: RoomPriceGenie DCAP records; IDeaS overview.
- Dependencies: Room types, PMS or channel manager.
- Shared-service requirements: Audit, optional approval.
- Standalone product potential: RMS products are sold separately.
- Multi-business and multi-workflow applicability: Pricing strategy is business-specific.
- Research confidence: Medium to high for RoomPriceGenie.
- Unresolved questions: Automated versus approved rate publication.
- Evidence gaps: IDeaS procedures.
- Origin: Competitor-supported.

### P3S-010 Market intelligence

- Proposed name: Market intelligence
- Business purpose: Compare demand and competitor rates.
- Target users: Revenue and commercial teams.
- Applicable industries: Lodging.
- Functional scope: Rate shopping, demand signals, comp set.
- Proposed capabilities and features: P3F-018 Review competitor rates.
- Supporting competitor capability references: Lighthouse overview.
- Dependencies: External market data.
- Shared-service requirements: Reporting.
- Standalone product potential: Market-intelligence products are sold separately.
- Multi-business and multi-workflow applicability: Comp sets are property-specific; portfolio views are reporting.
- Research confidence: Low to medium.
- Unresolved questions: Whether recommendations write prices automatically.
- Evidence gaps: No Lighthouse procedure was retrieved.
- Origin: Competitor-supported.

### P3S-011 Rate parity

- Proposed name: Rate parity monitoring
- Business purpose: Detect channel prices that differ from the intended rate.
- Target users: Revenue and distribution.
- Applicable industries: Lodging.
- Functional scope: Shop channels, flag disparities, alert staff.
- Proposed capabilities and features: P3F-019 Review parity violations.
- Supporting competitor capability references: Parity+ overview.
- Dependencies: Channel rates.
- Shared-service requirements: Alerts, reporting.
- Standalone product potential: Parity tools are sold separately.
- Multi-business and multi-workflow applicability: Chain, regional, and hotel views were described at overview level.
- Research confidence: Low to medium.
- Unresolved questions: Legal limits on parity clauses differ by market. Not independently verified.
- Evidence gaps: No parity procedure was retrieved.
- Origin: Competitor-supported.

## P3M-004 Guest relationship and loyalty

### P3S-012 Customer profiles

- Proposed name: Customer profiles
- Business purpose: Store and reuse a customer record.
- Target users: Front office, marketing, sales.
- Applicable industries: Hospitality and horizontal businesses.
- Functional scope: Create, merge, and look up profiles.
- Proposed capabilities and features: P3F-020 Create profile; P3F-021 Merge duplicate profiles.
- Supporting competitor capability references: OPERA profiles; Revinate identity resolution overview; SevenRooms client search.
- Dependencies: Consent and source systems.
- Shared-service requirements: Master data, permissions.
- Standalone product potential: CDP and CRM products are sold separately.
- Multi-business and multi-workflow applicability: Shared profile versus business-owned profile is MBD-005.
- Research confidence: Medium.
- Unresolved questions: Corporate roll-up versus property access.
- Evidence gaps: Revinate configuration steps.
- Origin: Competitor-supported. Stakeholder-requested shared master data.

### P3S-013 Campaigns and segmentation

- Proposed name: Campaigns and segmentation
- Business purpose: Select an audience and send a relevant offer.
- Target users: Marketing.
- Applicable industries: Hospitality and horizontal CRM.
- Functional scope: Segments, campaigns, pipelines.
- Proposed capabilities and features: P3F-022 Create a segment; P3F-023 Create a pipeline.
- Supporting competitor capability references: Revinate segmentation overview; HubSpot pipeline sequence.
- Dependencies: Profiles, consent, messaging.
- Shared-service requirements: Notifications, permissions.
- Standalone product potential: CRM and marketing products are sold separately.
- Multi-business and multi-workflow applicability: HubSpot pipelines show multiple workflows in one account.
- Research confidence: Medium.
- Unresolved questions: Hospitality CRM versus horizontal CRM placement.
- Evidence gaps: Hospitality campaign procedures were not retrieved.
- Origin: Competitor-supported.

### P3S-014 Loyalty

- Proposed name: Loyalty
- Business purpose: Recognize and reward repeat customers.
- Target users: Loyalty administrators and front office.
- Applicable industries: Hospitality; membership businesses.
- Functional scope: Tiers, points, awards, claims.
- Proposed capabilities and features: P3F-024 Maintain membership tier; P3F-025 Redeem an award.
- Supporting competitor capability references: OPERA Cloud Loyalty documentation topics; earlier OPERA loyalty capability.
- Dependencies: Profiles, stays, profile sharing.
- Shared-service requirements: Master data, reporting.
- Standalone product potential: Loyalty is often an add-on to a hotel platform. Commercial treatment is not decided.
- Multi-business and multi-workflow applicability: Cross-brand recognition is described in Oracle materials that were not fully examined.
- Research confidence: Medium for existence; low for procedure.
- Unresolved questions: Whether loyalty is native or an additional product.
- Evidence gaps: Configuration procedures were not examined.
- Origin: Competitor-supported.

### P3S-015 Reputation

- Proposed name: Reputation and feedback
- Business purpose: Collect and respond to guest feedback.
- Target users: Marketing and general managers.
- Applicable industries: Hospitality and other guest businesses.
- Functional scope: Reviews, surveys, response drafting.
- Proposed capabilities and features: P3F-026 Review guest feedback.
- Supporting competitor capability references: TrustYou overview.
- Dependencies: Stay or visit record, review channels.
- Shared-service requirements: Notifications, reporting.
- Standalone product potential: Reputation products are sold separately.
- Multi-business and multi-workflow applicability: Portfolio feedback views were illustrated on the TrustYou homepage and not verified as a workflow.
- Research confidence: Low to medium.
- Unresolved questions: Response workflow and permissions.
- Evidence gaps: No reputation procedure was retrieved.
- Origin: Competitor-supported.

## P3M-005 Service operations and tasks

### P3S-016 Service tickets

- Proposed name: Service tickets
- Business purpose: Record and complete a guest or internal request.
- Target users: Hotel staff.
- Applicable industries: Hospitality; similar request handling elsewhere.
- Functional scope: Create, edit, copy, assign, and close tickets.
- Proposed capabilities and features: P3F-027 Create ticket; P3F-028 Assign ticket.
- Supporting competitor capability references: ALICE ticket sequence.
- Dependencies: Locations, services, roles.
- Shared-service requirements: Workflow, notifications, permissions.
- Standalone product potential: Hotel operations platforms are sold separately.
- Multi-business and multi-workflow applicability: Ticket types and permissions should be business-configurable. Stakeholder-requested.
- Research confidence: High for the examined ALICE sequence.
- Unresolved questions: Cross-business assignment. MBD-004.
- Evidence gaps: Other CAT-017 products remain uninvestigated.
- Origin: Competitor-supported. Stakeholder-requested configurable workflows.

### P3S-017 Work orders

- Proposed name: Work orders
- Business purpose: Plan and close maintenance or engineering work.
- Target users: Engineering and facilities staff.
- Applicable industries: Hospitality and horizontal facilities.
- Functional scope: Create, start, pause, complete, and record solution and cost.
- Proposed capabilities and features: P3F-029 Create work order; P3F-030 Complete work order.
- Supporting competitor capability references: Quore and MaintainX sequences; earlier Transcendent evidence.
- Dependencies: Assets or locations, assignees, permissions.
- Shared-service requirements: Workflow, SLA, notifications.
- Standalone product potential: CMMS products are sold separately.
- Multi-business and multi-workflow applicability: Assignment and visibility rules differ by role and site.
- Research confidence: High for examined sequences.
- Unresolved questions: One work-order model or separate hotel and horizontal models.
- Evidence gaps: Other CMMS products remain uninvestigated.
- Origin: Competitor-supported.

### P3S-018 Housekeeping

- Proposed name: Housekeeping
- Business purpose: Assign and track room cleaning.
- Target users: Housekeeping managers and attendants.
- Applicable industries: Lodging.
- Functional scope: Room assignment, cleaning status, inspection.
- Proposed capabilities and features: P3F-031 Assign rooms; P3F-032 Update cleaning status.
- Supporting competitor capability references: Flexkeeping and Optii capabilities from earlier tranches.
- Dependencies: Room status, roster.
- Shared-service requirements: Mobile tasks, notifications.
- Standalone product potential: Housekeeping products are sold separately.
- Multi-business and multi-workflow applicability: Property-specific.
- Research confidence: Medium. Some evidence is dated or partial.
- Unresolved questions: Multi-property assignment.
- Evidence gaps: Flexkeeping help limits remain in GAP-0025.
- Origin: Competitor-supported.

### P3S-019 Concierge

- Proposed name: Concierge itinerary
- Business purpose: Plan guest activities with the guest.
- Target users: Concierge and guest.
- Applicable industries: Hospitality.
- Functional scope: Itinerary, requests, guest communication.
- Proposed capabilities and features: P3F-033 Update guest itinerary.
- Supporting competitor capability references: Alliants Concierge overview.
- Dependencies: Guest profile, outlet availability.
- Shared-service requirements: Messaging, tasks.
- Standalone product potential: Concierge products exist. Procedure evidence is missing.
- Multi-business and multi-workflow applicability: Property-specific guest service.
- Research confidence: Low.
- Unresolved questions: Boundary with guest messaging.
- Evidence gaps: No concierge procedure was retrieved.
- Origin: Competitor-supported.

## Remaining submodules

The same review fields apply to the remaining provisional submodules. They are listed here so the hierarchy is complete enough for sponsor review. None is approved.

| Submodule | Module | Proposed features | Evidence basis | Confidence | Origin |
| --- | --- | --- | --- | --- | --- |
| P3S-020 Restaurant POS | P3M-006 | P3F-034 Take an outlet payment; P3F-035 Maintain menu items | Toast sequences | Medium | Competitor-supported |
| P3S-021 Spa schedule | P3M-006 | P3F-036 Book a treatment | Book4Time overview | Low | Competitor-supported |
| P3S-022 Golf tee sheet | P3M-006 | P3F-037 Book a tee time | foreUP and Club Caddie overviews | Low | Competitor-supported |
| P3S-023 Outlet inventory | P3M-006 | P3F-038 Record outlet stock | Book4Time and Club Caddie overviews | Low | Competitor-supported |
| P3S-024 Event booking | P3M-007 | P3F-039 Create an event | Tripleseat dated sequence | Medium | Competitor-supported |
| P3S-025 Group intelligence | P3M-007 | P3F-040 Review group opportunities | Knowland overview | Low | Competitor-supported |
| P3S-026 Payment capture | P3M-008 | P3F-041 Take a folio payment | Apaleo Pay partial API sequence | Medium | Competitor-supported; integration-dependent |
| P3S-027 Fraud review | P3M-008 | P3F-042 Review a fraud score | Sertifi overview | Low | Competitor-supported |
| P3S-028 Accounting records | P3M-009 | P3F-043 Create an invoice | Xero partial sequence | Medium | Competitor-supported |
| P3S-029 Budget and forecast | P3M-009 | P3F-044 Create a budget | Sage Intacct Planning sequence; FairPlanner overview | Medium | Competitor-supported |
| P3S-030 Expense reports | P3M-009 | P3F-045 Submit an expense report | Sage Expense Management sequence | High | Competitor-supported |
| P3S-031 Purchasing and stock | P3M-010 | P3F-046 Create a requisition | BirchStreet and Eatec sequences | Medium | Competitor-supported |
| P3S-032 Time and schedule | P3M-011 | P3F-047 Publish a schedule; P3F-048 Approve time | Deputy, Homebase, Jibble | Medium | Competitor-supported |
| P3S-033 Training assignment | P3M-012 | P3F-049 Assign training | Typsy overview | Low | Competitor-supported |
| P3S-034 Digital access | P3M-013 | P3F-050 Issue guest access | Ambiance Cloud overview | Low | Competitor-supported; integration-dependent |
| P3S-035 Guest Wi-Fi | P3M-013 | P3F-051 Grant guest Wi-Fi access | ElevenOS overview | Low | Competitor-supported; integration-dependent |
| P3S-036 In-room media | P3M-013 | P3F-052 Present in-room offers | SONIFI overview | Low | Competitor-supported; integration-dependent |
| P3S-037 Energy control | P3M-014 | P3F-053 Set occupancy energy rules | INNCOM overview | Low | Competitor-supported; integration-dependent |
| P3S-038 Sustainability records | P3M-014 | P3F-054 Record sustainability data | Greenview Portal overview | Low | Competitor-supported |
| P3S-039 Parking access | P3M-014 | P3F-055 Control parking access | SKIDATA overview | Low | Competitor-supported |
| P3S-040 Website publishing | P3M-015 | P3F-056 Publish website content | Milestone overview | Low | Competitor-supported |
| P3S-041 Metasearch | P3M-015 | P3F-057 Manage metasearch bids | Triptease overview | Low | Competitor-supported; integration-dependent |
| P3S-042 Ancillary offers | P3M-015 | P3F-058 Sell an ancillary offer | Aven Retailing overview | Low | Competitor-supported; integration-dependent |
| P3S-043 Membership | P3M-016 | P3F-059 Manage membership billing | Clubessential and Club Caddie overviews | Low | Competitor-supported |
| P3S-044 Casino integration | P3M-016 | P3F-060 Exchange casino and hotel guest data | OASIS page inaccessible; earlier category discovery only | Low | Evidence gap; not treated as absent |

## Shared platform submodules

These are specified in the shared platform catalog and are not commercial products by themselves.

| Submodule | Proposed features | Origin |
| --- | --- | --- |
| P3S-045 Organization structure | P3F-061 Define a business unit | Stakeholder-requested; competitor models differ |
| P3S-046 Workflow definition | P3F-062 Create a workflow; P3F-063 Run a workflow | Competitor-supported and stakeholder-requested |
| P3S-047 Approvals and escalation | P3F-064 Submit for approval; P3F-065 Escalate overdue work | Competitor-supported |
| P3S-048 Roles and permissions | P3F-066 Assign a scoped role | Stakeholder-requested |
| P3S-049 Notifications | P3F-067 Send a task notification | Competitor-supported |
| P3S-050 Audit and version history | P3F-068 Review version history | Competitor-supported; Process Street version control |
| P3S-051 Integration gateway | P3F-069 Call a connected system | Competitor-supported; integration-dependent |
| P3S-052 Reporting | P3F-070 Produce a consolidated report | Stakeholder-requested; competitor portfolio views |

Proposed innovations, not yet supported as approved workzenX behavior:

- P3F-071 Allow one employee to hold different roles in different businesses inside one tenant. Stakeholder-requested; competitor evidence is incomplete. MBD-004.
- P3F-072 Activate modules per business without creating a separate tenant. Stakeholder-requested. MBD-009.
- P3F-073 Keep business data isolated while permitting authorized consolidated reporting. Stakeholder-requested. MBD-005 and MBD-008.
