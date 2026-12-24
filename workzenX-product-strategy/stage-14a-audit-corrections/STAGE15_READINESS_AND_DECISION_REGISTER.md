# Stage 15 readiness and decision register

Date: 2026-12-24
Status: Focused readiness assessment. No architecture is approved. Stage 15 is not started. Production implementation is not started.

Architecture evaluation may begin on options. It may not treat the whole catalog as implementation-ready. Not all 59 modules need to be implementation-ready before architecture options are evaluated.

## Decisions that can be made now

These are functional invariants already specified for review. They are not technology selections.

- Tenant and business context are derived on the server.
- Entitlement, account activation, membership, module activation, and permission are separate controls.
- A submodule cannot be activated without its module.
- Attendance can operate without payroll.
- Task management can operate without configurable workflow.
- Checkout does not release a room.
- Inspection PASS does not set Ready while HRS-DEC-003 is open.
- Approval permission does not grant execution permission.
- Historical records are not deleted by deactivation.

## Architecture options requiring evaluation

These can be evaluated without waiting for every module contract.

| Topic | Why evaluation can start | What must not be assumed |
| --- | --- | --- |
| Application boundary and server authority | Access and command contracts require server enforcement | A specific framework |
| Tenant isolation mechanism | Isolation behavior is specified | Shared database versus stronger isolation |
| Identity and session mechanism | Account states are specified | A specific identity provider |
| Background jobs | Import, notification, escalation, export, and recalculation need a job mechanism | A specific queue product |
| Integration delivery | Retry, idempotency, and dead-letter behavior are already researched | A specific broker |
| Physical data design | Logical ownership is specified for priority records | An approved schema |

## Decisions requiring stakeholder input

| ID | Decision | Effect on architecture evaluation |
| --- | --- | --- |
| MBD-001 to MBD-005 | Tenant, business, nesting, membership, shared master data | Blocks a final organization and sharing model. Does not block evaluating isolation options. |
| MBD-006 to MBD-010 | Workflow span, template authority, consolidated reporting, activation scope, industry defaults | Blocks final multi-business workflow and packaging design. |
| HRS-DEC-001 | Not-ready room at check-in | Blocks the final arrival rule. |
| HRS-DEC-002 | Out-of-service sellability | Blocks the final availability rule. |
| HRS-DEC-003 | Inspection before room release | Blocks the final room-release transition. |
| HRS-DEC-004 | Night audit hard stops | Blocks business-date close. Does not block reservation or checkout contracts. |
| HRS-DEC-005 | Restaurant day-close override | Blocks final day close. |
| HRS-DEC-006 | Stock reduction timing | Blocks restaurant inventory consumption design. |
| AR-DEC-003 | COMPANY scope meaning | Blocks final scope evaluation. |
| AR-DEC-004 | Technology stack | Blocks implementation. Does not block option evaluation. |
| AR-DEC-006 | Audit export permission | Blocks audit export. Does not block audit review. |
| PX-LIM-006 | SLA formula | Blocks SLA due-time calculation. |
| GAP-0003 | Card-data handling | Blocks payment implementation. |

## Requirements that block architecture

- Server-side tenant isolation and authorization.
- Separation of the five access controls.
- Identity account states and session invalidation on suspension or deactivation.
- Audit of successful commands and denied actions.
- Idempotent retry for clock, invitation, receipt, and integration delivery.

These are specified at functional level for the priority contracts. They still need an architecture decision before build.

## Requirements that block only later modules

- Night audit and business-date close.
- Payroll calculation and jurisdiction tax.
- Folio fiscal documents.
- Preventive maintenance.
- Channel, revenue, spa, golf, casino, and other research-backlog modules.
- Consolidated reporting across businesses.

These do not block evaluation of the shared foundation architecture.

## Requirements that can be refined in parallel

- Remaining developer contracts in the production specification backlog.
- Field-level closure of original requirements that Stage 14A did not re-close.
- Recommended permission codes that are not original stakeholder codes.
- Proposed API shapes.

## Readiness conclusion

The shared foundation and the seven journeys now have developer-level contracts for the prioritized features, with open decisions left visible. That is sufficient to evaluate architecture options for tenancy, authorization, workflow runtime, audit, and background work.

It is not sufficient to approve a production architecture or to start production implementation. Stage 15 remains unstarted pending consolidated review.
