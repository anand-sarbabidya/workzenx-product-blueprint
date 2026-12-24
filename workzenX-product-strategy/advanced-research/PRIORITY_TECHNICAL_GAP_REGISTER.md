# Priority technical gap register

Date: 2026-12-24
Status: Material gaps confirmed from existing research. Not a new research cycle.
Stage 13 is not started.

| ID | Gap | Why it is material | Current status | Next action |
| --- | --- | --- | --- | --- |
| XIG-001 | Hospitality stay journey lacks developer field and API contracts | Reservation through checkout is in the product scope and is not covered by the housekeeping field tables | Further technical investigation | Specify stay entities, states, and proposed contracts from the existing drafts |
| XIG-002 | Restaurant order-to-close journey lacks field and API contracts, and daily close is not a named canonical workflow | Restaurant and POS are canonical systems. The restaurant end-to-end draft stops at ticket preparation | Further technical investigation | Specify check, kitchen ticket, settlement, and close contracts. Do not invent a daily-close rule |
| XIG-003 | Project review and verification lack developer contracts | Task execution is partly specified. Project delivery is not | Further technical investigation | Extend the task journey to project ownership and verification |
| XIG-004 | Payroll handoff and calculation are not technically specified | Workforce journey ends at a handoff whose jurisdiction rules are unresolved | Further technical investigation | Keep statutory formulas uninvented and specify the handoff record |
| XIG-005 | Inventory receipt, consumption, and reconciliation lack technical contracts | Purchase-to-stock journey depends on them | Further technical investigation | Specify stock ownership and the receipt handoff |
| XIG-006 | Asset-register lifecycle remains deferred | Maintenance can proceed without it. Scan and meter fields are already specified and must stay preserved | Deferred | Preserve scan requirements. Do not treat them as completed asset-management research |
| XIG-007 | Accounting posting, tax, and reconciliation remain evidence-dependent | Financial management is in the canonical catalog | Further technical investigation | Do not invent tax or posting rules |
| XIG-008 | Most non-priority modules have no proposed API contract | The technical direction currently details only a subset of journeys | Further technical investigation | Add contracts only for modules selected for later implementation |
| XIG-009 | Cross-business configuration remains undecided | A tenant may need more than one business | Stakeholder decision | MBD-004 and MBD-005 remain open |
| XIG-010 | Room release rule remains conflicted | Hospitality journey cannot close release behavior | Stakeholder decision | HRS-DEC-003 remains open |
| XIG-011 | COMPANY scope and stack remain undecided | Shared authorization and implementation choices affect every management system | Stakeholder decision | AR-DEC-003 and AR-DEC-004 remain open |
| XIG-012 | Specialist and distribution modules lack technical contracts | They remain in the canonical catalog | Further technical investigation | Keep them selectable later. Do not force them into the first demonstration |

These gaps do not remove any canonical module from scope.
