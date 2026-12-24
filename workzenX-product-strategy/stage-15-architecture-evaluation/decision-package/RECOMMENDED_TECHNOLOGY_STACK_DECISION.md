# Recommended technology stack decision

Date: 2026-12-24
Status: Recommendation for stakeholder decision. AR-DEC-004 remains open. No stack is selected or approved.

## Recommended option

Prefer the historical stakeholder convention as the starting candidate:

| Area | Recommended candidate | Alternative |
| --- | --- | --- |
| Backend | Laravel | TypeScript server |
| Web frontend | React and TypeScript | React with the historical Ant Design component convention |
| Mobile frontend | Flutter | React Native |
| Database | PostgreSQL | Another relational database that stores the same logical keys |
| Cache | Server cache for sessions and reference data | No cache in the first release |
| Authentication | Application session plus membership records | External identity provider for sign-in only |
| Background processing | Queue workers | Database-backed job table |
| File storage | Object storage | Database storage for small files only |
| Reporting | Scoped operational queries first | Separate warehouse |
| Testing | Authorization, isolation, and idempotency contract tests, plus journey tests | UI tests only |
| CI/CD | Build and deploy the application and workers together | Independent service pipelines |
| Deployment | Separate application and worker deployments | Single process |
| Observability | Request identifier, structured logs, audit, and a failed-job view | Logs only |

The component library is not selected. Ant Design remains a historical convention, not an approved choice.

## Supporting industrial research

- The original stakeholder specification names Laravel, React, TypeScript, Ant Design, Flutter, and metadata-driven forms. That convention is historical and unapproved.
- The Stage 13 prototype uses Next.js, React, and TypeScript. The prototype is a web-client candidate only. It does not select the production stack.
- No separate measured inventory of current team skills is recorded. Team capability is unknown beyond those two sources.
- The architecture recommendation needs one transactional application, background workers, relational constraints, and tenant predicates. Those needs constrain the stack. They do not approve a vendor.

## Business implications

- The historical convention matches the implementation audience named in the original specification.
- A stack decision made before the architecture decisions would commit delivery to an unapproved operating model.
- Mobile offline behavior depends more on server authority and the still-open TD-007 action list than on the mobile framework.

## Technical implications

- The backend must keep business state, audit, and outbox rows in one transaction.
- Workers must continue when a request process restarts.
- Cache and client state must not become the authority for permission or business records.
- Reporting must keep the caller's authorized scope. A warehouse must not bypass isolation while MBD-008 is open.
- Physical schema, hosting vendor, and container platform remain later design choices.
- The chosen stack must allow stateless application instances, shared sessions, separately scaled workers, and later extraction of a selected capability. The stack decision does not approve a capacity result.

## Risks

- Laravel and a TypeScript backend both fit a modular monolith. Choosing either without AR-DEC-004 would be a silent approval.
- Treating the prototype stack as the production stack would ignore the historical mobile and backend conventions.
- A reporting warehouse introduced early can expose another business if grant checks are incomplete.
- Numeric capacity targets are untested. A stack choice does not prove those targets.

## Approval required

Stakeholders approve, reject, or replace each candidate under AR-DEC-004. This document does not approve the stack. Production implementation does not start from this recommendation.
