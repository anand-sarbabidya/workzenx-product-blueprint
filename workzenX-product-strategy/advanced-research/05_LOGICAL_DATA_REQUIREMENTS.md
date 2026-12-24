# Logical data requirements

Date: 2026-12-24
Status: Functional data requirements for review. Awaiting architecture approval.
This document does not choose a database, physical schema, or storage product.

Diagrams: [06_ENTITY_RELATIONSHIP_DIAGRAMS](06_ENTITY_RELATIONSHIP_DIAGRAMS/)

## Design rules

- Business meaning and ownership are specified here. Physical tables are not.
- Tenant isolation is mandatory. A client-submitted company identifier is never authorization. This preserves the PDF API rule.
- Company, tenant, legal entity, business unit, branch, and workspace stay distinct until MBD-001 through MBD-003 are decided.
- An inactive module does not delete or hide the records a standalone module still needs.
- Employee and user remain separate records.
- Audit records are append-only from the functional point of view. Retention length is not decided. PX-DEC-007 and GAP-0020 remain open.

## Entities

### Platform catalog

Purpose: the platform list of modules, submodules, features, and eligible templates.
Owner: platform administration, MOD-057.
Relationship: a catalog item may be entitled to many tenants. A tenant does not edit the catalog.
Scope: SYSTEM.
Lifecycle: draft, published, retired. Retirement does not remove historical customer configurations.
Mandatory attributes: catalog identifier, name, parent module where applicable, publication state.
Configurable attributes: eligibility notes, dependency declarations.
Validation: a submodule cannot be published without its module. A feature cannot be published without its submodule.
Uniqueness: canonical identifiers MOD, SUB, and FEAT are unique and are not reused.
Isolation: catalog records are platform records. Customer records reference them and do not copy their authority.
Retention: retired catalog versions remain readable for configuration history.
Dependencies: none. Business operation depends on entitlement to catalog items.

### Tenant

Purpose: the customer isolation boundary used by the original guide's tenant rule, pending MBD-001.
Owner: platform administration for provisioning. Customer administration for its own profile.
Relationship: one tenant may contain one or more companies or businesses. The legal meaning is open.
Scope: SYSTEM to create. COMPANY for the customer's own tenant.
Lifecycle: provisioned, active, suspended, closed. Closure does not silently delete records.
Mandatory attributes: tenant identifier, display name, status.
Configurable attributes: default timezone, locale, and invitation policy. PX-DEC-001 remains open.
Validation: status changes are explicit actions.
Uniqueness: tenant identifier is unique on the platform.
Isolation: every customer operational record belongs to one tenant.
Retention: closed tenant records follow a retention decision that is not yet made.
Dependencies: platform catalog.

### Company

Purpose: the customer organization named in the original Company Admin scope.
Owner: Company Admin, pending the MBD-001 and MBD-002 meaning.
Relationship: belongs to a tenant. May align with a legal entity or an operating company. That alignment is not decided.
Scope: COMPANY.
Lifecycle: created, active, inactive.
Mandatory attributes: company identifier, tenant, name, status.
Configurable attributes: address, contact, and branding where later approved.
Validation: company records cannot be moved to another tenant by an ordinary edit.
Uniqueness: company identifier unique within the tenant. Whether names must be unique is a policy.
Isolation: company users see only their tenant.
Retention: inactive companies keep historical records.
Dependencies: tenant.

### Legal entity

Purpose: the contracting or statutory organization, kept separate from the operating business until stakeholders decide otherwise.
Owner: customer administration.
Relationship: belongs to a tenant. A business may reference one legal entity. MBD-002 is open.
Scope: COMPANY.
Lifecycle: created, active, inactive.
Mandatory attributes: legal entity identifier, tenant, legal name, status.
Configurable attributes: registration references. No jurisdiction rule is invented here.
Validation: a legal entity is not created by activating a module.
Uniqueness: identifier unique within the tenant.
Isolation: tenant scoped.
Retention: inactive legal entities remain for financial history.
Dependencies: tenant. Accounting may later depend on a legal entity. That dependency is not activated by this document.

### Business unit

Purpose: the operating business that receives module activation and workspace configuration.
Owner: tenant or company administration, according to the later MBD decision.
Relationship: belongs to a tenant. May reference a company and a legal entity. May contain branches and sites.
Scope: COMPANY, and the business itself.
Lifecycle: created, configured, operating, suspended.
Mandatory attributes: business identifier, tenant, name, business type, status.
Configurable attributes: industry template reference, timezone, currency.
Validation: module activation is recorded per the later MBD-009 decision. This document does not decide that activation is only per business.
Uniqueness: business identifier unique within the tenant.
Isolation: operational records belong to one business unless an explicit share exists. MBD-005 is open.
Retention: suspended businesses keep records.
Dependencies: tenant. Workspace.

### Branch and site

Purpose: the operating location used by attendance, housekeeping, facility, and meetings.
Owner: Company Admin. PDF permission `core.tenant.configure`.
Relationship: a site belongs to one business. Locations form a tree under the site.
Scope: SITE, and COMPANY for administration.
Lifecycle: active or inactive. Inactive sites reject new transactions and keep history.
Mandatory attributes from the PDF: `site_code`, `name`, `timezone`, `is_active`.
Configurable attributes: `currency`, `address`, `location_parent_id`, `location_type`.
Validation: site code unique within the tenant. Location parent cannot create a cycle. Location type is a controlled value such as BUILDING, FLOOR, ZONE, ROOM, or SPACE.
Uniqueness: site code unique in the tenant.
Isolation: site-scoped actors see assigned sites only.
Retention: inactive sites remain.
Dependencies: business unit.

### Workspace

Purpose: the live configuration of one business: modules, roles, workflows, and readiness.
Owner: business administration. MOD-050 and MOD-057.
Relationship: one workspace instance belongs to one business. It may be created from a template version.
Scope: the business.
Lifecycle: preview, readiness, active, suspended. Preview does not create operational records.
Mandatory attributes: workspace identifier, business, status, activated modules.
Configurable attributes: template version, policy values, feature configuration.
Validation: an unentitled module cannot be activated. A submodule cannot be activated without its module.
Uniqueness: one active workspace per business in the current functional model. Multiple workspaces per business are not decided.
Isolation: workspace membership is required before operational access.
Retention: template version used at activation remains recorded.
Dependencies: entitlement, business, catalog.

### User

Purpose: the sign-in identity.
Owner: identity service, MOD-048.
Relationship: may link to one employee in the same tenant. PDF field `employee_id` is optional and must belong to the tenant.
Scope: COMPANY for administration. SYSTEM for platform users.
Lifecycle from later research: Created, Invited, Invitation expired, Active, Recovery, Locked, Suspended, Deactivated. The PDF also names ACTIVE, INVITED, and SUSPENDED.
Mandatory PDF fields: `email`, `display_name`, `roles`, `scope_type`, `status`.
Configurable attributes: `send_invite`, `scope_ids` when scope is not company-wide.
Validation: email normalized and unique according to the identity model, which is not yet approved. Only grantable roles may be assigned. SYSTEM scope is platform only.
Uniqueness: login email unique according to the identity model.
Isolation: a user account is tenant scoped except platform users.
Retention: deactivated users remain for audit. PX-DEC-007.
Dependencies: tenant. Roles.

### Employee

Purpose: the workforce person. An employee may exist before a user invitation.
Owner: MOD-029. Attendance needs at least a minimum employee record. DEP-0005.
Relationship: belongs to a business. May reference site, department, team, and manager.
Scope: COMPANY/SITE for HR. OWN for the employee.
Lifecycle PDF statuses: PENDING, ACTIVE, ON_LEAVE, SUSPENDED, TERMINATED.
Mandatory PDF fields: `employee_no`, `first_name`, `employment_type`, `employment_status`.
Configurable and optional PDF fields: last name, work email, work phone, job title, primary site, department, team, manager, hire date, termination date, attendance required.
Validation: employee number unique in the tenant. Names maximum 100. Termination date cannot precede hire date. Manager cannot be self or create a cycle. Team belongs to department if that rule is configured. Attendance required defaults to true.
Uniqueness: employee number unique in the tenant. Work email uniqueness follows policy.
Isolation: HR sees assigned company or site. The employee sees own records.
Retention: terminated employees remain for attendance and audit history.
Dependencies: business, and site where assigned. WFM-DEC-002 remains open and does not remove the PDF fields.

### Workspace membership

Purpose: the fact that a user may enter a business workspace.
Owner: MOD-050.
Relationship: user, tenant, business, workspace.
Scope: the business.
Lifecycle: assigned, active, removed. Removal does not delete historical actions.
Mandatory attributes: user, workspace, status.
Configurable attributes: default site.
Validation: tenant membership precedes business membership. Business membership precedes workspace membership.
Uniqueness: one active membership per user and workspace.
Isolation: absence of membership blocks the workspace even if the role would otherwise allow the action.
Retention: removed memberships remain in audit.
Dependencies: active user, active workspace. MBD-004 remains open for membership in several businesses.

### Role and permission

Purpose: the named authority to perform an action inside a scope.
Owner: MOD-049.
Relationship: a role groups permissions. A user receives roles with a scope.
Scope: the scope assigned on the grant: OWN, TEAM, DEPARTMENT, SITE, or COMPANY. SYSTEM is platform only.
Lifecycle: role defined, granted, revoked.
Mandatory attributes: role identifier, permission codes, scope type. Scope targets are required when the scope is not company-wide.
Configurable attributes: customer role names. Permission codes from the PDF are preserved.
Validation: an administrator can grant only roles the administrator may grant. Approval permission is separate from execution permission.
Uniqueness: permission code unique. Role name unique within the tenant or business, pending the MBD decision.
Isolation: a grant applies only in its business and scope.
Retention: revoked grants remain auditable.
Dependencies: module activation. A role cannot grant a module the workspace has not activated.

### Commercial entitlement

Purpose: whether the customer may use a module or feature.
Owner: MOD-057.
Relationship: tenant to catalog item.
Scope: tenant commercial record.
Lifecycle: entitled, not entitled, ended.
Mandatory attributes: tenant, catalog item, entitlement state.
Configurable attributes: dates. Commercial packaging is not decided.
Validation: entitlement is checked before activation and before operation.
Uniqueness: one current entitlement state per tenant and catalog item.
Isolation: one tenant cannot use another tenant's entitlement.
Retention: ended entitlements remain for billing history. Billing rules are not specified here.
Dependencies: tenant, catalog.

### Module activation

Purpose: whether an entitled module is turned on for the operating context.
Owner: MOD-057.
Relationship: workspace or business to module. MBD-009 remains open.
Scope: the business workspace in the provisional model.
Lifecycle: inactive, active, deactivated. Deactivation stops new operations and does not delete history.
Mandatory attributes: operating context, module, activation state.
Configurable attributes: eligible submodules and features.
Validation: activation requires entitlement. Deactivation of one module must not break a standalone module that does not depend on it.
Uniqueness: one activation state per context and module.
Isolation: activation in one business does not activate the module in another business.
Retention: historical records of a deactivated module remain visible to authorized reviewers. The full retention set is PX-DEC-007.
Dependencies: entitlement, workspace.

### Industry template

Purpose: an optional starting selection for a business type.
Owner: platform or customer template authority. MBD-007 and MBD-010 are open.
Relationship: references catalog modules. Does not become the live workspace.
Scope: platform catalog, or tenant if customer templates are later allowed.
Lifecycle: draft, published, superseded.
Mandatory attributes: template identifier, name, version, recommended modules.
Configurable attributes: recommended roles, workflows, and policies.
Validation: a template cannot recommend an unpublished module. Applying a template does not skip entitlement.
Uniqueness: template identifier and version.
Isolation: a published platform template is readable to entitled customers. It does not expose another customer's configuration.
Retention: prior versions remain because a workspace records the version it used.
Dependencies: catalog.

### Customer configuration

Purpose: the customer's chosen policies, master data, and feature settings.
Owner: customer administration, MOD-057.
Relationship: belongs to a tenant, business, or site according to the setting.
Scope: the owning context.
Lifecycle: draft, active, superseded.
Mandatory attributes: configuration key, owner context, value, version.
Configurable attributes: the value itself.
Validation: a policy cannot activate an unentitled module.
Uniqueness: one active value per key and context, with history retained.
Isolation: one business cannot read another business's configuration unless a later share rule allows it.
Retention: configuration history is required for audit.
Dependencies: workspace.

### Workflow definition, version, and instance

Purpose: the designed process, the published edition, and one running case.
Owner: MOD-025 for design. MOD-051 for execution.
Relationship: a definition has versions. An instance stays on the version it started.
Scope: the business that owns the workflow. MBD-006 is open for workflows that span businesses.
Lifecycle: definition draft and published. Instance open, waiting, completed, rejected, cancelled.
Mandatory attributes: definition identifier, version, instance identifier, owning business, current state.
Configurable attributes: approval rules, required comments, verification.
Validation: state changes use explicit actions. An instance does not jump to a later published version.
Uniqueness: instance identifier unique in the tenant.
Isolation: instances stay in the owning business under the current provisional rule.
Retention: completed instances remain for audit.
Dependencies: module activation for the business process. Basic tasks still run if configurable workflow is inactive.

### Operational business records

Purpose: the records created by daily work: clock events, correction requests, tasks, cleaning assignments, lost-and-found items, service requests, work orders, asset scans, meter readings, meetings, and approval requests.
Owner: the module that owns the state. Examples: MOD-031 owns clock events. MOD-006 owns cleaning assignments. MOD-027 owns work orders. Internal meetings have no canonical owner yet.
Relationship: records reference employee, site, and related records. They do not rewrite another module's authoritative state.
Scope: the actor scope for that record.
Lifecycle: defined per activity in the actor catalog.
Mandatory attributes: the required fields in the screen specifications.
Validation: the field rules in the original guide, repeated on the server.
Uniqueness: business references such as employee number and site code are unique as specified. Operational record identifiers are unique in the tenant.
Isolation: tenant and business isolation, then the actor scope.
Retention: operational history remains after completion.
Dependencies: the owning module must be active. A missing optional module uses the documented fallback and does not corrupt the owning record.

### Audit record

Purpose: the immutable trace of an action.
Owner: MOD-053.
Relationship: references actor, action, module, target, site, and request identifier.
Scope: COMPANY for the customer reviewer. SYSTEM for platform review.
Lifecycle: written after a successful transaction. Not edited.
Mandatory PDF search attributes: date range, actor, action, module, target, site, request identifier.
Validation: audit write failure after commit is an operational incident. The business rule for that incident needs architecture review. This document does not invent a compensation design.
Uniqueness: audit event identifier.
Isolation: a customer reviewer does not read another tenant's audit.
Retention: retention period is not decided. Export is a permitted action, not a silent download.
Dependencies: the action that produced the event.

## Records deliberately not finalized

Physical keys, indexes, partitioning, and storage engines are architecture decisions. They are outside this functional specification.
