# Comparative enterprise assessment

Date: 2026-12-23
Status: Comparison for workzenX planning. Not a market ranking and not a claim of superiority.
Comparators already investigated: Oracle NetSuite, Salesforce, Odoo, UKG as a boundary reference, Okta, monday.com, and other Stage 6 products where the pattern is useful.

## What this comparison can and cannot say

The opened sources show how each vendor documents administration, entitlement, organization, and activation. They do not measure customer satisfaction, implementation time, or market share.

UKG procedures remain unexamined. WFM-GAP-002 and WFM-DEC-009 stay open. UKG is used here only as a previously recorded boundary reference.

## Classification

| Product | Class | Why |
| --- | --- | --- |
| Google Workspace, Cloud Identity, AppSheet | Platform-design reference | Administration, identity, and configurable apps. Not a hospitality or workforce operating substitute |
| Microsoft 365, Entra ID, Power Platform | Platform-design reference | License, identity, environment, and approval patterns |
| Teams Shifts | Workforce scheduling reference | Frontline schedules and optional workforce-system connection |
| Dynamics 365 | Strategic enterprise benchmark | Modular business applications with a partial functional overlap |
| SAP S/4HANA Cloud Public Edition / SAP Cloud ERP | Strategic enterprise benchmark | Enterprise scope, company code, and configuration lifecycle |
| SAP SuccessFactors | Strategic workforce benchmark | Employee records and population-based permissions |
| SAP BTP | Platform-design reference | Contract, entitlement, and independent operating containers |
| Odoo | Previously examined modular suite | App install, company, invitation. PX-SRC-001 to PX-SRC-006 |
| Salesforce | Previously examined enterprise CRM administration | License, profile, role, deactivation. PX-SRC-008, PX-SRC-009 |
| NetSuite | Previously examined legal-entity hierarchy | Subsidiary is a legal entity. PX-SRC-015 |
| Okta | Previously examined identity lifecycle | Staged, pending, active, suspended, deactivated. PX-SRC-010 |
| monday.com | Previously examined workspace configuration | Invitation, membership, workspace template. PX-SRC-012 to PX-SRC-014 |

None of the Google, Microsoft, or SAP products in this tranche is classified as a direct hotel or restaurant competitor.

## Established market-standard capabilities

These capabilities appear across more than one examined vendor. They are market-standard administration patterns. They are not proof that every customer needs the same implementation.

| Capability | Evidence |
| --- | --- |
| An organization or tenant container distinct from a user | Google account as tenant, SEB-SRC-004. Power Platform environment under an Entra tenant, SEB-SRC-017. BTP global account independent of user accounts, SEB-SRC-030 |
| A person must be able to sign in before using the product | Google user account, SEB-SRC-001. Microsoft 365 user account, SEB-SRC-014. Entra Account enabled, SEB-SRC-016 |
| Invitation or pending acceptance is distinct from active use | Google email-verified invitation, SEB-SRC-001. Entra PendingAcceptance, SEB-SRC-016. Odoo invitation, PX-SRC-002. Okta pending user action, PX-SRC-010 |
| Commercial allowance is distinct from sign-in | Google licenses and service on/off, SEB-SRC-001, SEB-SRC-002. Microsoft 365 license and apps, SEB-SRC-014, SEB-SRC-015. Salesforce license, PX-SRC-008. SAP scope and BTP entitlement, SEB-SRC-024, SEB-SRC-030 |
| Role or permission is a further check | Dynamics security role, SEB-SRC-012. SAP business role, SEB-SRC-032. SuccessFactors permission role and target population, SEB-SRC-028. Salesforce profile and role, PX-SRC-008 |
| Suspension or deactivation can preserve history | Google suspension keeps data, SEB-SRC-006. Salesforce deactivation preserves history, PX-SRC-009. Okta suspension keeps app assignments, PX-SRC-011 |
| A customer can use less than the whole suite | Dynamics choose one, some, or all, SEB-SRC-011. Odoo installs selected apps, PX-SRC-001. SAP scope selection, SEB-SRC-024. workzenX attendance-only remains consistent with this pattern |
| Legal or accounting boundary is distinct from an operating container | Dynamics company, SEB-SRC-013. SAP company code, SEB-SRC-023. NetSuite subsidiary, PX-SRC-015. Odoo company, PX-SRC-003 |
| Configuration can be drafted before it is live | AppSheet deploy versus prototype, SEB-SRC-007. Jira publish, PX-SRC-019. SAP draft organizational structure and later activation, SEB-SRC-024, SEB-SRC-025. monday.com template creates a new workspace, PX-SRC-013 |

## Platform configuration principles

1. Name the container before naming the user. A tenant, environment, or account is not a person.
2. Treat entitlement as permission for the customer to select a capability. Entitlement does not activate the capability and does not grant a person a role.
3. Treat sign-in, membership, service or module availability, and role as separate refusals.
4. Keep a reusable template or draft configuration separate from the live workspace or deployed app.
5. Check required dependencies or organizational units before activation.
6. Preserve records when access is removed, unless a documented deletion rule applies.

Stage 7 already uses these principles. This benchmark confirms them. It does not replace them.

## Enterprise configuration patterns

| Pattern | Where documented | workzenX reading |
| --- | --- | --- |
| Settings grouping that is not an access group | Google organizational unit, SEB-SRC-004, SEB-SRC-005 | Do not call a workzenX business unit an organizational unit |
| Security grouping that is not the operating business unit | Dataverse business unit, SEB-SRC-012 | Keep access grouping distinct from the business record. MBD-002 remains open |
| Accounting company that limits which data the signed-in user sees | Dynamics company, SEB-SRC-013. SAP company code, SEB-SRC-023 | Legal entity and workspace stay separate while MBD-002 is open |
| Environment that cannot read another environment’s data | Power Platform, SEB-SRC-017. BTP subaccount independence, SEB-SRC-030 | Workspace isolation is a configuration principle. It does not decide MBD-005 |
| Scope selected before go-live, with some irreversible settings | SAP Central Business Configuration, SEB-SRC-024, SEB-SRC-031 | workzenX can show irreversible choices only if stakeholders later approve such rules. None is approved now |
| Connected system remains the owner of schedule changes | Teams Shifts with a workforce system, SEB-SRC-021 | Owning module keeps operational state. Stage 7 already records this |

## Opportunities for simpler customer onboarding

These are independently evaluated opportunities. They are not documented customer complaints.

- Show one path from customer registration to the first operation, instead of requiring the customer to learn several admin centers.
- Offer attendance without hotel, restaurant, payroll, or a full ERP scope.
- Name the failed control when access is refused: entitlement, activation, membership, module, or role.
- Let a small customer start from a template or an empty workspace, with the choice labeled while MBD-010 remains open.

The benchmark does not show that Google, Microsoft, or SAP lack guided setup. It shows that their documented controls are spread across identity, license, environment, and business configuration.

## Opportunities for configurable solution selection

- Keep catalog selection, customer entitlement, and workspace activation as separate steps.
- Allow one module to operate when its own dependencies are present.
- Keep later module addition possible without rewriting records already created.
- Show unresolved policies as alternatives.

SAP and Dynamics both document later scope or application addition. That supports configurable selection. It does not prove that workzenX selection is simpler.

## Potential differentiation

Potential differentiation is limited to design intent that still requires stakeholder acceptance and later prototype evidence:

- One original workzenX path for SaaS configuration, company setup, user activation, and workspace template setup.
- Standalone operation of a selected module, including attendance-only.
- Visible separation of company, tenant, legal entity, business unit, branch, and workspace while MBD-001 to MBD-003 remain open.
- Refusal messages that name the failed control.

This is not a claim that competitors cannot do these things.

## Unresolved customer problems

Customer reviews were not collected in this tranche. No customer-reported pain point is recorded.

Documented product limitations remain limitations of those products. They are not workzenX customer problems.

Prior workzenX research gaps remain open, including payment-card text, workforce jurisdiction rules, privacy residency, and UKG procedures.

## Evidence gaps

- Google Workspace signup itself was not examined.
- AppSheet data-source security beyond the official sign-in and sharing pages was not examined.
- Dynamics 365 Finance security roles were not examined in depth.
- SuccessFactors Time Tracking and leave procedures were not examined.
- SAP flexible workflow beyond the legal-transaction feature description was not examined.
- SAP Integration Suite procedures were not examined.
- Customer reviews and pricing were not collected.
- UKG procedures remain a Stage 4 gap.
- The BTP entitlements help page timed out. Entitlement claims use the platform PDF and the account-model page.
- The Maintain Business Users help page timed out. User lock and role claims use the 2608 feature document.
