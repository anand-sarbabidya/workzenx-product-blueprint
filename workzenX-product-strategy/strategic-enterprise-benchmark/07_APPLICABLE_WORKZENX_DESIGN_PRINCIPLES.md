# Applicable workzenX design principles

Date: 2026-12-23
Status: Principles for later prototype design. Not architecture, not copied workflows, and not approved production rules.
Each principle was evaluated against Stage 7. Vendor interfaces are not adopted.

| ID | Principle | Why it applies to workzenX | What is not adopted | Related Stage 7 record |
| --- | --- | --- | --- | --- |
| SEB-PRN-001 | Keep the customer container distinct from a user account | Google, Microsoft, and SAP all document an organization, tenant, or account boundary above the person | Vendor tenant implementation | MBD-001. Company setup blueprint |
| SEB-PRN-002 | Keep entitlement, sign-in, membership, module availability, and role as separate checks | Each examined administration model refuses access for more than one reason | License SKU design and admin-center layout | Five controls in the access blueprint. CCR-006 |
| SEB-PRN-003 | Name the failed check | A missing license, disabled account, missing role, or inactive service produces a different documented outcome | Vendor error text | Access refusal demonstrations |
| SEB-PRN-004 | Allow a smaller selection than the full catalog | Dynamics, Odoo, and SAP all document partial selection or scope | Vendor bundles and edition names | Attendance-only. PX-DEC-008 remains open |
| SEB-PRN-005 | Keep legal or accounting identity distinct from the operating workspace | Dynamics company, SAP company code, NetSuite subsidiary, and Odoo company are not workspaces | Vendor organizational charts | MBD-002. CCR-002 |
| SEB-PRN-006 | Do not reuse one vendor word for two workzenX records | Google OU, Dataverse business unit, Dynamics business unit, and workzenX business unit are different documented meanings | Any single imported hierarchy | Vocabulary clarification in the amendment |
| SEB-PRN-007 | Keep draft or template configuration separate from the live workspace | AppSheet deployment, SAP deployment versus activation, Jira publish, monday.com templates | Vendor template marketplaces | Workspace template blueprint. PX-DEC-005 |
| SEB-PRN-008 | Check required dependencies before activation | SAP scope checks and Odoo dependency installation both block an incomplete setup | Automatic silent installation of unentitled modules | Builder activation rules |
| SEB-PRN-009 | Preserve history when access is suspended or deactivated | Google suspension and Salesforce deactivation keep data | Vendor billing consequences | User lifecycle. PX-DEC-007 remains open for retention detail |
| SEB-PRN-010 | The owning module keeps the operational record | Connected Shifts leaves schedule changes in the workforce system | Shifts screens and connector design | Cross-module ownership map |
| SEB-PRN-011 | An automation belongs to the application that receives the change | AppSheet bots do not cross apps that share a table | AppSheet bot designer | Workflow instance rules |
| SEB-PRN-012 | Show an irreversible choice before it is confirmed | SAP documents one-time finance settings | SAP finance configuration | No irreversible workzenX rule is approved in this tranche |
| SEB-PRN-013 | A pending invitee does not receive operational rights | Google, Entra, Power Automate approvals, and Shifts all restrict people who are not fully admitted | Guest-product rules as workzenX policy | Invited user cannot operate |
| SEB-PRN-014 | Later extension should not redefine records already created | SAP allows later scope extension while protecting confirmed structure | SAP edit restrictions as workzenX rules | Module addition after first operation, still subject to entitlement |

## Principles deliberately not adopted

- Google organizational units as the workzenX organization model.
- Dataverse business-unit security hierarchy as the workzenX business structure.
- SAP company code, client, or Central Business Configuration as the workzenX setup procedure.
- SuccessFactors super-administrator lockout after permission enablement.
- Microsoft admin-center navigation.
- Any pricing, edition, or license package.

## Prototype use

The later prototype may illustrate these principles with original workzenX labels. It may not present them as stakeholder-approved architecture. Open MBD, HRS-DEC, WFM-DEC, PX-DEC, research, and jurisdiction decisions remain open.
