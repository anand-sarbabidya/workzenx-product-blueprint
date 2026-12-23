# Consolidated stakeholder decision register

Date: 2026-12-23
Status: Open. This tranche does not approve any of these decisions.
Historical DEC-001 through DEC-034 remain Approved in the research baseline. They are not reopened here.

A decision may carry more than one class. The primary class is the one that governs prototype planning.

## Class meanings

| Class | Meaning |
| --- | --- |
| Blocks priority prototype demonstration | The prototype cannot honestly show one required path until a choice is made, unless both alternatives are shown and labeled |
| Configurable policy | The prototype may show alternatives. No alternative is approved |
| Defer to detailed specification | The decision does not block reconciliation or the first demonstration plan |
| Jurisdiction-specific research | No compliance rule can be written until jurisdictions are named |
| Commercial or technical architecture review | Outside this functional tranche |

## Multi-business decisions

| ID | Decision | Primary class | Prototype treatment |
| --- | --- | --- | --- |
| MBD-001 | Tenant as customer organization, contracting party, or isolation boundary | Defer to detailed specification | Show tenant as a named record. Do not define the legal meaning |
| MBD-002 | Business as legal entity, operating unit, property, brand, or configurable type | Blocks priority prototype demonstration if a single meaning is required | Show business unit as an operating record and keep legal entity separate. Label the separation provisional |
| MBD-003 | Nesting of parents, subsidiaries, branches, departments, and properties | Defer to detailed specification | Show branch under a parent business. Do not finalize nesting |
| MBD-004 | Employee membership in several businesses and cross-business task roles | Configurable policy | Keep operations inside one business. Do not allow cross-business assignment |
| MBD-005 | Tenant-shared versus business-isolated master data | Defer to detailed specification | Use one business context. Do not share master data across businesses |
| MBD-006 | Several workflows of one type, and workflows that span businesses | Defer to detailed specification | Keep workflow instances inside one business |
| MBD-007 | Workflow template authority | Configurable policy | Show platform templates. Do not decide whether customers may publish global templates |
| MBD-008 | Consolidated reporting versus isolation | Defer to detailed specification | Show business-scoped reports only |
| MBD-009 | Module activation per business, tenant, or package | Blocks priority prototype demonstration if activation scope is hidden | Show activation on the business workspace. Label this a provisional demonstration assumption. Do not decide packaging |
| MBD-010 | Industry workflows as required defaults or optional templates | Configurable policy | Offer templates as optional starting points. Label that choice provisional |

## Hospitality and restaurant decisions

| ID | Decision | Primary class | Prototype treatment |
| --- | --- | --- | --- |
| HRS-DEC-001 | Not-ready room hard-blocks check-in, or authorized continuation is allowed | Configurable policy | Show both outcomes. Approve neither |
| HRS-DEC-002 | Out of Service sellable, unsellable, or property setting | Configurable policy | Show it as a property setting |
| HRS-DEC-003 | Inspection required before room release | Configurable policy | Show inspection as optional property configuration |
| HRS-DEC-004 | Which folios, deposits, and due-outs hard-stop date close | Defer to detailed specification | Night audit is a future demonstration |
| HRS-DEC-005 | Restaurant close of day may be overridden | Configurable policy | Future demonstration. Do not approve the override |
| HRS-DEC-006 | Stock reduces at hold, send, or serve | Configurable policy | Show the configured point. Do not approve one timing |
| HRS-DEC-007 | POS or inventory owns the first waste entry | Configurable policy | Require one recorded entry. Do not assign the owner yet |
| HRS-DEC-008 | Hotel may charge a restaurant that is a separate business | Configurable policy | Block the cross-business charge |
| HRS-DEC-009 | Activation per tenant, business, or property | Same open issue as MBD-009 | Same provisional workspace display |
| HRS-DEC-010 | Housekeeping uses MOD-023 or its own assignment | Defer to detailed specification | Keep housekeeping assignment as the owning record |
| HRS-DEC-011 | Name restaurant management as a solution bundle | Defer to detailed specification | Do not add a bundle module |
| HRS-DEC-012 | Stage 4 decisions remain open | See workforce decisions | Do not treat Stage 4 rules as approved |

## Workforce decisions

| ID | Decision | Primary class | Prototype treatment |
| --- | --- | --- | --- |
| WFM-DEC-001 | Accept challenged problem classes | Defer to detailed specification | Do not present Stage 4 as a feature-gap list |
| WFM-DEC-002 | Confirm the minimum employee record | Blocks priority prototype demonstration if fields are treated as final | Use the draft fields and label them provisional |
| WFM-DEC-003 | Coverage stays in MOD-033 and timesheet approval stays in MOD-031 | Defer to detailed specification | Follow the provisional hierarchy. Do not add modules |
| WFM-DEC-004 | Leave approval requires a shift decision when scheduling is active | Configurable policy | Show the decision as an optional policy |
| WFM-DEC-005 | Payroll handoff stays blocked while disputes remain | Configurable policy | Future demonstration. Do not approve the block |
| WFM-DEC-006 | Same issue as MBD-009 | See MBD-009 | See MBD-009 |
| WFM-DEC-007 | Same issues as MBD-004 and MBD-006 | See those decisions | Keep one business context |
| WFM-DEC-008 | Name jurisdictions or keep compliance deferred | Jurisdiction-specific research | Show no statutory break, overtime, or leave rule |
| WFM-DEC-009 | Whether ADP and UKG gaps must close before design uses them | Defer to detailed specification | Those products remain boundary references |
| WFM-DEC-010 | Hospitality and restaurant together or sequential | Defer to detailed specification | The later authorized tranche covered both together. This register does not treat that sequencing choice as a newly approved product rule |

WFM-CCR-001 through WFM-CCR-007 remain recommendations. They are carried into the controlled change record. They are not approved taxonomy changes.

## Platform decisions

| ID | Decision | Primary class | Prototype treatment |
| --- | --- | --- | --- |
| PX-DEC-001 | Invitation acceptance window | Configurable policy | Show expiry. Do not require a specific window |
| PX-DEC-002 | Domain join without invitation | Configurable policy | Use invitation as the demonstration path |
| PX-DEC-003 | Customer suspension stops in-progress work or only new work | Configurable policy | Show the open choice. Do not approve either |
| PX-DEC-004 | Catalog or template publication needs a second reviewer | Configurable policy | Allow publication by Platform Superadmin in the demonstration. Label review as optional |
| PX-DEC-005 | Automatic workspace upgrade to a new template version | Configurable policy | Require an explicit upgrade preview |
| PX-DEC-006 | Empty workspace allowed for every business type | Configurable policy | Allow empty start. Label it provisional while MBD-010 is open |
| PX-DEC-007 | Which historical records remain visible after module removal | Defer to detailed specification | Keep records visible to authorized reviewers. Do not define the full retention set |
| PX-DEC-008 | Default first demonstration operation | Blocks priority prototype demonstration if a default is required | Attendance-only is the provisional demonstration default. It is not a confirmed requirement |

## Research gaps that remain decisions or limitations

| ID | Subject | Primary class | Effect |
| --- | --- | --- | --- |
| GAP-0003 | PCI DSS standard text not retrieved | Commercial or technical architecture review, after the text is examined | No payment-card control is drafted |
| GAP-0018 | Workforce leave, holiday, biometric, and contractor rules | Jurisdiction-specific research | No statutory workforce rule |
| GAP-0020 | Residency, transfer, and retention | Jurisdiction-specific research | No privacy or hosting claim |

## Proposed invariants awaiting confirmation

These are not silently approved:

- An invited user cannot operate.
- The five access controls are separate.
- A global template is not a workspace instance.
- Deactivation does not delete history.
- A missing mandatory dependency blocks activation.
- Purchase confirmation is not stock receipt.
- Company, tenant, legal entity, business unit, branch, and workspace stay distinct until stakeholders decide otherwise.
- The first tenant administrator must be Active before other invitations. This is a proposed workzenX invariant.

## Provisional demonstration assumptions

| Assumption | Why it is provisional |
| --- | --- |
| Attendance-only is the first demonstrated operation | PX-DEC-008 |
| Module activation is displayed per business workspace | MBD-009 and HRS-DEC-009 |
| Draft minimum employee fields are used | WFM-DEC-002 |
| Leave-to-shift decision is an optional policy | WFM-DEC-004 |
| Arrival continuation is an optional policy | HRS-DEC-001 |
| Invitation expiry is visible without a required window | PX-DEC-001 |
| Cross-business work stays unavailable | MBD-004 and HRS-DEC-008 |
| Industry templates are optional starting points | MBD-010 |
