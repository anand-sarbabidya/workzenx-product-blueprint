# Evidence register

Date accessed: 2026-12-23
Rule: a claim uses an official page opened in this tranche, or a previously verified source named as reused. A timed-out page is not treated as opened. Search snippets alone are not evidence. Where a direct fetch timed out and the official page or PDF text was recovered in full, the status says so.

## New sources

| ID | Product | Title | URL | Claim supported | Status |
| --- | --- | --- | --- | --- | --- |
| SEB-SRC-001 | Google Workspace | Add an account for a new user | https://knowledge.workspace.google.com/admin/users/add-an-account-for-a-new-user | Domain-verified add, email-verified invitation, license block, 24-hour service delay, 48-hour password link, 20-day restore for data transfer | Verified. Page updated 2026-12-17 |
| SEB-SRC-002 | Google Workspace | Turn a service on or off | https://knowledge.workspace.google.com/admin/users/advanced/turn-a-service-on-or-off-for-google-workspace-users | Signed-in users have only services turned on. Organizational unit or access group. Changes can take up to 24 hours | Verified |
| SEB-SRC-003 | Cloud Identity | Overview of Cloud Identity | https://docs.cloud.google.com/identity/docs/overview | IDaaS for users and groups. Federation with Active Directory and Microsoft Entra ID | Verified |
| SEB-SRC-004 | Cloud Identity and Google Workspace | Overview of Google identity management | https://docs.cloud.google.com/architecture/identity/overview-google-authentication | Account corresponds to a tenant and is not a user account. Shared platform. User in one OU. Groups recommended for access | Verified. Last reviewed 2024-06-26 |
| SEB-SRC-005 | Google Workspace | How the organizational structure works | https://knowledge.workspace.google.com/admin/users/advanced/how-the-organizational-structure-works | Top-level OU, inheritance, one OU per user, configuration groups and access groups | Verified |
| SEB-SRC-006 | Google Workspace | Suspend a user temporarily | https://knowledge.workspace.google.com/admin/users/suspend-a-user-temporarily | Suspension blocks access, keeps data, and remains charged. Restore is available | Verified |
| SEB-SRC-007 | AppSheet | Deploy: The Essentials | https://support.google.com/appsheet/answer/10104495 | Some features wait for deployment. Pause, undeploy to prototype, delete | Verified |
| SEB-SRC-008 | AppSheet | Share: The Essentials | https://support.google.com/appsheet/answer/10104983 | Public sharing discouraged for sensitive apps. Restricted sharing requires sign-in. Use, view/copy, edit. Invited state. One editor at a time. User or Admin role. Default, Latest, or Stable version | Verified |
| SEB-SRC-009 | AppSheet | Require sign-in: The Essentials | https://support.google.com/appsheet/answer/10104975 | Sign-in required for confidential data. Security filters are not complete security. Publisher Pro does not support sign-in. Apps without sign-in are documented as insecure | Verified |
| SEB-SRC-010 | AppSheet | Bots: The Essentials | https://support.google.com/appsheet/answer/11432969 | Event, schedule, and Workspace triggers. Some automation needs a subscription. No trigger from direct source edits except AppSheet databases. No cross-app bots. Bot version follows user app version | Verified |
| SEB-SRC-011 | Dynamics 365 | What is Dynamics 365? | https://learn.microsoft.com/en-us/dynamics365/get-started/intro-crossapp-index | Choose one, some, or all applications | Verified |
| SEB-SRC-012 | Dynamics 365 customer engagement | Secure customer engagement apps | https://learn.microsoft.com/en-us/dynamics365/guidance/implementation-guide/security-strategy-product-ce | Dataverse business unit is not necessarily the operating business unit. Security role required. Environment security group | Verified. Page updated 2024-01-23 |
| SEB-SRC-013 | Dynamics 365 Finance | Organizations and organizational hierarchies overview | https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/organization-administration/organizations-organizational-hierarchies | Company is the current legal entity and data-security boundary. Operating units. Shared master data. Establishments from 10.0.48 | Verified. Recheck of SRC-000499 |
| SEB-SRC-014 | Microsoft 365 | Add users and assign licenses | https://learn.microsoft.com/en-us/microsoft-365/admin/add-users/add-users | Account required. License and apps. User can be added without an available license. Synced users need licenses. Unlicensed migrated mailbox disabled after 30 days | Verified |
| SEB-SRC-015 | Microsoft 365 | Assign or unassign licenses | https://learn.microsoft.com/en-us/microsoft-365/admin/manage/assign-licenses-to-users | Apps and services can be turned on or off inside a license. Exchange data held 30 days after license removal. OneDrive not deleted by license removal alone | Verified |
| SEB-SRC-016 | Microsoft Entra ID | Create, invite, and delete users | https://learn.microsoft.com/en-us/entra/fundamentals/how-to-create-delete-users | Account enabled. Guest invitation and PendingAcceptance. Resend. Deleted user recoverable 30 days. License freed on delete | Verified |
| SEB-SRC-017 | Power Platform | Environments overview | https://learn.microsoft.com/en-us/power-platform/admin/environments-overview | Environment under Entra tenant, geo-bound. App connects only inside the environment. Environment role does not grant database access. Default environment per tenant | Verified |
| SEB-SRC-018 | Power Automate | Overview of cloud flows | https://learn.microsoft.com/en-us/power-automate/overview-cloud | Automated, instant, and scheduled cloud flows | Verified |
| SEB-SRC-019 | Power Automate | Get started with approvals | https://learn.microsoft.com/en-us/power-automate/get-started-approvals | Approval waits. Dataverse and license prerequisites. Guest without accepted invitation removed | Verified |
| SEB-SRC-020 | Teams Shifts | Manage the Shifts app | https://learn.microsoft.com/en-us/microsoftteams/expand-teams-across-your-org/shifts/manage-the-shifts-app-for-your-organization-in-teams | Managers schedule. Workers view, swap, offer, request time off. Guests unsupported. Teams license required. Enabled by default | Verified |
| SEB-SRC-021 | Teams Shifts | Shifts for your frontline organization | https://learn.microsoft.com/en-us/microsoft-365/frontline/shifts-for-teams-landing-page | Standalone or connected to WFM. Connected schedule changes made in WFM. Time off applies to the requesting team. Open shifts across locations are Preview. Clock in and out | Verified |
| SEB-SRC-022 | SAP Cloud ERP | Enterprise resource planning software | https://www.sap.com/products/erp.html | SAP Cloud ERP name. S/4HANA is a type of SAP ERP. GROW, Business One, RISE. Extension through BTP and Integration Suite | Verified. Recheck of SRC-000202 |
| SEB-SRC-023 | SAP S/4HANA Cloud Public Edition | Organizational structure help, client and company code | https://help.sap.com/docs/SAP_S4HANA_CLOUD_PE/7b24a64d9d0941bda1afa753263d9e39/838ac95360267214e10000000a174cb4.html | Client generally represents a group. Company code is an independent accounting unit | Verified from official help text recovered after an earlier timeout |
| SEB-SRC-024 | SAP Central Business Configuration | Overview, December 2026 | https://help.sap.com/doc/sap-central-business-configuration-overview/SHIP3.0/en-US/SAP_Central_Business_Configuration_Overview.pdf | Scope by countries, languages, processes, and capabilities. Organizational structure. Draft and checks. License-dependent scenarios. Scope extension. One-time fiscal year and group currency on the activity description in the recovered overview text | Verified |
| SEB-SRC-025 | SAP Central Business Configuration | Project experience | https://help.sap.com/doc/c38e987da8cf471f8888d703938f2ef1/SHIP3.0/en-US/SAPCentralBusinessConfiguration_ProjectExperience_en-US.pdf | Deployment completed still requires activation. Primary finance settings cannot be changed after save | Verified from official PDF text |
| SEB-SRC-027 | SAP SuccessFactors Employee Central | User permissions for Employee Central | https://help.sap.com/docs/successfactors-employee-central/implementing-employee-central-core/user-permissions-for-employee-central | Profile cards depend on granted permissions and roles | Verified |
| SEB-SRC-028 | SAP SuccessFactors | Implementing Role-Based Permissions, 2611 | https://help.sap.com/doc/f9186ad17db5498a964ed12c847a6770/2611/en-US/SF_RBP_Impl.pdf | Permission role, access population, target population, role assignment. Super administrator before RBP. After enablement only super administrators can log in | Verified |
| SEB-SRC-029 | SAP BTP | Setting up your account model | https://help.sap.com/docs/BTP/df50977d8bfa4c9a8a063ddb37113c43/2db81f42f5194454beecde6cd4994dda.html | Global account is the contract. Directories organize subaccounts. Subaccounts hold applications, members, authorizations, and entitlements | Verified |
| SEB-SRC-030 | SAP BTP | Basic platform concepts, official platform PDF | https://help.sap.com/doc/bd6250c40c9c4c5391e3009a6f26dc3b/Cloud/en-US/SAP_Cloud_Platform.pdf | Subaccounts are independent. Global accounts and subaccounts are independent of user accounts. Entitlements are service plans | Verified from official PDF text |
| SEB-SRC-031 | SAP Central Business Configuration | Tips and tricks | https://help.sap.com/docs/CENTRAL_BUSINESS_CONFIGURATION/55c9333eed324cd284f6c4e5dab8462f/ccb365bc4d5a46b2a0c7bf3dc23d7ac5.html | Primary finance settings cannot be changed. Scope cannot be removed after save. Confirmed organizational units cannot be deleted. Contents list names plant, sales organization, retail site, and purchasing organization | Verified for the tips text and contents names. Unit procedures were not examined |
| SEB-SRC-032 | SAP S/4HANA Cloud Public Edition | Feature scope description 2608 | https://help.sap.com/doc/7c9e0bbbd1664c2581b2038a1c7ae4b3/2608.500/en-US/FSD_CE2608.pdf | Business roles, lock and unlock, role templates, deleted business users. Custom workflow steps for legal transactions | Verified |
| SEB-SRC-033 | SAP BTP | Managing entitlements and quotas | https://help.sap.com/docs/BTP/65de2977205c403bbc107264b8eccf4b/c8248745dde24afb91479361de336111.html | Entitlements managed at global account and consumed by subaccounts | Direct fetch timed out. Not used as the sole source. SEB-SRC-030 carries the entitlement claim |

SEB-SRC-026 was reserved and not used.

## Reused sources

| ID | Use in this benchmark |
| --- | --- |
| SRC-000202 | Earlier SAP Cloud ERP discovery. Product page reopened as SEB-SRC-022 |
| SRC-000499 | Earlier Dynamics organizational hierarchy. Page reopened as SEB-SRC-013 |
| SRC-000500 | Earlier create-legal-entity procedure. Not reopened |
| PX-SRC-001 to PX-SRC-015 | Odoo, Salesforce, Okta, monday.com, and NetSuite patterns used in the comparison |
| PX-SRC-013, PX-SRC-019 | Template and workflow publication used only as prior configuration evidence |
| WFM-GAP-002 | UKG procedures remain unexamined |

## Not examined

- Customer reviews
- Pricing pages as commercial recommendations
- Google Workspace signup procedure
- Dynamics 365 Finance security-role procedures
- SuccessFactors Time Tracking and leave procedures
- SAP Integration Suite procedures
- UKG procedures
- Maintain Business Users help page, which timed out
