# workzenX master functional specification V2

Date: 2026-12-24
Status: Research-enriched successor to the Actor-Wise Structured Functionality Guide. Ready for consolidated review. Not an implementation authorization.
Stop point: Stage 13 prototype redesign has not started.

## Controlled revision after semantic audit

This revision does not rewrite the historical coverage classifications. It records the audit corrections and the technical strengthening completed before Stage 13.

- Three submodule-parent mappings and 19 feature-parent mappings are corrected in [25_CORRECTED_CANONICAL_TRACEABILITY.csv](25_CORRECTED_CANONICAL_TRACEABILITY.csv). The Stage 8 register keeps the historical mapping columns.
- 175 workflow references are classified as proposed workflows, local scenario aliases, or a misfiled decision reference. None was already a canonical workflow identifier.
- Current coverage is [26_SEMANTIC_COVERAGE_REGISTER.csv](26_SEMANTIC_COVERAGE_REGISTER.csv). Field coverage now requires the correct activity, type, required rule, and validation. Blank-page notes are excluded from functional completeness.
- Facility service requests are not hotel request features. ORG-0205 and ORG-0331 no longer cite FEAT-00330 or FEAT-00323.
- Inspection is mapped to FEAT-00018. FEAT-00317 remains room release. HRS-DEC-003 stays open.
- Technical direction is [WORKZENX_TECHNICAL_DIRECTION_V1.md](WORKZENX_TECHNICAL_DIRECTION_V1.md). The technology stack is not finalized.
- Priority journey contracts are in [30_PRIORITY_JOURNEY_DEVELOPER_SPECIFICATIONS.md](30_PRIORITY_JOURNEY_DEVELOPER_SPECIFICATIONS.md) and [contracts/](contracts/). Those API contracts remain proposed.
- Cross-industry technical coverage for the canonical catalog is recorded in [MANAGEMENT_SYSTEM_TECHNICAL_ASSESSMENT.md](MANAGEMENT_SYSTEM_TECHNICAL_ASSESSMENT.md). Demonstration workspace names do not define scope. Historical classifications are unchanged. Stage 13 remains unstarted.

The earlier statement that the documentation is suitable for developer handover is narrowed by [31_DEVELOPER_HANDOVER_READINESS.md](31_DEVELOPER_HANDOVER_READINESS.md): suitable for review, not authorized for build.

## Section status

| Section | Status |
| --- | --- |
| Product vision and configurable hierarchy | Fully specified for functional review. MBD decisions remain open |
| Original actor-wise functionality | Fully specified for functional review, with field tables restored |
| Canonical module hierarchy | Retained. 59 modules, 86 submodules, 443 features |
| Screen and field specifications | Fully specified for the activities the PDF tabulated |
| Minutes and action-item fields | Awaiting stakeholder decisions |
| Logical data requirements | Draft. Awaiting architecture approval |
| Integration and API contracts | Draft. Proposed functional contracts |
| Security and access | Fully specified for functional review. Identity architecture not chosen |
| Reporting formulas | Partly evidence-incomplete where the PDF names a metric without a formula |
| Performance targets | Proposed only. Awaiting implementation and testing |
| Compliance | Awaiting jurisdiction decisions. No compliance claim |
| Historical technical stack | Awaiting stakeholder and architecture decisions |
| Prototype V2 | Awaiting review. Not started |

## Product vision

workzenX is one configurable operating platform. A tenant may run several businesses. Each business may activate a different set of eligible modules. Industry templates are starting recommendations. Eligible modules can operate alone when their minimum records exist.

The original guide remains the stakeholder requirement for actors, permissions, screens, fields, workflows, and acceptance. Later research adds entitlement, multi-business configuration, standalone operation, and verified operating problems.

## Configurable SaaS hierarchy

Platform catalog, commercial entitlement, tenant, company, legal entity, business unit, branch and site, workspace, membership, role, and feature configuration remain separate. The solution builder sequence is SaaS configuration, company setup, user activation, workspace template setup, module configuration, employee and role assignment, business operation, and reporting and audit.

## Business problems the specification answers

- Missed punches and informal attendance edits. Correction is a request and an approval.
- Access that depends on a role name without scope. Permission code and scope are both required.
- Hotel rooms released without a visible readiness rule. Inspection and release stay distinct while HRS-DEC-003 is open.
- Facility work that starts without triage or ends without verification.
- Integrations that can be enabled before a test, or webhooks that are not signed.
- A customer forced to buy unused modules before the first operation.

## Actor-wise functionality

The 14 original actors are preserved with their scopes, sidebars, dashboards, and journeys. Detailed activities are specified in the actor catalog and field specifications:

- Company Admin: create user and access; configure site and location.
- HR: create or update employee; attendance correction review.
- Employee: clock; task; service request.
- Housekeeping staff: cleaning; lost and found.
- Housekeeping supervisor: assign rooms; inspect.
- Facility technician: execute work order; scan asset.
- Facility supervisor: triage; assign and verify.
- Meeting organizer: create meeting and continue to minutes and action items.
- Approver: approval decision.
- Integration admin: configure integration; webhook endpoint.
- Security admin: audit review, plus sessions, devices, denied actions, sync conflicts, and security events.

Site Manager and Team Leader remain supervising actors with their original navigation and dashboards.

## Modules

Canonical identifiers are unchanged. Original PDF modules map as follows:

| PDF module | Canonical placement | Note |
| --- | --- | --- |
| Identity and RBAC | MOD-048, MOD-049 | Permission codes restored |
| Organization | MOD-050 | Site fields restored |
| Workforce | MOD-029 | PDF employee fields preserved |
| Attendance | MOD-031 | Correction distinct from timesheet approval |
| Tasks | MOD-023 | Verification preserved |
| Housekeeping | MOD-006 | Linen requirement preserved despite deferred research |
| Facility | MOD-027 | Staff requests distinguished from hotel guest requests in MOD-026 |
| Assets | MOD-028 | Still deferred, requirements preserved |
| Meetings | No canonical module | Missing capability. No new ID assigned |
| Approvals | MOD-051 and owning modules | Approval separate from execution |
| WorkzenX Connect | MOD-054 | Webhook contract restored |
| Security | MOD-053 and MOD-048 | Sessions and devices restored as requirements |
| Communications | MOD-052 | Inbox and announcements preserved as screen structure |

## Data, integration, API, and enterprise

Logical entities and relationships are in the data requirements and diagrams. Integration contracts cover internal handoffs, identity, devices, POS, payment, accounting, payroll, hotel systems, notifications, webhooks, and import. API contracts are proposed functional contracts. Enterprise requirements cover isolation, reliability, proposed performance targets, privacy limits, reporting, and offline operation.

## Business rules that developers must not collapse

- Never trust client `com_id`.
- Server revalidates fields, references, permission, scope, and state.
- Workflow actions are explicit.
- Audit is written after a successful transaction. Domain events publish after commit.
- 422, 403, and 409 remain the original error categories.
- Retryable mobile and integration actions use idempotency keys.
- Inactive optional modules do not break standalone operation.
- Approval permission is not execution permission.
- Cleaning completion, inspection, and room release are separate states.
- Work-order completion does not restore room sellability.
- Secrets are not returned to clients or logs.

## Use cases

The actor catalog uses operating scenarios: invitation of a site employee, clock-in at a property, correction of a missed checkout, checkout cleaning with linen and a maintenance issue, lost-item custody, work-order hold for parts, asset scan, meeting room conflict, webhook dead-letter replay, and audit review of denied actions.

## Permissions, reporting, and acceptance

Permission codes and scopes are listed in the security specification. Reports and named dashboard metrics are in the reporting catalog. Acceptance remains the PDF definition of done, plus the activity acceptance criteria in the actor catalog.

## Research references

Original PDF. Stage 3 through Stage 7 product strategy. Canonical crosswalk. WFM-SCN-004. HRS-DEC-003. MBD-001 through MBD-010. AR-SRC-001 through AR-SRC-005.

## Outstanding decisions

All previously open decisions remain open: MBD-001 through MBD-010, HRS-DEC-001 through HRS-DEC-012, WFM-DEC-001 through WFM-DEC-010, PX-DEC-001 through PX-DEC-008, GAP-0003, GAP-0018, GAP-0020.

New clarification items from this tranche:

- AR-DEC-001: confirm minutes and action-item fields.
- AR-DEC-002: confirm lost-and-found ownership between housekeeping and hotel service requests.
- AR-DEC-003: confirm whether COMPANY scope means tenant, company, or one business.
- AR-DEC-004: confirm the historical stack as a future architecture or replace it by an approved decision.
- AR-DEC-005: assign a canonical owner for internal meetings.
- AR-DEC-006: define the audit export permission, which the PDF requires without a code.

## Handover readiness

The specification is suitable for developer review and further architecture work. It is not suitable as an authorization to implement production software, choose a database, or redesign the prototype. Open decisions are labeled and are not silently closed. Current readiness is stated in the developer handover assessment.
