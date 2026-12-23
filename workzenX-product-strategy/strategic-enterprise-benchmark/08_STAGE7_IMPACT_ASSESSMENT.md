# Stage 7 impact assessment

Date: 2026-12-23
Status: Targeted assessment of the conditionally accepted Stage 7 reconciliation and prototype plan.
Pre-benchmark baseline: commit recorded in the Stage 7 readiness report, preserved unchanged in [../stage-7-reconciliation-prototype-plan/](../stage-7-reconciliation-prototype-plan/16_RECONCILIATION_AND_PROTOTYPE_READINESS_REPORT.md).
This assessment does not regenerate the functional catalog.

## Method

Each finding was compared with the existing Stage 7 records. The result is one of: confirm, clarify, controlled functional extension, missing dependency, missing operational scenario, new stakeholder decision, or no material impact.

No new canonical identifier is assigned.

## Finding results

| Finding | Result | Affected existing records | Reason |
| --- | --- | --- | --- |
| Separate entitlement, account, membership, module, and role | Confirm | Access blueprint. CCR-006. AC-030 | Google, Microsoft, SAP, Salesforce, and Okta document more than one access check |
| Template or draft is not the live workspace | Confirm | Workspace template blueprint. AC-016 | AppSheet deployment, SAP deployment and activation, and prior Jira and monday.com evidence |
| Invitation or pending state is not active use | Confirm | User activation blueprint. Proposed invariant | Google invitation, Entra PendingAcceptance, Odoo and Okta prior evidence |
| Attendance can operate without unrelated systems | Confirm | Standalone assessment. AC-021 | Partial suite selection is documented. Attendance-only remains a workzenX functional configuration, not a vendor copy |
| Legal entity, business unit, and workspace stay distinct | Confirm, with clarification | CCR-002. AC-012. MBD-002 | Vendor terms for company, company code, business unit, and organizational unit are not interchangeable |
| Prototype labels must not import vendor hierarchy words | Clarify | AC-012. Company setup blueprint. MBD-002 and MBD-003 | A reviewer could otherwise read “business unit” as a Dynamics operating unit, a Dataverse security unit, or a Google organizational unit |
| Business-level module activation for the demonstration | Confirm as a labeled demonstration assumption | MBD-009. Demonstration plan | The benchmark does not settle activation scope. Microsoft and SAP document several scopes |
| Draft minimum employee record | No material impact | WFM-DEC-002. DEP-0005 | Employee Central permissions were examined. The minimum field list was not re-researched |
| Unresolved policies shown as alternatives | Confirm | Demonstration plan. Open HRS-DEC and WFM-DEC items | Vendor products also document configurable policies. That does not approve a workzenX policy |
| Five controls and refusal naming | Confirm | Acceptance criteria | Documented refusals differ by missing license, disabled account, missing role, or unavailable service |
| Connected workforce system remains schedule owner | Confirm | Ownership map. MOD-033 | Shifts connected mode. Not a new dependency |
| Irreversible configuration | Clarify only | No existing irreversible workzenX rule | SAP one-time finance settings are a vendor limitation. They do not add a workzenX accounting rule |
| Cross-app automation boundary | No material impact on the first prototype path | Workflow records | Useful later. The first demonstration starts with configuration and attendance |
| Guest exclusion | Clarify | Invitation lifecycle | Pending people already cannot operate. A separate guest product rule is not required for the first prototype |
| New module, feature, or dependency | No material impact | Historical catalog counts | No missing workzenX dependency was found that blocks prototype planning |
| New operational scenario required before prototype | No material impact | Demonstration plan | Configuration, activation, template setup, and attendance-only already cover the required start |
| New stakeholder decision identifier | Not required | MBD-002, MBD-003 | The vocabulary issue is a clarification of open decisions, not a newly settled rule |

## What does not change

- Historical counts remain 59 modules, 86 submodules, 443 features, 197 workflows, and 95 dependencies.
- No capability is removed.
- CCR-001 through CCR-016 remain recommendations.
- MBD-001 through MBD-010, HRS-DEC-001 through HRS-DEC-012, WFM-DEC-001 through WFM-DEC-010, PX-DEC-001 through PX-DEC-008, GAP-0003, GAP-0018, and GAP-0020 remain open.
- Stage 7 files remain the pre-benchmark functional baseline.

## Controlled extension

No controlled functional extension is required before prototype authorization. A later authorized prototype may display the vocabulary clarification and the labeled demonstration assumptions. Those displays do not change the catalog.

## Amendment

A targeted amendment is required so the demonstration decisions and vocabulary clarification are recorded without editing Stage 7 files. See [09_TARGETED_STAGE7_AMENDMENT.md](09_TARGETED_STAGE7_AMENDMENT.md).
