# Reporting and KPI specifications

Date: 2026-12-24
Status: Functional reporting specification for review.
Prior catalog, reused: `workzenX-product-strategy/advanced-research/11_REPORTING_AND_KPI_CATALOG.md`.

## Common rules

- A report uses the same tenant, business, site, and role scope as the operational screen.
- Drill-down opens source records the actor may see.
- Export is authorized and audited. Audit export permission remains AR-DEC-006.
- Cross-business and consolidated reporting require an explicit grant. MBD-008 remains open.
- A metric without a formula is shown as unavailable. A guessed number is not used.
- Dashboard widgets refresh after a committed mutation.

## Specified counts

| Metric | Calculation | Scope | Status |
| --- | --- | --- | --- |
| Tenants by status | Count tenants in each recorded status | SYSTEM | Functionally specified for review |
| Module adoption | Count businesses with the module active | SYSTEM or company | Specified with open limitation. MBD-009 |
| Sites | Count sites in scope | COMPANY pending AR-DEC-003 | Specified with open limitation |
| Active users | Count active accounts | COMPANY pending AR-DEC-003 | Specified with open limitation |
| Active headcount | Count employees with status ACTIVE | HR scope | Functionally specified for review |
| On leave | Count employees with approved leave covering the day | HR scope | Functionally specified for review |
| Missing checkout | Count attendance records with clock-in and no clock-out after the expected end, when an expected end exists | HR scope | Functionally specified for review |
| Pending corrections | Count correction requests in pending | HR or approver | Functionally specified for review |
| Upcoming shifts | Count or list published shifts | HR or own schedule | Functionally specified for review |
| Housekeeping state counts | Count rooms or assignments in Dirty, Assigned, Cleaning, Pending Inspection, Rework, Ready, DND/OOO | Site | Functionally specified for review |
| Staff workload | Count open assignments per housekeeper or team | Site | Functionally specified for review |
| Open tasks | Count tasks not verified or closed, according to the task lifecycle | Own, team, or site | Functionally specified for review |
| Pending verification | Count work orders complete and not verified | Facility scope | Functionally specified for review |
| Open checks | Count checks not closed | Outlet | Functionally specified for review |
| Integration failures | Count failed or retrying deliveries | Integration admin | Functionally specified for review |
| Denied actions | Count denied actions in scope | Security reviewer | Functionally specified for review |
| Integration health | Count connections in tested, enabled, or failed state | Company or platform | Functionally specified for review |
| Sites/properties | Count sites in scope | Company Admin | Specified with open limitation. AR-DEC-003 |
| Enabled modules | Count modules active for the business | Company Admin | Specified with open limitation. MBD-009 |
| Pending approvals | Count requests waiting for the caller's approval scope | Approver or admin | Functionally specified for review |
| Audit/security exceptions | Count denied actions and open security events in scope | Company Admin or security reviewer | Functionally specified for review |
| Pending work | Count open assigned work in the actor's scope | Site manager or team leader | Functionally specified for review |
| Overdue/exceptions | Count open work past its due time | Site manager or team leader | Functionally specified for review |
| Items requiring decision | Count pending approvals or verifications in scope | Site manager or team leader | Functionally specified for review |
| Completed today | Count work completed on the current business date in scope | Site manager or team leader | Functionally specified for review |
| Relevant team/site workload | Count open assignments per person or team in scope | Site manager or team leader | Functionally specified for review |
| Clock status / shift | Show the employee's current clock state and published shift when scheduling is active | Employee | Functionally specified for review |
| Open tasks | Count the employee's tasks that are not complete | Employee | Functionally specified for review |
| Requests | Count the employee's open service requests | Employee | Functionally specified for review |
| Unread notifications | Count the employee's unread notices | Employee | Functionally specified for review |
| Assigned today | Count work orders assigned to the technician today | Facility technician | Functionally specified for review |
| Current work | Show the technician's in-progress work order | Facility technician | Functionally specified for review |
| Pending parts | Count work orders on hold for parts | Facility technician | Functionally specified for review |
| Completed today | Count the technician's work orders completed today | Facility technician | Functionally specified for review |
| New requests | Count facility requests in submitted state | Facility supervisor | Functionally specified for review |
| Open work orders | Count work orders not closed | Facility supervisor | Functionally specified for review |
| Critical | Count open work orders with priority CRITICAL | Facility supervisor | Functionally specified for review |
| Technician workload | Count open work orders per technician | Facility supervisor | Functionally specified for review |
| PM due | Count preventive work due. Preventive maintenance remains future coverage | Facility supervisor | Deferred |
| Assets out of service | Count assets marked out of service when the asset register is active | Facility supervisor | Deferred |
| Connected systems | Count configured integration connections | Integration admin | Functionally specified for review |
| Healthy/warning/error | Count connections by last test result | Integration admin | Functionally specified for review |
| Events today | Count delivery attempts on the current date | Integration admin | Functionally specified for review |
| Failures | Count failed deliveries | Integration admin | Functionally specified for review |
| Retrying | Count deliveries in retry | Integration admin | Functionally specified for review |
| Last sync | Show the latest successful delivery time | Integration admin | Functionally specified for review |
| API usage | Named metric. Calculation not defined | Integration admin | Specified with open limitation |
| Active sessions | Count active sessions in scope | Security reviewer | Functionally specified for review |
| Registered devices | Count registered devices in scope | Security reviewer | Functionally specified for review |
| Recent privileged changes | Count grant, credential, and activation changes in the review window | Security reviewer | Functionally specified for review |
| Sync conflicts | Count unresolved sync conflicts | Security reviewer | Functionally specified for review |
| Security events | Count recorded security events in scope | Security reviewer | Functionally specified for review |
| Active headcount | Already specified above | HR | Functionally specified for review |
| Present/absent | Named metric. Absence rule and grace period are not defined | HR | Specified with open limitation |
| Missing checkout | Already specified above | HR | Functionally specified for review |
| Pending corrections | Already specified above | HR | Functionally specified for review |
| Upcoming shifts | Already specified above | HR | Functionally specified for review |

## Evidence-incomplete metrics

| Metric | Why it is incomplete |
| --- | --- |
| Subscriptions and plans | The guide names the metric and gives no plan field table or formula. |
| Platform and API usage | Named without a calculation. |
| System and security alerts | Named without a closed alert definition. |
| Present, absent, late | Counts need a grace period and absence rule. No statutory rule is invented. WFM-DEC-008. |
| Average housekeeping turnaround | The guide names the metric and does not define the start and end events. |
| SLA due soon and SLA risk | Calculation is undefined. PX-LIM-006. |
| Facility SLA monitor | Same limitation. |

## Facility SLA

The SLA policy reference may be stored on triage. SLA due soon, SLA risk, and SLA-first sort remain unavailable until a calculation is decided. The reports remain required.

## Acceptance

A site manager's report excludes another site. An employee sees own metrics only. An undefined metric is labeled unavailable. Export outside scope is refused.
