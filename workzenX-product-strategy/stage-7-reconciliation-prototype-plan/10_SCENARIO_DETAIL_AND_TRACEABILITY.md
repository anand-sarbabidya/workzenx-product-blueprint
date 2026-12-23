# Scenario detail and traceability

Date: 2026-12-23
Status: Detailed requirements companion to the concise scenario catalog.
Canonical workflows are trace references. They are not rewritten here.

## RX-SCN-001

| Field | Record |
| --- | --- |
| Preconditions | Canonical modules exist in the historical baseline |
| Inputs | Systems, modules, submodules, eligibility, templates, dependencies |
| Validation | Draft template cannot be selected. Module without a catalog entry cannot be offered |
| Permissions | Only Platform Superadmin changes the global catalog |
| Source journeys | PX-JRN-001 |
| Workflows | None required before customer creation |
| Features | FEAT-00219, FEAT-00220 |
| Modules | MOD-057, MOD-050, MOD-053 |

## RX-SCN-002

| Field | Record |
| --- | --- |
| Preconditions | RX-SCN-001 complete. Entitlement recorded |
| Inputs | Customer name, contact, administrator identity, company profile, business type |
| Validation | Other users cannot be invited before the first administrator is Active. Branch is not an independent legal entity |
| Permissions | Platform Superadmin creates the tenant. Administrator completes company setup |
| Source journeys | PX-JRN-002, PX-JRN-003 |
| Workflows | WF-00001, WF-00002, XWF-0004, WF-00152 |
| Features | FEAT-00103, FEAT-00216, FEAT-00217, FEAT-00229 |
| Modules | MOD-050, MOD-048, MOD-052 |

## RX-SCN-003

| Field | Record |
| --- | --- |
| Preconditions | Active administrator. Workspace Active or Ready |
| Inputs | Person identity, invitation, memberships, role |
| Validation | Invited person cannot operate. Role cannot exceed activated modules |
| Permissions | Administrator invites and assigns. Person accepts |
| Source journeys | PX-JRN-005, PX-JRN-012 |
| Workflows | WF-00003, WF-00004, WF-00005, WF-00006, XWF-0001 |
| Features | FEAT-00115, FEAT-00218, FEAT-00221, FEAT-00223, FEAT-00226 |
| Modules | MOD-048, MOD-049, MOD-050, MOD-029 |

## RX-SCN-004 and RX-SCN-005

| Field | Record |
| --- | --- |
| Preconditions | Business unit configured. Entitlement covers intended modules |
| Inputs | Template or empty start, selections, master data, roles, policies |
| Validation | Missing dependency or master data blocks activation. Preview does not activate |
| Permissions | Tenant administrator or assigned business administrator |
| Source journeys | PX-JRN-004 |
| Workflows | WF-00151 |
| Features | FEAT-00220, FEAT-00102 distinguished from workspace instance |
| Modules | MOD-057, MOD-050, MOD-049 |
| Dependencies | PX-DEP-002 |

## RX-SCN-006

| Field | Record |
| --- | --- |
| Preconditions | MOD-031 active. Hotel, restaurant, payroll, and projects inactive |
| Inputs | Minimum employee record, clock events |
| Validation | Inactive modules are not required |
| Permissions | Employee clocks own time. Approver only if configured |
| Source journeys | WFM-JRN-005, WFM-JRN-001, PX-JRN-006 |
| Workflows | WF-00012, WF-00013 |
| Dependencies | DEP-0001 to DEP-0005 |
| Features | FEAT-00196 remains pending confirmation |

## RX-SCN-007

| Field | Record |
| --- | --- |
| Preconditions | MOD-032 active. MOD-033 active only for the shift branch |
| Inputs | Leave dates, overlap, shift assignee |
| Validation | Leave can finish if scheduling is inactive. Shift rule is provisional if scheduling is active |
| Source journeys | WFM-JRN-003, WFM-JRN-004 |
| Dependencies | DEP-0032, DEP-0034 |
| Decisions | WFM-DEC-004 remains open |

## RX-SCN-008

| Field | Record |
| --- | --- |
| Preconditions | MOD-023 active. Eligible member exists |
| Inputs | Task title, assignee, business context |
| Validation | Assignee belongs to the business and is Active |
| Source journeys | PX-JRN-009 |
| Workflows | WF-00018 |
| Dependencies | DEP-0006 to DEP-0009 |
| Features | FEAT-00060, FEAT-00209 remains a stakeholder decision |

## RX-SCN-009

| Field | Record |
| --- | --- |
| Preconditions | Property, room, and guest identity |
| Inputs | Stay dates, room, readiness |
| Validation | Room states stay distinct. Open readiness decision is not settled |
| Source journeys | HM-JRN-001, PX-JRN-008 |
| Dependencies | DEP-0045, DEP-0046 |
| Cross workflows | XWF-0005, XWF-0006 |

## RX-SCN-010

| Field | Record |
| --- | --- |
| Preconditions | Stay is in house |
| Inputs | Checkout, room condition, inspection result if required |
| Validation | Checkout is not room release |
| Source journeys | HM-JRN-003, HM-JRN-004, HM-JRN-005 |
| Features | FEAT-00317 |
| Cross workflows | XWF-0007, XWF-0008 |

## RX-SCN-011

| Field | Record |
| --- | --- |
| Preconditions | Outlet and menu item. MOD-018 active |
| Inputs | Check, items, settlement |
| Validation | Hotel modules stay inactive unless selected. Fired items only reach the kitchen |
| Source journeys | RM-JRN-002, RM-JRN-003, RM-JRN-004, PX-JRN-007 |
| Dependencies | DEP-0083, DEP-0084, DEP-0095 |
| Cross workflows | XWF-0019 |

## RX-SCN-012

| Field | Record |
| --- | --- |
| Preconditions | Stock item and location |
| Inputs | Movement, waste, count, purchase order if used |
| Validation | Waste recorded once. Confirmation does not increase stock |
| Source journeys | RM-JRN-005, PX-JRN-013 |
| Dependencies | DEP-0061, DEP-0062 |
| Features | FEAT-00341 |

## RX-SCN-013

| Field | Record |
| --- | --- |
| Preconditions | Asset or location identity |
| Inputs | Issue, restriction, completion, verification |
| Validation | Completion alone does not restore sellability |
| Source journeys | HM-JRN-006 |
| Dependencies | DEP-0053, DEP-0057, DEP-0058, DEP-0060 |
| Cross workflows | XWF-0009, XWF-0017 |

## RX-SCN-014

| Field | Record |
| --- | --- |
| Preconditions | MOD-023, and MOD-024 or MOD-025 if selected |
| Inputs | Project, task, workflow definition |
| Validation | Basic tasks run without MOD-025. Published execution requires MOD-051. Running instance keeps its version |
| Source journeys | PX-JRN-009 and Stage 6 workflow strategy |
| Workflows | WF-00015 to WF-00019 |
| Dependencies | DEP-0009, DEP-0010 |
| Features | FEAT-00102, FEAT-00123, FEAT-00211 |

## RX-SCN-015

| Field | Record |
| --- | --- |
| Preconditions | One tenant. Separate business units |
| Inputs | Separate workspaces and memberships |
| Validation | Switching business shows only that business’s active modules |
| Source journeys | PX-JRN-010, PX-JRN-011 |
| Workflows | WF-00152 |
| Features | FEAT-00152, FEAT-00230, FEAT-00253, FEAT-00259 remain stakeholder decisions |
| Open | MBD-004, MBD-005, HRS-DEC-008 |

## Access exceptions used by every operating scenario

Each operating scenario can be refused for an inactive account, an unentitled module, an entitled but inactive module, membership in another business, an inactive dependency, or a missing role. The expected outcomes are defined in the access blueprint. Detailed scenario text does not restate a different rule.
