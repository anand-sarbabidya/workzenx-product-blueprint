# Evidence-based competitor examination records

Date accessed: 2026-12-23
Rule: official help and product documentation can support a workflow claim. A source that could not be opened is not proof that a capability is absent. Review comments were not used as product rules in this tranche.

## Evidence register

| ID | Product | Title | URL | Claim supported | Status |
| --- | --- | --- | --- | --- | --- |
| PX-SRC-001 | Odoo | Apps and modules | https://www.odoo.com/documentation/20.0/applications/general/apps_modules.html | Installing an app can install required dependencies. Uninstalling an app deletes its records and can uninstall dependent apps. Restaurant requires Point of Sale. | Verified |
| PX-SRC-002 | Odoo | Users | https://www.odoo.com/documentation/20.0/applications/general/users.html | A user is invited by email and must accept to create a login. Access rights follow installed apps. A user can belong to one or more companies. Archive deactivates the user. Unconfirmed invitation can be resent. Confirmed user can receive password reset. | Verified |
| PX-SRC-003 | Odoo | Companies | https://www.odoo.com/documentation/20.0/applications/general/companies.html | A company is an independent business entity with its own legal identity. Branches are subdivisions under a parent company. Independent subsidiaries should be companies, not branches. A parent company cannot later be converted into a branch. | Verified |
| PX-SRC-004 | Odoo | Multi-company | https://www.odoo.com/documentation/20.0/applications/general/companies/multi_company.html | Several companies can share one database. Records can be shared or company-specific. A new company does not automatically receive a warehouse. | Verified |
| PX-SRC-005 | Odoo | New employees | https://www.odoo.com/documentation/20.0/applications/hr/employees/new_employee.html | Employee record and user login are separate. An employee can be invited and linked to a user. Statuses include Not Invited, Invited, Confirmed, and Archived. | Verified |
| PX-SRC-006 | Odoo | Employees technical reference | https://www.odoo.com/documentation/20.0/developer/reference/standard_modules/hr/hr_employee.html | A person working for two companies has two employee records. A user has at most one employee per company. | Verified as official technical documentation |
| PX-SRC-007 | Odoo | One-step receipt | https://www.odoo.com/documentation/20.0/applications/inventory_and_mrp/inventory/shipping_receiving/daily_operations/receipts_delivery_one_step.html | A confirmed purchase order creates a receipt. Validating the receipt moves goods into stock and updates received quantity. | Verified |
| PX-SRC-008 | Salesforce | Add a single user | https://help.salesforce.com/s/articleView?id=platform.adding_new_users.htm&language=en_US&type=5 | Creating a user requires a license with remaining seats, a profile, and optionally a role. The username must be unique across Salesforce orgs. | Verified |
| PX-SRC-009 | Salesforce | Deactivate users | https://help.salesforce.com/s/articleView?id=platform.how_to_deactivate_users.htm&language=en_US&type=5 | Users are deactivated, not deleted. Deactivation preserves history. Some ownership roles block deactivation; freeze can block login first. Freeze does not free the license. | Verified |
| PX-SRC-010 | Okta | User account status | https://help.okta.com/en-us/content/topics/users-groups-profiles/usgp-end-user-states.htm | States include Staged, Pending user action, Active, Recovery, Suspended, and Deactivated. Suspension keeps app assignments. Deactivation removes app assignments and the password. | Verified |
| PX-SRC-011 | Okta | Suspend and unsuspend users | https://help.okta.com/en-us/content/topics/users-groups-profiles/usgp-suspend.htm | Suspended users lose access. App and group memberships are kept and restored on unsuspend. | Verified |
| PX-SRC-012 | monday.com | Invite users | https://support.monday.com/hc/en-us/articles/360002430099-How-to-invite-users-to-join-an-account | Users join by invitation or authorized domain. Pending invitation is not full activation. Pending invitations unused for 90 days are deleted. Invitation can be resent or cancelled. | Verified |
| PX-SRC-013 | monday.com | Workspace settings | https://support.monday.com/hc/en-us/articles/28869384701586-Workspace-settings-and-customization | A workspace can be saved as a template. Only Main boards are carried over. Applying a template creates a new workspace from the Template Center. | Verified |
| PX-SRC-014 | monday.com | Workspace permissions | https://support.monday.com/hc/en-us/articles/360019180359-Workspace-permissions | Workspace roles are owner, member, and non-member. Account-level restrictions take precedence over workspace permissions. Closed workspace membership is separate from board subscription. | Verified |
| PX-SRC-015 | NetSuite | Subsidiaries in OneWorld | https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_N268563.html | A subsidiary represents a separate legal entity in a hierarchy. Country on the subsidiary affects edition and tax nexus. | Verified |
| PX-SRC-016 | Asana | Create projects | https://help.asana.com/s/article/create-projects-in-asana?language=en_US | A project needs a name, team, and privacy setting. Projects inherit team access unless made private. Status updates report progress. | Verified |
| PX-SRC-017 | Asana | Task dependencies | https://help.asana.com/s/article/task-dependencies?language=en_US | A task can be blocked by or blocking another task. Completing the precedent task notifies the dependent assignee. | Verified |
| PX-SRC-018 | Asana | Create and assign tasks | https://help.asana.com/s/article/how-to-create-and-assign-tasks?language=en_US | Tasks can be created and assigned or unassigned. | Partial. The opened page is a video summary. |
| PX-SRC-019 | Jira | Create workflows for business spaces | https://support.atlassian.com/jira-software-cloud/docs/how-to-create-workflows/ | A workflow has statuses and transitions. Edits stay draft until published. Publishing a new workflow can migrate existing work items. A shared workflow change affects every space that uses it. | Verified |
| PX-SRC-020 | Process Street | Making changes to workflows | https://www.process.st/help/docs/editing-workflows/ | Edits autosave but do not go live until Publish. Active runs can be updated together or one by one. A prior version can be restored from the activity log if runs have not yet been updated. | Verified |
| PX-SRC-021 | Process Street | What updates when I publish | https://www.process.st/help/docs/updates-to-workflow-runs/ | Publishing can update active runs. A run update report shows Scheduled, Updating, or Inactive. | Verified |
| PX-SRC-022 | Xero | Add a new user | https://central.xero.com/s/article/Add-a-new-user-to-your-organisation | An organisation user is invited with a role. The invite expires after 14 days and can be resent. The invitee must accept or decline. | Verified from the official article text returned in search. Direct page render timed out in this pass. |
| PX-SRC-023 | HubSpot | Create records | https://knowledge.hubspot.com/records/create-contacts | A contact needs a name or email. Email is recommended for deduplication and company association. | Verified. The opened URL resolved to the current index-page creation article. |
| PX-SRC-024 | MaintainX | Create a work order | https://help.getmaintainx.com/create-a-work-order | A work order requires a title. It can name asset, location, assignee, and due date. | Verified |

## Reused prior evidence

| Source | Use |
| --- | --- |
| Stage 4 workforce records | Attendance, leave, scheduling, and standalone activation |
| Hospitality and restaurant evidence HR-SRC-001 to HR-SRC-030 | Stay, room, POS, waste, and room-charge handoffs |
| Draft dependencies DEP-0001 to DEP-0095 | Existing module boundaries |

## Examination summary

### Track A

Odoo documents app activation, dependency installation, and destructive uninstall. PX-SRC-001. Company, branch, and multi-company access are separate records. PX-SRC-003, PX-SRC-004. User invitation is separate from employee record and from company membership. PX-SRC-002, PX-SRC-005, PX-SRC-006.

Salesforce documents license, profile, and role at user creation, and deactivation that preserves history. PX-SRC-008, PX-SRC-009.

Okta documents staged, pending, active, suspended, recovery, and deactivated states. PX-SRC-010, PX-SRC-011.

monday.com documents invitation, pending deletion after 90 days, workspace membership, and workspace templates that do not automatically rewrite other workspaces. PX-SRC-012, PX-SRC-013, PX-SRC-014.

NetSuite documents subsidiary as a legal entity, not as a workspace. PX-SRC-015.

### Track B

Asana documents project creation, team inheritance, and task dependencies. PX-SRC-016, PX-SRC-017. Assignment procedure is only partially verified. PX-SRC-018.

Jira documents workflow definition, draft, publish, and the effect of a shared workflow on multiple spaces. PX-SRC-019.

Process Street documents the difference between a published workflow and a running instance, including optional update of active runs. PX-SRC-020, PX-SRC-021.

### Track C

Odoo documents purchase confirmation and receipt validation into stock. PX-SRC-007. Xero documents organisation invitation. PX-SRC-022. HubSpot documents contact creation. PX-SRC-023. MaintainX documents work-order creation. PX-SRC-024.

## What these examinations do not support

- A claim that any shortlisted product lacks users, companies, templates, tasks, or inventory.
- Final pricing, license packaging, or commercial entitlement design.
- A completed profile of Salesforce org setup, NetSuite roles, Xero invoicing, or MaintainX completion.
- A claim that Odoo company, NetSuite subsidiary, monday.com workspace, and Salesforce org are the same concept.
