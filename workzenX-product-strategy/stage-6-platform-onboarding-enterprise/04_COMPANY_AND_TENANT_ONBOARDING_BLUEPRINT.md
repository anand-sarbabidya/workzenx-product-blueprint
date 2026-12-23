# Company and tenant onboarding blueprint

Date: 2026-12-23
Status: Functional blueprint. Not an approved organization hierarchy.
Track: A2.
Canonical placement: MOD-050 and SUB-0074. Related features: FEAT-00103, FEAT-00119, FEAT-00216, FEAT-00217, FEAT-00229. Related workflows: WF-00001, WF-00002, XWF-0004, WF-00152.

MBD-001, MBD-002, and MBD-003 remain unresolved. This blueprint keeps the concepts separate so later decisions can still be made.

## Purpose

A new customer is registered, a tenant is created, a tenant administrator is assigned, and the customer's organizational records are prepared so a business can later activate a workspace.

## Concepts that are not interchangeable

| Concept | Working meaning in this blueprint | Competitor evidence that the words differ | What remains open |
| --- | --- | --- | --- |
| Company | The customer organization being onboarded. It holds the company profile used for the relationship | Odoo uses company for an independent business entity with its own legal identity and financial records. PX-SRC-003 | Whether company means customer, legal entity, or operating business. Related to MBD-002 |
| Tenant | The membership and isolation boundary for one customer relationship | monday.com uses account. Salesforce uses org. Okta uses organization directory. workzenX uses tenant in MOD-050 | MBD-001 |
| Legal entity | An entity that can hold its own legal name, tax identity, and financial records | NetSuite subsidiary represents a separate legal entity. Country on the subsidiary affects edition and tax nexus. PX-SRC-015 | Whether each business is a legal entity |
| Business unit | An operating business inside the tenant, with a business type such as attendance-only, restaurant, hotel, or software company | Odoo company can also act as an operating company. workzenX keeps business unit separate until MBD-002 is decided | MBD-002 |
| Branch | A subdivision that operates under a parent. It is not an independent company | Odoo branches are subdivisions under a parent company. Independent subsidiaries should be companies, not branches. A parent cannot later be converted into a branch. PX-SRC-003 | MBD-003 nesting |
| Workspace | The configured operating instance used by people to do the work of one business | monday.com workspace holds boards and membership. PX-SRC-013, PX-SRC-014 | Whether a business may have more than one workspace |

A hotel property, a restaurant outlet, and a software-company site can be branches or locations of a business unit. They are not automatically legal entities, and they are not the workspace itself.

## Actors

| Actor | Function |
| --- | --- |
| Platform Superadmin | Registers the customer, creates the tenant, and assigns the first tenant administrator |
| Customer contact | Supplies company information and accepts the tenant-administrator invitation |
| Tenant administrator | Completes company profile, creates business units, and later configures workspaces |
| Business administrator | Manages one business unit after the tenant administrator assigns that authority |

## A2 functional areas

### Customer registration and onboarding

Trigger: a customer is accepted for onboarding.

Required inputs: customer name, primary contact, and the commercial entitlement already recorded for that customer.

The registration creates a customer account in Pending status and a tenant in Draft or Provisioning. It does not activate operational modules.

### Company creation

The company profile records the customer organization's name and the organizational information needed to continue setup. Legal name, address, and tax identity are collected when a legal entity is required. The company profile is not the workspace.

Odoo company creation records name, address, tax ID, legal entity identifier, company registry ID, and currency. PX-SRC-003. workzenX collects the fields required by the later localization policy. Jurisdiction rules are not invented in this tranche.

### Tenant creation

The tenant is created for the customer and receives the shared platform services. FEAT-00216.

A tenant can later hold more than one business. FEAT-00152 remains proposed because MBD-001 through MBD-010 are not confirmed.

### Tenant administrator assignment

The first tenant administrator is invited. workzenX proposes that the tenant cannot invite other users until that administrator has accepted and activated. Odoo, Salesforce, monday.com, and Xero each require an existing authorized administrator to invite or create users, and the invitee must accept before operating. PX-SRC-002, PX-SRC-008, PX-SRC-012, PX-SRC-022. Those pages do not themselves describe a first-tenant bootstrap. The bootstrap rule is a workzenX invariant proposed for review.

If the invitation expires or is cancelled, the tenant stays in Provisioning or Onboarding and a new invitation can be sent.

### Company profile and organizational information

The tenant administrator completes the company profile. Incomplete required fields block business-unit creation only where the later policy marks the field required. A missing optional field does not block onboarding.

### Business unit creation

The tenant administrator creates a business unit, names it, and selects its business type. FEAT-00217. XWF-0004.

A business unit is not activated for operation until its workspace passes readiness checks.

### Business type selection

Business type selects the industry template that may be offered. It does not by itself activate modules. MBD-010 remains open: the template may be a starting suggestion or a required default.

### Branch and location management

A business unit may have one or more branches or locations. A branch belongs to a parent and cannot be used as a substitute for an independent legal entity.

Odoo documents that branch-specific settings, except inherited accounting settings, are set per branch, and that user access can be limited to a branch. PX-SRC-003.

Whether hotel properties and restaurant outlets are branches, locations, or businesses remains open under MBD-002 and MBD-003.

### Multiple businesses under the same tenant

One tenant may operate a hotel, a restaurant, and a software company. WF-00152 already records a hotel and a restaurant in one tenant.

Each business unit keeps its own business type, workspace, and business-scoped records. A person switching business context must see which business and workspace are active. Odoo highlights the current active company in the company selector. PX-SRC-004.

### Shared and business-specific organizational records

Some records can be shared. Some must stay with one business or legal entity.

Odoo shares products and contacts by default and keeps quotations, invoices, and vendor bills company-specific. A shared product can still have a company-specific cost. PX-SRC-004. Odoo does not automatically create a warehouse for an additional company. PX-SRC-004.

workzenX records the classification requirement as FEAT-00232. Which master data is tenant-shared and which is business-isolated remains MBD-005. This blueprint requires only that each organizational record state whether it is shared or business-specific, and that a business-specific record is not used by another business unless a later decision allows it.

## Onboarding states

| Object | States |
| --- | --- |
| Customer | Pending, Enabled, Restricted, Disabled |
| Tenant | Draft, Provisioning, Onboarding, Active, Suspended, Closed |
| Company profile | Incomplete, Complete |
| Business unit | Draft, Configured, Workspace pending, Operational, Inactive |
| Branch or location | Draft, Active, Inactive |

A business unit reaches Operational only after its workspace is activated. Creating the business unit is not workspace activation.

## Blocked conditions

- No tenant administrator has accepted the invitation.
- Required company fields are missing.
- Business type is not selected.
- The customer account is Restricted or Disabled.
- A second business is requested while MBD decisions required for that structure are still unset, and the setup cannot show the unresolved choice. The setup records the choice as pending. It does not invent the hierarchy.

## Recovery

- Resend or replace a failed administrator invitation.
- Return an incomplete company profile to the tenant administrator.
- Deactivate a business unit that was created in error before any operational record exists. After operational records exist, the business unit is made Inactive and records are retained.

## Outcome

The tenant has an active administrator, a completed company profile, and at least one business unit ready for workspace template selection. No operational transaction has occurred yet.
