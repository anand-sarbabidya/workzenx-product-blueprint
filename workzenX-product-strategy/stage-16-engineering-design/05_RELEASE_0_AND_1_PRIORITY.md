# Release 0 and Release 1 priority

Date: 2026-12-24
Status: Proposed design priority. Not an implementation backlog approval.

The long-term product scope remains 10 domains, 59 modules, 86 submodules, and 443 canonical features. Release 0 and Release 1 are designed first because later modules depend on them. Features outside these releases stay in scope.

## Release 0 — SaaS foundation, administration, roles, and operational readiness

Release 0 designs the shared controls a tenant needs before business operations start.

| Priority area | Canonical home | Features to design first |
| --- | --- | --- |
| Sign-in and access realm | MOD-048 | FEAT-00096, FEAT-00115, FEAT-00221, FEAT-00235 |
| Roles and permissions | MOD-049 | FEAT-00013, FEAT-00062, FEAT-00222, FEAT-00223 |
| Tenant lifecycle and organization boundary | MOD-050 | FEAT-00216, FEAT-00229, FEAT-00100, FEAT-00119 |
| Audit | MOD-053 | FEAT-00070 |
| Catalog, entitlement, and master-data classification | MOD-057 | FEAT-00219, FEAT-00232, FEAT-00012 |
| SaaS configuration and platform administration | MOD-048, MOD-049, MOD-050, MOD-057 | The features above, enforced by the five access controls |

Shared services that follow the foundation, and remain in Release 0 design after identity and authorization, are MOD-051, MOD-052, MOD-054, MOD-055, MOD-056, MOD-058, and MOD-059. Their canonical features stay in scope. The 16 architecture-blocking platform features still need approved permissions and completed API contracts before implementation.

Operational readiness for Release 0 means a tenant can be administered, a user can be authorized, a denied action is refused and audited, and an inactive module cannot be used. It does not mean hotel, restaurant, or workforce operations are implemented.

## Release 1 — tenant setup, workspace, templates, and activation

| Priority area | Canonical home | Features to design first |
| --- | --- | --- |
| Tenant and company setup | MOD-050 | FEAT-00103, FEAT-00216 |
| User invitation and activation | MOD-048, MOD-050 | FEAT-00218, FEAT-00221 |
| Business and workspace creation | MOD-050 | FEAT-00152, FEAT-00184, FEAT-00217, FEAT-00231 |
| Multiple-business membership | MOD-050 | FEAT-00230, subject to MBD-004 |
| Workspace template selection | MOD-057, with MOD-025 templates later | Template authority remains MBD-007 and MBD-010 |
| Management system selection | MOD-057 | FEAT-00219 and the solution-builder decision |
| Module and submodule activation | MOD-057 | FEAT-00220 |
| Roles in the new business | MOD-049 | FEAT-00222, FEAT-00223 |
| Operational readiness | Platform modules | Empty workspace remains valid. Activation refuses a missing mandatory dependency and names it. |

Company, legal entity, business, and location stay separate while checklist entry 3 is unapproved. A prototype refusal of a second business membership is not permanent policy while MBD-004 is open.

## Later releases remain in the catalog

- Release 2: standalone operational modules
- Release 3: integrated cross-industry workflows
- Later releases: remaining canonical management systems, including payroll after jurisdiction decisions

MOD-025 configurable workflow is designed with the shared runtime. Business modules that can operate without it keep that fallback. MOD-034 payroll stays later while WFM-DEC-008 is open.

## Design order

1. Release 0 identity, roles, tenant boundary, entitlement, and audit
2. Release 1 company setup, invitation, business creation, templates, management-system selection, and activation
3. Remaining Release 0 shared services
4. Release 2 and later modules, without removing them from the 443-feature catalog
