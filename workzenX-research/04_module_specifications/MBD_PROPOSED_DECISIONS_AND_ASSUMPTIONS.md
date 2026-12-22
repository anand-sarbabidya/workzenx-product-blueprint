# MBD-001 through MBD-010 proposed decisions and unresolved assumptions

Status: Proposed. Not approved architecture. Stakeholder confirmation is still required.

The original unresolved questions remain in force. The revised taxonomy recorded proposed directions. The priority specification tranche used working assumptions only where a draft flow needed one. Those assumptions are not decisions.

## Unresolved questions and proposed directions

| ID | Unresolved question | Proposed direction | Tranche working assumption | Status |
| --- | --- | --- | --- | --- |
| MBD-001 | Whether a tenant is the customer organization, the contracting party, or a technical isolation boundary | A tenant represents a customer organizational account with tenant-level isolation. | Drafts treat the tenant as the customer account and record lifecycle states. | Proposed |
| MBD-002 | Whether a business is a legal entity, an operating business unit, a property, a brand, or a configurable business type | A business is a configurable operating business that may belong to a legal entity. | Drafts do not require every business to be a legal entity. | Proposed |
| MBD-003 | How parent companies, subsidiaries, branches, departments, and properties nest | Support flexible organizational structures covering subsidiaries, business units, branches, properties, and departments. | Drafts allow units and locations under a business. The nesting model is not approved. | Proposed |
| MBD-004 | Whether one employee may belong to several businesses with different roles, and which role applies to a cross-business task | Employees may have memberships and scoped roles in multiple businesses. | Drafts apply the role of the selected business. Cross-business task assignment requires an explicit grant. | Proposed |
| MBD-005 | Which master data is shared at tenant level and which data is isolated at business level | Support shared tenant master data and isolated business operational data, subject to explicit data ownership policies. | Drafts allow a shared-or-business-specific classification. The default is undecided. | Proposed |
| MBD-006 | Whether a business may run several workflows of the same type, and whether a workflow may span businesses | Support multiple concurrent workflows within each business. Cross-business execution requires explicit ownership and authorization rules. | Drafts allow more than one workflow in one tenant and one business. Cross-business workflow ownership is undecided. | Proposed |
| MBD-007 | Whether workflow templates are platform-supplied, business-supplied, or both | Support both platform-provided and customer-created workflow templates. | Drafts allow a business to customize a template. Template authority is undecided. | Proposed |
| MBD-008 | How consolidated reporting coexists with business-level and tenant-level data isolation | Permit authorized consolidated reporting while preserving business-level data restrictions. | Drafts require an explicit parent-level grant for consolidated reports. | Proposed |
| MBD-009 | Whether module activation is per business, per tenant, or per commercial package | Separate customer-level commercial entitlements from business-level module activation. | Drafts record entitlement and activate a module per business. Packaging and pricing are not approved. | Proposed |
| MBD-010 | Whether industry-specific workflows are required defaults or optional templates | Provide configurable industry workflow templates rather than mandatory rigid workflows. | Drafts use configurable workflows. Industry defaults are not approved. | Proposed |

## Confirmed constraint used by the drafts

One tenant can operate distinct business types and multiple configurable workflows. The drafts do not impose a one-workflow-per-tenant restriction.

## Assumptions that remain unresolved

- Business-context selection method.
- Whether one employee record is shared across businesses.
- Minimum employee fields when HRM is not purchased.
- Minimum assignee fields when Task Management is purchased alone.
- Whether template customization is tenant-level or business-level.
- Whether consolidated access follows from a parent-company relationship or only from an explicit grant.
- Identity-provider design, permission architecture, and database design.
