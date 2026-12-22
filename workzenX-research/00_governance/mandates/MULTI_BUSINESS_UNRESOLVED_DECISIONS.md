# Unresolved multi-business interpretation decisions

Date: 2026-12-22
Related addendum: [STAKEHOLDER_REQUIREMENT_ADDENDUM_MULTI_BUSINESS.md](STAKEHOLDER_REQUIREMENT_ADDENDUM_MULTI_BUSINESS.md)

These questions are recorded separately. They are not decided by this research tranche.

| ID | Unresolved question | Why it remains open |
| --- | --- | --- |
| MBD-001 | Whether a tenant is the customer organization, the contracting party, or a technical isolation boundary | The stakeholder statement uses tenant for a customer that may operate several business types. Competitor products use account, organization, company, and tenant differently. |
| MBD-002 | Whether a business is a legal entity, an operating business unit, a property, a brand, or a configurable business type | Hotels, restaurants, and software companies may be legal entities or operating units inside one legal entity. The addendum does not choose. |
| MBD-003 | How parent companies, subsidiaries, branches, departments, and properties nest | Competitor hierarchies differ. No workzenX hierarchy has been approved. |
| MBD-004 | Whether one employee may belong to several businesses with different roles, and which role applies to a cross-business task | The requirement allows shared organizational services and business-specific permissions. The assignment rule is not decided. |
| MBD-005 | Which master data is shared at tenant level and which data is isolated at business level | Shared services and business-level isolation are both required. The boundary is not decided. |
| MBD-006 | Whether a business may run several workflows of the same type, and whether a workflow may span businesses | The requirement rejects one workflow per tenant. It does not define cross-business workflow ownership. |
| MBD-007 | Whether workflow templates are platform-supplied, business-supplied, or both | Competitor template models differ. No workzenX template authority is selected. |
| MBD-008 | How consolidated reporting coexists with business-level and tenant-level data isolation | Both consolidated reporting and isolation are required. Access rules are not decided. |
| MBD-009 | Whether module activation is per business, per tenant, or per commercial package | The requirement mentions business-specific module activation. Commercial packaging remains a later decision. |
| MBD-010 | Whether industry-specific workflows are required defaults or optional templates | The examples include several industries. Required defaults are not decided. |

No technical architecture or database schema is selected by recording these questions.
