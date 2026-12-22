# workzenX multi-business operating model

Status: Draft. Confirmed requirements are separated from proposed MBD decisions.

One tenant may operate a hotel, a software company, a restaurant, a retail business, and a corporate office. Each business may hold several workflow definitions and several running instances. The model does not impose one workflow per tenant.

## Confirmed requirements

- One tenant may operate more than one business, including businesses of different types.
- A user may hold membership in more than one business inside the same tenant.
- A user who belongs to more than one business selects an authorized business context before business-scoped actions.
- Business-scoped records stay inside the authorized business unless an explicit grant allows otherwise.
- Consolidated reports are limited to a requester who holds the required grant.
- A business may operate more than one workflow. The baseline does not impose one workflow per tenant.
- Task Management remains operational on its default path when Configurable Workflow Management is not activated.

## Proposed MBD decisions

- MBD-001: Whether a tenant is the customer organization, the contracting party, or a technical isolation boundary. This remains proposed.
- MBD-002: Whether a business is a legal entity, an operating unit, a property, a brand, or a configurable business type. This remains proposed.
- MBD-003: How parent companies, subsidiaries, branches, departments, and properties nest. This remains proposed.
- MBD-004: Whether one employee may belong to several businesses with different roles, and which role applies to a cross-business task. This remains proposed.
- MBD-005: Which master data is shared at tenant level and which data is isolated at business level. This remains proposed.
- MBD-006: Whether a business may run several workflows of the same type, and whether a workflow may span businesses. This remains proposed.
- MBD-007: Whether workflow templates are platform-supplied, business-supplied, or both. This remains proposed.
- MBD-008: How consolidated reporting coexists with business-level and tenant-level data isolation. This remains proposed.
- MBD-009: Whether module activation is per business, per tenant, or per commercial package. This remains proposed.
- MBD-010: Whether industry-specific workflows are required defaults or optional templates. This remains proposed.

Tenant entitlement and business module activation are shown as separate controls. Business-specific roles, permissions, configurations, task types, and approval policies belong to the business. Shared platform services are not a substitute for those business controls.

Employees may belong to more than one business. Shared versus business-specific data, and the exact cross-business grant model, remain subject to MBD-004 and MBD-005.
