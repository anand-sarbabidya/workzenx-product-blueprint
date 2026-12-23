# Problem and improvement opportunity matrix

Date: 2026-12-23
Status: Planning matrix. Opportunities are not approved requirements and not proven market gaps.
Customer reviews were not collected. A row is included only when an official source documents the problem the product addresses, or when Stage 7 already recorded the workzenX problem.

| ID | Problem | Documented vendor response | workzenX Stage 7 position | Improvement opportunity | Evidence limit |
| --- | --- | --- | --- | --- | --- |
| SEB-OPP-001 | An organization needs managed user accounts | Google Workspace and Cloud Identity managed accounts. SEB-SRC-003, SEB-SRC-004. Entra user creation. SEB-SRC-016 | MOD-048 invitation and activation | Keep account creation distinct from business operation | No customer review |
| SEB-OPP-002 | A created or invited person must not operate before activation | Google invitation acceptance. SEB-SRC-001. Entra PendingAcceptance. SEB-SRC-016. Entra Account enabled can be cleared. SEB-SRC-016 | Invited user cannot operate | Show the pending state and the recovery | Invitation windows differ by vendor. PX-DEC-001 stays open |
| SEB-OPP-003 | A signed-in person may still lack the commercial allowance | Google license and service on/off. SEB-SRC-001, SEB-SRC-002. Microsoft 365 license and apps. SEB-SRC-014, SEB-SRC-015. Salesforce license. PX-SRC-008 | Entitlement separate from activation | Name a missing entitlement as its own refusal | Packaging is not decided. MBD-009 stays open |
| SEB-OPP-004 | A licensed person may still lack the role | Dynamics security role. SEB-SRC-012. SAP business role. SEB-SRC-032. SuccessFactors target population. SEB-SRC-028 | Five controls remain distinct | Keep role from repairing a missing earlier control | Finance security roles were not examined in depth |
| SEB-OPP-005 | Customers need one module without the whole suite | Dynamics choose one, some, or all. SEB-SRC-011. Odoo app install. PX-SRC-001. SAP scope selection. SEB-SRC-024 | Attendance-only remains valid | Demonstrate attendance-only as the first labeled example | PX-DEC-008 stays open |
| SEB-OPP-006 | Organization terms are reused for different boundaries | Google OU, SEB-SRC-004. Dataverse business unit, SEB-SRC-012. Dynamics company, SEB-SRC-013. SAP company code, SEB-SRC-023. NetSuite subsidiary, PX-SRC-015 | Company, tenant, legal entity, business unit, branch, and workspace stay distinct | Label each workzenX record type. Do not import vendor terms | MBD-001 to MBD-003 stay open |
| SEB-OPP-007 | Configuration should be reviewable before live use | AppSheet deployment. SEB-SRC-007. SAP draft structure and separate activation. SEB-SRC-024, SEB-SRC-025. Jira publish. PX-SRC-019 | Template preview does not activate the workspace | Keep preview, activation, and first operation as separate steps | No usability measurement |
| SEB-OPP-008 | Required structure must exist before activation | SAP scope-dependent organizational checks. SEB-SRC-024. Odoo dependency install. PX-SRC-001 | Missing mandatory dependency blocks activation | Name the missing dependency | workzenX dependency list is the Stage 7 map, not a vendor copy |
| SEB-OPP-009 | Removing access should not silently destroy history | Google suspension keeps data. SEB-SRC-006. Salesforce deactivation. PX-SRC-009 | Deactivation does not delete history | Show retained records after suspension | Deletion rules differ by product. No retention policy is approved |
| SEB-OPP-010 | A connected system should keep ownership of its records | Shifts connected mode leaves schedule changes in the workforce system. SEB-SRC-021 | Owning module holds operational state | Keep handoff visible when a later module is connected | Shifts is a scheduling reference, not an attendance specification |
| SEB-OPP-011 | Automation should stay inside the application that owns the change | AppSheet bots do not fire across apps that share a table. SEB-SRC-010 | Running workflow stays on its started version. Cross-module outputs are explicit | Do not treat a shared table as an integration | AppSheet is a design reference only |
| SEB-OPP-012 | Some configuration choices cannot be reversed | SAP fiscal year variant and group currency. SEB-SRC-031 | No irreversible workzenX finance rule is approved | If a later design includes an irreversible choice, show it before confirmation | Accounting procedure is outside this tranche |
| SEB-OPP-013 | Frontline scheduling may be separate from attendance | Shifts schedules, time off, swaps, and clock in or out. SEB-SRC-021 | Scheduling and attendance remain separate modules | Keep clock-in available without requiring Shifts-like scheduling | SuccessFactors time procedures were not examined |
| SEB-OPP-014 | Guests and pending invitees should not receive operational rights | Shifts excludes guests. SEB-SRC-020. Power Automate removes guests who have not accepted. SEB-SRC-019 | Invited user cannot operate | Keep pending people out of assignment and approval | Guest policy for workzenX is not decided |

## What this matrix does not claim

- It does not claim that any vendor fails to solve these problems.
- It does not claim that workzenX is easier, cheaper, or more complete.
- It does not add modules, features, or canonical identifiers.
- SEB-OPP identifiers are research labels for this benchmark. They are not catalog identifiers.
