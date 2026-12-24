# Requirement gap analysis

Date: 2026-12-24
Status: Stage 8 complete for review.
Register: [02_ORIGINAL_REQUIREMENT_REGISTER.csv](02_ORIGINAL_REQUIREMENT_REGISTER.csv)
Crosswalk: [03_ORIGINAL_TO_RESEARCH_CROSSWALK.csv](03_ORIGINAL_TO_RESEARCH_CROSSWALK.csv)

## What was examined

All 44 pages of the actor-wise guide were read. Pages 8 and 40 are blank. The register contains 500 atomic requirements. Every requirement is preserved. None is superseded.

| Classification | Count |
| --- | --- |
| Retained | 3 |
| Enhanced through research | 7 |
| Partially covered | 177 |
| Missing | 254 |
| Previously deferred | 51 |
| Conflicting | 2 |
| Requires stakeholder clarification | 6 |
| Superseded | 0 |

The high Missing count is expected. Later research specified modules, scenarios, and access controls. It did not carry forward the PDF field lists, permission codes, dashboard metrics, list behavior, or per-activity acceptance rules. A module name was not treated as coverage.

## Where the original guide is more detailed

The guide is more detailed than the current research in these areas:

- Actor purpose, default scope, sidebar, dashboard, and journey for 14 actors.
- Dotted permission codes, including `core.user.create`, `attendance.correction.approve`, `housekeeping.inspection.verify`, `connect.webhook.manage`, and `audit.view`.
- Field names, types, required rules, and conditional rules for user access, sites, employees, clock events, tasks, service requests, cleaning, lost and found, assignment, inspection, work orders, asset scan, triage, meetings, approvals, integrations, webhooks, and audit search.
- Global field conventions, list search and sort, API error categories, idempotency, and interface states.
- Form and list metadata contracts and the per-activity definition of done.

Later research is more detailed than the guide in these areas:

- Five separate access controls: entitlement, account activation, workspace membership, module activation, and role permission.
- Distinction among tenant, company, legal entity, business unit, branch, and workspace, still awaiting MBD-001 through MBD-003.
- Standalone operation of attendance, tasks, housekeeping, and maintenance.
- Correction as a controlled state change, not an informal edit.
- Separation of cleaning completion, inspection, and room release.
- Industry templates as optional starting points.

## Priority investigation

| Area | Coverage found | Classification | Disposition |
| --- | --- | --- | --- |
| Actor permission codes and data scopes | Role rules exist. Dotted codes are absent. Scopes are described as tenant, business, own, and assigned, not as the PDF scope names. | Missing for codes. Partially covered for scopes. | Preserve every PDF code and scope. |
| Department, team, site, and assigned-record access | Business isolation and own-record rules exist. TEAM, DEPARTMENT, SITE, and OWN/ASSIGNED are not specified as the PDF model. | Partially covered | Keep the PDF scopes until MBD-003 and MBD-004 are decided. |
| Employee input fields | Draft minimum record is identifier, display name, business membership, and active or inactive state. PDF fields are wider. WFM-DEC-002 is open. | Missing at field level. Partially covered at activity level. | Preserve every PDF employee field. Do not treat the draft minimum as a replacement. |
| Attendance input fields | Clock in and out, and location controls, are retained features. Break events, source, device, drift, and offline timestamp are not specified. | Partially covered | Preserve the PDF clock fields. |
| Attendance correction approval | WFM-SCN-004 requires request, reason, and approval. PDF fields and `attendance.correction.approve` are absent. FEAT-00105 timesheet approval is related and is not the same activity. | Partially covered | Preserve the correction review activity. |
| Housekeeping checklists and inspections | FEAT-00018 retains checklists and inspections. Field rules are absent. PASS setting Ready conflicts with the later release rule. | Partially covered, and Conflicting on Ready. | Keep both texts. HRS-DEC-003 stays open. Do not supersede. |
| Linen and amenity consumption | FEAT-00321 defers linen and laundry. Amenity usage is not a named feature. | Previously deferred for linen. Missing for amenities. | Preserve both PDF usage rows. |
| Lost and found custody | FEAT-00322 retains recording. FEAT-00072 also mentions lost items under hotel requests. Custody states are unspecified. | Partially covered | Preserve FOUND, STORED, CLAIMED, RETURNED, DISPOSED. Ownership between the two features needs clarification and is not superseded. |
| Facility request triage and dispatch | Work orders and hotel request features exist. PDF triage fields and CONVERT are unspecified. | Partially covered | Preserve facility triage as an original activity. |
| Maintenance SLA and verification | Work-order completion is retained. SLA procedure was not verified. Verification PASS or REWORK is unspecified. | Partially covered. SLA previously deferred as unverified evidence. | Preserve SLA monitor and verification. Do not invent an SLA calculation. |
| QR and barcode scanning | MOD-028 is deferred. Asset lifecycle was not researched. | Previously deferred | Preserve scan, manual fallback, and server-side resolution. |
| Asset meter readings | Asset condition is a deferred feature. Meter reading and monotonic rules are absent. | Previously deferred | Preserve the PDF meter field. |
| Internal meetings and resource booking | FEAT-00140 is group meeting sales opportunity identification in a deferred module. It is not internal meetings. | Missing | Preserve the meeting activity. Propose a later owner. Do not assign a new canonical ID in this tranche. |
| Agendas, minutes, and action items | Named in the meeting sidebar and workflow. Minutes and action-item fields have no separate PDF table. | Missing, with one clarification item | Preserve the lifecycle. Ask stakeholders to confirm minutes and action-item fields. |
| Webhook subscriptions and signing | MOD-054 is retained. Webhook fields were not specified. | Previously deferred | Preserve URL, events, signing secret, and active state. |
| Event mapping, retries, and dead-letter | Named on the integration sidebar and webhook workflow. Not specified later. | Previously deferred | Preserve retry and dead-letter. |
| Session and device administration | Security sidebar names sessions and devices. Later identity research covers account lifecycle, not session or device administration. | Missing | Preserve. Field tables were not in the PDF; the administration areas remain requirements. |
| Security events | Named on the security dashboard and sidebar. Audit history exists. Security-event records are unspecified. | Missing | Preserve. |
| Mobile offline synchronization | PDF requires queue, Pending Sync, and preserved idempotency key. Later research treated offline attendance as incomplete evidence. | Previously deferred | Preserve. |
| Idempotent operational actions | PDF requires idempotency keys. Not specified later. | Previously deferred | Preserve. |
| Dashboard definitions | Actor dashboards list metrics. Reporting module exists. Metric definitions do not. | Missing or partially covered | Preserve each named metric and define calculation later. |
| Field-level validations | PDF gives maxima, ranges, conditional requirements, and uniqueness rules. Later research does not. | Missing | Preserve every field rule. |

## Conflicts that stay open

1. Company Admin scope. The PDF says the company administrator covers the entire own tenant or company. Later research separates tenant, company, legal entity, and business. MBD-001 and MBD-002 remain open. The PDF scope is retained as an original requirement and is not rewritten.
2. Inspection PASS and room Ready. The PDF says PASS sets Ready. Later research says cleaning completion does not release a room unless the property ready-state rule is met. HRS-DEC-003 remains open.
3. Historical stack. The PDF names Laravel, React, TypeScript, Ant Design, Flutter, and metadata JSON. Later research refused to approve architecture. The stack remains a historical requirement awaiting a stakeholder and architecture decision.

## Requirements that need stakeholder clarification

- Final production stack and whether metadata JSON remains the form contract.
- Minimum employee record versus the wider PDF employee fields. WFM-DEC-002.
- Whether a lost-and-found item is owned by housekeeping, hotel service requests, or both with a handoff.
- Minutes and action-item fields that the meeting workflow requires but the PDF does not tabulate.
- Whether Company Admin COMPANY scope means tenant, company, or one business.

## Extraction rule

Repeated list, API, and interface-state blocks appear on each detailed activity. They are registered once as global requirements, and each activity still carries its own permission, fields, and workflow. No activity was dropped because its list block repeated.
