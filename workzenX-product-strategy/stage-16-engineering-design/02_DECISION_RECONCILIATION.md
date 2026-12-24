# Decision reconciliation

Date: 2026-12-24
Status: Reconciliation for stakeholder review. Every mapped decision remains unapproved.

The original executive package contains 12 architecture decisions. The updated stakeholder checklist contains 15 architecture entries. The three additional entries do not replace the original 12. They record the scalability refinement that was added after the original package.

## Mapping

| Checklist entry | Original decision | Relationship | Recommended option, still unapproved |
| --- | --- | --- | --- |
| 1. Application shape | 1. Modular monolith with background workers | Same decision. The later wording adds horizontal scale and a later hybrid path. | Horizontally scalable modular monolith with background workers |
| 2. Tenant and business isolation | 2. Tenant and business isolation model | Same decision | Tenant boundary, server-derived context, business keys, business-owned masters |
| 3. Organizational hierarchy | 3. Multi-business organizational hierarchy | Same decision | Tenant, business, and location; legal entity separate |
| 4. Memberships and roles | 4. Separate business memberships and roles | Same decision | Alternative A: separate membership and role in each business |
| 5. Module activation | 5. Business-level module activation | Same decision | Tenant entitlement and business-level activation |
| 6. Solution and workspace builder | 6. Configurable solution and workspace builder | Same decision | Select entitled modules; empty workspace valid |
| 7. Industry templates | 7. Optional industry templates | Same decision | Optional templates; explicit live upgrade |
| 8. Module boundaries | 8. Shared platform and industry module boundaries | Same decision | Platform services own shared services; modules own operational records |
| 9. Workflow runtime | 9. Workflow runtime | Same decision | Versioned shared runtime; instance stays in one business |
| 10. API, events, and integration | 10. API, event, and integration architecture | Same decision | Explicit commands, transactional outbox, signed webhooks |
| 11. Audit and consistency | 11. Audit and data consistency model | Same decision | Same-transaction audit and outbox; retain history |
| 12. Technology stack | 12. Technology stack recommendation | Same decision. AR-DEC-004 remains open. | Laravel, React, TypeScript, Flutter, and PostgreSQL as the preferred candidate |
| 13. Scalability and evolution | No separate original decision | Added by the scalability refinement. It details decision 1. It does not approve a service split. | Stateless instances, shared sessions, separate workers, selective extraction only when justified |
| 14. Tenant data growth | No separate original decision | Added by the scalability refinement. It details decision 2. Shared database remains the initial recommendation. Database per tenant remains an alternative. | Shared database first; replicas, partitioning, sharding, or a dedicated database only when justified |
| 15. Capacity objectives | No separate original decision | Added by the scalability refinement. It does not set numeric targets. | Confirm workload inputs before numeric targets; do not treat untested targets as achieved |

## What the reconciliation changes

- Stakeholders decide 15 architecture entries, not 12.
- Approving entry 1 without entry 13 would leave the scalability path undecided.
- Approving entry 2 without entry 14 would leave the data-growth path undecided.
- Entry 15 can be approved as a planning rule without approving any numeric service level.
- Related decisions outside the 15, including MBD-001 through MBD-010, AR-DEC-003, AR-DEC-005, AR-DEC-006, GAP-0003, GAP-0020, PX-DEC-006, and PX-DEC-007, remain separate approval items.

## What the reconciliation does not change

The original recommended options remain recommendations. Checklist order placed entries 13 through 15 after entry 1. Decision identity is the mapping above, not the display order.
