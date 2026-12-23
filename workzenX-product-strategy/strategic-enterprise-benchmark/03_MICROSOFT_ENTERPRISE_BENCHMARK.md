# Microsoft enterprise benchmark

Date: 2026-12-23
Classification: Dynamics 365 is a strategic enterprise benchmark. Power Platform, Entra ID, and Microsoft 365 are platform-design references. Teams Shifts is a workforce scheduling reference.
Sources: SEB-SRC-011 through SEB-SRC-021, plus historical SRC-000499 and SRC-000500. SRC-000499 was reopened as SEB-SRC-013.

## Product boundaries

| Product | Current documented role | Not treated as |
| --- | --- | --- |
| Dynamics 365 | A set of business applications. A customer can choose one, some, or all | One indivisible suite that every customer must activate |
| Power Platform | Environments that hold apps, data, and flows, with separate environment roles | The Dynamics business applications themselves |
| Microsoft Entra ID | Directory for creating, inviting, disabling, and deleting users, and assigning roles | The business application |
| Microsoft 365 | Admin center for users, licenses, and selected apps and services | A substitute for module activation inside a business workspace |
| Teams Shifts | Schedule management in Teams. Can run standalone or connect to a workforce system | A complete attendance, payroll, or hospitality system |

## Problems addressed

- Run selected business applications together or separately. SEB-SRC-011.
- Give a person an account, a license, and only the apps that license allows. SEB-SRC-014, SEB-SRC-015.
- Separate identity administration from application access. SEB-SRC-016, SEB-SRC-012.
- Keep apps and data in an environment boundary. SEB-SRC-017.
- Schedule frontline teams and optionally keep an external workforce system authoritative. SEB-SRC-020, SEB-SRC-021.

## Target customers

The opened pages address organizations of varying size using Microsoft business, identity, and frontline products. They do not establish that workzenX and Dynamics 365 serve the same customer.

## Functional hierarchy

Finance and operations documentation distinguishes legal entities, operating units, and teams. A company is currently the legal-entity type and is a data-security boundary. Users access data only for the company they are signed in to. Shared master data applies to the whole organization and cannot be overridden for individual organizations. SEB-SRC-013. A later Finance establishment feature, available from version 10.0.48 and controlled by Feature management, uses operating units as operational units of a legal entity. It does not create a second legal entity. SEB-SRC-013.

Customer-engagement documentation says a Dataverse business unit is a security building block and does not necessarily match an operating business unit. SEB-SRC-012.

These two hierarchies are not the same structure. workzenX should not merge them into one record type.

## Organizational onboarding

Creating a legal entity is a documented finance administration task. Historical SRC-000500 recorded name, company ID, country, addresses, and registration numbers. The hierarchy page confirms that companies remain the creatable legal-entity type. SEB-SRC-013. The create-legal-entity procedure was not reopened in this tranche. SRC-000500 remains the prior verified record.

Power Platform creates a default environment for each tenant. Additional environments can separate teams, branches, test, and production. SEB-SRC-017.

## User activation and administration

Entra ID can create an internal user with Account enabled cleared, so the person cannot sign in. An external guest is invited and has an invitation state, including PendingAcceptance, which can be resent. A deleted user can be restored for 30 days. Deleting a user frees licenses consumed by that user. SEB-SRC-016.

Microsoft 365 requires a user account before sign-in. Adding a user assigns a location and license, and apps inside the license can be selected or cleared. A user can be added when no licenses are available, and more licenses can then be bought. The person still needs a license before using the licensed apps. SEB-SRC-014, SEB-SRC-015.

Directory synchronization can add accounts. Synced users still need licenses before they can use mail and other apps. If a migrated user is not assigned a license, the mailbox is disabled after 30 days. SEB-SRC-014.

## Entitlement and modular function

A license is the commercial allowance. Apps and services inside the license can be turned on or off for the user. Removing a license does not immediately delete every kind of data. Exchange Online data is held for 30 days. OneDrive files are not deleted by license removal alone. SEB-SRC-015.

Dynamics applications can be chosen individually. SEB-SRC-011. Choosing an application is distinct from assigning the user a license and from granting a security role.

## Configurable workspace

A Power Platform environment is created under a Microsoft Entra tenant and is bound to a geographic location. An app can connect only to data sources in the same environment. Environment Admin and Environment Maker roles do not automatically grant database access. SEB-SRC-017.

A Dataverse environment can be associated with an Entra security group. Authentication and a security role are not enough if the user is outside that group, unless the user has specific highly privileged Microsoft 365 admin roles. SEB-SRC-012.

## Roles

A customer-engagement user needs one or more security roles. Multiple roles add together. Business-unit hierarchy limits which records the user can reach. SEB-SRC-012.

Entra roles are assigned separately from application security roles. SEB-SRC-016.

## Workflow

Power Automate cloud flows start from an event, a button, or a schedule. SEB-SRC-018.

Approvals can wait for every approver, the first response, or a sequence. A guest who has not accepted the B2B invitation is removed from the approval list. Approvals need a Dataverse database and a qualifying license. SEB-SRC-019.

## Cross-application coordination

Shifts can run alone or connect to a workforce system. When the Microsoft-managed connector is used, creating, updating, and deleting shifts are done in the workforce system, and the data syncs to Shifts. SEB-SRC-021.

Approved time off applies only to the team where it was requested. Open shifts across locations are Preview. Workers can clock in and out of shifts and breaks. SEB-SRC-021. Guests cannot use Shifts. A Teams license is required. Shifts is enabled by default for Teams users and can be blocked. SEB-SRC-020.

## Documented limitations

- Company sign-in limits finance data to the current company. SEB-SRC-013.
- Dataverse business unit is not necessarily the operating business unit. SEB-SRC-012.
- Environment role does not equal database access. SEB-SRC-017.
- An app cannot read another environment’s database. SEB-SRC-017.
- Synced users without licenses cannot use the apps. SEB-SRC-014.
- Removing a license starts a 30-day hold for Exchange Online data. SEB-SRC-015.
- Shifts does not support guests. SEB-SRC-020.
- Shifts does not support every configuration of a connected workforce system. SEB-SRC-021.

Customer reviews were not collected.

## Applicable principles for workzenX

- Let a customer choose one business application without activating the whole suite.
- Keep license or entitlement, account enablement, environment or workspace membership, and role as separate checks.
- Keep legal entity, operating unit, and security grouping distinct.
- Keep a connected workforce system as the owner of schedule changes when that connection is active.
- Do not let a role repair a missing membership or a missing license.

## Improvement opportunities, not claimed superiority

workzenX can show one guided path from catalog to first operation. Microsoft documents the controls across several admin centers. A single path may be simpler for a small customer. That is a planning opportunity, not a measured usability result.

workzenX should not copy Dynamics screens, Power Platform environment design, or Shifts.
