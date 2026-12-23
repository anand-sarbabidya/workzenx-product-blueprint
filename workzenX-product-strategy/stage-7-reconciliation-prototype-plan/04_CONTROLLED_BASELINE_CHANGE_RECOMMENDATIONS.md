# Controlled baseline change recommendations

Date: 2026-12-23
Status: Recommendations only. `workzenX-research/` is not modified.
No recommendation deletes a historical identifier.

## Recommendations

| ID | Recommendation | Identifiers affected | Disposition | Decision |
| --- | --- | --- | --- | --- |
| CCR-001 | Keep all 59 modules, 86 submodules, and 443 features. | All historical IDs | Retain | Accept as the reconciliation rule |
| CCR-002 | Clarify MOD-050 so company, tenant, legal entity, business unit, branch, and workspace are distinct records. | MOD-050, SUB-0074, FEAT-00103, FEAT-00216, FEAT-00217, FEAT-00231 | Extend | MBD-001 to MBD-003 remain open |
| CCR-003 | Add catalog, template, and feature-eligibility behavior to MOD-057. | MOD-057, SUB-0081 | Introduce a controlled addition | Stakeholder review |
| CCR-004 | Record entitlement separately from module activation. | FEAT-00219, FEAT-00220 | Extend | MBD-009 remains open |
| CCR-005 | Extend MOD-048 with invitation, activation, suspension, deactivation, and recovery states. | MOD-048, FEAT-00221 | Extend | Invitation window is a policy |
| CCR-006 | Evaluate access as five controls: entitlement, account activation, workspace membership, module activation, role permission. | MOD-048, MOD-049, MOD-057 | Introduce a controlled addition | Stakeholder review |
| CCR-007 | Keep shift coverage in SUB-0050 and timesheet approval in SUB-0047. | WFM-CCR-001, WFM-CCR-002 | Retain with clarification | WFM-DEC-003 |
| CCR-008 | Do not add Approval Management, Shift Management, Timesheet Management, or Workforce Reporting modules. | MOD-031, MOD-033, MOD-056 | Retain with clarification | WFM-DEC-003 |
| CCR-009 | Clarify room states and keep checkout from releasing a room. | MOD-002, MOD-004, MOD-006, FEAT-00317 | Retain with clarification | HRS-DEC-001 to HRS-DEC-003 remain open |
| CCR-010 | Keep restaurant management as MOD-017. Do not add a restaurant bundle module yet. | MOD-017, MOD-018 | Retain with clarification | HRS-DEC-011 |
| CCR-011 | Clarify that purchase-order confirmation does not increase stock. | FEAT-00341, MOD-041, MOD-042 | Retain with clarification | Stakeholder review |
| CCR-012 | Keep a running workflow on its started version until an authorized update. | FEAT-00123, FEAT-00211, MOD-051 | Extend | PX-DEC-005 |
| CCR-013 | Do not treat FEAT-00102 project workspace as the customer workspace. | FEAT-00102 | Retain with clarification | Stakeholder review |
| CCR-014 | Leave backlog modules in the catalog. | MOD-008 through MOD-012, MOD-014 through MOD-016, MOD-020 through MOD-022, MOD-028, MOD-030, MOD-035, MOD-036, MOD-040, MOD-043 through MOD-047 | Defer to a research backlog | Later research |
| CCR-015 | Do not approve cross-business membership or cross-business task assignment. | FEAT-00209, FEAT-00225, FEAT-00230 | Requires stakeholder decision | MBD-004 |
| CCR-016 | Confirm the minimum employee record before standalone attendance rules are approved. | FEAT-00196, DEP-0005 | Requires stakeholder decision | WFM-DEC-002 |

## What is not recommended

- Removing capabilities because focused research was incomplete.
- Creating duplicate industry modules for attendance, tasks, inventory, or maintenance.
- Assigning new canonical identifiers before stakeholder review.
- Changing commercial packaging or prices.
