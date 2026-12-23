# Focused research plan — Stage 2

Date: 2026-12-23
Status: Accepted as the Stage 2 plan. Stage 3 was later authorized and is recorded in `../stage-3-workforce/`. This plan itself was not rewritten during Stage 3.
Depends on: [STAKEHOLDER_REFERENCE_ANALYSIS.md](STAKEHOLDER_REFERENCE_ANALYSIS.md)
Research baseline: [../../workzenX-research/README.md](../../workzenX-research/README.md)

## Purpose

This plan defines how the next research tranche will examine Workforce Management, after explicit approval.

The plan uses the preserved Phase 0–5 baseline. It does not copy historical datasets, reopen closed discovery, or change the approved functional taxonomy. New findings will be recorded in this strategy workspace, with identifiers pointing back to the canonical records.

Workforce Management is the first research tranche. It is not the final workzenX scope.

## Scope of the first tranche

In scope for Workforce Management:

| Canonical module | Research subject |
| --- | --- |
| [MOD-029](../../workzenX-research/data/modules.csv) Human resource and employee management | Employee record, membership, and the minimum record needed by other workforce modules |
| [MOD-031](../../workzenX-research/data/modules.csv) Attendance and time management | Clock events, location controls, time-card review, and timesheet approval |
| [MOD-032](../../workzenX-research/data/modules.csv) Leave management | Request, approval, balances, and the effect of approved leave on the schedule |
| [MOD-033](../../workzenX-research/data/modules.csv) Workforce scheduling | Shift creation, publication, recommended schedules, and labor forecast |
| [MOD-034](../../workzenX-research/data/modules.csv) Payroll management | Handoff from approved time to regular, multi-location, and off-cycle payroll |

Adjacent canonical records used only where a workforce process hands work to them:

- [MOD-023](../../workzenX-research/data/modules.csv) Task management
- [MOD-025](../../workzenX-research/data/modules.csv) Configurable workflow management

Market categories that bound the search, without treating a category as a finished product:

- [CAT-032](../../workzenX-research/data/software_categories.csv) Hospitality workforce scheduling and labor management
- [CAT-039](../../workzenX-research/data/software_categories.csv) Human capital management and HRIS
- [CAT-040](../../workzenX-research/data/software_categories.csv) Payroll systems
- [CAT-041](../../workzenX-research/data/software_categories.csv) Horizontal workforce management
- [CAT-042](../../workzenX-research/data/software_categories.csv) Time and attendance systems

Draft workflows that the tranche must be able to explain, without treating the drafts as approved implementation:

- `WF-00033` Workforce scheduling end-to-end operation
- `XWF-0001` Invite employee and record attendance
- `WF-00037` Regular and multi-location payroll
- `WF-00038` Off-cycle payroll

Out of scope for this tranche: hospitality property operations, restaurant management, project and task management as a full module study, configurable workflows as a full module study, prototype design, application implementation, and portal changes.

Recruitment (`MOD-030`) and learning (`MOD-035`) are recorded only if a shortlisted product makes them a required dependency of scheduling, attendance, or payroll. They are not a separate study in this tranche.

## Later research sequence

After the Workforce Management tranche is reviewed, research continues in this order unless the stakeholder changes it:

1. Hospitality operations, including the handoff from workforce scheduling and attendance into property work.
2. Restaurant management, including the handoff from restaurant scheduling and time into service operations.
3. Project and task management.
4. Configurable workflow management.
5. Other relevant enterprise management systems needed for a multi-business tenant, including shared services and business-specific activation.

Each later tranche will reuse the same evidence, pain-point, ranking, and completion rules. A later tranche may add competitors. It will not expand the Workforce Management shortlist retroactively without a recorded reason.

## Research questions

### Workforce operations

1. What starts a schedule, an attendance event, a leave request, and a payroll run, and what business result marks each process complete?
2. Which actor owns each stage: employee, supervisor, manager, approver, payroll operator, or administrator?
3. Which state changes are required, and which holds, returns, and reassignments are part of normal operation?
4. Which conditions block publication, clock approval, leave approval, or payroll preparation?
5. How does approved leave or an open shift change the published schedule?
6. How does an unapproved or incomplete timesheet block payroll preparation?
7. What minimum employee record is required before attendance, scheduling, leave, or payroll can run?
8. How do multi-location and multi-business contexts change ownership, visibility, and approval?

### Customer and buyer

9. Which customer segments buy standalone scheduling or attendance, and which buy a connected workforce suite?
10. Which jobs are performed by the owner-operator, the location manager, and the central HR or payroll team?
11. Where do published workflows fail for hourly teams, hotels, and restaurants?

### Competitive pattern

12. Which capabilities are common across the shortlist, and which are distinctive to one product or one industry?
13. Where does a product hand scheduling or time to payroll, an external payroll system, or another business system?
14. Which claims are verified from official documentation, and which remain discovery labels?

### workzenX decisions that research may inform, but not decide

15. Which workforce problems are severe enough to shape a later product requirement?
16. Which workzenX behaviors are already supported by the draft modules, and which remain gaps under `GAP-0018`?
17. Which findings must wait for the unresolved multi-business decisions `MBD-001` through `MBD-010`?

## Target customer segments

The first tranche studies these segments. They are research lenses, not approved packaging.

| Segment | Why it is included | Primary shortlist coverage |
| --- | --- | --- |
| Hourly and deskless teams in a single location | The core scheduling, clock, and timesheet problem is visible without a large suite | Homebase, Deputy, Jibble |
| Multi-location hourly employers | Publication, transfer, and approval change when one employer runs several sites | Homebase, Deputy, ADP |
| Restaurants | Shift coverage, breaks, and payroll handoff are daily operating constraints | 7shifts, Homebase |
| Hotels and hospitality properties | Labor planning sits beside property operations and time rules | Unifocus, Deputy |
| Employers that already run payroll as a separate system | Time-to-pay handoff is a cross-module dependency, not only a workforce feature | ADP, UKG |
| Customers that need attendance without a full workforce suite | Standalone attendance is an explicit workzenX operating mode to test | Jibble, ADP time functions |

A segment is covered when at least one primary product has verified documentation for that segment's scheduling, time, or payroll-handoff behavior. Coverage of a segment is not a claim that the segment is the only buyer.

## Competitor selection methodology

The shortlist is chosen for quality, relevance, and evidence availability. A longer list is not a better list.

A product is eligible only when all of the following are true:

1. It already exists as a canonical product record in `workzenX-research/data/products.csv`.
2. Its official positioning covers at least one of scheduling, time and attendance, leave, labor management, or payroll handoff.
3. An official site or help source is already recorded, or the product note states why the source was only partly examined.
4. It represents a distinct pattern needed by the research questions. A second product with the same pattern is a reserve, not a second primary record.
5. The current discovery or partial investigation is sufficient to justify examination. Discovery status is not treated as completed research.

Each eligible product is scored only to order the shortlist:

| Criterion | Weight | What is scored |
| --- | --- | --- |
| Relevance to the five workforce modules | 30 | Direct coverage of employee record, schedule, attendance, leave, or payroll handoff |
| Segment coverage | 20 | Hourly, multi-location, restaurant, hotel, payroll-connected, or standalone attendance |
| Evidence already available | 20 | Examined official help or product pages, with source identifiers |
| Distinct operating pattern | 20 | Adds a pattern the other shortlisted products do not already supply |
| Known limitation that research can resolve | 10 | A documented boundary, such as a suite split or a country restriction, that the tranche can test |

A product that scores well but duplicates a stronger pattern stays on the reserve list. A product is removed from the primary list if official documentation for the required workflow cannot be reached. Inaccessibility is recorded. It is not treated as evidence that the capability is absent.

Existing partial investigations stay labeled as partial. Stage 3, if approved, deepens them. It does not relabel them as completed investigations before the evidence standard is met.

## Preliminary competitor shortlist

This shortlist is preliminary. It is drawn only from existing registers and product notes. No new competitor research was performed to prepare it.

### Primary shortlist

| Product | Company | Current status | Why it is on the primary list | Evidence already recorded | Limit that Stage 3 must respect |
| --- | --- | --- | --- | --- | --- |
| [PR-0227 Homebase](../../workzenX-research/02_competitor_research/products/PR-0227-homebase.md) | CO-0127 | Partial investigation; help articles VERIFIED | Horizontal hourly-team product with the deepest existing workforce evidence: scheduling, time clocks, time off, timesheets, and multi-location payroll. Also covers restaurant use without being restaurant-only. | SRC-000317, SRC-000318, SRC-000368 through SRC-000372 | Hiring, HR, integrations, settings, and billing remain pending. Payroll eligibility is documented as limited to US-based businesses. Remaining help categories are not yet examined. |
| [PR-0090 Deputy](../../workzenX-research/02_competitor_research/products/PR-0090-deputy.md) | CO-0033 | Partial investigation; PARTIALLY VERIFIED | Scheduling, time, and workforce management for hourly teams, with a recorded capability to add another business. Useful for schedule publication, timesheet approval, and location settings. | SRC-000151, SRC-000508, SRC-000540; DCAP-000219, DCAP-000220, DCAP-000221, DCAP-000248 | Trademark entity and headquarters relationship remain unresolved. Ultimate ownership remains unresolved. The partial investigation is not a completed profile. |
| [PR-0138 Jibble](../../workzenX-research/02_competitor_research/products/PR-0138-jibble.md) | CO-0074 | Partial investigation; PARTIALLY VERIFIED | Time and attendance specialist. Needed to test standalone attendance, separate from a full scheduling suite. | SRC-000192, SRC-000504, SRC-000505 | Legal name was stated only as Jibble Group. Scheduling and payroll depth were not established by the partial investigation. |
| [PR-0096 Unifocus](../../workzenX-research/data/products.csv) | CO-0039 | Discovered; PARTIALLY VERIFIED | Hospitality workforce, time, and operations for hotels. Needed so the first tranche does not study hourly scheduling only as a generic service business. | SRC-000157 | Headquarters was not stated. Discovery record only. Not yet a product investigation. |
| [PR-0091 7shifts](../../workzenX-research/data/products.csv) | CO-0034 | Discovered; PARTIALLY VERIFIED | Restaurant scheduling, team management, and payroll. Needed so restaurant labor is examined in the first tranche, while restaurant operations remain a later tranche. | SRC-000152 | Legal name and headquarters were not stated. Discovery record only. |
| [PR-0128 ADP](../../workzenX-research/02_competitor_research/products/PR-0128-adp.md) | CO-0065 | Partial investigation; VERIFIED | Payroll, HR, and time and attendance. Needed for the handoff from approved time into payroll, and for employers that treat payroll as the system of record. | SRC-000183, SRC-000506, SRC-000507 | Size-based solution pages are not separate products. The earlier note that one ADP page was dated remains a source limitation until rechecked. |
| [PR-0102 UKG](../../workzenX-research/data/products.csv) | CO-0044 | Discovered; VERIFIED identity | HR, payroll, and workforce management for employers. Needed as the enterprise suite pattern against which standalone workforce products can be compared. | SRC-000162 | Suite product split was not completed. Research must bound the workforce offering before treating UKG as one product. If the boundary cannot be established from official pages, UKG stays on the shortlist only for the bounded offering that can be evidenced. |

Seven primary products cover the required patterns: hourly scheduling and time, standalone attendance, hotel labor, restaurant labor, and payroll handoff, plus one enterprise suite. That is the intended size of the first tranche.

### Reserve list

A reserve product is examined only if a primary product cannot supply the required evidence, or if the primary evidence shows that the reserve pattern is materially different.

| Product | Company | Why it is a reserve, not a primary record |
| --- | --- | --- |
| PR-0169 When I Work / CO-0094 | Discovered; VERIFIED | Scheduling and time for hourly teams and hospitality. Overlaps Homebase and Deputy. Use if one of those sources cannot support schedule publication or time tracking. SRC-000212. |
| PR-0130 HotSchedules / CO-0067 | Discovered; VERIFIED | Restaurant workforce management. Overlaps 7shifts for the restaurant labor pattern. Use if 7shifts documentation cannot support restaurant scheduling. SRC-000185. Fourth ownership percentage remains unresolved. |
| PR-0137 Connecteam / CO-0073 | Discovered; PARTIALLY VERIFIED | Scheduling, time, communication, and HR for deskless teams. Overlaps the horizontal hourly pattern. Use if Homebase or Deputy cannot evidence employee communication tied to a published schedule. SRC-000191. |

### Considered and not shortlisted for this tranche

| Product | Reason |
| --- | --- |
| PR-0103 BambooHR | HR platform for small and medium employers. Payroll is described as an add-on. It does not add a scheduling pattern beyond the primary list. |
| PR-0136 Zoho People | Partial HR investigation. Useful later for employee-record depth, not for the first scheduling and attendance comparison. |
| PR-0167 Darwinbox | Enterprise HR, payroll, and workforce management. Overlaps the UKG suite pattern. Headquarters country was not stated. |
| PR-0155 QuickBooks Time | Time tracking tied to specified payroll plans. Narrower standalone-attendance evidence than Jibble, and payroll-plan dependence already studied through ADP. |
| PR-0140 Restaurant365 | Restaurant accounting, operations, and workforce. Payroll is purchased separately. Better placed in the later restaurant tranche. |
| PR-0203 Time Doctor | Distributed-team visibility. Weaker fit to shift operations, clock rules, and labor scheduling. |

## Research depth and evidence standards

Stage 3, if approved, examines official documentation only: product pages, help centers, administrator guides, and published API or integration descriptions where they explain a business exchange. Marketing slogans are not evidence of workflow behavior.

Each finding is recorded as one of:

| Status | Meaning |
| --- | --- |
| Verified | An official source states the behavior, and the source identifier is recorded. |
| Partially verified | The source supports part of the behavior, or the page was examined with a stated limitation. |
| Discovery only | The product is identified and positioned, but the workflow has not been examined. |
| Not evidenced | The examined sources do not show the behavior. This is not proof of absence. |
| Inaccessible | The source could not be opened. The gap stays open. |

Required record for each capability claim:

- Product identifier and company identifier from the research baseline
- Source identifier, or a new source recorded in this strategy workspace with the URL, title, access date, and what was examined
- The claim in business language
- The module or workflow identifier the claim informs
- The verification status
- What the source does not show

Public review scores and ranking sites are secondary. They may suggest a pain point. They do not establish a capability.

Inaccessible documentation is not evidence of absence. A missing help article does not remove a competitor capability, and it does not add one.

Depth for a primary product is the set of workflows in the next section, not a page count. A product is not deepened further once those workflows are evidenced or the remaining gaps are explicitly recorded.

## Problem and customer pain-point validation

A pain point is not accepted because a category description names it. Category statements such as overtime leakage or missing punches are starting hypotheses from `CAT-032` and `CAT-042`.

A pain point is validated only when at least two of the following are present, and at least one is an official product or operating source:

1. An official help article describes the failure, the exception, or the recovery step.
2. A second shortlisted product documents the same failure or the same control.
3. An existing research gap or draft business rule already records the unresolved condition, such as `GAP-0018`, `BR-00090`, or `BR-00129`.
4. A published operating constraint, such as a required approval, a blocked publication, or a payroll hold, shows the cost of the failure.

Each validated pain point records:

- The customer segment
- The actor who experiences it
- The trigger
- The failed or blocked result
- The recovery the product documents, or the absence of a documented recovery
- The source identifiers
- Whether the pain is confirmed, partly confirmed, or still a hypothesis

Customer interviews are not part of this plan unless the stakeholder later authorizes them. Until then, pain points remain evidence-based hypotheses grounded in documentation and the existing research baseline.

## Criteria for ranking business problems

Problems are ranked after evidence is collected. Ranking does not start from a preferred feature list.

| Rank factor | High | Medium | Low |
| --- | --- | --- | --- |
| Operational consequence | Work cannot be published, paid, or released | Work continues with manual correction | Inconvenience without a blocked outcome |
| Frequency in the documented workflow | Part of the normal daily or weekly cycle | Occurs at period close or exception peaks | Rare or administrator-only |
| Actor impact | Affects employee pay, coverage, or a manager's ability to staff the operation | Affects an approver or administrator | Affects reporting only |
| Cross-module effect | Blocks attendance, scheduling, leave, payroll, or a later operational handoff | Affects one workforce module | Stays inside one screen |
| Evidence strength | Verified in at least two products, or verified and already an open research gap | Verified in one product | Hypothesis only |
| Segment relevance | Present in at least two target segments | Present in one target segment | Present only in an out-of-scope industry |

A problem enters the priority set only if operational consequence is high or medium, and evidence strength is not "hypothesis only." A high-frequency problem with weak evidence stays on the watch list.

The ranked list will separate:

- Problems that a later workzenX requirement should address
- Problems that depend on an unresolved stakeholder decision
- Problems that remain jurisdiction-specific under `GAP-0018`

## Product differentiation methodology

Differentiation is assessed after the common workflow is understood. A distinctive screen is not a differentiation finding.

For each shortlisted product, the tranche will classify each examined behavior as:

| Class | Meaning |
| --- | --- |
| Common | Documented by at least three primary products, or by both a horizontal product and an industry product |
| Industry-specific | Documented for hotels or restaurants, and not shown as a general hourly-team behavior |
| Suite-bound | Available only because the product is tied to HR, payroll, or a wider suite |
| Distinctive | Documented for one product, with a business outcome the others do not show in the examined sources |
| Unclear | Sources are insufficient |

A possible workzenX difference is proposed only when all of the following are true:

1. A ranked business problem is confirmed.
2. The common competitor pattern leaves a documented gap, a weak recovery path, or a handoff that the customer must complete outside the product.
3. The draft workzenX modules can express the behavior without inventing a new module.
4. The proposal does not depend on copying a competitor workflow or the stakeholder reference HTML.

Differentiation claims will be written as hypotheses for later review. They are not approved product decisions.

## Expected customer-value measurements

Measurements are proposed indicators for later evaluation. This tranche will not collect customer metrics, and it will not claim that a competitor achieves a numeric result unless an official source states that result.

| Measurement | What would show customer value | Evidence the tranche can actually collect |
| --- | --- | --- |
| Schedule readiness | A published schedule names who works, where, and when, and refuses publication when a conflict remains | Documented publish rules, conflict checks, and open-shift handling |
| Coverage recovery | An absence or open shift can be reassigned without rebuilding the week | Documented open-shift, swap, or reassignment behavior |
| Time accuracy | A clock event can be reviewed, corrected, and approved before pay preparation | Documented time-card review and timesheet approval |
| Leave effect | Approved leave changes availability and does not leave a published shift silently staffed | Documented leave approval and its effect on the schedule |
| Payroll readiness | Payroll preparation can identify unapproved time, missing punches, and location scope | Documented handoff from time records to payroll, including holds |
| Exception visibility | A manager can see blocked, unassigned, or unapproved work and the next action | Documented exception queues or approval lists |
| Standalone operation | Attendance or scheduling can run with the minimum employee record, without requiring the full suite | Documented minimum setup and dependency |
| Multi-location control | A second location can be scheduled or paid without mixing approval authority | Documented location settings and multi-location payroll, where evidenced |

A measurement is usable for later comparison only if the tranche can point to the workflow step that produces it. A measurement without a workflow step stays a proposal.

## Criteria for sufficient research depth

The Workforce Management tranche is deep enough to return for review when all of the following are true:

1. Each primary product has a bounded examination record, or a recorded reason why examination stopped.
2. For each primary product, the applicable workflows among schedule publication, attendance approval, leave approval, and payroll handoff are marked verified, partially verified, not evidenced, or inaccessible.
3. Each target segment has at least one primary product with verified workflow evidence, or an explicit coverage gap.
4. At least the schedule, attendance, leave, and time-to-payroll handoffs have a documented actor, state change, blocking condition, and recovery path where the sources show them.
5. Pain points used in the ranking have passed the validation rule, or are labeled as hypotheses.
6. Business problems are ranked with the criteria above, and jurisdiction-specific gaps remain tied to `GAP-0018` rather than being closed by assumption.
7. Differentiation statements are hypotheses tied to a ranked problem and a source, not to a preferred design.
8. Customer-value measurements are tied to workflow steps.
9. `MBD-001` through `MBD-010` remain unresolved unless the stakeholder decides them. The tranche may record which findings depend on those decisions.
10. No finding is written into the research baseline, the portal, or the product-direction deck.

The tranche stops, and returns the open gaps, if a primary source remains inaccessible after a documented attempt, or if the UKG suite boundary cannot be established. Incomplete depth is reported. It is not filled with inference.

## Method, if Stage 3 is approved

1. Confirm the approved shortlist and any stakeholder substitutions.
2. Re-open only the official sources needed for the workflows in scope. Record access date and limitations.
3. Extract workflow steps, actors, states, blocks, recoveries, and handoffs.
4. Map each claim to the canonical module and, where one exists, the draft workflow identifier.
5. Validate pain points with the rule above.
6. Rank business problems.
7. Classify common, industry-specific, suite-bound, and distinctive patterns.
8. Write the tranche report in this strategy workspace, with references to the research baseline.

No prototype, application, or portal change is part of that method.

## Expected deliverables

If Stage 3 is later approved, the deliverables will be:

1. A shortlist confirmation note, including any reserve substitution and the reason.
2. One examination record per primary product, citing canonical identifiers and new source records.
3. A Workforce Management workflow comparison covering trigger, actor, state, block, recovery, and handoff.
4. A validated pain-point register and a ranked business-problem list.
5. A differentiation hypothesis note, clearly separated from verified competitor behavior.
6. A customer-value measurement note tied to workflow steps.
7. A completion note stating which depth criteria were met and which gaps remain.
8. A statement of later-tranche implications for hospitality, restaurant management, project and task management, and configurable workflows.

Until Stage 3 is approved, the only deliverables are this plan, the Stage 1 analysis, the workspace correction record, and the stored reference file.

## Reference principles retained for later prototype work

The later prototype, when authorized, must remain original and research-driven. It must not copy the reference HTML.

The reference analysis retains these priorities:

- Clear workflow starting points and business outcomes
- Named actors and responsibilities
- Operational state transitions
- Cross-module handoffs
- Blocking conditions and recovery paths
- Role-based perspectives
- Interactive operational demonstrations
- On-demand access to research references

Those priorities guide later presentation. They do not authorize prototype work now.

## Outstanding stakeholder decisions

1. Approve, reduce, or substitute the preliminary shortlist and the reserve list.
2. Confirm whether UKG should be examined only after its workforce offering is bounded, or deferred if the suite boundary stays unclear.
3. Confirm that desk research from official sources is sufficient for this tranche, and that customer interviews are not required.
4. Name the jurisdictions, if any, that the Workforce Management tranche must examine under `GAP-0018`. Without a named jurisdiction, regional leave, holiday, biometric, and contractor rules stay open.
5. Confirm the later sequence: hospitality, restaurant management, project and task management, configurable workflows, then other enterprise management systems.
6. Leave `MBD-001` through `MBD-010` open, or identify any of those decisions that must be made before Workforce Management research starts.
7. Confirm that Stage 3 may begin only after this plan is approved.

## Gate

Stage 3 was later authorized and completed for Workforce Management only. The Stage 3 records are in `../stage-3-workforce/`. Prototype development, application implementation, and changes to the deployed portal remain unauthorized.
