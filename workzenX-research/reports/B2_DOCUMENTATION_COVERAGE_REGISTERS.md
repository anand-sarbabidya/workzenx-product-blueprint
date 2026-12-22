# Documentation coverage registers

Date: 2026-12-22

Canonical register: [documentation_coverage.csv](../data/documentation_coverage.csv)

No coverage percentage is calculated. The declared research units do not form a complete denominator for any product. Absence from examined documentation is not evidence that a capability does not exist.

The register now distinguishes review scope, extraction scope, and pending subsections. Extracting capabilities from selected sections of a chapter is recorded as partial-unit review and selected-section extraction. No unit is marked complete extraction of the declared documentation unit. Capability and claim links are in [capability_coverage_links.csv](../data/capability_coverage_links.csv).

No investigated product is publicly documented coverage complete.

## PR-0001 OPERA Cloud Property Management

Declared scope: Release 26.5 user guide chapters identified from the retrieved guide, plus the product page and the 26.4 contents cross-check.

| Disposition | Units |
| --- | --- |
| Retrieved | 1 |
| Capabilities extracted | 16 |
| Reviewed | 2 |
| Reviewed with no new capability | 1 |
| Pending | 3 |

Pending units are the legacy mobile part, administration configuration procedures, and toolbox utilities other than data synchronization.

Channel, miscellaneous, mobile task companion, and toolbox synchronization were reviewed after the first deepening pass. Administration configuration procedures, legacy mobile documentation, remaining toolbox utilities, and unextracted procedures inside reviewed chapters remain pending. Chapters marked Capabilities extracted were not exhausted.

## PR-0226 Optii

Declared scope: Learning Center categories and the articles examined in the pilot and deepening pass.

Current register: 26 units. Capabilities extracted 10, Pending 13, Retrieved 1, Reviewed 1, Duplicate 1.

The learning center and housekeeping category inventories were retrieved. Housekeeping room assignment and the housekeeping history report were examined. Pending categories still include onboarding, platform settings, remaining housekeeping and service lessons, reports beyond the history-report lesson, webinars, FAQs, troubleshooting, multilingual tutorials, guest messaging, above-property dashboard documentation beyond the examined release notes, and API documentation.

## PR-0227 Homebase

Declared scope: the help-center topic catalog and the articles examined for scheduling, time clocks, time off, timesheets, and payroll.

Current register: 26 units. Capabilities extracted 13, Pending 11, Retrieved 1, Reviewed 1.

Task Manager, off-cycle payroll, payroll eligibility, announcements, and job posting were examined. Remaining schedule, time, payroll, team, hiring, integration, settings, billing, team-member, mobile, and plan articles remain pending.

## PR-0228 ClickUp

Declared scope: examined task, view, automation, custom-field, dependency, checklist, template, import, and task-section articles, plus categories not yet inventoried.

Current register: 22 units. Capabilities extracted 16, Pending 5, Retrieved 1.

The help-center category list was retrieved. Intro articles for Docs, Chat, Dashboards, time tracking, and the mobile app were examined. Hierarchy administration, Whiteboards, Goals, API and webhooks, plan comparison, release notes, and non-spreadsheet imports remain pending.

## B-2.B1.1 products

PR-0011 now includes the rendered check-out report and space-status articles. A guessed space-status URL returned an invalid page and is recorded Unavailable. Remaining Mews categories are pending.

PR-0013 now includes the channel-distribution FAQ, role configuration, and a re-examination of folio accounting actions. Remaining Cloudbeds categories are pending.

PR-0014 help is blocked by login. Knowledge-center videos remain pending. The brochure was examined only as marketing description.

Remaining documentation work for the seven earlier partial products is unchanged by this tranche:

- PR-0001: administration configuration procedures, legacy mobile documentation, remaining toolbox utilities, and unextracted procedures inside reviewed chapters
- PR-0226: pending Optii help categories beyond the examined housekeeping, service, and report articles
- PR-0227: remaining schedule, time, payroll, team, hiring, integration, settings, billing, mobile, and plan articles
- PR-0228: hierarchy administration, Whiteboards, Goals, API and webhooks, plan comparison, release notes, and non-spreadsheet imports
- PR-0011: remaining Mews help categories
- PR-0013: remaining Cloudbeds help categories
- PR-0014: login-blocked help and pending knowledge-center videos

No earlier product was marked coverage complete.

## B-2.B1.2 products

Canonical assignment remains B-2.B1. The tranche identifier is B-2.B1.2. Each extracted capability is linked to its documentation unit in [capability_coverage_links.csv](../data/capability_coverage_links.csv). Extracted units are partial-unit reviews with selected-section extraction. No B-2.B1.2 unit is marked complete extraction of a declared documentation unit.

### PR-0019 Yanolja Cloud Solution

Declared scope: official identity pages, the help portal, and the indexed official articles that were examined.

| Disposition | Units |
| --- | --- |
| Retrieved | 1 |
| Capabilities extracted | 6 |
| Unavailable | 1 |

Direct help retrieval required login and is recorded Unavailable. Indexed official article text supported the extracted records as partial verification. Remaining help articles were not examined.

### PR-0020 Protel Cloud PMS

Declared scope: Planet product and support pages, plus examined protel HMS help articles.

| Disposition | Units |
| --- | --- |
| Retrieved | 1 |
| Capabilities extracted | 4 |

The public help identifies protel HMS. Cloud-specific applicability remains unresolved. Other help topics remain unexamined.

### PR-0022 FLEX PMS

Declared scope: the official product page and the reservation help topic.

| Disposition | Units |
| --- | --- |
| Capabilities extracted | 1 |
| Unavailable | 2 |

The help host did not resolve. The extracted reservation record is overview-only. The new-reservation procedure remains Unavailable.

### PR-0027 Hotelogix

Declared scope: FrontDesk FAQ and the manual archive.

| Disposition | Units |
| --- | --- |
| Retrieved | 1 |
| Capabilities extracted | 4 |
| Pending | 1 |

FAQ procedures were examined. The Single Reservation manual body remains Pending.

### PR-0028 IDS Next

Declared scope: official homepage and front-office product pages.

| Disposition | Units |
| --- | --- |
| Reviewed | 1 |
| Capabilities extracted | 2 |
| Unavailable | 1 |

Product pages describe functions. The official front-office procedure manual was not public and is Unavailable. Extracted records are overview-only.

### PR-0051 Guestline Evo

Declared scope: examined Rezlynx help articles, Access Evo getting-started help, and the Guestline Evo campaign page.

| Disposition | Units |
| --- | --- |
| Retrieved | 1 |
| Capabilities extracted | 7 |

Extracted Rezlynx procedures remain partially verified against PR-0051 because Guestline Evo versus Rezlynx identity is unresolved. Remaining help articles are unexamined.

### PR-0054 Stayntouch PMS

Declared scope: examined reservation, check-in, checkout, and open-balance checkout help articles.

| Disposition | Units |
| --- | --- |
| Retrieved | 1 |
| Capabilities extracted | 4 |

Other Stayntouch help articles remain unexamined.

### PR-0061 RoomRaccoon

Declared scope: the Ticket Centre and the booking-confirmation article.

| Disposition | Units |
| --- | --- |
| Capabilities extracted | 1 |
| Unavailable | 2 |

The help host did not resolve. Indexed confirmation-article text was examined. The reservation-creation procedure remains Unavailable.

### PR-0062 Apaleo

Declared scope: examined help articles and the help-center article search.

| Disposition | Units |
| --- | --- |
| Retrieved | 1 |
| Capabilities extracted | 8 |
| Pending | 1 |

Examined article bodies were retrieved through the public help API. The unit-condition update guide remains Pending. Remaining help articles are unexamined.

### PR-0065 Daylight PMS

Declared scope: the official product page and examined check-in, accompanying-guest, and key-making documentation.

| Disposition | Units |
| --- | --- |
| Retrieved | 1 |
| Capabilities extracted | 3 |
| Unavailable | 1 |
| Pending | 1 |

Reservation creation returned a failed retrieval and is Unavailable. Checkout procedure remains Pending. Documentation paths still use the former Shiji Enterprise Platform name.

## B-2.XD cross-domain tranche

Declared scope: selected official pages and help articles examined for the 24 authorized products. Each product also has a pending unit for remaining documentation. No product is coverage complete.

| Product | Coverage result |
| --- | --- |
| PR-0149 Process Street | Four capability units extracted. Workflow-versus-run article reviewed. Remaining help pending. |
| PR-0143 Jira | Two capability units extracted. Workflow overview reviewed. Remaining administration help pending. |
| PR-0126 monday.com | Two capability units extracted. Remaining help pending. |
| PR-0152 Microsoft Dynamics 365 | Two units extracted. Hierarchy unit is overview only. Remaining documentation pending. |
| PR-0139 Odoo | Multi-company documentation extracted. Remaining documentation pending. |
| PR-0136 Zoho People | Approval and workflow units extracted. Organization-structure and multi-organization articles were later extracted. Remaining help pending. |
| PR-0138 Jibble | Two capability units extracted. Remaining help pending. |
| PR-0128 ADP | Dated payroll help extracted and partially verified. Homepage reviewed for identity. Current payroll screens pending. |
| PR-0090 Deputy | Location-manager help extracted. Add-another-business article was later extracted. Remaining help pending. |
| PR-0052 SiteMinder | help.siteminder.com unavailable. Zendesk inventory article extracted and partially verified. Official help-platform inventory and multi-property rate-plan articles were later extracted. Remaining help pending. |
| PR-0208 SynXis CRS | Developer reservation page extracted from an earlier capture and partially verified. Remaining documentation pending. |
| PR-0113 STAAH Booking Engine | Help center reviewed. Widget article extracted and partially verified because the title uses Access Evo. Remaining help pending. |
| PR-0092 IDeaS RMS | Product page extracted as overview. Help unavailable. Remaining documentation pending. |
| PR-0115 Revinate | Product page extracted as overview. Remaining documentation pending. |
| PR-0117 Canary Technologies | Check-in guide extracted as a partial sequence. Remaining documentation pending. |
| PR-0094 Flexkeeping | Product page extracted as overview. A 2020 scheduling article was later extracted as a partial sequence. Mews identity page reviewed. Mews help article unavailable. Remaining documentation pending. |
| PR-0089 Transcendent | Product page extracted as overview. Scheduled-work help was later extracted. CapEx procedures remain pending. |
| PR-0118 Toast | Two help articles extracted. Remaining help pending. |
| PR-0129 Xero | Product FAQ extracted as a partial sequence. Xero Central unavailable. Remaining documentation pending. |
| PR-0229 BirchStreet | Inventory user guide extracted. Remaining guides pending. |
| PR-0016 Eatec | Product page extracted as overview. The public user guide was later retrieved for requisitions, purchase orders, sites, and document approvals. Remaining guide topics pending. |
| PR-0220 Okta | Application-assignment help extracted. Realm-creation help was later extracted. Remaining help pending. |
| PR-0018 Agilysys Pay | Product page extracted as overview. Remaining documentation pending. |
| PR-0242 Boomi | Process-building help extracted. Remaining help pending. |

Unavailable units are not evidence that a capability is absent.

## B-2.XG coverage

Date: 2026-12-22
Canonical units: DCV-000269 onward in [documentation_coverage.csv](../data/documentation_coverage.csv)

Each examined page was reviewed as a partial unit. Selected sections were extracted. No product is publicly documented coverage complete.

| Product | Examined unit | Result |
| --- | --- | --- |
| PR-0109 RoomPriceGenie | Base-price and price-upload help | Operational sequences extracted |
| PR-0092 IDeaS RMS | Product page re-examined | Overview only; procedure manuals not retrieved |
| PR-0088 ALICE | Ticket help | Operational sequence extracted |
| PR-0095 Quore | Work-order help | Operational sequence extracted |
| PR-0063 Apaleo Pay | Folio payment developer guide | Partial API sequence extracted |
| PR-0157 Sage Intacct Planning | Planning Wizard help | Operational sequence extracted |
| PR-0240 FairPlanner | Product page | Overview only; click-path help not found |
| PR-0086 ProfitSword | Accounting-actuals import help | Operational sequence extracted |
| PR-0008 Oracle Hospitality Integration Platform | API-call documentation | Partial API sequence extracted |
| PR-0159 HubSpot Smart CRM | Pipeline help | Operational sequence extracted |
| PR-0158 Sage Expense Management | Expense-report help and rebrand article | Operational sequence extracted; identity confirmed from the rebrand article |
| PR-0097 MaintainX | Work-order help | Operational sequence extracted |
| PR-0149 Process Street | Version-control help | Partial sequence extracted |
| PR-0121 SevenRooms | Official dining training PDF | Partial sequence; current help center required login |
| PR-0115 Revinate | CDP product page | Overview only |
| PR-0068 Iceportal | Content product page | Overview only |
| PR-0230 Leonardo | Registered product URL | Overview only |
| PR-0050 Lighthouse | Pricing product page | Overview only |
| PR-0234 Parity+ | Rate-parity product page | Overview only |
| PR-0210 Aven Retailing | Retailing product page | Overview only |
| PR-0006 OPERA Cloud Loyalty | Loyalty documentation topic | Configuration topics listed; procedures not examined |
| PR-0132 TrustYou | Homepage | Overview only |
| PR-0215 Ambiance Cloud | Access-management product page | Overview only |
| PR-0233 Alliants Concierge | Product page | Overview only |
| PR-0017 Book4Time | Product page | Overview only |
| PR-0123 Tripleseat | Event-creation help dated 2022 | Sequence extracted; partially verified because dated |
| PR-0216 Clubessential | Homepage | Overview only |
| PR-0224 Sertifi | Fraud-tools page | Overview only |
| PR-0239 React Mobile | Homepage | Overview only |
| PR-0214 Aven Voice Agent | Product page | Overview only |
| PR-0243 Typsy | Homepage | Overview only |
| PR-0244 Milestone | Homepage | Overview only |
| PR-0245 Triptease | Homepage | Overview only |
| PR-0247 Knowland | Product page | Overview only |
| PR-0250 foreUP | Homepage | Overview only; product registered in this tranche |
| PR-0251 Club Caddie | Homepage | Overview only; product registered in this tranche |
| PR-0217 SKIDATA | Parking page | Overview only |
| PR-0223 Honeywell INNCOM | Product page | Overview only |
| PR-0238 Greenview Portal | Product page | Overview only |
| PR-0219 SONIFI | Product page | Overview only |
| PR-0218 ElevenOS | Product page | Overview only |
| PR-0222 OASIS | Product page | Blocked; HTTP 403; no capability extracted |

Unavailable or blocked units are not evidence that a capability is absent.

