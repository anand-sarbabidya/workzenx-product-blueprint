# Manual review of highest-priority operational contracts

Date: 2026-12-24
Status: Semantic review record. Automated validation did not replace this review.
Reviewer method: read the written contracts against the original requirements, Stage 6 platform blueprints, Stage 5 journey catalog, workforce drafts, and the open decision registers.

## Contracts reviewed

| Contract | Finding | Disposition |
| --- | --- | --- |
| FEAT-00216 Onboard a tenant | Onboarding creates a provisioning tenant and does not activate modules. Tenant, company, and business remain separate. | Accepted for review. MBD-001 and MBD-002 stay open. |
| FEAT-00218 Invite a user | Invitation, expiry, cancellation, and activation stay distinct. An invited user cannot operate. | Accepted for review. PX-DEC-001 window remains configurable. |
| FEAT-00219 and FEAT-00220 | Entitlement and business activation are separate. Attendance can activate without payroll. | Accepted with MBD-009 labeled provisional. |
| FEAT-00222 and FEAT-00223 | Business role grant and server authorization are separate from client visibility. Approval does not grant execution. | Accepted for review. AR-DEC-003 remains open. |
| FEAT-00230 and FEAT-00225 | Second business membership and second employee assignment are refused while MBD-004 is open. | Accepted as a current refusal, not as a final product decision. |
| FEAT-00211, FEAT-00097, FEAT-00153 | Draft, published version, and running instance are distinct. Runtime does not own the business record. | Accepted for review. MBD-006 cross-business workflow stays refused. |
| FEAT-00023 and FEAT-00201 | Clock sequence is server-controlled. A rejected correction leaves the original event unchanged. | Accepted for review. |
| FEAT-00002, FEAT-00006, FEAT-00043, FEAT-00317 | Reservation, check-in, checkout, and room release are separate. Checkout makes the room unclean. PASS does not release the room. | Accepted with HRS-DEC-001 and HRS-DEC-003 open. Check-in to a not-ready room is refused as a provisional rule, not as the final decision. |
| FEAT-00412, FEAT-00413, FEAT-00405, FEAT-00111 | Open check, add item, send ticket, and payment are separate. Adding an item does not send a ticket. Failed payment leaves the check open. | Accepted with HRS-DEC-006 and GAP-0003 open. |
| S14A-CAP-005 | Day close refuses override and lists open checks. | Accepted as decision-dependent. HRS-DEC-005 remains open. No canonical feature owns day close. |
| Task features FEAT-00031, FEAT-00034, FEAT-00049, FEAT-00058, FEAT-00185, FEAT-00061, FEAT-00085, FEAT-00207, FEAT-00237 | Each task operation now has its own rule. Subtasks, custom fields, messages, attachments, assignment, import, time, escalation, and reports are not the same contract. | Accepted for review. |
| FEAT-00341 and FEAT-00344 | Receipt and stock issue are separate. Over-receipt and issue above on-hand are refused. | Accepted for review. |
| S14A-CAP-006 through FEAT-00120 | Facility request, triage, work order, and verification stay on MOD-027. Hotel request identifiers are not used. | Accepted with PX-LIM-006 open. SLA time is not calculated. |

## Contradictions checked

- Checkout and room release do not set the same state.
- Inspection PASS and room Ready are not the same result.
- Entitlement and module activation are not the same control.
- Employee offboarding and user deactivation are not the same command.
- Task completion and task approval are not the same command when the task type requires approval.
- Facility request and hotel service request are not the same record.

## Limits of this review

This review covered the highest-priority contracts. It did not re-close the 487 original requirements that remain "Not re-closed in Stage 14A". It did not convert backlog features into developer contracts. Demonstration workspaces were not used as product scope.
