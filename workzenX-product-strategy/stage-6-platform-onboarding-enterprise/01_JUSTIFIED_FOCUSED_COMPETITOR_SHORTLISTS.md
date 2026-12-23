# Justified focused competitor shortlists

Date: 2026-12-23
Status: Focused shortlists. Not a market-leader ranking.
Discovery pool: existing Phase 0–5 product and category registers. No new catalog records were created.
Documentation availability was used only to judge whether a procedure could be examined.

## Selection rule

A primary product had to already exist in `workzenX-research/data/products.csv`, cover a distinct pattern needed by the track, and have an official procedure page that could be opened. A second product with the same pattern stayed on the reserve list. Competitor breadth was not increased merely to raise the count.

## Track A — SaaS platform configuration and customer onboarding

### Primary

| Product | Record | Pattern | Why selected | Evidence limit |
| --- | --- | --- | --- | --- |
| Odoo | PR-0139 | Modular business apps, company and branch setup, user invitation, employee-to-user link | Needed because the track must show module activation, dependency, and multi-company setup in one business suite. | Current Odoo 20 documentation was opened. Pricing and plan rules were noted only where they affect activation, not as packaging advice. |
| Salesforce | PR-0163 | Enterprise org user creation, license, profile, freeze, and deactivation | Needed for a documented user lifecycle that separates access from record ownership. | User creation and deactivation were opened. Org provisioning and commercial entitlement setup were not examined. |
| Okta | PR-0220 | Identity lifecycle states, suspension, and deactivation | Needed because account activation is a platform service, separate from business modules. | Lifecycle states and suspend behavior were opened. Application assignment rules beyond the status page were not examined. |
| monday.com | PR-0126 | Account invitation, workspace membership, and workspace templates | Needed for workspace template and membership patterns. | Invitation, workspace permission, and template procedures were opened. Automation depth was not examined. |
| NetSuite | PR-0010 | Subsidiary as a legal-entity hierarchy | Needed so legal entity is not collapsed into company or workspace. | The OneWorld subsidiary page was opened. User and role setup was not examined. |

### Reserve

| Product | Record | Why reserve |
| --- | --- | --- |
| Microsoft Dynamics 365 | PR-0152 | Overlaps the enterprise suite pattern. Use if Odoo or NetSuite cannot support a required setup step. |
| Microsoft Dynamics 365 Business Central | PR-0153 | Company setup reserve. |
| Xero | PR-0129 | Organisation invitation is examined on Track C. Not needed as a second platform-onboarding product. |
| Zoho People | PR-0136 | Workforce identity was already bounded in Stage 3 and Stage 4. |

## Track B — Project, task, and configurable workflow

### Primary

| Product | Record | Pattern | Why selected | Evidence limit |
| --- | --- | --- | --- | --- |
| Asana | PR-0125 | Project, membership privacy, task assignment, and dependencies | Needed for project and task structure. | Project creation and dependency help were opened. The assignment help page returned only a video summary, so assignment detail stays partial. |
| Jira | PR-0143 | Configurable statuses, transitions, draft, and publish | Needed for workflow definition versus running work. | Business-space workflow create and publish were opened. Advanced conditions were described only at summary level on that page. |
| Process Street | PR-0149 | Workflow template, published version, and running instance | Needed to separate definition, version, and run. | Publish, run update, and restore procedures were opened. SLA procedure was not opened. |
| monday.com | PR-0126 | Workspace and board work management | Reused from Track A for workspace-scoped work. | Board task procedure was not separately opened. |

### Reserve

| Product | Record | Why reserve |
| --- | --- | --- |
| ClickUp | PR-0228 | Overlaps Asana and monday.com. |
| Trello | PR-0144 | Visual task board. Overlaps Asana. |
| Smartsheet | PR-0145 | Project and work management. Overlaps Asana. |
| Wrike | PR-0147 | Enterprise work management. Overlaps Asana. |

## Track C — Reusable enterprise systems

### Primary

| Product | Record | Pattern | Why selected | Evidence limit |
| --- | --- | --- | --- | --- |
| Odoo Inventory and Purchase | PR-0139 | Purchase order confirmation and receipt validation | Needed for a documented procurement-to-stock handoff. | One-step receipt was opened. Multi-step receipt was seen in search results and is not used as a verified procedure. |
| Xero | PR-0129 | Organisation user invite and accounting roles | Needed for billing and accounting access boundaries. | Invitation procedure was opened. Invoice posting procedure was not opened. |
| HubSpot Smart CRM | PR-0159 | Customer record creation | Needed for a reusable customer record. | Contact creation help was opened. The current page describes index-page creation. |
| MaintainX | PR-0097 | Work order with asset, location, and assignee | Needed for maintenance as an independently selectable system. | Work-order creation was opened. Completion and asset retirement were not examined. |
| Restaurant365 | PR-0140 | Location-based inventory, waste, and purchase order | Reused from the hospitality and restaurant tranche. | Not reopened. |
| MarketMan | PR-0206 | Waste and inventory variance | Reused from the hospitality and restaurant tranche. | Not reopened. |

### Reserve

| Product | Record | Why reserve |
| --- | --- | --- |
| QuickBooks | PR-0154 | Overlaps Xero for small-business accounting. |
| UpKeep CMMS | PR-0098 | Overlaps MaintainX. |
| Salesforce | PR-0163 | CRM reserve. User lifecycle was already examined on Track A. |
| Oracle NetSuite | PR-0010 | Finance reserve after subsidiary evidence. |

## Reused prior evidence

Workforce findings stay with Stage 3 and Stage 4. Hospitality and restaurant findings stay with the accepted combined tranche. This tranche reuses those records and does not reopen those competitor studies.
