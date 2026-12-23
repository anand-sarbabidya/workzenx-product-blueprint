# SAP enterprise benchmark

Date: 2026-12-23
Classification: S/4HANA Cloud Public Edition and SuccessFactors are strategic enterprise benchmarks. BTP is a platform-design reference.
Sources: SEB-SRC-022 through SEB-SRC-025 and SEB-SRC-027 through SEB-SRC-033, plus historical SRC-000202. SEB-SRC-026 is unused because a planned organizational-structure page was covered by the opened company-code page and the configuration contents list.

## Product names verified

| Name used in this benchmark | What the opened source says |
| --- | --- |
| SAP Cloud ERP | The SAP ERP page presents SAP Cloud ERP as the cloud enterprise management solution and says SAP S/4HANA is a type of SAP ERP software. SEB-SRC-022 |
| SAP S/4HANA Cloud Public Edition | Help and configuration documents use this name for the public cloud ERP. SEB-SRC-023, SEB-SRC-024, SEB-SRC-025 |
| SAP SuccessFactors Employee Central | Workforce employee records and role-based permissions. SEB-SRC-027, SEB-SRC-028 |
| SAP Business Technology Platform | Platform account, entitlement, and extension layer. SEB-SRC-022, SEB-SRC-029, SEB-SRC-030 |

The historical product register names SAP Cloud ERP. This benchmark keeps both current names and does not treat them as two unrelated products. Private edition and Business One were not examined.

## Problems addressed

- Configure an enterprise around selected countries, processes, and organizational units. SEB-SRC-024.
- Keep company codes as independent accounting units. SEB-SRC-023.
- Control which apps and employee data a person can use. SEB-SRC-032, SEB-SRC-027.
- Separate the commercial platform contract from the place where an application runs. SEB-SRC-029, SEB-SRC-030.

## Target customers

SAP presents GROW for midsize and large companies, Business One for small businesses, and RISE for existing on-premises customers. SEB-SRC-022. SuccessFactors is examined here as a workforce benchmark. BTP is examined as a platform reference.

## Functional hierarchy

S/4HANA Cloud configuration documentation says a client generally represents a group, and a company code represents a company as an independent accounting unit. Company codes are independent from each other in the legal sense. SEB-SRC-023.

Central Business Configuration sets scope and organizational structure. Structure can be drafted and reviewed before confirmation. Checks require the organizational units demanded by the selected scope. SEB-SRC-024. The Central Business Configuration contents list plant, sales organization, retail site, and purchasing organization as organizational units. That contents list is a name index, not a completed procedure examination. SEB-SRC-031. Deployment to the target system and activation in that target are separate statuses. Deployed content still has to be activated. SEB-SRC-025.

BTP uses a global account for the contract, directories for organization, and subaccounts for applications, members, authorizations, and entitlements. SEB-SRC-029. Official platform documentation says subaccounts in one global account are independent, and that global accounts and subaccounts are independent of user accounts. SEB-SRC-030.

## Organizational onboarding

Configuration starts by defining scope: countries or regions, languages, business processes, and solution capabilities. Primary finance settings set the fiscal year variant and group currency. Those settings are documented as a one-time decision that cannot be changed after saving. SEB-SRC-024, SEB-SRC-031. Organizational structure is then created and confirmed.

Scope can be extended later, including after go-live. SEB-SRC-024. After saving, scope cannot be removed, and already confirmed organizational units cannot be deleted. SEB-SRC-031.

This is an enterprise implementation path. It is not a short self-service attendance setup.

## User activation and administration

The S/4HANA Cloud Public Edition 2608 feature description says business users receive access through business roles. Administrators can lock and unlock users, and can assign or remove roles. SAP delivers role templates and allows custom roles with restrictions. Deleted business users can be maintained, including a decision on whether they can be recreated. SEB-SRC-032.

The Maintain Business Users help page timed out in this pass. The lock and role claims use the opened feature-scope document.

SuccessFactors role-based permissions separate the permission role, the access population, and the target population. A role says what can be done. The target population says whose data can be reached. SEB-SRC-028.

Employee Central profile cards depend on the permissions and roles granted to the user. SEB-SRC-027.

The role-based permissions guide says a super administrator must exist before role-based permissions are enabled. After enablement, only super administrators can log in. SEB-SRC-028. That is an implementation control for that product. It is not adopted as a workzenX rule.

## Entitlement and modular function

Central Business Configuration defines solution scope by selecting countries, processes, and capabilities. Some scenarios are license-dependent. SEB-SRC-024. That scope is the functional allowance for the implementation.

BTP entitlements are the service plans the customer may use. They are managed at the global account and assigned to subaccounts for consumption. SEB-SRC-030, SEB-SRC-033. Entitlement is separate from a user account. SEB-SRC-030. The entitlements help page timed out on direct fetch. The entitlement claims use the official platform PDF text and the account-model page.

## Configurable processes

SAP describes business configuration as translating business need into a scope of processes and capabilities in the context of organizational structure. Best-practice content can be adapted. The chosen scope is meant to be preserved from undesired change. SEB-SRC-024.

The 2608 feature description includes workflow steps for legal transactions, including custom steps. That is evidence of configurable workflow in one functional area. It is not a complete workflow-product examination. SEB-SRC-032.

## Cross-module dependency

Organizational units required by the selected scope are checked before the structure is confirmed. SEB-SRC-024. Company code remains the accounting boundary. SEB-SRC-023.

SuccessFactors permissions can span products that use the same permission model. The central permission list can be filtered by product. This claim is limited to the opened permission documentation. Cross-product operating procedures were not examined.

## Integration

The ERP page says Cloud ERP can be extended and integrated through SAP BTP and SAP Integration Suite. SEB-SRC-022. Integration procedures were not opened.

## Documented limitations

- Company code independence is a legal and accounting boundary. SEB-SRC-023.
- Fiscal year variant and group currency are one-time decisions. A later change can require a new system. SEB-SRC-031.
- After scope is saved, scope cannot be removed. Confirmed organizational units cannot be deleted. SEB-SRC-031.
- Deployment completed does not mean the target system has activated the content. SEB-SRC-025.
- SuccessFactors super-admin handling differs when SAP Cloud Identity Services manages super admins. SEB-SRC-028.
- BTP subaccounts do not share members or data automatically. SEB-SRC-030.

Customer reviews were not collected. SuccessFactors time, leave, and payroll procedures were not examined. UKG procedure evidence remains a prior gap and was not closed here.

## Applicable principles for workzenX

- Select scope before operating. Do not activate every process by default.
- Keep accounting independence distinct from a workspace.
- Separate permission to act from permission to see another person’s records.
- Separate the commercial contract from the operating container.
- Check required organizational units before activation.
- Allow later scope extension without rewriting the meaning of already confirmed structure, while keeping irreversible finance choices visible.

## Improvement opportunities, not claimed superiority

workzenX can offer a shorter configuration path for a customer who needs only attendance. SAP’s documented path is an implementation configuration. A shorter path is an opportunity only if the customer’s scope is actually smaller. It is not evidence that SAP customers cannot configure scope.

workzenX should not copy SAP organizational terminology, Fiori administration, or BTP account structure.
